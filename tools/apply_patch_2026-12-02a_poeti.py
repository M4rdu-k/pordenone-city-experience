#!/usr/bin/env python3
"""Atlante della poesia: ritratti di Pasolini e Naldini al posto dei monogrammi + immagine dei due insieme nella sezione Casarsa."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
keys = ["poeti-pasolini", "poeti-naldini", "poeti-pasolini-naldini"]
add = "".join('"%s": "%s", ' % (k, base64.b64encode((ROOT / f"assets/site/{k}.webp").read_bytes()).decode()) for k in keys)
rep('const __LIT_IMG = {', 'const __LIT_IMG = {' + add, "img")
rep('{ n: 0, name: "Pier Paolo Pasolini", years: "1922–1975", mono: "PP",', '{ n: 0, name: "Pier Paolo Pasolini", years: "1922–1975", mono: "PP", img: "poeti-pasolini",', "pasolini")
rep('{ n: 0, name: "Nico Naldini", years: "1929–2020", mono: "NN",', '{ n: 0, name: "Nico Naldini", years: "1929–2020", mono: "NN", img: "poeti-naldini",', "naldini")
old = '<div class="atl-top"><div class="atl-mono" aria-hidden="true">${a.mono}</div>'
new = '<div class="atl-top">${a.img ? `<img class="atl-ph-img" src="/letterati/${a.img}.webp?v=1" width="80" height="80" alt="${loc === "en" ? "Watercolour portrait of " : "Ritratto ad acquerello di "}${__atlEsc(a.name)}" loading="lazy" decoding="async"/>` : `<div class="atl-mono" aria-hidden="true">${a.mono}</div>`}'
rep(old, new, "card")
# figura dei due insieme in coda alla lista dei poeti di Casarsa (n === 0)
rep('.map((a) => `<li><article class="atl-card">', '.map((a) => `<li><article class="atl-card">', "chk") if False else None
fn_old = 'function __atlAuthors(loc, T, n) {\n  return __ATL_AUTHORS.filter((a) => a.n === n).map('
fn_new = ('function __atlAuthors(loc, T, n) {\n  const fig = n === 0 ? `<li class="atl-fig"><figure><img src="/letterati/poeti-pasolini-naldini.webp?v=1" width="900" height="976" '
          'alt="${loc === "en" ? "Watercolour illustration of Nico Naldini and Pier Paolo Pasolini standing side by side" : "Illustrazione ad acquerello di Nico Naldini e Pier Paolo Pasolini in piedi, l\'uno accanto all\'altro"}" loading="lazy" decoding="async"/>'
          '<figcaption>${loc === "en" ? "Nico Naldini and Pier Paolo Pasolini, cousins and companions of the Casarsa years. Illustration." : "Nico Naldini e Pier Paolo Pasolini, cugini e compagni degli anni di Casarsa. Illustrazione."}</figcaption></figure></li>` : "";\n'
          '  return __ATL_AUTHORS.filter((a) => a.n === n).map(')
rep(fn_old, fn_new, "fn")
# chiusura: aggiungi fig dopo il join
rep('<p class="d">${__atlRich(loc === "en" ? a.en : a.it)}</p></article></li>`).join("");\n}\nfunction __atlasPage',
    '<p class="d">${__atlRich(loc === "en" ? a.en : a.it)}</p></article></li>`).join("") + fig;\n}\nfunction __atlasPage', "join")
rep('.atl-card h3{font-size:1.55rem;line-height:1.1}',
    '.atl-ph-img{flex:none;width:5rem;height:5rem;object-fit:cover;object-position:50% 18%;border:2px solid var(--color-gold,#e3b45f);background:#e9e2d0}.atl-fig{grid-column:1/-1}.atl-fig figure{margin:0;display:grid;gap:.75rem;justify-items:center}.atl-fig img{width:100%;max-width:34rem;height:auto;border:1px solid var(--atl-line)}.atl-fig figcaption{font-size:.9rem;color:var(--color-slate-deep,#475569);text-align:center;max-width:36rem}\n.atl-card h3{font-size:1.55rem;line-height:1.1}', "css")
rep('const __BUILD_ID = "1796227038";', 'const __BUILD_ID = "1796228039";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
