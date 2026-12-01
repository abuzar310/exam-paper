"""Uploads the lesson videos to YouTube (Data API v3), one playlist per course.

python3 tools/youtube/make_manifest.py                          (writes manifest.json from the course.json files)
python3 tools/youtube/upload.py --whoami                        (checks the token: prints the channel it uploads to)
python3 tools/youtube/upload.py --dry-run                       (prints what it would upload)
python3 tools/youtube/upload.py --privacy unlisted              (or public / private)
python3 tools/youtube/upload.py --only hindi-plays,hindi-essays (just these playlists, by course id)

The access token is never in this file or on disk: the session's network proxy adds it to every request to
www.googleapis.com. state.json remembers what is already uploaded, so a re-run skips those and carries on where it
stopped (after an expired token, or YouTube's daily limit).
"""
import argparse, json, os, socket, subprocess, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
API = "https://www.googleapis.com"
AUTH = {"Authorization": "Bearer proxy-injected"}
CHUNK = 8 * 1024 * 1024                      # a multiple of 256 KiB, as resumable uploads require
LONG = 15 * 60                               # longer videos need a phone-verified channel, or YouTube deletes them


class Stop(SystemExit):
    pass


def explain(code, msg, what):
    if code == 401:
        return ("The token was refused (it lasts 1 hour). Make a new access token in the OAuth Playground, save it in "
                "the secure form, and run this again: it carries on where it stopped.")
    if "uploadLimitExceeded" in msg:
        return ("YouTube's daily upload limit for this channel is reached (it resets about 24 hours later). "
                "Run this again tomorrow with a fresh token: it carries on where it stopped.")
    if code == 403 and ("quotaExceeded" in msg or "dailyLimit" in msg):
        return "The API project's daily quota is used up. Run this again tomorrow: it carries on where it stopped."
    if code == 403 and "insufficient" in msg.lower():
        return "The token has the wrong scope. In the OAuth Playground pick https://www.googleapis.com/auth/youtube."
    return f"HTTP {code} on {what}: {msg}"


def call(method, url, body=None, headers=None, raw=None, ok=()):
    """Returns (status, headers, body). Status codes in `ok` (e.g. 308) come back instead of raising."""
    h = {**AUTH, **(headers or {})}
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


def upload_video(v, privacy):
    meta = {"snippet": {"title": v["title"][:100], "description": v["description"][:5000], "tags": v.get("tags", []),
                        "categoryId": "27", "defaultLanguage": v.get("lang", "en"), "defaultAudioLanguage": v.get("lang", "en")},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "embeddable": True}}
    blob = open(os.path.join(ROOT, v["file"]), "rb").read()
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


def playlist(title, description, privacy):
    _, _, out = call("POST", f"{API}/youtube/v3/playlists?part=snippet,status",
                     {"snippet": {"title": title[:150], "description": description[:5000]}, "status": {"privacyStatus": privacy}})
    return json.loads(out)["id"]


def add_to_playlist(pid, vid, pos):
    call("POST", f"{API}/youtube/v3/playlistItems?part=snippet",
         {"snippet": {"playlistId": pid, "position": pos, "resourceId": {"kind": "youtube#video", "videoId": vid}}})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", nargs="?", default=os.path.join(HERE, "manifest.json"))
    ap.add_argument("--privacy", default="unlisted", choices=["public", "unlisted", "private"])
    ap.add_argument("--only", help="comma-separated course ids, e.g. hindi-plays,english-lessons")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--whoami", action="store_true")
    a = ap.parse_args()
    if a.whoami:
        _, _, out = call("GET", f"{API}/youtube/v3/channels?part=snippet&mine=true")
        items = json.loads(out).get("items", [])
        print("channel:", ", ".join(f"{i['snippet']['title']} (https://www.youtube.com/channel/{i['id']})" for i in items)
              or "none: this Google account has no YouTube channel yet (create one on youtube.com first)")
        return
    m = json.load(open(a.manifest, encoding="utf-8"))
    only = set(a.only.split(",")) if a.only else None
    sp = os.path.join(HERE, "state.json")
    st = json.load(open(sp)) if os.path.exists(sp) else {"videos": {}, "playlists": {}, "added": []}
    save = lambda: json.dump(st, open(sp, "w"), indent=1)
    long_ok = True
    if not a.dry_run:
        _, _, out = call("GET", f"{API}/youtube/v3/channels?part=status&mine=true")
        long_ok = json.loads(out)["items"][0]["status"].get("longUploadsStatus") == "allowed"
        if not long_ok:
            print("This channel can't take videos over 15 minutes yet (verify it at youtube.com/verify): "
                  "those are skipped this run.", flush=True)
    skipped = []
    for pl in m["playlists"]:
        if only and pl["id"] not in only:
            continue
        if a.dry_run:
            print(f"PLAYLIST {pl['title']}  [{pl['id']}, {len(pl['videos'])} videos, {a.privacy}]")
            for v in pl["videos"]:
                done = "  (already up)" if v["file"] in st["videos"] else ""
                f = os.path.join(ROOT, v["file"]); long = "  [over 15 min]" if seconds(f) > LONG else ""
                print(f"   {os.path.getsize(f) / 1e6:5.1f} MB  {v['title']}{long}{done}")
            continue
        if pl["title"] not in st["playlists"]:
            st["playlists"][pl["title"]] = playlist(pl["title"], pl["description"], a.privacy); save()
            print(f"playlist created: {pl['title']}", flush=True)
        pid = st["playlists"][pl["title"]]
        for v in pl["videos"]:
            if v["file"] not in st["videos"]:
                if not long_ok and seconds(os.path.join(ROOT, v["file"])) > LONG:
                    skipped.append(v["title"]); continue
                t = time.time()
                vid, priv = upload_video(v, a.privacy)
                st["videos"][v["file"]] = vid; save()
                print(f"uploaded ({priv}, {time.time() - t:.0f}s)  https://youtu.be/{vid}  {v['title'][:60]}", flush=True)
            key = f"{pid}:{st['videos'][v['file']]}"
            if key not in st["added"]:          # position = how many earlier lessons are already in the playlist
                pos = sum(f"{pid}:{st['videos'].get(w['file'])}" in st["added"] for w in pl["videos"][:pl["videos"].index(v)])
                add_to_playlist(pid, st["videos"][v["file"]], pos); st["added"].append(key); save()
        print(f"done: {pl['title']}  https://www.youtube.com/playlist?list={pid}", flush=True)
    if skipped:
        print(f"skipped {len(skipped)} over 15 min (channel not verified): " + "; ".join(t[:40] for t in skipped))


if __name__ == "__main__":
    main()
