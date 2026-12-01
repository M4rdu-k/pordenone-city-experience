#!/usr/bin/env python3
"""Pagina Mappa: sezione «Popolazione di Pordenone» (dati forniti dall'utente)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
lit = json.dumps((ROOT / "tools" / "pop-client.js").read_text(encoding="utf8"), ensure_ascii=True)
rep('// ==== fine mappa 3D ====\n', '// ==== fine mappa 3D ====\n\n// ==== Popolazione di Pordenone (MNC Software Development) ====\nconst __POP_JS = ' + lit + ';\n// ==== fine popolazione ====\n', "def")
rep('<script>" + __C3D_JS + "</script>', '<script>" + __C3D_JS + "</script><script>" + __POP_JS + "</script>', "inject")
rep('const __BUILD_ID = "1796218029";', 'const __BUILD_ID = "1796219030";', "build")
SRC.write_text(s, encoding="utf8"); print("OK")
