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
b = base64.b64encode((ROOT / "assets/site/galvani-laboratorio-ceramica.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"galvani-laboratorio-ceramica": "%s", ' % b, "img")
alt = {"it": "Fotografia d'epoca in tonalità seppia di un laboratorio di ceramica: operai al lavoro tra scaffali pieni di vasi, anfore e terraglie",
       "en": "Sepia period photograph of a ceramics workshop: workers at work among shelves full of vases, amphorae and earthenware",
       "de": "Sepiafarbenes historisches Foto einer Keramikwerkstatt: Arbeiter zwischen Regalen voller Vasen, Amphoren und Steingut",
       "sl": "Starinska fotografija v sepiji: keramična delavnica z delavci med policami, polnimi vaz, amfor in lončenine"}
photo = {"src": "/letterati/galvani-laboratorio-ceramica.webp?v=9", "alt": alt}
ANCH = 'name: "Famiglia Galvani", group: "entrepreneurs", '
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796180419";', 'const __BUILD_ID = "1796181420";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

