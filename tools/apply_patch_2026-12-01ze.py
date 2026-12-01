#!/usr/bin/env python3
"""Club service: presidenti 2026/2027 forniti dall'editore."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = s.index("const __ECO = ") + len("const __ECO = "); b = s.index(";\nconst __ECO_CSS", a)
E = json.loads(s[a:b])
def R(l, m, f, term):
    P = {"it": "Presidente", "en": "President", "de": "Präsidentin" if f else "Präsident", "sl": "Predsednica" if f else "Predsednik"}[l]
    return f"{P}: {m} · {term[l]}"
TA = {"it": "annata 2026–2027", "en": "2026–2027 term", "de": "Amtsjahr 2026–2027", "sl": "mandat 2026–2027"}
TB = {"it": "biennio 2025–2027", "en": "2025–2027 term", "de": "Amtszeit 2025–2027", "sl": "mandat 2025–2027"}
P = {"Rotary Club Pordenone": ("Mario Fadalti", False, TA), "Lions Club Pordenone Naonis": ("Mariagrazia Formentini", True, TA),
     "Lions Club Pordenone Host": ("Tullio Frau", False, TA), "FIDAPA BPW Italy, sezione di Pordenone": ("Sonja Pin", True, TB)}
n = 0
for l, d in E.items():
    for sec in d["secs"]:
        if sec["id"] != "club": continue
        for it in sec["items"]:
            if it["n"] in P:
                m, f, t = P[it["n"]]; it["r"] = R(l, m, f, t); n += 1
assert n == 16, n
s = s[:a] + json.dumps(E, ensure_ascii=True) + s[b:]
old = 'const __BUILD_ID = "1796196007";'
assert s.count(old) == 1
s = s.replace(old, 'const __BUILD_ID = "1796197008";')
SRC.write_text(s, encoding="utf8"); print("OK")
