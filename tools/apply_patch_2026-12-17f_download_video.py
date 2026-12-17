#!/usr/bin/env python3
"""Download: aggiunge il video «Pordenone in bianco e nero» (MP4 9:16 dal KV, con supporto Range) e il suo poster.
Modifica sia tools/download-page.js sia la copia dentro il worker. Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; D = ROOT / "tools/download-page.js"
TXT = {"it": ["Il video", "Video verticale 9:16 di 4 secondi, in bianco e nero e senza audio: una fontana a testa di leone e la facciata del Duomo.", "Scarica il video (MP4)", "Pordenone in bianco e nero: video, una fontana a testa di leone e la facciata del Duomo"],
       "en": ["The video", "Vertical 9:16 video, 4 seconds, black and white, no sound: a lion-head fountain and the façade of the cathedral.", "Download the video (MP4)", "Pordenone in black and white: video of a lion-head fountain and the cathedral façade"],
       "de": ["Das Video", "Vertikales 9:16-Video, 4 Sekunden, Schwarzweiß, ohne Ton: ein Brunnen mit Löwenkopf und die Fassade des Doms.", "Video herunterladen (MP4)", "Pordenone in Schwarzweiß: Video eines Brunnens mit Löwenkopf und der Domfassade"],
       "sl": ["Videoposnetek", "Navpičen videoposnetek 9:16, 4 sekunde, črno-bel, brez zvoka: vodnjak z levjo glavo in pročelje stolnice.", "Prenesi videoposnetek (MP4)", "Pordenone v črno-beli tehniki: videoposnetek vodnjaka z levjo glavo in pročelja stolnice"]}
import json
VID = '''const __DL_VID = "video-bianco-nero";
const __DL_VTXT = %s;
function __dlVid(lang) {
  const V = __DL_VTXT[lang] || __DL_VTXT.en, T = __DL_TXT[lang] || __DL_TXT.en, x = __atlEsc, src = "/download/pordenone-bianco-e-nero.mp4";
  return `<section class="dl-vid" aria-labelledby="dl-vid"><h2 id="dl-vid">${x(V[0])}: <span lang="it">Pordenone in bianco e nero</span></h2><p id="dl-vid-d">${x(V[1])}</p><video controls playsinline preload="none" poster="/download/${__DL_VID}-poster.jpg" width="540" height="960" aria-label="${x(V[3])}" aria-describedby="dl-vid-d"><source src="${src}" type="video/mp4"></video><a class="dl-get" href="${src}" download="pordenone-bianco-e-nero.mp4">${x(V[2])}</a></section>`;
}
// MP4 dal KV (chiave dl:<nome>); Range obbligatorio per Safari/iOS.
async function __dlVideo(request, env) {
  if (new URL(request.url).pathname !== "/download/pordenone-bianco-e-nero.mp4" || (request.method !== "GET" && request.method !== "HEAD")) return null;
  const buf = await env.EVENTS.get("dl:" + __DL_VID, { type: "arrayBuffer", cacheTtl: 3600 });
  if (!buf) return null;
  const n = buf.byteLength, head = request.method === "HEAD", h = { "content-type": "video/mp4", "accept-ranges": "bytes", "cache-control": "public, max-age=86400", "x-content-type-options": "nosniff" };
  const r = /^bytes=(\\d*)-(\\d*)$/.exec(request.headers.get("range") || "");
  if (r && (r[1] || r[2])) {
    const a = r[1] === "" ? Math.max(0, n - +r[2]) : +r[1], b = r[1] === "" || r[2] === "" ? n - 1 : Math.min(+r[2], n - 1);
    if (a > b || a >= n) return new Response(null, { status: 416, headers: { ...h, "content-range": `bytes */${n}` } });
    return new Response(head ? null : buf.slice(a, b + 1), { status: 206, headers: { ...h, "content-range": `bytes ${a}-${b}/${n}`, "content-length": String(b - a + 1) } });
  }
  return new Response(head ? null : buf, { headers: { ...h, "content-length": String(n) } });
}
''' % json.dumps(TXT, ensure_ascii=False)
def apply(t, worker):
    if "const __DL_VID = " in t: return t
    def rep(old, new):
        nonlocal t
        assert t.count(old) == 1, old
        t = t.replace(old, new, 1)
    rep("const __DL_STYLE = `", VID + "const __DL_STYLE = `")
    rep(".dl-link{color:#e3b45f}", ".dl-vid{max-width:26rem;margin-top:2.5rem}.dl-vid video{display:block;width:100%;height:auto;aspect-ratio:9/16;background:#000;border:1px solid rgba(227,180,95,.4);margin:1.25rem 0 .75rem}.dl-link{color:#e3b45f}")
    rep("${__dlSong(lang)}${__dlPosters(lang)}", "${__dlSong(lang)}${__dlVid(lang)}${__dlPosters(lang)}")
    rep('const __DL_NAMES = new Set(["pordenone-nostra", ', 'const __DL_NAMES = new Set(["pordenone-nostra", __DL_VID + "-poster", ')
    return t
D.write_text(apply(D.read_text(encoding="utf8"), False), encoding="utf8")
s = W.read_text(encoding="utf8")
s = apply(s, True)
call = "    { const __di = await __dlImage(new URL(request.url).pathname, env); if (__di) return __di; }\n"
if "__dlVideo(request, env)" not in s:
    assert s.count(call) == 1
    s = s.replace(call, "    { const __dv = await __dlVideo(request, env); if (__dv) return __dv; }\n" + call, 1)
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
