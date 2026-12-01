#!/usr/bin/env python3
"""Ado Furlan: foto ritagliata in verticale (giovane e busto entrambi visibili) con nuova chiave cache."""
import base64, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b64 = base64.b64encode((ROOT / "assets/site/artists-furlan2.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"artists-furlan2": "%s", ' % b64, "img")
rep('{ g: 2, name: "Ado Furlan", img: "artists-furlan",', '{ g: 2, name: "Ado Furlan", img: "artists-furlan2",', "card")
rep('"src": "/letterati/artists-furlan.webp?v=10", "pos": "50% 30%"', '"src": "/letterati/artists-furlan2.webp?v=10", "pos": "50% 35%"', "volti")
rep('const __BUILD_ID = "1796221032";', 'const __BUILD_ID = "1796222033";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
