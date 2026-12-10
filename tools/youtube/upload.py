"""Uploads the lesson videos to YouTube (Data API v3), one playlist per course, and keeps their metadata in sync.

python3 tools/youtube/make_manifest.py                          (writes manifest.json from the course.json files)
python3 tools/youtube/upload.py --whoami                        (checks the token: prints the channel it uploads to)
python3 tools/youtube/upload.py --dry-run                       (prints what it would do; touches no network)
python3 tools/youtube/upload.py --privacy unlisted              (or public / private)
python3 tools/youtube/upload.py --only hindi-plays,hindi-essays (just these playlists, by course id)
python3 tools/youtube/upload.py --publish-at 2026-12-06T04:30:00Z (new uploads stay private and go public then)
python3 tools/youtube/upload.py --channel channel.json          (also sets the channel description and keywords)
python3 tools/youtube/upload.py --prune-playlists               (also removes playlist items that are not this
                                                                 manifest's uploads, e.g. the old 720p copies)

Every run is a sync, so re-running is safe:
- playlists: reused by course id (state.json "playlist_ids"), or found by their old titles, and renamed / re-described
  with playlists.update when the manifest changed them; created only when none exists;
- videos: uploaded once (resumable, 8 MB chunks). "{playlist}" and "{video:<file>}" in descriptions become links;
  an uploaded video whose title, description or tags differ from the manifest gets videos.update;
- thumbnails: thumbnails.set with the manifest's PNG, again whenever the PNG changes.
Sign-in, two ways (since 8 Dec 2026 the saved sign-in works in the cloud too: copy secrets/youtube-login.json from the private
abuzar-video-studio repo to the login.json path below, and no token is needed):
- cloud session: the network proxy adds a 1-hour access token (OAuth Playground, saved in the secure form) to every
  request to www.googleapis.com; nothing is on disk.
- own PC, once: `upload.py --login client_secret.json` (a "Desktop app" OAuth client from Google Cloud > Credentials)
  opens the browser, you allow it, and the refresh token is kept in ~/.config/exam-paper-youtube/login.json (outside
  the repo). Every later run gets fresh access tokens by itself; no more tokens to paste. `--logout` forgets it. state.json remembers what is done, so a re-run carries on where it stopped (after an expired token,
or YouTube's daily limit).
"""
import argparse, hashlib, json, os, re, socket, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
AUTH = {"Authorization": "Bearer proxy-injected"}
LOGIN = os.path.join(os.path.expanduser("~"), ".config", "exam-paper-youtube", "login.json")
SCOPE = "https://www.googleapis.com/auth/youtube"
# With the saved sign-in, talk to youtube.googleapis.com: the cloud proxy replaces the Authorization header on
# www.googleapis.com with its own, and YouTube then refuses the request (401).
API = "https://youtube.googleapis.com" if os.path.exists(LOGIN) else "https://www.googleapis.com"
_access = {"token": None, "exp": 0.0}


def _token_post(fields):
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=urllib.parse.urlencode(fields).encode(),
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise Stop(f"Google sign-in failed ({e.code}): {e.read().decode(errors='replace')[:300]} "
                   "If it says invalid_grant, sign in again with --login.")


def auth_header(force=False):
    """The proxy's header in the cloud; on a PC that ran --login, a fresh access token from the saved refresh token."""
    if not os.path.exists(LOGIN):
        return AUTH
    if force or time.time() > _access["exp"] - 120:
        L = json.load(open(LOGIN))
        d = _token_post({"client_id": L["client_id"], "client_secret": L["client_secret"],
                         "refresh_token": L["refresh_token"], "grant_type": "refresh_token"})
        _access.update(token=d["access_token"], exp=time.time() + d.get("expires_in", 3600))
    return {"Authorization": f"Bearer {_access['token']}"}


def login(client_file):
    """One-time sign-in on your own PC (loopback flow with PKCE); keeps only the refresh token, in LOGIN."""
    import base64, http.server, secrets, webbrowser
    c = json.load(open(client_file))
    c = c.get("installed") or c.get("web") or c
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            got.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
            msg = "Sign-in cancelled." if "error" in got else "Signed in."
            self.wfile.write(f"<h2>{msg} You can close this tab and go back to the terminal.</h2>".encode())

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_address[1]}"
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code", "scope": SCOPE,
        "access_type": "offline", "prompt": "consent", "code_challenge": challenge, "code_challenge_method": "S256"})
    print("Opening the browser to sign in. If it doesn't open, paste this link into it:\n" + url, flush=True)
    webbrowser.open(url)
    while "code" not in got and "error" not in got:
        srv.handle_request()
    if "error" in got:
        raise Stop(f"Sign-in was cancelled or refused: {got['error']}")
    d = _token_post({"code": got["code"], "client_id": c["client_id"], "client_secret": c["client_secret"],
                     "redirect_uri": redirect, "grant_type": "authorization_code", "code_verifier": verifier})
    if "refresh_token" not in d:
        raise Stop("Google sent no refresh token. Remove the app at myaccount.google.com/permissions and run --login again.")
    os.makedirs(os.path.dirname(LOGIN), exist_ok=True)
    fd = os.open(LOGIN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump({"client_id": c["client_id"], "client_secret": c["client_secret"], "refresh_token": d["refresh_token"]}, f)
    print(f"Signed in. Saved to {LOGIN} (only on this PC). From now on uploads need no token.")
CHUNK = 8 * 1024 * 1024                      # a multiple of 256 KiB, as resumable uploads require
LONG = 15 * 60                               # longer videos need a phone-verified channel, or YouTube deletes them
SITE = "https://bcom3.vercel.app/"
CATEGORY = "27"                              # Education


class Stop(SystemExit):
    pass


def explain(code, msg, what):
    if code == 401:
        return ("The token was refused (it lasts 1 hour). Make a new access token in the OAuth Playground, save it in "
                "the secure form, and run this again: it carries on where it stopped. (On your own PC: run --login once "
                "and tokens renew by themselves.)")
    if "uploadLimitExceeded" in msg:
        return ("YouTube's daily upload limit for this channel is reached (it resets about 24 hours later). "
                "Run this again tomorrow with a fresh token: it carries on where it stopped.")
    if code == 403 and ("quotaExceeded" in msg or "dailyLimit" in msg):
        return "The API project's daily quota is used up. Run this again tomorrow: it carries on where it stopped."
    if code == 403 and "insufficient" in msg.lower():
        return "The token has the wrong scope. In the OAuth Playground pick https://www.googleapis.com/auth/youtube."
    if "channelTitleUpdateForbidden" in msg:
        return "The API cannot rename a channel: change the name in YouTube Studio > Customization > Basic info."
    return f"HTTP {code} on {what}: {msg}"


def call(method, url, body=None, headers=None, raw=None, ok=()):
    """Returns (status, headers, body). Status codes in `ok` (e.g. 308) come back instead of raising."""
    h = {**auth_header(), **(headers or {})}
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    if body is not None and raw is None:
        h["Content-Type"] = "application/json; charset=UTF-8"
    for attempt in range(5):
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            if e.code in ok:
                return e.code, dict(e.headers), e.read()
            msg = e.read().decode(errors="replace")[:600]
            if e.code in (500, 502, 503, 504) and attempt < 4:
                time.sleep(5 * (attempt + 1)); continue
            if e.code == 401 and os.path.exists(LOGIN) and attempt == 0:   # expired mid-run: renew once and retry
                h.update(auth_header(force=True)); continue
            raise Stop(explain(e.code, msg, f"{method} {url.split('?')[0]}"))
        except (urllib.error.URLError, ConnectionError, socket.timeout, TimeoutError) as e:
            if attempt < 4:
                time.sleep(5 * (attempt + 1)); continue
            raise Stop(f"Network error on {method} {url.split('?')[0]}: {e}")


def seconds(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)


def next_offset(headers):
    r = headers.get("Range") or headers.get("range")      # "bytes=0-1234" = bytes 0..1234 are stored
    return int(r.split("-")[1]) + 1 if r else 0


def digest(*parts):
    return hashlib.sha1(json.dumps(parts, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def local(path):
    return os.path.join(ROOT, path)            # an absolute path stays as it is


VIDEO_DIR = None                               # --video-dir: take each video by file name from there (the 1080p copies)


def video(path):
    return os.path.join(VIDEO_DIR, os.path.basename(path)) if VIDEO_DIR else local(path)


# ---- metadata ---------------------------------------------------------------------------------------------------------

def fill(text, pid, st):
    """{playlist} -> the playlist link; {video:<file>} -> that lesson's YouTube link once it is up (else the website)."""
    text = text.replace("{playlist}", f"https://www.youtube.com/playlist?list={pid}" if pid else SITE)
    return re.sub(r"\{video:([^}]+)\}",
                  lambda m: f"https://youtu.be/{st['videos'][m.group(1)]}" if m.group(1) in st["videos"] else SITE, text)


def snippet(v, pid, st):
    return {"title": v["title"][:100], "description": fill(v["description"], pid, st)[:5000], "tags": v.get("tags", []),
            "categoryId": CATEGORY, "defaultLanguage": v.get("lang", "en"), "defaultAudioLanguage": v.get("lang", "en")}


def upload_video(v, sn, privacy, publish_at=None):
    status = {"privacyStatus": "private", "publishAt": publish_at} if publish_at else {"privacyStatus": privacy}
    meta = {"snippet": sn, "status": status | {"selfDeclaredMadeForKids": False, "embeddable": True}}
    blob = open(video(v["file"]), "rb").read()
    size = len(blob)
    _, h, _ = call("POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", meta,
                   {"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    session = h.get("Location") or h.get("location")
    off = 0
    for _ in range(200):
        end = min(off + CHUNK, size) - 1
        try:
            code, h, out = call("PUT", session, raw=blob[off:end + 1], ok=(308,),
                                headers={"Content-Type": "video/mp4", "Content-Range": f"bytes {off}-{end}/{size}"})
        except Stop as e:
            if "Network error" not in str(e):
                raise
            code, h, out = call("PUT", session, raw=b"", ok=(308,), headers={"Content-Range": f"bytes */{size}"})
        if code in (200, 201):
            res = json.loads(out)
            return res["id"], res.get("status", {}).get("privacyStatus", "?")
        off = next_offset(h)
    raise Stop(f"Upload of {v['file']} did not finish")


def update_video(vid, sn):
    """videos.update replaces the whole snippet, so title, category and everything else go in every time."""
    call("PUT", f"{API}/youtube/v3/videos?part=snippet", {"id": vid, "snippet": sn})


def set_thumbnail(vid, path):
    """Returns None when set, else the reason (403: custom thumbnails not allowed yet; 429: today's limit reached)."""
    png = open(local(path), "rb").read()
    kind = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    code, _, out = call("POST", f"{API}/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=media", raw=png,
                        headers={"Content-Type": kind}, ok=(403, 429))
    if code == 403:
        return ("custom thumbnails are not allowed for this channel yet (verify it at youtube.com/verify, then run "
                "this again)" + (f": {out.decode(errors='replace')[:200]}" if b"forbidden" not in out else ""))
    if code == 429:
        return "YouTube's daily custom-thumbnail limit is reached; run this again tomorrow"
    return None


# ---- playlists --------------------------------------------------------------------------------------------------------

def find_playlist(pl, st):
    pid = st["playlist_ids"].get(pl["id"])
    for t in [pl["title"]] + pl.get("old_titles", []):
        pid = pid or st["playlists"].get(t)
    return pid


def sync_playlist(pl, st, privacy, save):
    pid, want = find_playlist(pl, st), digest(pl["title"], pl["description"])
    if not pid:
        _, _, out = call("POST", f"{API}/youtube/v3/playlists?part=snippet,status",
                         {"snippet": {"title": pl["title"][:150], "description": pl["description"][:5000]},
                          "status": {"privacyStatus": privacy}})
        pid = json.loads(out)["id"]
        print(f"playlist created: {pl['title']}", flush=True)
    elif st["playlist_meta"].get(pl["id"]) != want:   # playlists.update replaces the snippet: title and description both
        call("PUT", f"{API}/youtube/v3/playlists?part=snippet",
             {"id": pid, "snippet": {"title": pl["title"][:150], "description": pl["description"][:5000]}})
        print(f"playlist updated: {pl['title']}", flush=True)
    st["playlist_ids"][pl["id"]], st["playlist_meta"][pl["id"]] = pid, want
    st["playlists"][pl["title"]] = pid
    save()
    return pid


def add_to_playlist(pid, vid, pos):
    call("POST", f"{API}/youtube/v3/playlistItems?part=snippet",
         {"snippet": {"playlistId": pid, "position": pos, "resourceId": {"kind": "youtube#video", "videoId": vid}}})


def prune_playlist(pid, keep):
    """Removes items whose video is not one of `keep` (e.g. the earlier 720p uploads). The videos themselves stay."""
    token, gone = "", 0
    while True:
        _, _, out = call("GET", f"{API}/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={pid}"
                                + (f"&pageToken={token}" if token else ""))
        page = json.loads(out)
        for it in page.get("items", []):
            if it["snippet"]["resourceId"].get("videoId") not in keep:
                call("DELETE", f"{API}/youtube/v3/playlistItems?id={it['id']}")
                gone += 1
                print(f"   removed from playlist: {it['snippet'].get('title', '?')[:60]}", flush=True)
        token = page.get("nextPageToken")
        if not token:
            return gone


# ---- channel ----------------------------------------------------------------------------------------------------------

def channel_settings(path):
    c = json.load(open(path, encoding="utf-8"))
    kw = " ".join(f'"{k}"' if " " in k else k for k in c["keywords"])
    assert len(c["description"]) <= 1000, f"channel description is {len(c['description'])} characters (max 1000)"
    assert len(kw) <= 500, f"channel keywords are {len(kw)} characters (max 500)"
    assert not re.search("[<>]", c["description"] + kw), "no < or > in channel text"
    return {"description": c["description"], "keywords": kw, "defaultLanguage": c.get("defaultLanguage", "en"),
            "country": c.get("country", "IN")}, c.get("trailer")


def update_channel(want, trailer, st):
    """channels.update overwrites every brandingSettings value it is not sent, so fetch them all, change only ours.
    The channel title cannot change through the API (it must stay as it is), nor can the handle.
    `trailer` (a manifest video file) becomes the trailer for visitors who have not subscribed, once it is uploaded."""
    if trailer in st["videos"]:
        want = {**want, "unsubscribedTrailer": st["videos"][trailer]}
    elif trailer:
        print(f"channel trailer not set yet: {trailer} is not uploaded", flush=True)
    _, _, out = call("GET", f"{API}/youtube/v3/channels?part=brandingSettings&mine=true")
    ch = json.loads(out)["items"][0]
    bs = ch.get("brandingSettings", {})
    bs["channel"] = {**bs.get("channel", {}), **want}
    call("PUT", f"{API}/youtube/v3/channels?part=brandingSettings", {"id": ch["id"], "brandingSettings": bs})
    print(f"channel updated: description ({len(want['description'])} chars), keywords ({len(want['keywords'])} chars). "
          f"Channel name: '{bs['channel'].get('title', '?')}' (the name and handle change only in YouTube Studio).",
          flush=True)


# ---- main -------------------------------------------------------------------------------------------------------------

def dry_run(m, st, only, a):
    for pl in m["playlists"]:
        if only and pl["id"] not in only:
            continue
        pid = find_playlist(pl, st)
        how = (f"reuse {pid}" + ("" if st["playlist_meta"].get(pl["id"]) == digest(pl["title"], pl["description"])
                                 else ", update title/description")) if pid else f"create ({a.privacy})"
        print(f"PLAYLIST [{pl['id']}] {pl['title']}  ({len(pl['videos'])} videos; {how})")
        for v in pl["videos"]:
            f = video(v["file"])
            vid = st["videos"].get(v["file"])
            sn = snippet(v, pid, st)
            state = ("up, metadata " + ("ok" if st["meta"].get(v["file"]) == digest(sn) else "to update")) if vid else "to upload"
            long = "  [over 15 min]" if os.path.exists(f) and seconds(f) > LONG else ""
            th = v.get("thumbnail")
            th_s = ("thumb " + (f"{os.path.getsize(local(th)) / 1e6:.2f} MB" if os.path.exists(local(th)) else "MISSING")) if th else "no thumb"
            size = f"{os.path.getsize(f) / 1e6:5.1f} MB" if os.path.exists(f) else "  MISSING"
            print(f"   {size}  {len(v['title']):3d}c  {len(v.get('chapters', [])):2d} ch  {th_s}  {state}{long}\n"
                  f"      {v['title']}")
            left = re.findall(r"\{[a-z]+[:}]", sn["description"])
            assert not left, f"unfilled placeholder in {v['file']}: {left}"
    if a.channel:
        c, trailer = channel_settings(a.channel)
        tr = (f"trailer {trailer} ({'uploaded' if trailer in st['videos'] else 'after it is uploaded'})" if trailer
              else "no trailer")
        print(f"CHANNEL would set: description {len(c['description'])} chars, keywords {len(c['keywords'])} chars, "
              f"language {c['defaultLanguage']}, country {c['country']}, {tr}. (Name and handle: by hand in Studio.)")
    if a.prune_playlists:
        print("PRUNE would remove, from each playlist, every item that is not one of its manifest videos.")
    print("dry run: nothing was sent.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", nargs="?", default=os.path.join(HERE, "manifest.json"))
    ap.add_argument("--privacy", default="unlisted", choices=["public", "unlisted", "private"])
    ap.add_argument("--only", help="comma-separated course ids, e.g. hindi-plays,english-lessons")
    ap.add_argument("--channel", help="channel.json: set the channel description and keywords (brandingSettings)")
    ap.add_argument("--prune-playlists", action="store_true", help="remove playlist items that are not manifest videos")
    ap.add_argument("--video-dir", help="folder with the video files to upload, matched by file name (e.g. the 1080p renders)")
    ap.add_argument("--publish-at", help="schedule new uploads: private until this UTC time (RFC 3339), then public")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--whoami", action="store_true")
    ap.add_argument("--login", metavar="CLIENT_SECRET_JSON", help="one-time sign-in on your own PC; later runs need no token")
    ap.add_argument("--logout", action="store_true", help="forget the sign-in saved by --login")
    a = ap.parse_args()
    if a.login:
        return login(a.login)
    if a.logout:
        if os.path.exists(LOGIN):
            os.remove(LOGIN)
        return print("Signed out on this PC.")
    global VIDEO_DIR
    VIDEO_DIR = a.video_dir
    if a.whoami:
        _, _, out = call("GET", f"{API}/youtube/v3/channels?part=snippet&mine=true")
        items = json.loads(out).get("items", [])
        print("channel:", ", ".join(f"{i['snippet']['title']} (https://www.youtube.com/channel/{i['id']})" for i in items)
              or "none: this Google account has no YouTube channel yet (create one on youtube.com first)")
        return
    m = json.load(open(a.manifest, encoding="utf-8"))
    only = set(a.only.split(",")) if a.only else None
    sp = os.path.join(HERE, "state.json")
    st = json.load(open(sp)) if os.path.exists(sp) else {}
    for k, empty in (("videos", {}), ("playlists", {}), ("added", []), ("playlist_ids", {}), ("playlist_meta", {}),
                     ("meta", {}), ("thumbs", {})):
        st.setdefault(k, empty)
    if a.dry_run:
        return dry_run(m, st, only, a)
    save = lambda: json.dump(st, open(sp, "w"), indent=1)
    channel = channel_settings(a.channel) if a.channel else None     # checked before anything is sent
    _, _, out = call("GET", f"{API}/youtube/v3/channels?part=status&mine=true")
    long_ok = json.loads(out)["items"][0]["status"].get("longUploadsStatus") == "allowed"
    if not long_ok:
        print("This channel can't take videos over 15 minutes yet (verify it at youtube.com/verify): "
              "those are skipped this run.", flush=True)
    skipped, thumbs_off = [], None
    for pl in m["playlists"]:
        if only and pl["id"] not in only:
            continue
        pid = sync_playlist(pl, st, a.privacy, save)
        for v in pl["videos"]:
            f = v["file"]
            sn = snippet(v, pid, st)
            if f not in st["videos"]:
                if not os.path.exists(video(f)):              # not rendered yet: the next run uploads it
                    skipped.append(v["title"]); continue
                if not long_ok and seconds(video(f)) > LONG:
                    skipped.append(v["title"]); continue
                t = time.time()
                vid, priv = upload_video(v, sn, a.privacy, a.publish_at)
                st["videos"][f], st["meta"][f] = vid, digest(sn); save()
                print(f"uploaded ({priv}{', public at ' + a.publish_at if a.publish_at else ''}, {time.time() - t:.0f}s)  https://youtu.be/{vid}  {v['title'][:60]}", flush=True)
            elif st["meta"].get(f) != digest(sn):
                update_video(st["videos"][f], sn)
                st["meta"][f] = digest(sn); save()
                print(f"metadata updated  https://youtu.be/{st['videos'][f]}  {v['title'][:60]}", flush=True)
            vid = st["videos"][f]
            th = v.get("thumbnail")
            if th and not thumbs_off and os.path.exists(local(th)):
                h = hashlib.sha1(open(local(th), "rb").read()).hexdigest()[:16]
                if st["thumbs"].get(f) != h:
                    thumbs_off = set_thumbnail(vid, th)
                    if thumbs_off:
                        print(f"thumbnails paused: {thumbs_off}", flush=True)
                    else:
                        st["thumbs"][f] = h; save()
                        print(f"thumbnail set  {os.path.basename(th)}", flush=True)
            key = f"{pid}:{vid}"
            if key not in st["added"]:          # position = how many earlier lessons are already in the playlist
                pos = sum(f"{pid}:{st['videos'].get(w['file'])}" in st["added"] for w in pl["videos"][:pl["videos"].index(v)])
                add_to_playlist(pid, vid, pos); st["added"].append(key); save()
        if a.prune_playlists:
            keep = {st["videos"][f] for f in [v["file"] for v in pl["videos"]] + pl.get("keep", []) if f in st["videos"]}
            print(f"   pruned {prune_playlist(pid, keep)} old item(s)", flush=True)
        print(f"done: {pl['title']}  https://www.youtube.com/playlist?list={pid}", flush=True)
    # descriptions that link to another lesson ({video:...}) may have been written before that lesson was up
    for pl in m["playlists"]:
        if only and pl["id"] not in only:
            continue
        pid = st["playlist_ids"].get(pl["id"])
        for v in pl["videos"]:
            sn = snippet(v, pid, st)
            if v["file"] in st["videos"] and st["meta"].get(v["file"]) != digest(sn):
                update_video(st["videos"][v["file"]], sn); st["meta"][v["file"]] = digest(sn); save()
                print(f"links updated  {v['title'][:60]}", flush=True)
    if channel:                                 # last, so the trailer video exists
        update_channel(*channel, st)
    if skipped:
        print(f"skipped {len(skipped)} (not rendered yet, or over 15 min on an unverified channel): " + "; ".join(t[:40] for t in skipped))


if __name__ == "__main__":
    main()
