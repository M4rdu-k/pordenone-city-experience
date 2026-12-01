#!/usr/bin/env python3
"""Pagina Artisti: Giovanni Toffolo detto Anzil con foto (immagine fornita dall'utente)."""
import base64, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
img = "artists-anzil"
b64 = base64.b64encode((ROOT / f"assets/site/{img}.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"%s": "%s", ' % (img, b64), "img")
alt = {"it": "Giovanni Toffolo detto Anzil, in fotografia in bianco e nero, mentre porta una sigaretta alla bocca con una mano guantata",
  "en": "Giovanni Toffolo, known as Anzil, in a black-and-white photograph, bringing a cigarette to his mouth with a gloved hand",
  "de": "Giovanni Toffolo, genannt Anzil, auf einer Schwarz-Weiß-Fotografie, mit einer Zigarette im Mund und behandschuhter Hand",
  "sl": "Giovanni Toffolo, imenovan Anzil, na črno-beli fotografiji, s cigareto v ustih in roko v rokavici"}
rep('{ g: 2, name: "Giovanni Toffolo, detto Anzil", years: "",', '{ g: 2, name: "Giovanni Toffolo, detto Anzil", img: "%s", alt: %s, years: "1911\u20132000",' % (img, json.dumps(alt, ensure_ascii=True)), "anzil")
rep('const __BUILD_ID = "1796215026";', 'const __BUILD_ID = "1796216027";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
