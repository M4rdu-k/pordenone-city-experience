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
b = base64.b64encode((ROOT / "assets/site/rorario-palazzo-spelladi.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"rorario-palazzo-spelladi": "%s", ' % b, "img")
alt = {"it": "Facciata di Palazzo Spelladi, in Corso Vittorio Emanuele a Pordenone: finestre rettangolari e ad arco, fregio ad archetti e portico con archi a sesto acuto",
       "en": "Façade of Palazzo Spelladi on Corso Vittorio Emanuele in Pordenone: rectangular and arched windows, a frieze of small arches and a lower arcade of pointed arches",
       "de": "Fassade des Palazzo Spelladi am Corso Vittorio Emanuele in Pordenone: rechteckige und Bogenfenster, ein Bogenfries und darunter eine Arkade mit Spitzbögen",
       "sl": "Pročelje palače Palazzo Spelladi na Corso Vittorio Emanuele v Pordenonu: pravokotna in obokana okna, friz iz majhnih lokov in spodaj arkade s koničastimi loki"}
photo = {"src": "/letterati/rorario-palazzo-spelladi.webp?v=9", "alt": alt}
ANCH = "name: \"Rorario, Spelladi, Silvestri\", group: \"families\", "
rep(ANCH, ANCH + "photo: %s, " % json.dumps(photo, ensure_ascii=True), "entry")
rep('const __BUILD_ID = "1796173412";', 'const __BUILD_ID = "1796174413";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")

