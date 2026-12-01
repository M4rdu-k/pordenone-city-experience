#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Il Pordenone."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/zanussi-electrolux-stabilimento.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"zanussi-electrolux-stabilimento": "%s", ' % b, "img")
alt = {"it": "Fotografia in bianco e nero di uno stabilimento Zanussi Elettrodomestici: lungo capannone bianco con la grande insegna, recinzione a staccionata e strada in primo piano",
       "en": "Black-and-white photograph of a Zanussi Elettrodomestici plant: a long white factory building with a large sign, a picket-style fence and a road in the foreground",
       "de": "Schwarz-Weiß-Foto eines Werks von Zanussi Elettrodomestici: langes weißes Fabrikgebäude mit großem Schriftzug, Lattenzaun und Straße im Vordergrund",
       "sl": "Črno-bela fotografija tovarne Zanussi Elettrodomestici: dolga bela hala z velikim napisom, lesena ograja in cesta v ospredju"}
photo = {"src": "/letterati/zanussi-electrolux-stabilimento.webp?v=9", "alt": alt}
ANCH = r'name: "Zanussi \u2014 Electrolux", group: "entrepreneurs", '
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796179418";', 'const __BUILD_ID = "1796180419";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

