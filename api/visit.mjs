// Posts a "someone opened the site" message to the owner's Discord channel (his request, 2 Dec 2026).
// The site calls this once per browser session (site/app.js, sendVisit). The webhook URL is the Vercel
// environment variable DISCORD_VISIT_WEBHOOK on the exam-paper-bcom project; it is never in this repo.
// Place comes from Vercel's own IP lookup (city level, approximate). The IP address itself is not sent.

const SITES = new Set(["https://bcom3.vercel.app", "https://exam-paper-bcom.vercel.app"]);
const recent = new Map(); // visitor id -> last post time, so a burst of reloads posts once (best effort)

const clean = (t, n = 80) => String(t ?? "").replace(/[@*_`~|>#\[\]<]/g, "").replace(/\s+/g, " ").trim().slice(0, n);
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
  if (!hook) return new Response(null, { status: 204 });

  let v = {};
  try { v = JSON.parse((await request.text()).slice(0, 4000)); } catch { return new Response(null, { status: 400 }); }
  const id = clean(v.visitor, 12) || "unknown";
  const now = Date.now();
  if (now - (recent.get(id) || 0) < 10 * 60e3) return new Response(null, { status: 204 });
  recent.set(id, now);
  if (recent.size > 2000) recent.clear();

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

  const fields = [
    ["🕒 Time", `${when} IST`],
    ["📍 Place (approx.)", `${clean(place, 90)}${map}`],
    ["📱 Device", [d.kind, d.model, d.os].filter(Boolean).join(" · ")],
    ["🌐 Browser", `${d.browser}${v.app ? " · installed app" : ""}`],
    ["📄 Opened", page],
    ["🔗 Came from", cameFrom(clean(v.ref, 300))],
    ["🖥️ Screen", clean(v.screen, 20) || "?"],
    ["🗣️ Language", clean(v.lang, 20) || "?"],
    ["📶 Network", clean(v.net, 20) || "?"],
    ["🆔 Visitor", `${id} · visit ${visits}`],
  ].map(([name, value]) => ({ name, value: value || "?", inline: true }));

  const body = {
    username: "Exam Paper visits",
    allowed_mentions: { parse: [] },
    embeds: [{
      title: visits === 1 ? "👋 New visitor opened the site" : `🔁 Visitor came back (visit ${visits})`,
      url: "https://bcom3.vercel.app/",
      color: visits === 1 ? 0x2f6fde : 0x7a8699,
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

export function GET() {
  return new Response("POST only", { status: 405 });
}
