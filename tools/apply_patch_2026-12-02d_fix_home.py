#!/usr/bin/env python3
"""Fix: la home (tessere dei luoghi) usa ancora l'elenco N delle vecchie categorie. Ripristina N, unifica a valle (mappa, tessere); chunk client -c2."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cat_model as M
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
OLDN = ["museums", "theatres", "palaces", "libraries", "bookshops", "culturalCentres", "associations", "fairs", "restaurants", "pastry", "landmarks", "schools", "parkingFree", "parkingPaid", "transport"]
rep(', "N", 0, ' + json.dumps(M.PL_IDS), ', "N", 0, ' + json.dumps(OLDN), "N ripristinato", 4)
rep('"N",0,\' + JSON.stringify(__PL_IDS));', '"N",0,\' + JSON.stringify(__OLD_N));', "N chunk") if False else None
# chunk client: sostituisci solo la lista eventi, lascia N com'è
old = '''    const OLDG = '["exhibitions","music","literature","cinema","theatre","sport","fairs","city"],"N",0,["museums","theatres","palaces","libraries","bookshops","culturalCentres","associations","fairs","restaurants","pastry","landmarks","schools","parkingFree","parkingPaid","transport"]';
    must(t.includes(OLDG), "g"); t = t.replace(OLDG, JSON.stringify(__EV_TOPICS) + ',"N",0,' + JSON.stringify(__PL_IDS));'''
new = '''    const OLDG = '["exhibitions","music","literature","cinema","theatre","sport","fairs","city"],"N"';
    must(t.includes(OLDG), "g"); t = t.replace(OLDG, JSON.stringify(__EV_TOPICS) + ',"N"');'''
rep(old, new, "g chunk")
# funzioni di supporto
rep('function __UT(t) {', 'function __UCN(a) { return [...new Set(a.map(__UC))]; }\nconst __UR = __UR_MAP;\nfunction __UT(t) {', "UCN")
rep('const __UT_MAP = ', 'const __UR_MAP = %s;\nconst __UT_MAP = ' % json.dumps({"ritrovo": "museums", "associazione": "associations", "formazione": "schools", "ristorante": "restaurants", "pasticceria": "pastry", "trasporti": "transport", "parcheggi": "parkingFree"}), "UR_MAP")
rep('"globalThis.__UC=" + __UC.toString() + ";', '"globalThis.__UC=" + __UC.toString() + ";globalThis.__UCN=" + __UCN.toString() + ";', "prelude UCN")
# mappa SSR
rep('new Set(["events", ...F.N])', 'new Set(["events", ...__UCN(F.N)])', "map set")
rep('children: ["events", ...F.N].map(', 'children: ["events", ...__UCN(F.N)].map(', "map layers")
# mappa client
rep("""    const A = 't.categories.includes(a.category)""", """    t = t.replace('new Set(["events",...A.N])', 'new Set(["events",...__UCN(A.N)])').replace('["events",...A.N].map(', '["events",...__UCN(A.N)].map(');
    const A = 't.categories.includes(a.category)""", "map chunk")
# tessere home
rep('children: l.N.map((c2) => {\n            let d2 = ai[c2];', 'children: __UCN(l.N).map((c2) => {\n            let d2 = ai[c2] || ai[__UR[c2]];', "home tessere")
# versione chunk -c2 (cache immutabile)
for a_, b_ in [('-c1\\\\.js$/', '-c2\\\\.js$/')]:
    pass
rep('([A-Za-z0-9_-]+)-c1\\.js$/', '([A-Za-z0-9_-]+)-c2\\.js$/', "route c2")
for k in ("23yk88nqaf3lv", "31hpjp8vdsb62", "338za-4bfe5xt"):
    rep('"%s-c1.js"' % k, '"%s-c2.js"' % k, "rename " + k)
rep('const __CATCH_SUF = "-c1";', 'const __CATCH_SUF = "-c2";', "suf")
rep('const __BUILD_ID = "1796230041";', 'const __BUILD_ID = "1796231042";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
