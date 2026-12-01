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
b = base64.b64encode((ROOT / "assets/site/odorico-ritratto.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"odorico-ritratto": "%s", ' % b, "img")
alt = {"it": "Ritratto a matita del Beato Odorico da Pordenone, frate francescano anziano con lunga barba bianca e cappuccio",
       "en": "Pencil portrait of Blessed Odoric of Pordenone, an elderly Franciscan friar with a long white beard and a hood",
       "de": "Bleistiftporträt des seligen Odorico da Pordenone, eines älteren Franziskanermönchs mit langem weißem Bart und Kapuze",
       "sl": "Svinčnikov portret blaženega Odorika iz Pordenoneja, starejšega frančiškana z dolgo belo brado in kapuco"}
photo = {"src": "/letterati/odorico-ritratto.webp?v=9", "alt": alt}
ANCH = "name: \"Beato Odorico da Pordenone\", group: \"writers\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796172411";', 'const __BUILD_ID = "1796173412";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

