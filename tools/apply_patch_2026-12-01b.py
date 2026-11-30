#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Famiglia Ricchieri."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/ricchieri-stemma.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"ricchieri-stemma": "%s", ' % b, "img")
alt = {"it": "Stemma araldico della famiglia Ricchieri (immagine segnaposto): scudo con due aquile e due rose, sormontato da elmo e cimiero",
       "en": "Coat of arms of the Ricchieri family (placeholder image): a shield with two eagles and two roses, topped by a helmet and crest",
       "de": "Wappen der Familie Ricchieri (Platzhalterbild): Schild mit zwei Adlern und zwei Rosen, darüber Helm und Helmzier",
       "sl": "Grb družine Ricchieri (začasna slika): ščit z dvema orloma in dvema vrtnicama, nad njim čelada in nakit"}
photo = {"src": "/letterati/ricchieri-stemma.webp?v=9", "contain": True, "alt": alt}
rep('name: "Famiglia Ricchieri", group: "families", ', 'name: "Famiglia Ricchieri", group: "families", photo: %s, ' % json.dumps(photo, ensure_ascii=True), "entry")
rep('className: "size-full object-cover object-top transition duration-700 ease-out group-hover:scale-[1.04]" })',
    'className: a2.photo.contain ? "size-full pf-crest" : "size-full object-cover object-top transition duration-700 ease-out group-hover:scale-[1.04]" })', "img class")
rep('".pf-li{grid-column:1/-1}', '".pf-crest{object-fit:contain;object-position:center;padding:.9rem;background:#ece1cb}.pf-li{grid-column:1/-1}', "css")
rep('const __BUILD_ID = "1796162401";', 'const __BUILD_ID = "1796163402";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
