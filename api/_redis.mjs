// Upstash Redis over its REST API (no package needed). Vercel's Upstash integration sets KV_REST_API_URL and
// KV_REST_API_TOKEN (or UPSTASH_REDIS_REST_URL / _TOKEN) on the exam-paper-bcom project. Without them the site
// works as before and simply stores no counts.
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;

export const hasRedis = () => Boolean(URL_ && TOKEN);

// Runs many commands in one request; returns their results in order.
export async function pipe(cmds) {
  if (!hasRedis() || !cmds.length) return [];
  const r = await fetch(`${URL_}/pipeline`, {
    method: "POST",
    headers: { authorization: `Bearer ${TOKEN}`, "content-type": "application/json" },
    body: JSON.stringify(cmds),
  });
  if (!r.ok) throw new Error(`Redis ${r.status}`);
  return (await r.json()).map((x) => x.result);
}

// A day in India time, "2026-12-04".
export const dayOf = (ms) => new Date(ms + 5.5 * 3600e3).toISOString().slice(0, 10);
export const KEEP_DAYS = 400;
