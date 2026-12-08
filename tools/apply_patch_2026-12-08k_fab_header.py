#!/usr/bin/env python3
"""Tasto Accessibilità dentro l'intestazione (fissa in alto), accanto a Menu; pannello sotto l'intestazione.
L'inserimento avviene solo dopo l'idratazione di React; senza intestazione resta fisso in basso a destra."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, P = ROOT / "worker" / "worker.patched.mjs", ROOT / "tools" / "a11y-panel.js"
s, js = W.read_text(encoding="utf8"), P.read_text(encoding="utf8")
m = re.search(r'^const __A11Y_JS = ("(?:[^"\\]|\\.)*");', s, re.M)
assert json.loads(m.group(1)) == js, "tools/a11y-panel.js diverso da quello incorporato"

def rep(old, new, label):
    global js
    assert js.count(old) == 1, (label, js.count(old))
    js = js.replace(old, new)

def line(start, new):
    global js
    n, k = re.subn(r'^    "' + re.escape(start) + r'.*" \+$', lambda m: '    "' + new + '" +', js, flags=re.M)
    assert k == 1, (start, k)
    js = n

rep('"html{scroll-padding-bottom:5rem}body>footer{padding-bottom:calc(4.75rem + env(safe-area-inset-bottom))}html.ck-on body>footer{padding-bottom:calc(var(--ckh,6rem) + 4.75rem)}',
    '"html.ck-on body>footer{padding-bottom:var(--ckh,6rem)}', "footer")
line("html.ck-on #a11y-fab{", "html.ck-on body>#a11y-fab{bottom:calc(var(--ckh,6rem) + .75rem)}html.ck-on #a11y-p{max-height:calc(100svh - var(--ckh,6rem) - 6rem)}html.ck-on{scroll-padding-bottom:9rem}html.a11y-hc #ck-b{background:#000!important;border-color:#fff!important}html.a11y-hc #ck-b button{background:#ffeb3b!important;color:#000!important;border-color:#ffeb3b!important}")
line("#a11y-fab{position:fixed", "#a11y-fab{flex:none;min-width:2.75rem;min-height:2.75rem;display:inline-flex;align-items:center;justify-content:center;gap:.45rem;padding:.25rem .5rem;border-radius:.4rem;border:1px solid #e3b45f;background:#0c1621;color:#f4f1ea;font:600 .8rem/1 Inter,system-ui,sans-serif;cursor:pointer}body>#a11y-fab{position:fixed;right:max(.75rem,env(safe-area-inset-right));bottom:max(.75rem,env(safe-area-inset-bottom));z-index:70}")
line("#a11y-fab:hover{", "#a11y-fab:hover{background:#e3b45f;color:#0c1621}#a11y-fab svg{flex:none}@media (max-width:899px){#a11y-fab{padding:.25rem}#a11y-fab>span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}header a[aria-label='Pordenone City Experience']{min-width:0;overflow:hidden}@media (max-width:639px){header .container-page.h-20{gap:.5rem}header a[aria-label='Pordenone City Experience']{gap:.5rem}header a[aria-label='Pordenone City Experience'] .font-display{font-size:19px;letter-spacing:.11em}header a[aria-label='Pordenone City Experience'] .label{white-space:nowrap;letter-spacing:.02em}}@media (max-width:379px){header .container-page button[aria-controls='mobile-menu']::after,header .container-page .atl-menu summary::after{display:none}header .container-page button[aria-controls='mobile-menu'],header .container-page .atl-menu summary{min-width:3rem;padding-inline:.5rem!important;gap:0}}@media (max-width:339px){header a[aria-label='Pordenone City Experience'] .font-display{font-size:17px;letter-spacing:.07em}header a[aria-label='Pordenone City Experience'] span[aria-hidden=true]{display:none}}")
line("#a11y-p{position:fixed", "#a11y-p{position:fixed;right:max(.75rem,env(safe-area-inset-right));top:5.25rem;z-index:71;width:min(22rem,calc(100vw - 1.5rem));max-height:calc(100svh - 6rem);overflow:auto;background:#0c1621;color:#f4f1ea;border:2px solid #e3b45f;border-radius:.9rem;padding:1rem;font:400 .95rem/1.45 Inter,system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.5)}")
rep('style="width:2rem;height:2rem;flex:none;', 'style="width:1.75rem;height:1.75rem;flex:none;', "icona")
rep('fab.appendChild(mk("span", {}, T.btn));', 'fab.appendChild(mk("span", {}, T.btn)); fab.setAttribute("title", T.btn);', "titolo")
rep('    D.body.appendChild(fab); D.body.appendChild(panel);\n', '''    D.body.appendChild(panel);
    place(0);
''', "inserimento")
rep('  function banner() {\n', '''  /* nell'intestazione, prima di Menu; mai prima che React abbia idratato la pagina */
  function place(tries) {
    var ready = window.__pceReady ? window.__pceReady() : !self.__next_f;
    if (!ready && tries < 100) { setTimeout(function () { place(tries + 1); }, 100); return; }
    var c = D.querySelector("body header .container-page"), g = c && c.lastElementChild;
    if (g && g.tagName === "DIV") g.insertBefore(fab, g.lastElementChild); else D.body.appendChild(fab);
    if (!place.o) { place.o = new MutationObserver(function () { if (!fab.isConnected) place(0); }); place.o.observe(D.body, { childList: true, subtree: true }); }
  }
  function banner() {
''', "place")
# testo molto grande su telefono: resta lo stemma; l'avviso cookie non copre mai l'intestazione
rep('H.style.fontSize = S.t ? SIZES[S.t] + "%" : "";', 'H.style.fontSize = S.t ? SIZES[S.t] + "%" : ""; c.toggle("a11y-big", S.t > 1);', "testo-grande")
rep('if (S.t) H.style.fontSize = SIZES[S.t] + "%";', 'if (S.t) H.style.fontSize = SIZES[S.t] + "%"; H.classList.toggle("a11y-big", S.t > 1);', "testo-grande-avvio")
rep('"#a11y-p[hidden]{display:none}', '"@media (max-width:639px){html.a11y-big header a[aria-label=\'Pordenone City Experience\']>span{display:none}}#ck-b{max-height:60svh;overflow:auto}#a11y-p[hidden]{display:none}', "stili-extra")
s = s.replace(m.group(0), "const __A11Y_JS = " + json.dumps(js) + ";", 1)
b = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); P.write_text(js, encoding="utf8"); print("ok")
