#!/usr/bin/env python3
"""Mappa ed elenco: categorie separate Bar, Pub, Enoteca (OSM riclassificato + locali del catalogo scuole-circoli)."""
import json, pathlib, re, sys, colorsys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cat_model as M
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
NEW = {"pub": (75, ["Pub", "Pub", "Pub", "Pub"]),
       "enoteca": (350, ["Enoteche e wine bar", "Wine shops and wine bars", "Weinbars und Enotheken", "Vinoteke in vinski bari"])}
p = ROOT / "tools" / "cat_model.py"; t = p.read_text(encoding="utf8")
for k, (h, lab) in NEW.items():
    if f'"{k}": ("p"' not in t:
        t = t.replace(' "pasticceria": ("p"', f' "{k}": ("p", {h}, {json.dumps(lab, ensure_ascii=False)}),\n "pasticceria": ("p"', 1)
p.write_text(t, encoding="utf8")
import importlib; importlib.reload(M); PAL = M.palette()
cats = css = col = ""
for k, (h, lab) in NEW.items():
    r, g, b = colorsys.hls_to_rgb(h/360, .66, .7); D = "#%02X%02X%02X" % (round(r*255), round(g*255), round(b*255))
    assert M.contrast(D, "#0E1A2B") >= 3, k
    e = dict(PAL[k]); e["d"] = D
    cats += f'"{k}": ' + json.dumps(e, ensure_ascii=True) + ", "
    css += '[data-cat=\\"%s\\"]{--cc:%s;--cb:%s;--ct:%s}' % (k, PAL[k]["c"], PAL[k]["b"], PAL[k]["t"])
    col += f'"{k}": "{PAL[k]["c"]}", '
rep('"alloggio": {"k": "p"', cats + '"alloggio": {"k": "p"', "__CAT")
rep('[data-cat=\\"alloggio\\"]{--cc:', css + '[data-cat=\\"alloggio\\"]{--cc:', "css")
rep('let I = {"events": "#D8BB83", "alloggio": "#298E29",', 'let I = {"events": "#D8BB83", ' + col + '"alloggio": "#298E29",', "colori SSR")
# etichette
rep('"placeCats":{"alloggio":"Hotels and accommodation","bar":"Bar",', '"placeCats":{"alloggio":"Hotels and accommodation","bar":"Bar","pub":"Pub","enoteca":"%s",' % NEW["enoteca"][1][1], "msg en")
rep('"placeCats":{"alloggio":"Alberghi e strutture ricettive","bar":"Bar",', '"placeCats":{"alloggio":"Alberghi e strutture ricettive","bar":"Bar","pub":"Pub","enoteca":"%s",' % NEW["enoteca"][1][0], "msg it")
rep('\\"alloggio\\": \\"Hotels und Unterkünfte\\", \\"bar\\": \\"Bar\\",', '\\"alloggio\\": \\"Hotels und Unterkünfte\\", \\"bar\\": \\"Bar\\", \\"pub\\": \\"Pub\\", \\"enoteca\\": \\"%s\\",' % NEW["enoteca"][1][2], "msg de")
rep('\\"alloggio\\": \\"Hoteli in nastanitve\\", \\"bar\\": \\"Bar\\",', '\\"alloggio\\": \\"Hoteli in nastanitve\\", \\"bar\\": \\"Bar\\", \\"pub\\": \\"Pub\\", \\"enoteca\\": \\"%s\\",' % NEW["enoteca"][1][3], "msg sl")
# dati
POI = json.loads((ROOT / "tools" / "poi_data.json").read_text(encoding="utf8"))
for x in POI:
    if x["category"] != "bar": continue
    n = x["name"].lower()
    if re.search(r"\bpub\b", n): x["category"] = "pub"
    elif re.search(r"enoteca|wine|degusteria|vino e gola", n): x["category"] = "enoteca"
(ROOT / "tools" / "poi_data.json").write_text(json.dumps(POI, ensure_ascii=False, indent=1), encoding="utf8")
SC = json.loads((ROOT / "data" / "scuole.json").read_text(encoding="utf8"))
SC = SC if isinstance(SC, list) else SC["items"]
ALIAS = {"caffe-municipio": "Bar Municipio", "bar-alla-posta": "Al Posta", "grosmi-1958": "Caffè Grosmi", "caffe-nuovo": "Caffè nuovo",
         "vino-e-gola": "Vino e gola", "kings-arm-pub": "King's Arm Pub"}
nz = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
BPE = [dict(x) for x in POI if x["category"] in ("bar", "pub", "enoteca")]
for c in (x for x in SC if x["group"] == "locali"):
    cat = c["catKey"]; assert cat in ("bar", "pub", "enoteca"), cat
    extra = {"address": c["address"] + ", " + c["municipality"] if c["municipality"] not in c["address"] else c["address"],
             "description": c["what"], "phone": c.get("phone") or "", "website": c.get("website") or ""}
    m = next((x for x in BPE if nz(x["name"]) == nz(ALIAS.get(c["id"], c["name"]))), None)
    if m:
        m.update({k: v for k, v in extra.items() if k != "address" or not m.get("address")}); m["category"] = cat
    else:
        BPE.append({"id": "loc-" + c["id"], "name": c["name"], "category": cat, "lat": None, "lon": None, **extra})
for x in BPE:
    x.setdefault("phone", ""); x.setdefault("website", ""); x.pop("osm", None) if x["id"].startswith("loc-") else None
poi_json = json.dumps([x for x in POI], ensure_ascii=True, separators=(",", ":"))
bpe_json = json.dumps(BPE, ensure_ascii=True, separators=(",", ":"))
m = re.search(r"^const __POI = .*;$", s, re.M); assert m
s = s[:m.start()] + "const __POI = " + poi_json + ";\nconst __BPE = " + bpe_json + ";" + s[m.end():]
rep('"bar", "alloggio"])]; }', '"bar", "pub", "enoteca", "alloggio"])]; }', "UCM")
# elenco
rep('categories: ["alloggio", "restaurants",', 'categories: ["alloggio", "bar", "pub", "enoteca", "restaurants",', "directory cats")
rep('a3 === "alloggio" ? __GUIDE_ACC :', 'a3 === "alloggio" ? __GUIDE_ACC : (a3 === "bar" || a3 === "pub" || a3 === "enoteca") ? __BPE.filter((x) => x.category === a3).sort((a4, b2) => a4.name.localeCompare(b2.name)) :', "directory items")
# cache chunk
rep('const __CATCH_SUF = "-c3";', 'const __CATCH_SUF = "-c4";', "suf")
n = s.count("-c3.js"); assert n == 3, n
s = s.replace("-c3.js", "-c4.js").replace("-c3\\.js$", "-c4\\.js$")
bid = re.search(r'const __BUILD_ID = "(\d+)"', s).group(1)
rep(f'const __BUILD_ID = "{bid}"', f'const __BUILD_ID = "{int(bid)+1}"', "build id")
SRC.write_text(s, encoding="utf8"); print("ok", len(BPE), {c: sum(1 for x in BPE if x["category"] == c) for c in ("bar", "pub", "enoteca")})
