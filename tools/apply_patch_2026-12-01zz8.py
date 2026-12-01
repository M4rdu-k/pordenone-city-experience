#!/usr/bin/env python3
"""Pagine atlante/artisti ecc.: includere anche lo script movimento+accessibilita (__MO_JS)."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = "<script>${__LIT_TTS}</script>"
n = s.count(a)
if n < 10: sys.exit(f"attese >=10 occorrenze, trovate {n}")
s = s.replace(a, a + "<script>${__MO_JS}</script>")
old = 'const __BUILD_ID = "1796224035";'
if s.count(old) != 1: sys.exit("build")
s = s.replace(old, 'const __BUILD_ID = "1796225036";')
SRC.write_text(s, encoding="utf8"); print("OK", n)
