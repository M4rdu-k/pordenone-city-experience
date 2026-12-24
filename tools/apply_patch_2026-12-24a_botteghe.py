#!/usr/bin/env python3
"""Guida alla citta': negozi storici, panetterie, tabaccherie e farmacie (data/botteghe.json). Rilanciabile: se gia' applicata aggiorna solo i dati."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = original = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

data = json.dumps(json.loads((ROOT / "data" / "botteghe.json").read_text(encoding="utf8")), ensure_ascii=True, separators=(",", ":"))
line = "const __BTG_DATA = " + data + ";\n"
if "const __BTG_DATA = " in s:
    s, n = re.subn(r"^const __BTG_DATA = .*\n", lambda m: line, s, flags=re.M)
    assert n == 1, n
else:
    # il collegamento OpenStreetMap usa l'indirizzo: niente coordinate inventate
    rep("const __BPE = [", line
        + 'const __BTG = __BTG_DATA.items.map((x) => ({ ...x, social: [["OpenStreetMap", "https://www.openstreetmap.org/search?query=" + encodeURIComponent(x.address)]] }));\n'
        + "const __BPE = [", "dati")
    rep('categories: ["alloggio", "bar", "pub", "enoteca", "restaurants", "pastry", "parkingFree"',
        'categories: ["alloggio", "bar", "pub", "enoteca", "restaurants", "pastry", "panetteria", "negozio-storico", "tabaccheria", "farmacia", "parkingFree"', "guida")
    rep('items: a3 === "alloggio" ? __GUIDE_ACC : (a3 === "bar"',
        'items: __BTG_DATA.cats[a3] ? __BTG.filter((x) => x.category === a3).sort((a4, b2) => a4.name.localeCompare(b2.name)) : a3 === "alloggio" ? __GUIDE_ACC : (a3 === "bar"', "voci")
    i = s.index('children: l.map((a3) => (0, b.jsxs)("a", { href: `#cat-${a3.c}`')
    j = s.index("a.s([", i) if "a.s([" in s[i:i + 9000] else i + 9000
    c = s[i:j]
    def r2(old, new, n):
        global c
        assert c.count(old) == n, (old, c.count(old)); c = c.replace(old, new)
    r2("__html: __catIco(a3.c)", "__html: __BTG_DATA.cats[a3.c]?.ico || __catIco(a3.c)", 2)
    r2("j(`placeCats.${a3.c}`)", "(__BTG_DATA.cats[a3.c] ? (0, i.O)(__BTG_DATA.cats[a3.c].l, k) : j(`placeCats.${a3.c}`))", 2)
    r2('"data-cat": a3.c, children: [', '"data-cat": a3.c, style: __BTG_DATA.cats[a3.c] ? { "--cc": __BTG_DATA.cats[a3.c].c } : undefined, children: [', 1)
    r2('style: { minWidth: 0,', 'style: { ...(__BTG_DATA.cats[a3.c] ? { "--cc": __BTG_DATA.cats[a3.c].c } : {}), minWidth: 0,', 1)
    r2('children: j("directory.count", { count: a3.items.length }) })] }), (0, b.jsx)("ul",',
       'children: j("directory.count", { count: a3.items.length }) })] }), __BTG_DATA.cats[a3.c] ? (0, b.jsxs)("div", { className: "mb-5 flex flex-wrap items-center gap-x-4 text-sm text-slate-deep", children: [(0, b.jsx)("p", { children: (0, i.O)(__BTG_DATA.cats[a3.c].note, k) }), ...__BTG_DATA.cats[a3.c].src.map(([t2, u2]) => (0, b.jsxs)("a", { href: u2, target: "_blank", rel: "noopener noreferrer", className: "inline-flex min-h-11 items-center gap-1 font-medium underline decoration-gold underline-offset-4", children: [t2, " ", (0, b.jsx)(e.f, { "aria-hidden": true, size: 14 })] }, u2))] }) : null, (0, b.jsx)("ul",', 1)
    s = s[:i] + c + s[j:]
    rep("(https://pordenonecityexperience.com/it/guide): guida pratica", "(https://pordenonecityexperience.com/it/guide): guida pratica, con negozi storici, panetterie, tabaccherie e farmacie", "llms")

if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "caratteri")
