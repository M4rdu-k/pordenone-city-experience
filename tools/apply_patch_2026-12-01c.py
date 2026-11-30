#!/usr/bin/env python3
"""Segnaposto: stemma al posto del monogramma nella scheda Famiglie Mantica e Montereale Mantica."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/mantica-stemma.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"mantica-stemma": "%s", ' % b, "img")
alt = {"it": "Stemma della famiglia Mantica: scudo diviso, in alto aquila nera in campo oro, in basso leone rosso in campo argento sopra tre colonne grigie",
       "en": "Coat of arms of the Mantica family: shield divided in two, a black eagle on gold above, a red lion on silver over three grey columns below",
       "de": "Wappen der Familie Mantica: geteilter Schild, oben ein schwarzer Adler auf Gold, unten ein roter Löwe auf Silber über drei grauen Säulen",
       "sl": "Grb družine Mantica: razdeljen ščit, zgoraj črn orel na zlatem polju, spodaj rdeč lev na srebrnem polju nad tremi sivimi stebri"}
photo = {"src": "/letterati/mantica-stemma.webp?v=9", "contain": True, "alt": alt}
rep('name: "Famiglie Mantica e Montereale Mantica", group: "families", ', 'name: "Famiglie Mantica e Montereale Mantica", group: "families", photo: %s, ' % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796163402";', 'const __BUILD_ID = "1796164403";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
