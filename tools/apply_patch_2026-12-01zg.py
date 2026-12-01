#!/usr/bin/env python3
"""Club service: Inner Wheel e Soroptimist (presidenti, sedi), sede Rotary."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
a = s.index("const __ECO = ") + len("const __ECO = "); b = s.index(";\nconst __ECO_CSS", a)
E = json.loads(s[a:b])
P = {"it": "Presidente", "en": "President", "de": "Präsidentin", "sl": "Predsednica"}
IW = {"it": "dal luglio 2026", "en": "since July 2026", "de": "seit Juli 2026", "sl": "od julija 2026"}
SO = {"it": "dal gennaio 2025", "en": "since January 2025", "de": "seit Januar 2025", "sl": "od januarja 2025"}
VB = "Villa Baschiera Tallon, via Oberdan 19"
n = 0
for l, d in E.items():
    for sec in d["secs"]:
        if sec["id"] != "club": continue
        for it in sec["items"]:
            if it["n"] == "Inner Wheel Club di Pordenone": it["r"] = f"{P[l]}: Anna Donada · {IW[l]}"; it["a"] = "Via Damiani 12"; n += 1
            elif it["n"] == "Soroptimist Club Pordenone": it["r"] = f"{P[l]}: Stefania Garofalo · {SO[l]}"; it["a"] = VB; n += 1
            elif it["n"] == "Rotary Club Pordenone": it["a"] = VB; n += 1
    d["links"] += [{"t": "Inner Wheel Italia — Club di Pordenone", "u": "https://www.innerwheel.it/club/iwc0060"},
                   {"t": "A.I.L. Pordenone — incontro con il club Inner Wheel", "u": "https://www.ailpordenone.com/club-inner-wheel-2026/"},
                   {"t": "PordenoneOggi — Soroptimist club Pordenone, anno sociale 2026", "u": "https://pordenoneoggi.it/pordenone/il-2026-del-soroptimist-club-pordenone-dalla-scuola-al-cro-avviato-anno-sociale/"}]
assert n == 12, n
s = s[:a] + json.dumps(E, ensure_ascii=True) + s[b:]
old = 'const __BUILD_ID = "1796198009";'; assert s.count(old) == 1
s = s.replace(old, 'const __BUILD_ID = "1796199010";')
SRC.write_text(s, encoding="utf8"); print("OK")
