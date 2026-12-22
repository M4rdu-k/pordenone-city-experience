#!/usr/bin/env python3
"""Enti di formazione e scuole: civici, telefono, email e sito (data/formazione.json, chiave = id OSM) in /places, mappa e /it/mappa/<id>.
Incorpora anche data/scuole.json aggiornato nella pagina Scuole e circoli. Idempotente: rilanciare dopo ogni modifica ai due JSON."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s0 = s = W.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)
def js(p):
    return json.dumps(json.loads((ROOT / p).read_text(encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")

sch = json.loads((ROOT / "data/formazione.json").read_text(encoding="utf8"))
rows = dict(re.findall(r'\{ osm: "(\w+)", name: ("(?:[^"\\]|\\.)*"|\'[^\']*\'|`[^`]*`), tag: "[^"]+", lat: [\d.]+, lon: [\d.]+, street: "[^"]*", housenumber: [^,]+, level: "', s))
assert set(rows) == {k for k, v in sch.items() if "level" not in v}  # con "level" = scuola aggiunta da noi, non presente nei dati OSM originali

if "const __SCH = " not in s:
    rep("const __CATCH_SUF = ", "const __SCH = {};\nfunction __SCHX(id) { return __SCH[id] || {}; }\nconst __CATCH_SUF = ", "tabella")
    rep('...f("schools")(a2), description: g[a2.level]', '...f("schools")(a2), description: g[a2.level], ...__SCHX(a2.osm)', "elenco")
    rep('...x("schools")(a2), description: y[a2.level]', '...x("schools")(a2), description: y[a2.level], ...__SCHX(a2.osm)', "mappa ssr")
    rep('    must(t.includes(\'...P.pastry.map(S("pastry"))\'), "poi chunk");',
        '    must(t.includes(\'...S("schools")(e),description:M[e.level]\'), "scuole chunk"); t = t.replace(\'...S("schools")(e),description:M[e.level]\', \'...S("schools")(e),description:M[e.level],...__SCHX(e.osm)\');\n'
        '    must(t.includes(\'...P.pastry.map(S("pastry"))\'), "poi chunk");', "mappa client")
    rep('const __CAT_PRE = "globalThis.__UC="', 'const __CAT_PRE = "globalThis.__SCH=" + JSON.stringify(__SCH) + ";globalThis.__SCHX=" + __SCHX.toString() + ";globalThis.__UC="', "prelude")
    rep('" ", a4.phone] }) : null, a4.website ?',
        '" ", a4.phone] }) : null, a4.email ? (0, b.jsx)("a", { href: "mailto:" + a4.email, style: { overflowWrap: "anywhere" }, className: "inline-flex min-h-11 items-center font-medium underline decoration-gold underline-offset-4", children: a4.email }) : null, a4.website ?', "email")
    rep('(p.a ? "<dt>Indirizzo</dt><dd>" + E(p.a) + "</dd>" : "") + \'</dl>',
        '(p.a ? "<dt>Indirizzo</dt><dd>" + E(p.a) + "</dd>" : "") + (p.t ? \'<dt>Telefono</dt><dd><a href="tel:\' + E(p.t.replace(/[^+\\d]/g, "")) + \'">\' + E(p.t) + "</a></dd>" : "") + (p.e ? \'<dt>Email</dt><dd><a href="mailto:\' + E(p.e) + \'">\' + E(p.e) + "</a></dd>" : "") + (p.w ? \'<dt>Sito</dt><dd><a href="\' + E(p.w) + \'" target="_blank" rel="noopener noreferrer">\' + E(new URL(p.w).hostname) + "</a></dd>" : "") + \'</dl>', "scheda luogo")

if "function __SCHN(" not in s:
    rep("const __CATCH_SUF = ", "function __SCHN() { return Object.keys(__SCH).filter((k) => __SCH[k].level).map((k) => ({ osm: k, ...__SCH[k], street: __SCH[k].address })); }\nconst __CATCH_SUF = ", "scuole aggiunte")
    rep("i = c.default.sort((a2, b2) => h.indexOf(a2.level)", "i = c.default.concat(__SCHN()).sort((a2, b2) => h.indexOf(a2.level)", "elenco +")
    rep("A = u.default.sort((a2, b2) => z.indexOf(a2.level)", "A = u.default.concat(__SCHN()).sort((a2, b2) => z.indexOf(a2.level)", "mappa ssr +")
    rep("'...S(\"schools\")(e),description:M[e.level],...__SCHX(e.osm)\');\n", "'...S(\"schools\")(e),description:M[e.level],...__SCHX(e.osm)\');\n    must(t.includes('x.default.sort((e,a)=>N.indexOf(e.level)'), \"scuole chunk +\"); t = t.replace('x.default.sort((e,a)=>N.indexOf(e.level)', 'x.default.concat(__SCHN()).sort((e,a)=>N.indexOf(e.level)');\n", "mappa client +")
    rep('";globalThis.__SCHX=" + __SCHX.toString() +', '";globalThis.__SCHX=" + __SCHX.toString() + ";globalThis.__SCHN=" + __SCHN.toString() +', "prelude +")
    rep("children: a4.email }) : null, a4.website ?", "children: a4.email }) : null, ...(a4.social || []).map(([t2, u2]) => (0, b.jsxs)(\"a\", { href: u2, target: \"_blank\", rel: \"noopener noreferrer\", className: \"inline-flex min-h-11 items-center gap-1 font-medium underline decoration-gold underline-offset-4\", children: [t2, \" \", (0, b.jsx)(e.f, { \"aria-hidden\": true, size: 14 })] }, u2)), a4.website ?", "social")
    rep('E(new URL(p.w).hostname) + "</a></dd>" : "") + \'</dl>', 'E(new URL(p.w).hostname) + "</a></dd>" : "") + (p.s ? "<dt>Social</dt><dd>" + p.s.map((x) => \'<a href="\' + E(x[1]) + \'" target="_blank" rel="noopener noreferrer">\' + E(x[0]) + "</a>").join(" · ") + "</dd>" : "") + (p.d ? "<dt>Descrizione</dt><dd>" + E(p.d) + "</dd>" : "") + \'</dl>', "scheda luogo +")

s, n = re.subn(r"const __SCH = \{.*\};\n", lambda m: "const __SCH = " + js("data/formazione.json") + ";\n", s); assert n == 1
s, n = re.subn(r"const __SCL_DATA = .*;\n", lambda m: "const __SCL_DATA = " + js("data/scuole.json") + ";\n", s); assert n == 1

# schede /it/mappa/<id>: stesso nome OSM; dopo la prima passata la chiave e' il campo "o"
m = re.search(r"const __GP_DATA = (.*);\n", s); gp = json.loads(m[1])
unq = lambda q: re.sub(r"\\u([0-9a-fA-F]{4})", lambda x: chr(int(x[1], 16)), q[1:-1]).replace("\\xAB", "«").replace("\\xBB", "»").replace('\\"', '"').replace("\\'", "'")
byname = {unq(q): o for o, q in rows.items()}; done = 0
for p in gp["places"]:
    if p["c"] != "Ente di formazione": continue
    o = p.get("o") or byname[p["n"]]; d = sch[o]
    p.update(o=o, n=d.get("name", p["n"]), a=d["address"], t=d["phone"], w=d["website"])
    if d.get("email"): p["e"] = d["email"]
    if "level" in d: p.update(s=d.get("social"), d=d["description"]["it"])
    done += 1
for o, d in sch.items():
    if "level" in d and not any(p.get("o") == o for p in gp["places"]):
        gp["places"].append({"c": "Ente di formazione", "id": d["id"], "o": o, "geo": [d["lat"], d["lon"]], "n": d["name"], "a": d["address"], "t": d["phone"], "w": d["website"], "e": d["email"], "s": d.get("social"), "d": d["description"]["it"]}); done += 1
assert done == len(sch), done
(ROOT / "data/pages.json").write_text(json.dumps(gp, ensure_ascii=False, separators=(",", ":")), encoding="utf8")  # sorgente delle schede
s = s.replace(m[0], "const __GP_DATA = " + json.dumps(gp, ensure_ascii=False, separators=(",", ":")) + ";\n")

if s == s0: print("gia' applicata"); raise SystemExit
# i chunk sono immutabili per un anno: nuovo suffisso a ogni cambio
suf = int(re.search(r'const __CATCH_SUF = "-c(\d+)";', s)[1]); old, new = f"-c{suf}", f"-c{suf + 1}"
for base in ("23yk88nqaf3lv", "31hpjp8vdsb62", "338za-4bfe5xt"): rep(f"{base}{old}.js", f"{base}{new}.js", base)
rep(f'__CATCH_SUF = "{old}"', f'__CATCH_SUF = "{new}"', "suf"); rep(f"([A-Za-z0-9_-]+){old}\\.js$", f"([A-Za-z0-9_-]+){new}\\.js$", "rotta")
b = re.search(r'__BUILD_ID = "(\d+)"', s); s = s.replace(b[0], '__BUILD_ID = "%d"' % (int(b[1]) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(b[1]) + 1)
