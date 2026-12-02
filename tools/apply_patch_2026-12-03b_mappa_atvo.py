#!/usr/bin/env python3
"""Sezione ATVO: mappa della rete ATVO sotto le linee, ingrandibile (finestra con zoom +/-, trascinamento, tastiera)."""
import base64, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"atvo-mappa-rete": "%s", ' % base64.b64encode((ROOT / "assets/site/atvo-mappa-rete.webp").read_bytes()).decode(), "img")
js = (ROOT / "tools/bus-lines-client.js").read_text(encoding="utf8")
a = s.index("const __BUSLINES_JS = "); b = s.index("\nconst __WEBCAM_JS = ")
s = s[:a] + "const __BUSLINES_JS = " + json.dumps(js) + ";" + s[b:]
rep('__BUILD_ID = "1796267078"', '__BUILD_ID = "1796268079"', "build")
SRC.write_text(s, encoding="utf8"); print("ok")
