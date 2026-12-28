#!/usr/bin/env python3
"""Sitemap: lastmod solo sulle pagine che cambiano ogni giorno. Titoli troppo lunghi accorciati. Rilanciabile."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker" / "worker.patched.mjs"
G = ROOT / "tools" / "gap-layer.js"

def sub(s, old, new, n=1):
    if s.count(new) >= n and s.count(old) == 0:
        return s
    assert s.count(old) == n, (old[:70], s.count(old))
    return s.replace(old, new)

GP = [('"<url>\\n<loc>" + __GP_ORIGIN + p + "</loc>\\n<lastmod>" + lastmod + "</lastmod>\\n"',
       '"<url>\\n<loc>" + __GP_ORIGIN + p + "</loc>\\n" + (p.startsWith("/it/eventi") ? "<lastmod>" + lastmod + "</lastmod>\\n" : "")')]
SM = [('<loc>${esc(u(l, p.it, p.en))}</loc>\\n<lastmod>${__SM_LASTMOD}</lastmod>\\n',
       '<loc>${esc(u(l, p.it, p.en))}</loc>\\n${p.freq === "daily" || p.it === "events" || p.it === "almanacco" ? `<lastmod>${__SM_LASTMOD}</lastmod>\\n` : ""}')]
TITOLI = [
    ("Le origini di Pordenone: dal primo insediamento allo sviluppo della città", "Le origini di Pordenone: la storia della città", 1),
    ("The origins of Pordenone: from first settlement to the growth of the city", "The origins of Pordenone: how the city grew", 1),
    ("Die Ursprünge von Pordenone: von der ersten Siedlung zur gewachsenen Stadt", "Die Ursprünge von Pordenone: wie die Stadt wuchs", 1),
    ("Umetniki iz Pordenona in njegove province: slikarji, kiparji in striparji", "Umetniki iz pokrajine Pordenone: slikarji in kiparji", 2),
]

for path, subs in ((W, [(a, b, 1) for a, b in GP + SM] + TITOLI), (G, [(a, b, 1) for a, b in GP])):
    s = original = path.read_text(encoding="utf8")
    for old, new, n in subs:
        s = sub(s, old, new, n)
    if s != original:
        if path == W:
            m = re.search(r'__BUILD_ID = "(\d+)"', s)
            s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
        path.write_text(s, encoding="utf8")
print("ok")
