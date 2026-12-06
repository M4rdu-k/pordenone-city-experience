#!/usr/bin/env python3
"""Meteo e notizie / FVG Live: loghi delle fonti di notizie locali (stessa misura, con link) sotto "Fonti: ANSA e testate locali"."""
import pathlib, re, base64
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)
SRCS = [
  ("news-pordenone-today", "Pordenone Today", "https://www.pordenonetoday.it/"),
  ("news-pordenone-oggi", "PordenoneOggi", "https://www.pordenoneoggi.it/"),
  ("news-il-gazzettino", "Il Gazzettino — Pordenone", "https://www.ilgazzettino.it/nordest/pordenone/"),
  ("news-messaggero-veneto", "Messaggero Veneto — Pordenone", "https://www.messaggeroveneto.it/pordenone/"),
]
# 1) immagini nella mappa servita da /letterati/
b64 = ", ".join('"%s": "%s"' % (k, base64.b64encode((ROOT / ("assets/site/%s.webp" % k)).read_bytes()).decode()) for k, _, _ in SRCS)
rep("const __LIT_IMG = {", "const __LIT_IMG = {" + b64 + ", ", "img")
# 2) riga di loghi nel blocco notizie del widget
items = ",".join('["%s","%s","%s"]' % (k, n, u) for k, n, u in SRCS)
rep('<p class="fl-n">${E(X.nS)}</p></section>',
    '<p class="fl-n">${E(X.nS)}</p><ul class="fl-src" aria-label="${E(X.nS)}">${[' + items + '].map((r) => `<li><a href="${r[2]}" target="_blank" rel="noopener noreferrer"><img src="/letterati/${r[0]}.webp?v=${__LIT_VER}" width="480" height="240" alt="${E(r[1])}" loading="lazy" decoding="async"/><span class="sr-only"> (${E(X.ext)})</span></a></li>`).join("")}</ul></section>', "html")
# 3) stile (tutte uguali, 2x2, focus visibile)
rep(".fl-ns{font-size:.85rem;color:rgba(244,241,234,.85)}",
    ".fl-ns{font-size:.85rem;color:rgba(244,241,234,.85)}.fl-src{list-style:none;margin:.9rem 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.7rem}.fl-src[hidden]{display:none}.fl-src li{display:block;padding:0;border:0}.fl-src a{display:block;aspect-ratio:2/1;overflow:hidden;border:1px solid rgba(227,180,95,.45);background:#fff;min-height:0;text-decoration:none;transition:transform .15s,border-color .15s}.fl-src a:hover{border-color:#e3b45f;transform:translateY(-2px)}.fl-src a:focus-visible{outline:3px solid #e3b45f;outline-offset:3px}.fl-src img{display:block;width:100%;height:100%;object-fit:cover}@media(prefers-reduced-motion:reduce){.fl-src a{transition:none}.fl-src a:hover{transform:none}}", "css")
# 4) i loghi sono di Pordenone: si vedono solo con la provincia di Pordenone selezionata
rep("function side(){var pv=L.pv[sel],h=r.querySelector('#fl-nh')", "function side(){var sr=r.querySelector('.fl-src');if(sr)sr.hidden=sel!=='pn';var pv=L.pv[sel],h=r.querySelector('#fl-nh')", "js")
m = re.search(r'__LIT_VER = "(\d+)"', s); rep(m.group(0), '__LIT_VER = "%d"' % (int(m.group(1)) + 1), "lit-ver")
m = re.search(r'__BUILD_ID = "(\d+)"', s); rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), "build")
SRC.write_text(s, encoding="utf8"); print("ok")
