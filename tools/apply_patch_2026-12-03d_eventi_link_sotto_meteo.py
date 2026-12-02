#!/usr/bin/env python3
"""Pagina Eventi: il link "Eventi in Regione" va sotto il meteo e prima del riquadro di ricerca eventi."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
new_js = json.dumps((ROOT / "tools" / "fvg-link-client.js").read_text(encoding="utf8"))
m = re.search(r'const __FVGLINK_JS = ("(?:[^"\\]|\\.)*");\n', s)
assert m, "costante __FVGLINK_JS non trovata"
s = s[:m.start(1)] + new_js + s[m.end(1):]
b = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok", b.group(1), "->", int(b.group(1)) + 1)
