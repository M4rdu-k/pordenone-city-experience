#!/usr/bin/env python3
"""Indirizzi e contatti mancanti (data/indirizzi.json, chiave = id OSM) in mappa, elenchi e schede; posizione della sede centrale del Leopardi-Majorana. Idempotente."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, POIF, GPF, FORM = ROOT / "worker" / "worker.patched.mjs", ROOT / "tools" / "poi_data.json", ROOT / "data" / "pages.json", ROOT / "data" / "formazione.json"
D = json.loads((ROOT / "data" / "indirizzi.json").read_text(encoding="utf8"))
s = orig = SRC.read_text(encoding="utf8")

def const(name, fn, ascii_):
    global s
    m = re.search(r"^const " + name + r" = (.*);$", s, re.M); d = json.loads(m[1]); fn(d)
    s = s[:m.start(1)] + json.dumps(d, ensure_ascii=ascii_, separators=(",", ":")) + s[m.end(1):]
    return d

def poi(rows):
    for x in rows:
        v = D["poi"].get(x["id"][4:]) if x["id"].startswith("poi-") else None
        if v: x.update(dict(zip(("address", "phone", "website"), v)))
P = const("__POI", poi, True); const("__BPE", poi, True)
assert {x["id"][4:] for x in P} >= set(D["poi"])
raw = json.loads(POIF.read_text(encoding="utf8")); poi(raw)

byname = {x["name"]: D["poi"][x["id"][4:]] for x in P if x["id"][4:] in D["poi"]}
assert len(byname) == len(D["poi"])
# luoghi: tabella coordinate (2 copie SSR), copie JSON escapate, chunk client
old = {}
for osm, (key, addr) in D["luoghi"].items():
    rx = re.compile(r'(osm: "%s", (?:osmName|name): "([^"]*)", (?:lat: [\d.]+, lon: [\d.]+, )?street: )(?:"[^"]*"|null), housenumber: null' % osm)
    hits = rx.findall(s); assert len(hits) == 2, (osm, len(hits))
    s = rx.sub(lambda m: m[1] + json.dumps(addr, ensure_ascii=False) + ", housenumber: null", s)
    if key:
        s, n = re.subn(r'(\\"id\\":\\"%s\\",\\"n\\":\\"[^"\\]*\\",\\"c\\":\[[^\]]*\],\\"la\\":[\d.]+,\\"lo\\":[\d.]+,\\"a\\":\\")[^"\\]*' % key, lambda m: m[1] + addr, s)
        assert n == 2, (key, n)
    byname[hits[0][1].replace("CinemaZero", "Cinemazero")] = [addr]

def gp(d):
    done = set()
    for p in d["places"]:
        v = byname.get(p["n"])
        if v and p.get("c") != "Ente di formazione": p.update(dict(zip("atw", v))); done.add(p["n"])
    assert done == set(byname), set(byname) - done
GP = const("__GP_DATA", gp, False)

adr = "const __ADR = " + json.dumps({k: v[1] for k, v in D["luoghi"].items()}, ensure_ascii=True) + ";\n"
if "const __ADR = " in s: s = re.sub(r"const __ADR = .*;\n", lambda m: adr, s)
else:
    a = 'const __CATCH_SUF = "'; assert s.count(a) == 1; s = s.replace(a, adr + a)
    a = "    must(t.includes('...P.pastry.map(S(\"pastry\"))'), \"poi chunk\");"; assert s.count(a) == 1
    s = s.replace(a, "    for (const o in __ADR) t = t.replace(new RegExp('(osm:\"' + o + '\",(?:osmName|name):\"[^\"]*\",(?:lat:[\\\\d.]+,lon:[\\\\d.]+,)?street:)(?:\"[^\"]*\"|null),housenumber:null'), (m, x) => x + JSON.stringify(__ADR[o]) + \",housenumber:null\");\n" + a)

# sede centrale senza punto (il poligono OSM e' via Colvera): civico OSM piazza Maestri del Lavoro 2
def sch(d): d["W759423431"].update(lat=45.963243, lon=12.656832)
const("__SCH", sch, False)
f = FORM.read_text(encoding="utf8"); f2, n = re.subn(r'("W759423431": \{[^{}]*"lat": )(?:null|[\d.]+)(, "lon": )(?:null|[\d.]+)', r'\g<1>45.963243\g<2>12.656832', f); assert n == 1

if s != orig:
    m = re.search(r'const __CATCH_SUF = "-c(\d+)";', s); a, b = m[1], str(int(m[1]) + 1)
    s = s.replace(m[0], m[0].replace(a, b)).replace(f"-c{a}.js", f"-c{b}.js").replace(f"-c{a}\\.js$", f"-c{b}\\.js$")
    m = re.search(r'__BUILD_ID = "(\d+)"', s); s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
FORM.write_text(f2, encoding="utf8")
POIF.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf8")
GPF.write_text(json.dumps(GP, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
print("ok", s != orig)
