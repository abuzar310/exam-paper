// Posts a "someone opened the site" message to the owner's Discord channel (his request, 2 Dec 2026).
// The site calls this once per browser session (site/app.js, sendVisit). The webhook URL is the Vercel
// environment variable DISCORD_VISIT_WEBHOOK on the exam-paper-bcom project; it is never in this repo.
// Place comes from Vercel's own IP lookup (city level, approximate). The IP address itself is not sent.
// Since 3 Dec 2026 a classmate can tell the site their name, course and college (the "Who's studying today?" card):
// the card's first send is kind "hello" ("New student: ..."), and later visit alerts carry the same details.
// Since 4 Dec 2026 the same visits are also counted in Upstash Redis for the owner's dashboard (api/admin.mjs):
// counts per day, unique visitors, devices, places, where people came from, the students who filled in the card,
// and (kind "hit") which papers, PDFs and videos are opened. No IP address is stored.
import { dayOf, KEEP_DAYS, pipe } from "./_redis.mjs";

const SITES = new Set(["https://bcom3.vercel.app", "https://exam-paper-bcom.vercel.app"]);
const recent = new Map(); // visitor id -> last post time, so a burst of reloads posts once (best effort)
const hellos = new Map(); // visitor id + details -> last post time: the same card sent twice posts once
const COURSES = new Set(["B.Com", "BBA"]);

const clean = (t, n = 80) => String(t ?? "").replace(/[@*_`~|>#\[\]<]/g, "").replace(/\s+/g, " ").trim().slice(0, n);
// What a student typed: line breaks and tabs made spaces, control and invisible characters removed (the joiners
// Kannada and Hindi need are kept), cut to n characters. Then made safe for Discord: markdown escaped so it shows as
// typed, mentions broken so @everyone, @here or <@123> can never ping anyone, and "https\://" is no link.
function typed(t, n) {
  const s = String(t ?? "").normalize("NFC").replace(/\s+/g, " ")
    .replace(/(?![\u200c\u200d])[\p{Cc}\p{Cf}]/gu, "").replace(/ {2,}/g, " ").trim();
  return [...s].slice(0, n).join("").trim();
}
const safe = (t) => t
  .replace(/[\\*_~`|>#\-\[\]()<:]/g, "\\$&")  // markdown; the < of <@id>, <#channel>, <t:time>; the : of links
  .replace(/@/g, "@\u200b");                  // @everyone, @here, @name
function student(v) {
  const name = typed(v.name, 40), college = typed(v.college, 60), course = String(v.course ?? "").trim();
  if ([...name].length < 2 || !/\p{L}/u.test(name) || !COURSES.has(course)) return null;
  return { name: safe(name), course, college: safe(college), raw: `${name}|${course}|${college}` };
}

const header = (req, k) => { try { return decodeURIComponent(req.headers.get(k) || ""); } catch { return req.headers.get(k) || ""; } };

const COUNTRIES = { IN: "India", US: "United States", GB: "United Kingdom", AE: "UAE", SA: "Saudi Arabia" };
const REGIONS_IN = { KA: "Karnataka", MH: "Maharashtra", TN: "Tamil Nadu", AP: "Andhra Pradesh", TG: "Telangana",
  KL: "Kerala", GA: "Goa", DL: "Delhi", UP: "Uttar Pradesh", GJ: "Gujarat", RJ: "Rajasthan", WB: "West Bengal" };

function device(ua, hints) {
  const os =
    /Android ([\d.]+)/.exec(ua) ? `Android ${/Android ([\d.]+)/.exec(ua)[1]}` :
    /(iPhone|iPad|iPod).*? OS ([\d_]+)/.exec(ua) ? `iOS ${/OS ([\d_]+)/.exec(ua)[1].replace(/_/g, ".")}` :
    /Windows NT 10/.test(ua) ? "Windows 10/11" : /Windows NT ([\d.]+)/.test(ua) ? "Windows" :
    /Mac OS X/.test(ua) ? "macOS" : /CrOS/.test(ua) ? "ChromeOS" : /Linux/.test(ua) ? "Linux" : "Unknown OS";
  const kind = /iPad|Tablet/.test(ua) || (/Android/.test(ua) && !/Mobile/.test(ua)) ? "Tablet"
    : /Mobi|iPhone|Android/.test(ua) ? "Phone" : "Computer";
  const browser =
    /Instagram/.test(ua) ? "Instagram in-app browser" : /FBAN|FBAV/.test(ua) ? "Facebook in-app browser" :
    /SamsungBrowser\/([\d]+)/.exec(ua) ? `Samsung Internet ${/SamsungBrowser\/([\d]+)/.exec(ua)[1]}` :
    /EdgA?\/([\d]+)/.exec(ua) ? `Edge ${/EdgA?\/([\d]+)/.exec(ua)[1]}` :
    /OPR\/([\d]+)/.exec(ua) ? `Opera ${/OPR\/([\d]+)/.exec(ua)[1]}` :
    /Firefox\/([\d]+)/.exec(ua) ? `Firefox ${/Firefox\/([\d]+)/.exec(ua)[1]}` :
    /CriOS\/([\d]+)/.exec(ua) ? `Chrome ${/CriOS\/([\d]+)/.exec(ua)[1]} (iPhone)` :
    /Chrome\/([\d]+)/.exec(ua) ? `Chrome ${/Chrome\/([\d]+)/.exec(ua)[1]}` :
    /Version\/([\d.]+).*Safari/.exec(ua) ? `Safari ${/Version\/([\d.]+)/.exec(ua)[1]}` : "Unknown browser";
  // Model: Chrome on Android tells it through client hints; older Android user agents carry it ("; SM-A515F)").
  let model = clean(hints?.model, 40);
  if (!model) { const m = /Android [\d.]+; (?:[a-z]{2}-[a-z]{2}; )?([^;)]+?)(?: Build|\))/i.exec(ua); if (m && m[1] !== "K") model = clean(m[1], 40); }
  if (!model && /iPhone/.test(ua)) model = "iPhone"; else if (!model && /iPad/.test(ua)) model = "iPad";
  const osVer = clean(hints?.platformVersion, 12);
  const osFull = osVer && /^Android/.test(os) ? `Android ${osVer.split(".")[0]}` : osVer && /^Windows/.test(os) && Number(osVer.split(".")[0]) >= 13 ? "Windows 11" : os;
  return { kind, os: osFull, browser, model };
}

function cameFrom(ref) {
  if (!ref) return "Opened directly (link, bookmark or home-screen app)";
  try {
    const h = new URL(ref).hostname.replace(/^www\./, "");
    if (/bcom3\.vercel\.app|exam-paper-bcom/.test(h)) return "Within the site";
    const known = { "google.com": "Google search", "l.instagram.com": "Instagram", "instagram.com": "Instagram",
      "web.whatsapp.com": "WhatsApp Web", "wa.me": "WhatsApp", "t.co": "X (Twitter)", "youtube.com": "YouTube",
      "m.youtube.com": "YouTube", "lm.facebook.com": "Facebook", "m.facebook.com": "Facebook", "bing.com": "Bing" };
    return known[h] || (/google\./.test(h) ? "Google search" : clean(h, 60));
  } catch { return "Unknown"; }
}

const PAGES = { "": "Home (papers)", videos: "Video lessons", search: "Search" };

export async function POST(request) {
  const origin = request.headers.get("origin") || "";
  if (!SITES.has(origin)) return new Response(null, { status: 403 });
  const hook = process.env.DISCORD_VISIT_WEBHOOK;

  let v = {};
  try { v = JSON.parse((await request.text()).slice(0, 4000)); } catch { return new Response(null, { status: 400 }); }
  const id = clean(v.visitor, 12) || "unknown";
  const now = Date.now();
  // Blocked visitors (his call, 11 Dec 2026): turned away before anything is counted or posted. See blockedVisitor.
  const blocked = await blockedVisitor(v, id);
  if (blocked) return blockedAnswer(blocked, v, id, now, hook);
  if (v.kind === "hit") return countHits(v, id, now);
  const hello = v.kind === "hello";
  const who = student(v);
  if (hello) {
    // A filled-in card is never held back by the 10-minute visit limit; only the very same card sent again is.
    if (!who) return new Response(null, { status: 400 });
    const key = `${id}|${who.raw}`;
    if (now - (hellos.get(key) || 0) < 10 * 60e3) return new Response(null, { status: 204 });
    hellos.set(key, now);
    if (hellos.size > 2000) hellos.clear();
  } else {
    if (now - (recent.get(id) || 0) < 10 * 60e3) return new Response(null, { status: 204 });
    recent.set(id, now);
    if (recent.size > 2000) recent.clear();
  }

  const ua = request.headers.get("user-agent") || "";
  const d = device(ua, v.hints);
  const city = header(request, "x-vercel-ip-city"), region = header(request, "x-vercel-ip-country-region");
  const country = header(request, "x-vercel-ip-country");
  const lat = header(request, "x-vercel-ip-latitude"), lon = header(request, "x-vercel-ip-longitude");
  const place = [city, country === "IN" ? REGIONS_IN[region] || region : region, COUNTRIES[country] || country].filter(Boolean).join(", ") || "Unknown";
  const map = lat && lon ? ` · [map](https://www.google.com/maps?q=${encodeURIComponent(lat)},${encodeURIComponent(lon)})` : "";
  const when = new Date(now).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit" });
  const visits = Math.max(1, Math.min(99999, Number(v.visits) || 1));
  const page = v.page in PAGES ? PAGES[v.page] : clean(v.title || v.page, 60) || "Home";

  const timeRow = ["🕒 Time", `${when} IST`];
  const placeRow = ["📍 Place (approx.)", `${clean(place, 90)}${map}`];
  const deviceRow = ["📱 Device", [d.kind, d.model, d.os].filter(Boolean).join(" · ")];
  const browserRow = ["🌐 Browser", `${d.browser}${v.app ? " · installed app" : ""}`];
  const visitorRow = ["🆔 Visitor", `${id} · visit ${visits}`];
  const rows = hello ? [
    ["🎓 Name", who.name],
    ["📚 Course", who.course],
    ["🏫 College", who.college || "Not given"],
    timeRow, placeRow, deviceRow, browserRow, visitorRow,
  ] : [
    ...(who ? [["🎓 Student", [`**${who.name}**`, who.course, who.college].filter(Boolean).join(" · "), false]] : []),
    timeRow, placeRow, deviceRow, browserRow,
    ["📄 Opened", page],
    ["🔗 Came from", cameFrom(clean(v.ref, 300))],
    ["🖥️ Screen", clean(v.screen, 20) || "?"],
    ["🗣️ Language", clean(v.lang, 20) || "?"],
    ["📶 Network", clean(v.net, 20) || "?"],
    visitorRow,
  ];
  await record({ hello, who, id, now, visits, d, place: clean(place, 90), city: clean(city, 40) || "Unknown",
    page, ref: cameFrom(clean(v.ref, 300)), app: Boolean(v.app), net: clean(v.net, 20) });
  if (!hook) return new Response(null, { status: 204 });

  const fields = rows.map(([name, value, inline = true]) => ({ name, value: value || "?", inline }));

  const title = hello
    ? `${v.update ? "✏️ Student changed their details" : "🎓 New student"}: ${who.name} (${[who.course, who.college].filter(Boolean).join(", ")})`
    : who
      ? visits === 1 ? `👋 ${who.name} opened the site` : `🔁 ${who.name} opened the site (visit ${visits})`
      : visits === 1 ? "👋 New visitor opened the site" : `🔁 Visitor came back (visit ${visits})`;
  const body = {
    username: "Exam Paper visits",
    allowed_mentions: { parse: [] },
    embeds: [{
      title,
      url: "https://bcom3.vercel.app/",
      color: hello ? 0x2e9d5b : visits === 1 ? 0x2f6fde : 0x7a8699,
      fields,
      footer: { text: "bcom3.vercel.app" },
      timestamp: new Date(now).toISOString(),
    }],
  };
  try {
    await fetch(hook, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
  } catch { /* Discord down: the visit just isn't reported */ }
  return new Response(null, { status: 204 });
}

// ---- Dashboard counts (Redis). Every key of a day expires after KEEP_DAYS.
const TTL = KEEP_DAYS * 86400;
async function record({ hello, who, id, now, visits, d, place, city, page, ref, app, net }) {
  const day = dayOf(now);
  const c = [];
  const bump = (key, field, by = 1) => { c.push(["HINCRBY", key, field, by]); c.push(["EXPIRE", key, TTL]); };
  const brief = { t: now, id, who: who ? `${who.raw.split("|")[0]} (${who.raw.split("|")[1]})` : "", place, device: [d.kind, d.model, d.os].filter(Boolean).join(" · "),
    browser: d.browser, page: hello ? "Filled in the student card" : page, ref: hello ? "" : ref, visit: visits, hello };
  c.push(["LPUSH", "recent", JSON.stringify(brief)], ["LTRIM", "recent", 0, 299]);
  if (who) {
    const [name, course, college] = who.raw.split("|");
    c.push(["HSETNX", "member-first", id, String(now)]);
    c.push(["HSET", "members", id, JSON.stringify({ name, course, college, place, device: brief.device, visits, last: now })]);
  }
  if (hello) bump(`day:${day}`, "hellos");
  else {
    bump(`day:${day}`, "visits");
    if (visits === 1) bump(`day:${day}`, "new");
    c.push(["PFADD", `uv:${day}`, id], ["EXPIRE", `uv:${day}`, TTL], ["PFADD", "uv:all", id]);
    for (const [dim, val] of [["kind", d.kind], ["os", d.os.replace(/ [\d.]+$/, (m) => m.split(".")[0])], ["browser", d.browser.replace(/ \d+.*$/, "")],
      ["city", city], ["place", place], ["ref", ref], ["page", page], ["app", app ? "Installed app" : "Browser tab"], ["net", net || "Unknown"]]) {
      bump(`dim:${day}:${dim}`, val || "Unknown");
    }
    // Hour of the visit in India time ("07"), for the dashboard's busiest-hours chart (since 5 Dec 2026).
    bump(`dim:${day}:hour`, new Date(now + 5.5 * 3600e3).toISOString().slice(11, 13));
    act(c, id, { t: now, k: "Visit", l: page });
  }
  try { await pipe(c); } catch { /* Redis down: the visit just isn't counted */ }
}

// What one visitor opened, newest first (the last 40 things, kept 90 days): the dashboard shows it when the owner taps a
// student. Since 5 Dec 2026.
function act(c, id, item) {
  if (!/^[\w-]{1,12}$/.test(id) || id === "unknown") return;
  c.push(["LPUSH", `act:${id}`, JSON.stringify(item)], ["LTRIM", `act:${id}`, 0, 39], ["EXPIRE", `act:${id}`, 90 * 86400]);
}

// kind "hit": {hits: [{t: "paper"|"pdf"|"video"|"page", label}]}; the site sends each item once per browser session.
const HIT_KINDS = { paper: "Paper", pdf: "PDF", video: "Video", page: "Page" };
async function countHits(v, id, now) {
  const hits = Array.isArray(v.hits) ? v.hits.slice(0, 10) : [];
  const key = `hits:${dayOf(now)}`;
  const c = [];
  for (const h of hits) {
    const kind = HIT_KINDS[h?.t], label = clean(h?.label, 100);
    if (!kind || !label) continue;
    c.push(["HINCRBY", key, `${kind} · ${label}`, 1]);
    act(c, id, { t: now, k: kind, l: label });
  }
  if (c.length) {
    c.push(["EXPIRE", key, TTL]);
    try { await pipe(c); } catch { /* not counted */ }
  }
  return new Response(null, { status: 204 });
}

// ---- Blocked visitors (his call, 11 Dec 2026). A visitor is blocked when the name they typed in the card, now or
// before (Redis "members"), contains a name from the BLOCKED_NAMES environment variable (comma-separated, whole words,
// any case; kept on Vercel, out of this public repo), or when their visitor id is already in the Redis set "blocked".
// The answer adds the id to that set and sets the xp_block cookie, which middleware.js turns away at the edge on every
// page and file. A blocked visit (not a paper hit) is reported to Discord once per 10 minutes.
const blockedNames = () => String(process.env.BLOCKED_NAMES || "").split(",").map((t) => t.trim()).filter(Boolean)
  .map((t) => new RegExp(`(^|[^\\p{L}])${t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}($|[^\\p{L}])`, "iu"));
const okId = (id) => /^[\w-]{1,12}$/.test(id) && id !== "unknown";

async function blockedVisitor(v, id) {
  const names = blockedNames();
  const typed = String(v.name ?? "").trim();
  if (typed && names.some((r) => r.test(typed))) return typed;
  if (!okId(id)) return null;
  try {
    const [inSet, member] = await pipe([["SISMEMBER", "blocked", id], ["HGET", "members", id]]);
    if (Number(inSet) === 1) return "blocked visitor";
    const name = member ? String(JSON.parse(member).name || "") : "";
    if (name && names.some((r) => r.test(name))) return name;
  } catch { /* Redis down: not blocked by id this time; the cookie still works */ }
  return null;
}

async function blockedAnswer(who, v, id, now, hook) {
  if (okId(id)) { try { await pipe([["SADD", "blocked", id]]); } catch { /* the cookie still works */ } }
  if (hook && v.kind !== "hit" && now - (recent.get(`blocked:${id}`) || 0) > 10 * 60e3) {
    recent.set(`blocked:${id}`, now);
    try {
      await fetch(hook, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({
        username: "Exam Paper visits", content: `⛔ Blocked visitor turned away: ${clean(who, 40)} (🆔 ${clean(id, 12)})` }) });
    } catch { /* Discord down */ }
  }
  return new Response(JSON.stringify({ blocked: true }), { status: 403, headers: {
    "content-type": "application/json", "cache-control": "no-store", "x-visitor-blocked": "1",
    "set-cookie": "xp_block=1; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax" } });
}

export function GET() {
  return new Response("POST only", { status: 405 });
}
