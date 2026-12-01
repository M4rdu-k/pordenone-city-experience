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
b = base64.b64encode((ROOT / "assets/site/pasolini-foto.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"pasolini-foto": "%s", ' % b, "img")
alt = {"it": "Fotografia in bianco e nero di Pier Paolo Pasolini, con la mano al mento e un lieve sorriso, in camicia chiara",
       "en": "Black-and-white photograph of Pier Paolo Pasolini, his hand at his chin and a faint smile, in a light shirt",
       "de": "Schwarz-Weiß-Foto von Pier Paolo Pasolini, die Hand am Kinn, mit leichtem Lächeln, in hellem Hemd",
       "sl": "Črno-bela fotografija Pierja Paola Pasolinija z roko ob bradi in rahlim nasmeškom, v svetli srajci"}
photo = {"src": "/letterati/pasolini-foto.webp?v=9", "alt": alt}
ANCH = "name: \"Pier Paolo Pasolini\", group: \"writers\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796171410";', 'const __BUILD_ID = "1796172411";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

