#!/usr/bin/env python3
"""Mappa 3D CesiumJS compatibile con la CSP senza 'unsafe-eval': riincorpora tools/c3d-client.js nel Worker tenendo dati, versione e SRI attuali. Idempotente."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
found = re.findall(r"^const __C3D_JS = (.*);$", s, flags=re.M)
assert len(found) == 1, len(found)
cur = json.loads(found[0])
def one(rx):
    m = re.findall(rx, cur, flags=re.M)
    assert len(m) == 1, (rx, len(m)); return m[0]
js = (ROOT / "tools" / "c3d-client.js").read_text(encoding="utf8")
js = js.replace("var D = __C3D_DATA__;", "var D = " + one(r"^  var D = (.*);$") + ";")
for k, rx in (("__CESIUM_VER__", r'var VER = "([^"]+)"'), ("__CESIUM_JS_SRI__", r'SRI_JS = "([^"]+)"'), ("__CESIUM_CSS_SRI__", r'SRI_CSS = "([^"]+)"')):
    js = js.replace('"%s"' % k, '"%s"' % one(rx))
# il commento iniziale cita i segnaposto: si tiene quello gia' pubblicato
js = cur[:cur.index("(function () {")] + js[js.index("(function () {"):]
assert "__CESIUM_" not in js and "__C3D_DATA__" not in js
orig = s
if js != cur:
    s = s.replace("const __C3D_JS = " + found[0] + ";", "const __C3D_JS = " + json.dumps(js) + ";")
# i worker di Cesium (terreno, edifici) sono moduli su jsDelivr: si autorizza solo la loro cartella, a versione fissata
WS = "worker-src 'self' blob: https://cdn.jsdelivr.net/npm/cesium@" + one(r'var VER = "([^"]+)"') + "/Build/Cesium/Workers/;"
if WS not in s:
    assert s.count("worker-src 'self' blob:;") == 1
    s = s.replace("worker-src 'self' blob:;", WS)
if s != orig:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", s != orig)
