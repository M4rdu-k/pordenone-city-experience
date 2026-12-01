#!/usr/bin/env python3
"""Home: dopo il titolo prima Eventi, poi Origini (nuova sezione), poi Scopri; il resto segue."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
TX = {
 "it": ["Origini", "Pordenone nasce dall'acqua", "Un porto sul fiume Noncello, punto d'incontro tra la laguna veneta e il mondo tedesco: come si è formata la città, dal primo insediamento allo sviluppo moderno.", "Scopri le origini"],
 "en": ["Origins", "Pordenone was born of water", "A port on the River Noncello, a meeting point between the Venetian lagoon and the German-speaking world: how the city took shape, from first settlement to modern growth.", "Explore the origins"],
 "de": ["Ursprünge", "Pordenone ist aus dem Wasser entstanden", "Ein Hafen am Fluss Noncello, Treffpunkt zwischen der venezianischen Lagune und der deutschsprachigen Welt: wie die Stadt entstand, von der ersten Siedlung bis zur modernen Entwicklung.", "Die Ursprünge entdecken"],
 "sl": ["Izvori", "Pordenone se je rodil iz vode", "Pristanišče ob reki Noncello, stičišče med beneško laguno in nemškim svetom: kako je mesto nastalo, od prve naselbine do sodobnega razvoja.", "Odkrij izvore"],
}
fn = ('        const __ORIG_TX = %s;\n'
      '        function __homeOrigini(loc) {\n'
      '          let t2 = __ORIG_TX[loc] || __ORIG_TX.en;\n'
      '          return (0, b.jsx)("section", { "aria-labelledby": "origins-title", className: "container-page py-24", children: (0, b.jsxs)("div", { id: "origins-copy", children: [(0, b.jsx)(ah.f, { id: "origins-title", eyebrow: t2[0], title: t2[1], readAloudTarget: "origins-copy", children: t2[2] }), (0, b.jsx)("div", { className: "mt-10", children: (0, b.jsx)(e.f, { href: "/origini-della-citta", className: "btn btn-navy", children: t2[3] }) })] }) });\n'
      '        }\n') % json.dumps(TX, ensure_ascii=False)
rep('        async function aw({ params: a2 }) {', fn + '        async function aw({ params: a2 }) {', "fn")
rep('children: [(0, b.jsx)(j, {}), (0, b.jsx)(o, {}), (0, b.jsx)(av, {}), (0, b.jsx)(au, {}), (0, b.jsx)(am, {}), (0, b.jsx)(t, {}), (0, b.jsx)(an, {}), (0, b.jsx)(ao, {}), (0, b.jsx)(ap, {}), (0, b.jsx)(as, {}), (0, b.jsx)(aq, {}), (0, b.jsx)(ar, {}), (0, b.jsx)(at, {})] });',
    'children: [(0, b.jsx)(j, {}), (0, b.jsx)(o, {}), (0, b.jsx)(am, {}), (0, b.jsx)(ar, {}), __homeOrigini(d2), (0, b.jsx)(ao, {}), (0, b.jsx)(av, {}), (0, b.jsx)(au, {}), (0, b.jsx)(t, {}), (0, b.jsx)(an, {}), (0, b.jsx)(ap, {}), (0, b.jsx)(as, {}), (0, b.jsx)(aq, {}), (0, b.jsx)(at, {})] });', "ordine")
rep('const __BUILD_ID = "1796241052"', 'const __BUILD_ID = "1796242053"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
