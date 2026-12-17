#!/usr/bin/env python3
"""Download video: la griglia dei video vince su .dl-grid (specificita') e le parole lunghe vanno a capo. Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = ".dl-vgrid{grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr))}"
NEW = ".dl-vid .dl-vgrid{grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr))}.dl-vid li{min-width:0}.dl-vid h3,.dl-vid p,.dl-vid .dl-get{overflow-wrap:anywhere}"
for f in ("tools/download-page.js", "worker/worker.patched.mjs"):
    p = ROOT / f; s = p.read_text(encoding="utf8")
    if ".dl-vid .dl-vgrid" in s: continue
    assert s.count(OLD) == 1, f
    s = s.replace(OLD, NEW, 1)
    if f.endswith(".mjs"):
        m = re.search(r'__BUILD_ID = "(\d+)"', s); s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    p.write_text(s, encoding="utf8"); print("ok", f)
