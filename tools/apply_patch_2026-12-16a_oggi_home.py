#!/usr/bin/env python3
"""Home: fascia 'Oggi a Pordenone' sopra la piega (meteo Open-Meteo con temperatura + eventi in corso da /api/eventi).
Sorgente del client: tools/oggi-client.js. Eseguire dalla radice: python3 tools/apply_patch_2026-12-16a_oggi_home.py"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf-8")
js = (ROOT / "tools/oggi-client.js").read_text(encoding="utf-8")

def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new)

s = re.sub(r"const __OGGI_JS = .*\n", "", s)  # idempotente: rigenera la costante
rep('const __REV_CSS =', 'const __OGGI_JS = %s;\nconst __REV_CSS =' % json.dumps(js), "const")
if "__REV_JS2 + __OGGI_JS" not in s:
    rep('+ __REV_JS + __REV_JS2 + "</script>"', '+ __REV_JS + __REV_JS2 + __OGGI_JS + "</script>"', "wire")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf-8")
print("ok build", int(m.group(1)) + 1)
