#!/usr/bin/env python3
"""Soroptimist: presidente in carica 2026-2027 = Lucia Taormina."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = s.index("const __ECO = ") + len("const __ECO = "); b = s.index(";\nconst __ECO_CSS", a)
E = json.loads(s[a:b])
P = {"it": "Presidente", "en": "President", "de": "Präsidentin", "sl": "Predsednica"}
n = 0
for l, d in E.items():
    for sec in d["secs"]:
        if sec["id"] != "club": continue
        for it in sec["items"]:
            if it["n"] == "Soroptimist Club Pordenone":
                it["r"] = f"{P[l]}: Lucia Taormina · 2026–2027"; n += 1
assert n == 4, n
s = s[:a] + json.dumps(E, ensure_ascii=True) + s[b:]
old = 'const __BUILD_ID = "1796199010";'; assert s.count(old) == 1
s = s.replace(old, 'const __BUILD_ID = "1796200011";')
SRC.write_text(s, encoding="utf8"); print("OK")
