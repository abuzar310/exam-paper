// GET /api/site -> {hide, show, notice}: the owner's live site settings from the dashboard. hide/show adjust
// site/hidden.json (hide adds a paper key, show takes one out); notice is a line shown at the top of every page.
// Cached at Vercel's edge for a minute, so classmates' visits cost almost no Redis reads.
import { hasRedis, pipe } from "./_redis.mjs";

export async function GET() {
  let hide = [], show = [], notice = "";
  if (hasRedis()) {
    try { [hide, show, notice] = await pipe([["SMEMBERS", "ctl:hide"], ["SMEMBERS", "ctl:show"], ["GET", "ctl:notice"]]); }
    catch { /* Redis down: the built-in list stands */ }
  }
  return new Response(JSON.stringify({ hide: hide || [], show: show || [], notice: notice || "" }), {
    headers: { "content-type": "application/json", "cache-control": "public, max-age=0, s-maxage=60, stale-while-revalidate=600" },
  });
}
