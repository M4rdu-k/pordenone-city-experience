#!/usr/bin/env python3
"""Pelle grafica (tools/pce-skin.css) inserita dal server in fondo a <head> su tutte le pagine con lingua.
Si può rilanciare dopo aver modificato il CSS: sostituisce quello già incorporato."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
css = (ROOT / "tools" / "pce-skin.css").read_text(encoding="utf8")
assert "</style" not in css
line = "const __PCE_SKIN = " + json.dumps(css) + ";\n"
if "const __PCE_SKIN = " in s:
    s = re.sub(r"^const __PCE_SKIN = .*\n", lambda m: line, s, count=1, flags=re.M)
else:
    js = ROOT / "tools" / "seo-fix.js"
    old = js.read_text(encoding="utf8")
    new = old.replace("  return head + body;\n", '  const skin = typeof __PCE_SKIN === "string" ? \'<style id="pce-skin">\' + __PCE_SKIN + "</style>" : "";\n  return head + skin + body;\n')
    assert new != old and s.count(old.strip()) == 1
    s = s.replace(old.strip(), line + new.strip())
    js.write_text(new, encoding="utf8")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
