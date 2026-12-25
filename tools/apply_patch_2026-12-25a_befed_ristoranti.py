#!/usr/bin/env python3
"""BEFeD: da Bar a Ristorante in mappa, elenco e scheda. Idempotente."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, POI, GP = ROOT / "worker" / "worker.patched.mjs", ROOT / "tools" / "poi_data.json", ROOT / "data" / "pages.json"

def swap(t, old, new, n):
    assert (t.count(old), t.count(new)) in ((n, 0), (0, n)), (old[:80], t.count(old), t.count(new))
    return t.replace(old, new)

s = orig = SRC.read_text(encoding="utf8")
s = swap(s, '"name":"BEFeD","category":"bar"', '"name":"BEFeD","category":"ristorante"', 2)  # __POI e __BPE
gp = ('"n":"BEFeD","a":"Viale Franco Martelli 19","c":"Bar"', '"n":"BEFeD","a":"Viale Franco Martelli 19","c":"Ristorante"')
s = swap(s, *gp, 1)
# l'elenco Ristorante legge solo il catalogo storico: aggiunge i locali di __BPE passati a ristorante
s = swap(s, ': h.f.filter(ok).sort((a4, b2) => a4.name.localeCompare(b2.name)) }; }).filter((a3) => a3.items.length);',
         ': h.f.filter(ok).concat(__BPE.filter((x) => x.category === a3)).sort((a4, b2) => a4.name.localeCompare(b2.name)) }; }).filter((a3) => a3.items.length);', 1)
if s != orig:
    # il chunk della mappa ha cache immutabile: nuovo nome, altrimenti chi torna vede la categoria vecchia
    m = re.search(r'const __CATCH_SUF = "-c(\d+)";', s)
    a, b = m[1], str(int(m[1]) + 1)
    for old, new, n in ((m[0], m[0].replace(a, b), 1), (f"-c{a}.js", f"-c{b}.js", None), (f"-c{a}\\.js$", f"-c{b}\\.js$", 1)):
        assert s.count(old) == n if n else s.count(old) > 0, old
        s = s.replace(old, new)
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
POI.write_text(swap(POI.read_text(encoding="utf8"), '"name": "BEFeD",\n  "category": "bar"', '"name": "BEFeD",\n  "category": "ristorante"', 1), encoding="utf8")
GP.write_text(swap(GP.read_text(encoding="utf8"), *gp, 1), encoding="utf8")
print("ok", s != orig)
