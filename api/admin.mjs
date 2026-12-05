// POST /api/admin {action, ...}: the owner's dashboard at #/admin (his request, 4 Dec 2026).
//   login {password}            -> {token, exp}; every other action needs "Authorization: Bearer <token>"
//   check                       is this token still signed in?
//   stats {days}                traffic (and the period before, for comparison), busiest hours, devices, places,
//                               popular content, members and recent visits
//   member {ids}                what one student's devices opened lately (api/visit.mjs keeps act:<id>)
//   hide {key} / show {key}     hide a paper from classmates, or put it back (overrides site/hidden.json)
//   notice {text}               a line shown at the top of every page ("" removes it)
import { cleared, isAdmin, missed, newToken, passwordOk, tooMany } from "./_auth.mjs";
import { dayOf, hasRedis, pipe } from "./_redis.mjs";
import { STUDENTS_BEFORE } from "./_students-before.mjs";

const SITES = new Set(["https://bcom3.vercel.app", "https://exam-paper-bcom.vercel.app"]);
const json = (body, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { "content-type": "application/json", "cache-control": "no-store" },
});
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const KEY = /^[pq]:[\w./-]{1,200}$/;
const DIMS = ["kind", "os", "browser", "city", "ref", "page", "app", "net"];

const pairs = (flat) => { const o = {}; for (let i = 0; flat && i < flat.length; i += 2) o[flat[i]] = Number(flat[i + 1]); return o; };
const add = (into, from) => { for (const [k, n] of Object.entries(from)) into[k] = (into[k] || 0) + n; return into; };
const top = (o, n = 12) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n);

async function stats(days) {
  const now = Date.now();
  // This period and the one before it (for the "vs previous" comparison on the headline numbers).
  const list = Array.from({ length: days }, (_, i) => dayOf(now - (days - 1 - i) * 86400e3));
  const prev = Array.from({ length: days }, (_, i) => dayOf(now - (2 * days - 1 - i) * 86400e3));
  const c = [];
  for (const d of list) c.push(["HGETALL", `day:${d}`], ["PFCOUNT", `uv:${d}`]);
  for (const d of list) for (const dim of DIMS) c.push(["HGETALL", `dim:${d}:${dim}`]);
  for (const d of list) c.push(["HGETALL", `hits:${d}`]);
  for (const d of list) c.push(["HGETALL", `dim:${d}:hour`]);
  for (const d of prev) c.push(["HGETALL", `day:${d}`]);
  c.push(["PFCOUNT", ...list.map((d) => `uv:${d}`)], ["PFCOUNT", ...prev.map((d) => `uv:${d}`)], ["PFCOUNT", "uv:all"],
    ["HGETALL", "members"], ["HGETALL", "member-first"],
    ["LRANGE", "recent", 0, 299], ["SMEMBERS", "ctl:hide"], ["SMEMBERS", "ctl:show"], ["GET", "ctl:notice"]);
  const r = await pipe(c);
  let i = 0;
  const perDay = list.map((day) => { const h = pairs(r[i++]); return { day, visits: h.visits || 0, new: h.new || 0, hellos: h.hellos || 0, unique: r[i++] || 0 }; });
  const dims = Object.fromEntries(DIMS.map((d) => [d, {}]));
  for (let k = 0; k < list.length; k++) for (const dim of DIMS) add(dims[dim], pairs(r[i++]));
  const hits = {};
  for (let k = 0; k < list.length; k++) add(hits, pairs(r[i++]));
  const hours = {};
  for (let k = 0; k < list.length; k++) add(hours, pairs(r[i++]));
  const before = { visits: 0, new: 0, hellos: 0 };
  for (let k = 0; k < prev.length; k++) add(before, pairs(r[i++]));
  const [uniqueRange, uniquePrev, uniqueAll, membersRaw, firstRaw, recentRaw, hide, show, notice] = r.slice(i);
  before.unique = uniquePrev || 0;
  const first = pairs(firstRaw);
  const members = [];
  for (let k = 0; membersRaw && k < membersRaw.length; k += 2) {
    try { members.push({ id: membersRaw[k], ...JSON.parse(membersRaw[k + 1]), first: first[membersRaw[k]] || 0 }); } catch { /* skip */ }
  }
  for (const s of STUDENTS_BEFORE) {
    const m = members.find((x) => x.id === s.id);
    if (!m) members.push({ ...s });
    else if (!m.first || s.first < m.first) m.first = s.first;
  }
  members.sort((a, b) => b.last - a.last);
  return {
    days, now, perDay, before, uniqueRange: uniqueRange || 0, uniqueAll: uniqueAll || 0,
    dims: Object.fromEntries(DIMS.map((d) => [d, top(dims[d])])),
    hours: Array.from({ length: 24 }, (_, h) => hours[String(h).padStart(2, "0")] || 0),
    popular: top(hits, 100),
    members,
    recent: (recentRaw || []).map((x) => { try { return JSON.parse(x); } catch { return null; } }).filter(Boolean),
    controls: { hide: hide || [], show: show || [], notice: notice || "" },
  };
}

// One visitor (a student's device): the last 40 things they opened.
async function member(id) {
  const [raw] = await pipe([["LRANGE", `act:${id}`, 0, 39]]);
  return { id, activity: (raw || []).map((x) => { try { return JSON.parse(x); } catch { return null; } }).filter(Boolean) };
}

export async function POST(request) {
  if (!SITES.has(request.headers.get("origin") || "")) return json({ error: "Not allowed." }, 403);
  let body;
  try { body = JSON.parse((await request.text()).slice(0, 4000)); } catch { return json({ error: "Bad request." }, 400); }

  if (body.action === "login") {
    const ip = (request.headers.get("x-forwarded-for") || "").split(",")[0].trim() || "?";
    if (tooMany(ip)) return json({ error: "Too many wrong tries. Wait 15 minutes." }, 429);
    if (!(await passwordOk(body.password || ""))) {
      missed(ip);
      await wait(1200);
      return json({ error: "Wrong password." }, 401);
    }
    cleared(ip);
    return json(newToken());
  }
  if (!isAdmin(request)) return json({ error: "Signed out. Sign in again." }, 401);

  switch (body.action) {
    case "check":
      return json({ ok: true, storage: hasRedis() });
    case "stats": {
      if (!hasRedis()) return json({ error: "No database yet: connect Upstash Redis to this Vercel project." }, 503);
      const days = [1, 7, 30, 90].includes(Number(body.days)) ? Number(body.days) : 7;
      return json(await stats(days));
    }
    case "member": {
      const ids = (Array.isArray(body.ids) ? body.ids : [body.id]).map(String).filter((x) => /^[\w-]{1,12}$/.test(x)).slice(0, 5);
      if (!ids.length) return json({ error: "Bad visitor id." }, 400);
      if (!hasRedis()) return json({ error: "No database yet." }, 503);
      return json({ members: await Promise.all(ids.map(member)) });
    }
    case "hide":
    case "show": {
      const key = String(body.key || "");
      if (!KEY.test(key)) return json({ error: "Bad paper key." }, 400);
      if (!hasRedis()) return json({ error: "No database yet." }, 503);
      const [on, off] = body.action === "hide" ? ["ctl:hide", "ctl:show"] : ["ctl:show", "ctl:hide"];
      await pipe([["SADD", on, key], ["SREM", off, key]]);
      return json({ ok: true });
    }
    case "notice": {
      if (!hasRedis()) return json({ error: "No database yet." }, 503);
      const text = String(body.text || "").replace(/\s+/g, " ").trim().slice(0, 200);
      await pipe([text ? ["SET", "ctl:notice", text] : ["DEL", "ctl:notice"]]);
      return json({ ok: true, notice: text });
    }
    default:
      return json({ error: "Unknown action." }, 400);
  }
}

export function GET() {
  return new Response("POST only", { status: 405 });
}
