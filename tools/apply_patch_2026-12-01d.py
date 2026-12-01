#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Famiglia Gregoris."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/gregoris-stemma.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"gregoris-stemma": "%s", ' % b, "img")
alt = {"it": "Stemma della famiglia Gregoris in un disegno a inchiostro d'epoca: scudo partito di nero e d'argento con un leone rampante, e la scritta «Gregoris»",
       "en": "Coat of arms of the Gregoris family in a period ink drawing: a shield divided black and silver with a rampant lion, labelled “Gregoris”",
       "de": "Wappen der Familie Gregoris in einer historischen Tuschezeichnung: in Schwarz und Silber gespaltener Schild mit aufgerichtetem Löwen, beschriftet „Gregoris“",
       "sl": "Grb družine Gregoris na starem tušnem risbi: ščit, razdeljen na črno in srebrno, z vzpetim levom ter napisom »Gregoris«"}
photo = {"src": "/letterati/gregoris-stemma.webp?v=9", "contain": True, "alt": alt}
rep('name: "Famiglia Gregoris", group: "families", ', 'name: "Famiglia Gregoris", group: "families", photo: %s, ' % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796164403";', 'const __BUILD_ID = "1796165404";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
