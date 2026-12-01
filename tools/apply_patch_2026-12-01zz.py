#!/usr/bin/env python3
"""Pagina Artisti: Mirko Basaldella con foto fornita dall'utente."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-basaldella"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
alt = {"it": "Ritratto di Mirko Basaldella, in bianco e nero, con capelli ondulati e maglia chiara, davanti al verde di un giardino",
  "en": "Black-and-white portrait of Mirko Basaldella, with wavy hair and a light knit top, in front of garden greenery",
  "de": "Schwarz-Weiß-Porträt von Mirko Basaldella, mit welligem Haar und hellem Strickoberteil, vor dem Grün eines Gartens",
  "sl": "Črno-beli portret Mirka Basaldelle, z valovitimi lasmi in svetlo pleteno majico, pred zelenjem vrta"}
rep('{ g: 2, name: "Mirko Basaldella", years: "1910\u20131969",', '{ g: 2, name: "Mirko Basaldella", img: "%s", alt: %s, years: "1910\u20131969",' % (img, json.dumps(alt, ensure_ascii=True)), "basaldella")
rep('const __BUILD_ID = "1796217028";', 'const __BUILD_ID = "1796218029";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
