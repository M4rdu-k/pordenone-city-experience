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
b = base64.b64encode((ROOT / "assets/site/zenari-microscopio.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"zenari-microscopio": "%s", ' % b, "img")
alt = {"it": "Fotografia d'epoca color seppia di Silvia Zenari al tavolo di lavoro, accanto a un microscopio, con un pennello in mano",
       "en": "Sepia period photograph of Silvia Zenari at her work table beside a microscope, holding a brush",
       "de": "Sepiafarbenes historisches Foto von Silvia Zenari an ihrem Arbeitstisch neben einem Mikroskop, einen Pinsel in der Hand",
       "sl": "Starinska fotografija v sepiji: Silvia Zenari za delovno mizo ob mikroskopu, s čopičem v roki"}
photo = {"src": "/letterati/zenari-microscopio.webp?v=9", "pos": "15% 0%", "alt": alt}
ANCH = "name: \"Silvia Zenari\", group: \"scientists\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796170409";', 'const __BUILD_ID = "1796171410";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

s = SRC.read_text(encoding="utf8")
rep('alt: (0, h.O)(a2.photo.alt, m2), loading: "lazy", decoding: "async", className: a2.photo.contain',
    'alt: (0, h.O)(a2.photo.alt, m2), loading: "lazy", decoding: "async", style: a2.photo.pos ? { objectPosition: a2.photo.pos } : void 0, className: a2.photo.contain', "focal point")
SRC.write_text(s, encoding="utf8"); print("OK2")
