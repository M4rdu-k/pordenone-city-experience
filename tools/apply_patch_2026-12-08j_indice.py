P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
def rep(old,new,label):
    global s
    assert s.count(old)==1,(label,s.count(old)); s=s.replace(old,new)
# Search Console: col 307 Google teneva come canonico l'URL senza lingua (/ invece di /it).
rep('var worker_default = {','''// ==== reindirizzamento stabile per l'indicizzazione ====
// Solo senza preferenza di lingua (come Googlebot) il passaggio a /it e' permanente; ai browser resta il 307.
function __permLang(request, res) {
  if (res.status !== 307 || request.headers.get("accept-language")) return res;
  const from = new URL(request.url), to = new URL(res.headers.get("location") || "", from);
  if (to.host !== from.host || to.pathname !== "/it" + (from.pathname === "/" ? "" : from.pathname)) return res;
  const out = new Response(null, { status: 308, headers: res.headers });
  out.headers.set("vary", "accept-language");
  out.headers.set("cache-control", "no-cache");
  return out;
}
// ==== fine reindirizzamento stabile ====
var worker_default = {''','def')
rep('return __edgeCached(request, ctx, async () => __secHeaders(request, await __seoFix(request, await __worker_inner.fetch(request, env, ctx)))); } };',
    'return __permLang(request, await __edgeCached(request, ctx, async () => __secHeaders(request, await __seoFix(request, await __worker_inner.fetch(request, env, ctx))))); } };','call')
open(P,'w',encoding='utf8').write(s);print('ok')
