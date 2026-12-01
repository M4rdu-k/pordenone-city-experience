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
b = base64.b64encode((ROOT / "assets/site/luciano-savio.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"luciano-savio": "%s", ' % b, "img")
alt = {"it": "Fotografia in bianco e nero di Luciano Savio, sorridente, in giacca e cravatta a righe, in piedi davanti a due microfoni",
       "en": "Black-and-white photograph of Luciano Savio, smiling, in a jacket and striped tie, standing in front of two microphones",
       "de": "Schwarz-Weiß-Foto von Luciano Savio, lächelnd, in Jackett und gestreifter Krawatte, vor zwei Mikrofonen stehend",
       "sl": "Črno-bela fotografija nasmejanega Luciana Savia v suknjiču in progasti kravati, ki stoji pred dvema mikrofonoma"}
photo = {"src": "/letterati/luciano-savio.webp?v=9", "alt": alt}
ANCH = "name: \"Luciano Savio\", group: \"entrepreneurs\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796176415";', 'const __BUILD_ID = "1796177416";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

