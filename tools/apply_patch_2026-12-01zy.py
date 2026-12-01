#!/usr/bin/env python3
"""Pagina Artisti: Loris Cordenos con foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-cordenos"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
alt = {"it": "Ritratto di Loris Cordenos, di profilo, con capelli grigi e camicia a righe azzurre su fondo chiaro",
  "en": "Portrait of Loris Cordenos, in profile, with grey hair and a blue-striped shirt against a light background",
  "de": "Porträt von Loris Cordenos im Profil, mit grauem Haar und blau gestreiftem Hemd vor hellem Hintergrund",
  "sl": "Portret Lorisa Cordenosa v profilu, s sivimi lasmi in modro progasto srajco pred svetlim ozadjem"}
rep('{ g: 2, name: "Loris Cordenos", years: "",', '{ g: 2, name: "Loris Cordenos", img: "%s", alt: %s, years: "",' % (img, json.dumps(alt, ensure_ascii=True)), "cordenos")
rep('const __BUILD_ID = "1796216027";', 'const __BUILD_ID = "1796217028";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
