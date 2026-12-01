#!/usr/bin/env python3
"""Sportivi: nuova foto di Manlio Moro (fornita dall'utente) con testo alternativo aggiornato."""
import base64, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/sport-moro.webp").read_bytes()).decode()
m = re.search(r'"sport-moro": "[A-Za-z0-9+/=]+"', s); assert m
s = s[:m.start()] + '"sport-moro": "%s"' % b64 + s[m.end():]
rep('"src": "/letterati/sport-moro.webp?v=9"', '"src": "/letterati/sport-moro.webp?v=10"', "src")
rep('Fotografia di Manlio Moro, giovane sorridente con maglia azzurra e medaglia al collo davanti a un gazebo rosso', 'Fotografia di Manlio Moro, giovane con la barba, casco bianco con visiera a specchio e maglia azzurra da ciclista', "it")
rep('Photograph of Manlio Moro, a smiling young man in a blue jersey with a medal around his neck in front of a red gazebo', 'Photograph of Manlio Moro, a bearded young man wearing a white helmet with a mirrored visor and a blue cycling jersey', "en")
rep('Foto von Manlio Moro, einem l\\u00e4chelnden jungen Mann im blauen Trikot mit Medaille um den Hals vor einem roten Pavillon', 'Foto von Manlio Moro, einem jungen Mann mit Bart, wei\\u00dfem Helm mit Spiegelvisier und blauem Radtrikot', "de")
rep('Fotografija Manlia Mora, nasmejanega mladeni\\u010da v modrem dresu z medaljo okoli vratu pred rde\\u010dim \\u0161otorom', 'Fotografija Manlia Mora, mladeni\\u010da z brado, v belem \\u010deladi z zrcalnim vizirjem in modrem kolesarskem dresu', "sl")
rep('const __BUILD_ID = "1796203014";', 'const __BUILD_ID = "1796204015";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
