#!/usr/bin/env python3
"""Sportivi: nuova foto di Mirko Zanni (fornita dall'utente) con testo alternativo aggiornato."""
import base64, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/sport-zanni.webp").read_bytes()).decode()
m = re.search(r'"sport-zanni": "[A-Za-z0-9+/=]+"', s); assert m
s = s[:m.start()] + '"sport-zanni": "%s"' % b64 + s[m.end():]
rep('"src": "/letterati/sport-zanni.webp?v=9"', '"src": "/letterati/sport-zanni.webp?v=10"', "src")
rep('Fotografia di Mirko Zanni in canotta azzurra ITA, sorridente, davanti ai cerchi olimpici su fondo rosso', 'Fotografia di Mirko Zanni, sorridente, con la medaglia di bronzo di Tokyo 2020 in mano, giacca nera della nazionale e un mazzo di girasoli, su fondo rosso', "it")
rep('Photograph of Mirko Zanni in a blue ITA singlet, smiling, in front of the Olympic rings on a red background', 'Photograph of Mirko Zanni, smiling, holding up his Tokyo 2020 bronze medal, in a black national-team jacket with a bouquet of sunflowers, on a red background', "en")
rep('Foto von Mirko Zanni im blauen ITA-Trikot, l\\u00e4chelnd, vor den olympischen Ringen auf rotem Grund', 'Foto von Mirko Zanni, l\\u00e4chelnd, mit seiner Bronzemedaille von Tokio 2020 in der Hand, in schwarzer Nationalmannschaftsjacke und mit einem Sonnenblumenstrau\\u00df, vor rotem Hintergrund', "de")
rep('Fotografija Mirka Zannija v modri majici ITA, nasmejanega, pred olimpijskimi krogi na rde\\u010dem ozadju', 'Fotografija nasmejanega Mirka Zannija z bronasto medaljo iz Tokia 2020 v roki, v \\u010drni jakni reprezentance in s šopkom son\\u010dnic, pred rde\\u010dim ozadjem', "sl")
rep('const __BUILD_ID = "1796205016";', 'const __BUILD_ID = "1796206017";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
