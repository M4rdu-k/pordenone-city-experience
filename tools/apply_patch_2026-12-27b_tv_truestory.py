#!/usr/bin/env python3
"""TV12, Telequattro e TrueStory nella pagina Media locali: reincorpora tools/media-page.js nel Worker e aggiorna llms.txt. Rilanciabile."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = original = SRC.read_text(encoding="utf8")
START, END = '// ==== Pagina "Media locali" (MNC Software Development) ====', "// ==== fine Media locali ===="
assert s.count(START) == 1 and s.count(END) == 1
s = s[:s.index(START)] + (ROOT / "tools" / "media-page.js").read_text(encoding="utf8").strip() + s[s.index(END) + len(END):]
OLD, NEW = "radio e televisioni locali Il13 e Telefriuli", "radio (anche TrueStory) e televisioni Il13, Telefriuli, TV12 e Telequattro"
if NEW not in s:
    assert s.count(OLD) == 1, s.count(OLD)
    s = s.replace(OLD, NEW)
if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "caratteri")
