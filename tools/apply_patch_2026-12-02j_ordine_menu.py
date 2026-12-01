#!/usr/bin/env python3
"""Menu: ordine Eventi (01), Origini (02), Scopri (03), poi le altre voci."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n):
    global s
    if s.count(old) != n: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}/{n}): {label}")
    s = s.replace(old, new)
rep('["discover", "origini-della-citta", "map", "events",', '["events", "origini-della-citta", "discover", "map",', "slug spaziati", 2)
rep('["discover","origini-della-citta","map","events",', '["events","origini-della-citta","discover","map",', "slug compatti", 1)
a = s.index("const __ATL_NAV = ") + len("const __ATL_NAV = "); b = s.index(";\n", a)
nav = json.loads(s[a:b])
for loc, lst in nav.items():
    lst.sort(key=lambda x: (0 if x["href"].split("/", 2)[2] in ("events",) else 1 if x["href"].split("/", 2)[2] in ("origini-della-citta", "city-origins") else 2 if x["href"].split("/", 2)[2] in ("discover",) else 3))
    for i, x in enumerate(lst, 1): x["n"] = "%02d" % i
    print(loc, [x["t"] for x in lst][:5])
s = s[:a] + json.dumps(nav, ensure_ascii=True) + s[b:]
rep('const __BUILD_ID = "1796240051"', 'const __BUILD_ID = "1796241052"', "build", 1)
SRC.write_text(s, encoding="utf8"); print("ok")
