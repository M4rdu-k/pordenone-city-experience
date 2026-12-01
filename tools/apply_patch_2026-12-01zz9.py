#!/usr/bin/env python3
"""Conteggi animati (Eventi/Mappa/Personaggi/Itinerari) e fix del campo data che sporge su mobile: rigenera __MO_JS."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = s.index("const __MO_JS = "); b = s.index(";\n// ==== fine movimento ====", a)
lit = json.dumps((ROOT / "tools" / "mo-client.js").read_text(encoding="utf8"), ensure_ascii=True)
s = s[:a] + "const __MO_JS = " + lit + s[b:]
old = 'const __BUILD_ID = "1796225036";'
if s.count(old) != 1: sys.exit("build")
s = s.replace(old, 'const __BUILD_ID = "1796227038";')
SRC.write_text(s, encoding="utf8"); print("OK")
