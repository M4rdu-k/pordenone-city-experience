#!/usr/bin/env python3
"""Tema chiaro dichiarato: i browser non applicano piu' lo scurimento automatico (le sezioni crema #F4F1EA diventavano marrone-verde).
Palette del sito: blu notte, avorio, crema, bianco, oro, giallo, beige chiaro. Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
if "/*pce-light*/" in s:
    print("gia' applicato"); raise SystemExit
vp = '<meta name="viewport" content="width=device-width, initial-scale=1"/>'
n = s.count(vp); assert n >= 10, n
s = s.replace(vp, vp + '<meta name="color-scheme" content="light"/><meta name="supported-color-schemes" content="light"/>')
old = "const __REV_HEAD = '<link rel=\"manifest\""
assert s.count(old) == 1
s = s.replace(old, "const __REV_HEAD = '<meta name=\"color-scheme\" content=\"light\"/><link rel=\"manifest\"")
css = "/*pce-light*/:root{color-scheme:light}"
i = s.index("const __REV_CSS = "); j = s.index("\n", i)
cur = json.loads(s[i + len("const __REV_CSS = "):j].rstrip().rstrip(";"))
s = s[:i] + "const __REV_CSS = %s;" % json.dumps(cur + css) + s[j:]
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8"); print("ok", n, "template; build", int(m.group(1)) + 1)
