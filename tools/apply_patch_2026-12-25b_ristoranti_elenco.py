#!/usr/bin/env python3
"""Elenco Ristorante: aggiunge tutti i ristoranti della mappa (__POI). Idempotente."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, POI, GP = ROOT / "worker" / "worker.patched.mjs", ROOT / "tools" / "poi_data.json", ROOT / "data" / "pages.json"

def swap(t, old, new):
    assert (t.count(old), t.count(new)) in ((1, 0), (0, 1)), (old[:80], t.count(old), t.count(new))
    return t.replace(old, new)

s = orig = SRC.read_text(encoding="utf8")
s = swap(s, "h.f.filter(ok).concat(__BPE.filter((x) => x.category === a3))", 'h.f.filter(ok).concat(a3 === "ristorante" ? __POI.filter((x) => x.category === a3) : [])')
# «Senza sede geolocalizzata» solo a chi non ha davvero il punto sulla mappa
s = swap(s, 'children: a4.address }) : (0, b.jsx)("p", { className: "mt-1 text-xs text-slate-deep", children: j("directory.noMap") })',
         'children: a4.address }) : a4.lat != null ? null : (0, b.jsx)("p", { className: "mt-1 text-xs text-slate-deep", children: j("directory.noMap") })')
# OSM ha solo il civico, senza via
dcn = re.compile(r'("name": ?"DCN Taste of India",\s*"category": ?"ristorante",\s*"lat": ?[\d.]+,\s*"lon": ?[\d.]+,\s*"address": ?)"(?:15)?"')
gp = re.compile(r'("n":"DCN Taste of India","a":)"(?:15)?"')
def blank(rx, t):
    t, n = rx.subn(r'\1""', t); assert n == 1, (rx.pattern, n); return t
s = blank(gp, blank(dcn, s))
if s != orig:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
POI.write_text(blank(dcn, POI.read_text(encoding="utf8")), encoding="utf8")
GP.write_text(blank(gp, GP.read_text(encoding="utf8")), encoding="utf8")
print("ok", s != orig)
