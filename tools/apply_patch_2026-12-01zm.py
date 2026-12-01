#!/usr/bin/env python3
"""Sportivi: nuova foto di Alessia Trost (fornita dall'utente) con testo alternativo aggiornato."""
import base64, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/sport-trost.webp").read_bytes()).decode()
m = re.search(r'"sport-trost": "[A-Za-z0-9+/=]+"', s); assert m
s = s[:m.start()] + '"sport-trost": "%s"' % b64 + s[m.end():]
rep('"src": "/letterati/sport-trost.webp?v=9"', '"src": "/letterati/sport-trost.webp?v=10"', "src")
rep('Fotografia di Alessia Trost in maglia azzurra della nazionale di atletica, su una pista verde al coperto', 'Ritratto di Alessia Trost, sorridente, con lunghi capelli castani e polo bianca con il tricolore, su fondo grigio', "it")
rep('Photograph of Alessia Trost in the blue Italian athletics team vest on a green indoor track', 'Portrait of Alessia Trost, smiling, with long brown hair and a white polo shirt with the Italian flag, against a grey background', "en")
rep('Foto von Alessia Trost im blauen Trikot der italienischen Leichtathletik-Nationalmannschaft auf einer gr\\u00fcnen Hallenbahn', 'Portr\\u00e4t von Alessia Trost, l\\u00e4chelnd, mit langen braunen Haaren und wei\\u00dfem Poloshirt mit italienischer Flagge, vor grauem Hintergrund', "de")
rep('Fotografija Alessie Trost v modrem dresu italijanske atletske reprezentance na zeleni dvoranski stezi', 'Portret nasmejane Alessie Trost z dolgimi rjavimi lasmi in belo polo majico z italijansko zastavo pred sivim ozadjem', "sl")
rep('const __BUILD_ID = "1796204015";', 'const __BUILD_ID = "1796205016";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
