#!/usr/bin/env python3
"""Muoversi > Autobus: linee ATVO 14 e 15 per Pordenone (numeri, colori del sito ATVO, fermate dagli orari PDF ufficiali)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
js = (ROOT / "tools/bus-lines-client.js").read_text(encoding="utf8")
a = s.index("const __BUSLINES_JS = "); b = s.index("\nconst __WEBCAM_JS = ")
s = s[:a] + "const __BUSLINES_JS = " + json.dumps(js) + ";" + s[b:]
assert s.count('__BUILD_ID = "1796266077"') == 1
s = s.replace('__BUILD_ID = "1796266077"', '__BUILD_ID = "1796267078"')
SRC.write_text(s, encoding="utf8"); print("ok")
