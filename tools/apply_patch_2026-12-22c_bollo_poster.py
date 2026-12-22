#!/usr/bin/env python3
"""Reincorpora nel worker gli SVG dei poster con il bollo PCE (prima: tools/ritocca_logo.py). Rilanciabile."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; s = W.read_text(encoding="utf8")
svgs = {p.stem: p.read_text(encoding="utf8") for p in sorted((ROOT / "assets/site/download").glob("*.svg"))}
s, n = re.subn(r"^const __DL_SVG = .*;$", lambda m: "const __DL_SVG = " + json.dumps(svgs, ensure_ascii=False) + ";", s, flags=re.M); assert n == 1
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
