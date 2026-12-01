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
b = base64.b64encode((ROOT / "assets/site/cotonifici-filatura.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"cotonifici-filatura": "%s", ' % b, "img")
alt = {"it": "Fotografia d'epoca in bianco e nero del reparto di filatura di un cotonificio: lunghe file di macchine, alberi di trasmissione con pulegge sul soffitto e operai in tuta di lavoro",
       "en": "Black-and-white period photograph of the spinning room of a cotton mill: long rows of machines, overhead drive shafts with pulleys and workers in overalls",
       "de": "Historisches Schwarz-Weiß-Foto des Spinnsaals einer Baumwollspinnerei: lange Maschinenreihen, Transmissionswellen mit Riemenscheiben an der Decke und Arbeiter in Arbeitskleidung",
       "sl": "Starinska črno-bela fotografija predilnice bombažne predilnice: dolgi nizi strojev, transmisijske gredi s jermenicami pod stropom in delavci v delovnih oblačilih"}
photo = {"src": "/letterati/cotonifici-filatura.webp?v=9", "alt": alt}
ANCH = "name: \"I cotonifici\", group: \"entrepreneurs\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796178417";', 'const __BUILD_ID = "1796179418";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

