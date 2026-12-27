#!/usr/bin/env python3
"""Diario FVG tra le testate di Media locali, con logo in /letterati/. Rilanciabile."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker" / "worker.patched.mjs"
s = original = W.read_text(encoding="utf8")
KEY = "news-diario-fvg"
if '"%s": "' % KEY not in s:
    b64 = (ROOT / "tools" / "diariofvg-logo.b64").read_text().strip()
    anchor = '"news-messaggero-veneto": "'
    assert s.count(anchor) == 1
    s = s.replace(anchor, '"%s": "%s", %s' % (KEY, b64, anchor))
START, END = '// ==== Pagina "Media locali" (MNC Software Development) ====', "// ==== fine Media locali ===="
assert s.count(START) == 1 and s.count(END) == 1
s = s[:s.index(START)] + (ROOT / "tools" / "media-page.js").read_text(encoding="utf8").strip() + s[s.index(END) + len(END):]
if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    W.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "caratteri")
