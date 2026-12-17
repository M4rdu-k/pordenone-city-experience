#!/usr/bin/env python3
"""Download: da un solo video a elenco di video (+ «Pordenone a colori»). Tocca tools/download-page.js e la copia nel worker. Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; D = ROOT / "tools/download-page.js"
VIDS = [
 ["video-bianco-nero", "pordenone-bianco-e-nero", "Pordenone in bianco e nero", {
  "it": ["Video verticale 9:16 di 4 secondi, in bianco e nero e senza audio: una fontana a testa di leone e la facciata del Duomo.", "Scarica il video (MP4)", "Pordenone in bianco e nero: video, una fontana a testa di leone e la facciata del Duomo"],
  "en": ["Vertical 9:16 video, 4 seconds, black and white, no sound: a lion-head fountain and the façade of the cathedral.", "Download the video (MP4)", "Pordenone in black and white: video of a lion-head fountain and the cathedral façade"],
  "de": ["Vertikales 9:16-Video, 4 Sekunden, Schwarzweiß, ohne Ton: ein Brunnen mit Löwenkopf und die Fassade des Doms.", "Video herunterladen (MP4)", "Pordenone in Schwarzweiß: Video eines Brunnens mit Löwenkopf und der Domfassade"],
  "sl": ["Navpičen videoposnetek 9:16, 4 sekunde, črno-bel, brez zvoka: vodnjak z levjo glavo in pročelje stolnice.", "Prenesi videoposnetek (MP4)", "Pordenone v črno-beli tehniki: videoposnetek vodnjaka z levjo glavo in pročelja stolnice"]}],
 ["video-fontana-colore", "pordenone-a-colori", "Pordenone a colori", {
  "it": ["Video verticale 9:16 di 7 secondi, a colori e senza audio: una fontana a testa di leone e i portici illuminati dalle luminarie natalizie.", "Scarica il video (MP4)", "Pordenone a colori: video, una fontana a testa di leone e i portici con le luminarie natalizie"],
  "en": ["Vertical 9:16 video, 7 seconds, in colour, no sound: a lion-head fountain and the arcades lit by Christmas lights.", "Download the video (MP4)", "Pordenone in colour: video of a lion-head fountain and the arcades with Christmas lights"],
  "de": ["Vertikales 9:16-Video, 7 Sekunden, in Farbe, ohne Ton: ein Brunnen mit Löwenkopf und die Arkaden im Schein der Weihnachtsbeleuchtung.", "Video herunterladen (MP4)", "Pordenone in Farbe: Video eines Brunnens mit Löwenkopf und der Arkaden mit Weihnachtsbeleuchtung"],
  "sl": ["Navpičen videoposnetek 9:16, 7 sekund, barven, brez zvoka: vodnjak z levjo glavo in arkade, osvetljene z božičnimi lučkami.", "Prenesi videoposnetek (MP4)", "Pordenone v barvah: videoposnetek vodnjaka z levjo glavo in arkad z božičnimi lučkami"]}]]
HEAD = {"it": "I video", "en": "The videos", "de": "Die Videos", "sl": "Videoposnetki"}
NEW = '''const __DL_VIDS = %s;
const __DL_VH = %s;
function __dlVid(lang) {
  const x = __atlEsc;
  const items = __DL_VIDS.map(([key, file, title, tx], i) => {
    const V = tx[lang] || tx.en, src = `/download/${file}.mp4`;
    return `<li><h3 lang="it">${x(title)}</h3><video controls playsinline preload="none" poster="/download/${key}-poster.jpg" width="540" height="960" aria-label="${x(V[2])}" aria-describedby="dl-vid-d${i}"><source src="${src}" type="video/mp4"></video><p id="dl-vid-d${i}">${x(V[0])}</p><a class="dl-get" href="${src}" download="${file}.mp4">${x(V[1])}</a></li>`;
  }).join("");
  return `<section class="dl-vid" aria-labelledby="dl-vid"><h2 id="dl-vid">${x(__DL_VH[lang] || __DL_VH.en)}</h2><ul class="dl-grid dl-vgrid">${items}</ul></section>`;
}
''' % (json.dumps(VIDS, ensure_ascii=False), json.dumps(HEAD, ensure_ascii=False))
def apply(t):
    if "const __DL_VIDS" in t: return t
    a = t.index('const __DL_VID = "video-bianco-nero";'); b = t.index("// MP4 dal KV")
    t = t[:a] + NEW + t[b:]
    def rep(old, new):
        nonlocal t
        assert t.count(old) == 1, old
        t = t.replace(old, new, 1)
    rep('''  if (new URL(request.url).pathname !== "/download/pordenone-bianco-e-nero.mp4" || (request.method !== "GET" && request.method !== "HEAD")) return null;
  const buf = await env.EVENTS.get("dl:" + __DL_VID, { type: "arrayBuffer", cacheTtl: 3600 });''',
        '''  const path = new URL(request.url).pathname, f = __DL_VIDS.find((v) => path === `/download/${v[1]}.mp4`);
  if (!f || (request.method !== "GET" && request.method !== "HEAD")) return null;
  const buf = await env.EVENTS.get("dl:" + f[0], { type: "arrayBuffer", cacheTtl: 3600 });''')
    rep(".dl-vid{max-width:26rem;margin-top:2.5rem}", ".dl-vid{margin-top:2.5rem}.dl-vgrid{grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr))}")
    rep('__DL_VID + "-poster", ', '...__DL_VIDS.map((v) => v[0] + "-poster"), ')
    return t
D.write_text(apply(D.read_text(encoding="utf8")), encoding="utf8")
s = apply(W.read_text(encoding="utf8"))
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
