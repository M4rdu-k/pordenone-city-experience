#!/usr/bin/env python3
"""Scienza: foto al posto del segnaposto per Riccardo Brunetta."""
import base64, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
b = base64.b64encode((ROOT / "assets/site/sci-brunetta.webp").read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"sci-brunetta": "%s", ' % b, "img")
rep('{ g: "gio", n: "Riccardo Brunetta",', '{ g: "gio", img: "sci-brunetta", n: "Riccardo Brunetta",', "entry")
rep('const __BUILD_ID = "1796191002";', 'const __BUILD_ID = "1796192003";', "build id")
SRC.write_text(s, encoding="utf8"); print("OK")
