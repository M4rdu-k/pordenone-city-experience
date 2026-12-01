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
b = base64.b64encode((ROOT / "assets/site/armando-cimolai.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"armando-cimolai": "%s", ' % b, "img")
alt = {"it": "Ritratto fotografico di Armando Cimolai, sorridente, con capelli bianchi, abito scuro, gilet grigio e un fiore bianco all'occhiello",
       "en": "Photographic portrait of Armando Cimolai, smiling, with white hair, a dark suit, a grey waistcoat and a white flower in his lapel",
       "de": "Porträtfoto von Armando Cimolai, lächelnd, mit weißem Haar, dunklem Anzug, grauer Weste und einer weißen Blume am Revers",
       "sl": "Fotografski portret nasmejanega Armanda Cimolaija z belimi lasmi, v temni obleki, sivem telovniku in z belim cvetom na ovratniku"}
photo = {"src": "/letterati/armando-cimolai.webp?v=9", "alt": alt}
ANCH = "name: \"Armando Cimolai\", group: \"entrepreneurs\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796177416";', 'const __BUILD_ID = "1796178417";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

