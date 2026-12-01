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
b = base64.b64encode((ROOT / "assets/site/calderari-affresco.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"calderari-affresco": "%s", ' % b, "img")
alt = {"it": "Affresco con l'Adorazione dei Magi: la Sacra Famiglia sotto una capanna, un Magio inginocchiato e personaggi in abiti cinquecenteschi, con un corteo a cavallo sullo sfondo",
       "en": "Fresco of the Adoration of the Magi: the Holy Family under a shed, a kneeling Magus and figures in sixteenth-century dress, with a mounted procession in the background",
       "de": "Fresko der Anbetung der Könige: die Heilige Familie unter einem Unterstand, ein kniender König und Gestalten in Kleidung des 16. Jahrhunderts, im Hintergrund ein Reiterzug",
       "sl": "Freska Poklona svetih treh kraljev: Sveta družina pod lopo, klečeči kralj in osebe v oblačilih 16. stoletja, v ozadju konjenikov sprevod"}
photo = {"src": "/letterati/calderari-affresco.webp?v=9", "alt": alt}
ANCH = "name: \"Giovanni Maria Zaffoni, detto il Calderari\", group: \"artists\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796169408";', 'const __BUILD_ID = "1796170409";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
