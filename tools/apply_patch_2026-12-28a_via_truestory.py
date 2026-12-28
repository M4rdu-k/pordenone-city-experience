#!/usr/bin/env python3
"""Toglie TrueStory da Media locali e llms.txt. Rilanciabile."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker" / "worker.patched.mjs"
s = original = W.read_text(encoding="utf8")
START, END = '// ==== Pagina "Media locali" (MNC Software Development) ====', "// ==== fine Media locali ===="
assert s.count(START) == 1 and s.count(END) == 1
s = s[:s.index(START)] + (ROOT / "tools" / "media-page.js").read_text(encoding="utf8").strip() + s[s.index(END) + len(END):]
s = s.replace("radio (anche TrueStory) e televisioni", "radio e televisioni")
# frase nella scheda radio (pagina Radio), 4 lingue
s = re.sub(r" (?:Tra i progetti giovanili, |Among its youth projects is |Zu den Jugendprojekten geh(?:ö|\\u00f6)rt |Med mladinskimi projekti je )Truestory,[^\"]*?Pordenone\.", "", s)
assert not re.search("truestory", s, re.I)
if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    W.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "caratteri")
