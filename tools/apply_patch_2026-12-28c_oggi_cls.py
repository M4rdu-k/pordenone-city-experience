#!/usr/bin/env python3
"""Home: le due liste del riquadro Oggi hanno spazio riservato, cosi' non spingono il contenuto quando arrivano i dati (CLS). Rilanciabile."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
C = ROOT / "tools" / "oggi-client.js"
s = C.read_text(encoding="utf8")
SUB = [
    ('var ul = el("ul"); ul.setAttribute("aria-label", L.now); b.appendChild(ul);',
     'var ul = el("ul"); ul.setAttribute("aria-label", L.now); var bx = el("div", "pce-oggi__now"); bx.appendChild(ul); b.appendChild(bx);'),
    ('b.insertBefore(st2, ul);', 'bx.insertBefore(st2, ul);'),
    ('b.insertBefore(el("p", "pce-oggi__msg", L.none), ul);', 'bx.insertBefore(el("p", "pce-oggi__msg", L.none), ul);'),
    ('rg.appendChild(st3); rg.appendChild(ul2);', 'var bx2 = el("div", "pce-oggi__next"); bx2.appendChild(st3); bx2.appendChild(ul2); rg.appendChild(bx2);'),
    ('rg.insertBefore(el("p", "pce-oggi__msg", L.regNone), ul2);', 'bx2.insertBefore(el("p", "pce-oggi__msg", L.regNone), ul2);'),
    ('".pce-oggi__msg{margin:0;',
     '".pce-oggi__now{min-height:18rem}.pce-oggi__next{min-height:19rem}@media(min-width:900px){.pce-oggi__now{min-height:11rem}.pce-oggi__next{min-height:11rem}}" +\n    ".pce-oggi__msg{margin:0;'),
]
if "pce-oggi__now" not in s:
    for old, new in SUB:
        assert s.count(old) == 1, (old, s.count(old))
        s = s.replace(old, new)
    C.write_text(s, encoding="utf8")
    subprocess.run([sys.executable, str(ROOT / "tools/apply_patch_2026-12-16a_oggi_home.py")], check=True)
print("ok")
