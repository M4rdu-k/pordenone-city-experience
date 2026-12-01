#!/usr/bin/env python3
"""Mappa: aggiunge bar, ristoranti, pasticcerie/gelaterie e alberghi/strutture ricettive (dati OpenStreetMap, ODbL)."""
import json, pathlib, sys, colorsys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cat_model as M
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
# --- categoria "alloggio" ---
if '"alloggio"' not in (ROOT / "tools" / "cat_model.py").read_text(encoding="utf8"):
    p = ROOT / "tools" / "cat_model.py"; t = p.read_text(encoding="utf8")
    t = t.replace(' "parcheggi": ("p", 240,', ' "alloggio": ("p", 120, ["Alberghi e strutture ricettive", "Hotels and accommodation", "Hotels und Unterkünfte", "Hoteli in nastanitve"]),\n "parcheggi": ("p", 240,')
    p.write_text(t, encoding="utf8"); import importlib; importlib.reload(M)
PAL = M.palette(); A = PAL["alloggio"]
r, g, b = colorsys.hls_to_rgb(120/360, .66, .7); D = "#%02X%02X%02X" % (round(r*255), round(g*255), round(b*255))
assert M.contrast(D, "#0E1A2B") >= 3
ent = dict(A); ent["d"] = D
rep('"pasticceria": {"k": "p"', '"alloggio": ' + json.dumps(ent, ensure_ascii=True) + ', "pasticceria": {"k": "p"', "__CAT")
rep('[data-cat=\\"pasticceria\\"]', '[data-cat=\\"alloggio\\"]{--cc:%s;--cb:%s;--ct:%s}[data-cat=\\"pasticceria\\"]' % (A["c"], A["b"], A["t"]), "css")
rep('let I = {"events": "#D8BB83", "bar"', 'let I = {"events": "#D8BB83", "alloggio": "%s", "bar"' % A["c"], "colori SSR")
# --- messaggi ---
LAB = M.CATS["alloggio"][2]
rep('"placeCats":{"bar":"Bar","pasticceria":"Pastry shop"', '"placeCats":{"alloggio":"%s","bar":"Bar","pasticceria":"Pastry shop"' % LAB[1], "msg en")
rep('"placeCats":{"bar":"Bar","pasticceria":"Pasticceria"', '"placeCats":{"alloggio":"%s","bar":"Bar","pasticceria":"Pasticceria"' % LAB[0], "msg it")
rep('\\"placeCats\\": {\\"bar\\": \\"Bar\\", \\"pasticceria\\": \\"Konditorei\\"', '\\"placeCats\\": {\\"alloggio\\": \\"%s\\", \\"bar\\": \\"Bar\\", \\"pasticceria\\": \\"Konditorei\\"' % LAB[2], "msg de")
i = s.index('\\"placeCats\\": {\\"bar\\": \\"Bar\\"'); assert s.count('\\"placeCats\\": {\\"bar\\": \\"Bar\\"') == 1
s = s.replace('\\"placeCats\\": {\\"bar\\": \\"Bar\\"', '\\"placeCats\\": {\\"alloggio\\": \\"%s\\", \\"bar\\": \\"Bar\\"' % LAB[3])
# --- dati ---
POI = json.loads((ROOT / "tools" / "poi_data.json").read_text(encoding="utf8"))
rep('function __UCN(a) { return [...new Set(a.map(__UC))]; }',
    'function __UCN(a) { return [...new Set(a.map(__UC))]; }\nconst __POI = %s;\nfunction __UCM(a) { return [...new Set([...__UCN(a), "bar", "alloggio"])]; }' % json.dumps(POI, ensure_ascii=True, separators=(",", ":")), "poi")
rep('";globalThis.__UCN=" + __UCN.toString()', '";globalThis.__UCN=" + __UCN.toString() + ";globalThis.__UCM=" + __UCM.toString().replace("__UCN", "globalThis.__UCN") + ";globalThis.__POI=" + JSON.stringify(__POI)', "prelude")
# SSR
rep('...e.pastry.map(f("pastry"))', '...__POI, ...e.pastry.map(f("pastry"))', "SSR dati")
rep('new Set(["events", ...__UCN(F.N)])', 'new Set(["events", ...__UCM(F.N)])', "SSR set")
rep('["events", ...__UCN(F.N)].map(', '["events", ...__UCM(F.N)].map(', "SSR layers")
# chunk client
rep("""t = t.replace('new Set(["events",...A.N])', 'new Set(["events",...__UCN(A.N)])').replace('["events",...A.N].map(', '["events",...__UCN(A.N)].map(');""",
    """t = t.replace('new Set(["events",...A.N])', 'new Set(["events",...__UCM(A.N)])').replace('["events",...A.N].map(', '["events",...__UCM(A.N)].map(');
    must(t.includes('...P.pastry.map(S("pastry"))'), "poi chunk"); t = t.replace('...P.pastry.map(S("pastry"))', '...__POI,...P.pastry.map(S("pastry"))');""", "chunk")
# nuovo suffisso (cache immutabile)
n = s.count("-c2"); assert n == 5, n
s = s.replace("-c2", "-c3")
bid = '"1796234045"'; rep("const __BUILD_ID = " + bid, 'const __BUILD_ID = "1796236047"', "build id")
SRC.write_text(s, encoding="utf8"); print("ok")
