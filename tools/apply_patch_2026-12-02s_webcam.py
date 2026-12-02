import json
P='worker/worker.patched.mjs'
s=open(P,encoding='utf8').read()
js=open('tools/webcam-client.js',encoding='utf8').read()
def rep(old,new,l):
    global s
    assert s.count(old)==1,(l,s.count(old)); s=s.replace(old,new)
rep('function __litInjectTts(response) {','''const __WEBCAM_JS = %s;
async function __webcamImage() {
  try {
    const r = await fetch("http://webcam.comune.pordenone.it/pordenone.jpg", { cf: { cacheTtl: 60, cacheEverything: true }, headers: { "user-agent": "PordenoneCityExperience/1.0 (+https://pordenonecityexperience.com)" } });
    const ct = r.headers.get("content-type") || "";
    if (!r.ok || !ct.startsWith("image/")) return new Response("Webcam non disponibile", { status: 502, headers: { "cache-control": "no-store", "content-type": "text/plain; charset=utf-8" } });
    return new Response(r.body, { headers: { "content-type": ct, "cache-control": "public, max-age=30, s-maxage=60", "x-content-type-options": "nosniff", "x-robots-tag": "noindex" } });
  } catch (e) {
    return new Response("Webcam non disponibile", { status: 502, headers: { "cache-control": "no-store", "content-type": "text/plain; charset=utf-8" } });
  }
}
function __litInjectTts(response) {''' % json.dumps(js),'def')
rep('+ __METEO_JS + "</script>"','+ __METEO_JS + "</script><script>" + __WEBCAM_JS + "</script>"','inject')
rep('    if (new URL(request.url).pathname === "/sitemap.xml") return __sitemapResponse(request);','    if (new URL(request.url).pathname === "/api/webcam/pordenone.jpg") return __webcamImage();\n    if (new URL(request.url).pathname === "/sitemap.xml") return __sitemapResponse(request);','route')
rep('__BUILD_ID = "1796256067"','__BUILD_ID = "1796257068"','build')
open(P,'w',encoding='utf8').write(s);print('ok')
