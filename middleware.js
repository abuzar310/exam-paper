// Turns blocked visitors away at Vercel's edge, before any page, PDF or picture is sent (his call, 11 Dec 2026).
// api/visit.mjs sets the xp_block cookie on a blocked visitor's phone; everyone else passes through untouched.
// A blocked phone that asks for sw.js gets a worker that deletes the site's offline copies, signs itself off and
// reloads the open page, so nothing stays readable from the phone's cache either.
const KILL_WORKER = `self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) await caches.delete(k);
  await self.clients.claim();
  const open = await self.clients.matchAll({ type: "window" });
  await Promise.allSettled(open.map((c) => c.navigate(c.url)));
  await self.registration.unregister();
})()));`;

const PAGE = `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Not available</title></head>
<body style="margin:0;min-height:100vh;display:grid;place-items:center;font:17px/1.5 system-ui,sans-serif;color:#222;background:#f4f5f7">
<main style="max-width:26rem;padding:2rem;text-align:center"><h1 style="font-size:1.4rem">You don't have access to this site.</h1></main>
</body></html>`;

export default function middleware(request) {
  const cookie = request.headers.get("cookie") || "";
  if (!/(?:^|;\s*)xp_block=1(?:;|$)/.test(cookie)) return; // not blocked: carry on as normal
  const path = new URL(request.url).pathname;
  if (path === "/sw.js") {
    return new Response(KILL_WORKER, { headers: { "content-type": "application/javascript; charset=utf-8", "cache-control": "no-store" } });
  }
  return new Response(PAGE, { status: 403, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
}
