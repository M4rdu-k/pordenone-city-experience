#!/usr/bin/env python3
"""Personaggi: Nane Zavagno (arte astratta e mosaico) nel gruppo Artisti, con foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-zavagno"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
e = {"id": "zavagno", "name": "Nane Zavagno", "group": "artists",
 "photo": {"src": f"/letterati/{img}.webp?v=10", "pos": "50% 30%", "alt": {
  "it": "Nane Zavagno nel suo studio, in camice da lavoro, accanto a disegni a inchiostro appesi alla parete",
  "en": "Nane Zavagno in his studio, wearing a work smock, beside ink drawings hanging on the wall",
  "de": "Nane Zavagno in seinem Atelier, im Arbeitskittel, neben Tuschezeichnungen an der Wand",
  "sl": "Nane Zavagno v svojem ateljeju, v delovni halji, ob risbah s tušem na steni"}},
 "years": "1932 – 2025",
 "bio": {
  "it": "Artista legato a San Vito al Tagliamento e al Friuli occidentale. La sua ricerca ha attraversato pittura, scultura e mosaico, con un interesse per strutture, moduli, materiali e relazioni spaziali. È presente nelle collezioni e nei repertori dedicati all'arte moderna del territorio.",
  "en": "An artist linked to San Vito al Tagliamento and western Friuli. His work has ranged across painting, sculpture and mosaic, with an interest in structures, modules, materials and spatial relations. He appears in the collections and repertories devoted to the area's modern art.",
  "de": "Künstler, verbunden mit San Vito al Tagliamento und dem westlichen Friaul. Sein Werk reichte über Malerei, Skulptur und Mosaik, mit Interesse an Strukturen, Modulen, Materialien und räumlichen Beziehungen. Er ist in den Sammlungen und Verzeichnissen zur modernen Kunst der Region vertreten.",
  "sl": "Umetnik, povezan s San Vitom al Tagliamento in zahodno Furlanijo. Njegovo delo je zajemalo slikarstvo, kiparstvo in mozaik, z zanimanjem za strukture, module, materiale in prostorske odnose. Zastopan je v zbirkah in repertoarjih moderne umetnosti območja."},
 "sources": [
  {"name": "Patrimonio culturale FVG — catalogo", "url": "https://patrimonioculturale.regione.fvg.it/esplora-catalogo/"}]}
rep(', { id: "odorico", name:', ", " + json.dumps(e, ensure_ascii=True) + ', { id: "odorico", name:', "entry")
rep('const __BUILD_ID = "1796213024";', 'const __BUILD_ID = "1796214025";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
