#!/usr/bin/env python3
"""Sportivi: nuova foto di Daniele Molmenti (fornita dall'utente) con testo alternativo aggiornato."""
import base64, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/sport-molmenti.webp").read_bytes()).decode()
m = re.search(r'"sport-molmenti": "[A-Za-z0-9+/=]+"', s); assert m
s = s[:m.start()] + '"sport-molmenti": "%s"' % b64 + s[m.end():]
rep('"src": "/letterati/sport-molmenti.webp?v=9"', '"src": "/letterati/sport-molmenti.webp?v=10"', "src")
rep('Fotografia di Daniele Molmenti con cappellino azzurro, barba e sorriso, davanti a un canale di canoa slalom', 'Ritratto di Daniele Molmenti, con barba e cappellino Italia Team, davanti ai cerchi olimpici su fondo azzurro', "it")
rep('Photograph of Daniele Molmenti in a blue cap, bearded and smiling, in front of a canoe slalom channel', 'Portrait of Daniele Molmenti, bearded, in an Italia Team cap, in front of the Olympic rings on a blue background', "en")
rep('Foto von Daniele Molmenti mit blauer Kappe, Bart und L\\u00e4cheln vor einem Kanuslalom-Kanal', 'Portr\\u00e4t von Daniele Molmenti mit Bart und Italia-Team-Kappe vor den olympischen Ringen auf blauem Hintergrund', "de")
rep('Fotografija Daniela Molmentija z modro kapo, z brado in nasmehom pred kanalom za kajaka\\u0161ki slalom', 'Portret Daniela Molmentija z brado in kapo Italia Team pred olimpijskimi krogi na modrem ozadju', "sl")
rep('const __BUILD_ID = "1796206017";', 'const __BUILD_ID = "1796207018";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
