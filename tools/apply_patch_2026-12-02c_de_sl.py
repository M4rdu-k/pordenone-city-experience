#!/usr/bin/env python3
"""Categorie unificate: traduzioni tedesche e slovene (topics + placeCats) nel dizionario __PCE_MSG."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cat_model as M
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
PAL = M.palette()
def esc(x): return "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in x)
def pairs(ids, lang): return ", ".join('\\"%s\\": \\"%s\\"' % (k, esc(PAL[k]["l"][lang])) for k in ids)
for lang, old_first in (("de", "Ausstellungen"), ("sl", "Razstave")):
    pat = re.compile(r'\\"topics\\": \{\\"exhibitions\\": \\"' + old_first + r'\\"[^}]*\}')
    if len(pat.findall(s)) != 1: sys.exit("topics " + lang)
    s = pat.sub(lambda m: '\\"topics\\": {' + pairs(M.EV_TOPICS, lang) + "}", s)
pcs = [m for m in re.finditer(r'\\"placeCats\\": \{', s)]
if len(pcs) != 2: sys.exit("placeCats %d" % len(pcs))
# in ordine: de poi sl
out, last = [], 0
for m, lang in zip(pcs, ("de", "sl")):
    out.append(s[last:m.end()]); out.append(pairs(M.PL_IDS, lang) + ", "); last = m.end()
out.append(s[last:]); s = "".join(out)
old = 'const __BUILD_ID = "1796229040";'
if s.count(old) != 1: sys.exit("build")
s = s.replace(old, 'const __BUILD_ID = "1796230041";')
SRC.write_text(s, encoding="utf8"); print("OK")
