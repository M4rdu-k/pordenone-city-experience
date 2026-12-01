#!/usr/bin/env python3
"""Armando Pizzinato: foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-pizzinato"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
photo = {"src": f"/letterati/{img}.webp?v=10", "pos": "50% 20%", "alt": {
  "it": "Armando Pizzinato in età avanzata, con barba bianca, mentre osserva un foglio dipinto e tiene in mano un mazzo di pennelli",
  "en": "Armando Pizzinato in his later years, with a white beard, looking at a painted sheet and holding a bunch of brushes",
  "de": "Armando Pizzinato im höheren Alter, mit weißem Bart, beim Betrachten eines bemalten Blattes, mit einem Bündel Pinsel in der Hand",
  "sl": "Armando Pizzinato v poznih letih, z belo brado, ko opazuje poslikan list in v roki drži šopek čopičev"}}
rep('"name": "Armando Pizzinato", "group": "artists", "years"', '"name": "Armando Pizzinato", "group": "artists", "photo": ' + json.dumps(photo, ensure_ascii=True) + ', "years"', "photo")
rep('const __BUILD_ID = "1796209020";', 'const __BUILD_ID = "1796210021";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
