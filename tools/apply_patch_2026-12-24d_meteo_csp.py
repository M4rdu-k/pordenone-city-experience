#!/usr/bin/env python3
"""Riquadro meteo, aria e webcam (Mappa ed Eventi): via `new Function`, vietato dalla CSP senza 'unsafe-eval'. Idempotente."""
import json, pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
found = re.findall(r"^const __METEO_JS = (.*);$", s, flags=re.M)
assert len(found) == 1, len(found)
js = json.loads(found[0])
RUN = "try { (new Function(W))(); } catch (e) {}"
changed = RUN in js
if changed:
    at = js.index("  var W = ") + len("  var W = ")
    body, end = json.JSONDecoder().raw_decode(js, at)
    assert js[end:].startswith(", n = 0;")
    js = js[:at] + "function () {" + body + "}" + js[end:]
    assert js.count(RUN) == 1
    js = js.replace(RUN, 'try { W(); } catch (e) { console.error("pce-meteo", e); }')
    s = s.replace("const __METEO_JS = " + found[0] + ";", "const __METEO_JS = " + json.dumps(js) + ";")
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
assert "new Function" not in js
print("ok", changed)
