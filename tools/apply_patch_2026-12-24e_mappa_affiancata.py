#!/usr/bin/env python3
"""Mappa: da 1024px la prima mappa sta accanto a webcam e qualita' dell'aria, coi filtri compatti sopra. Solo CSS, ordine del DOM invariato. Idempotente."""
import json, pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
M = "main:has(#map-q)"
# riquadro e mappa condividono la stessa riga: il riquadro occupa i 380px a sinistra, la mappa il resto
CSS = ("/*pce-mappa-affiancata*/@media(min-width:1024px){"
    + M + "{display:grid;grid-template-columns:minmax(0,1fr);align-content:start}"
    + M + ">#pce-meteo-wrap{grid-area:2/1;z-index:1;pointer-events:none;padding-top:2.5rem!important;padding-bottom:2.5rem}"
    + M + " #pce-meteo{width:380px;pointer-events:auto}"
    + M + ">.container-page:has(#map-q){grid-area:2/1;padding-top:2.5rem}"
    + M + ">.container-page>.grid:has(#map-q){grid-template-columns:minmax(0,1fr);margin-left:404px}"
    + M + " aside:has(#map-q){display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem 1.5rem}"
    + M + " aside:has(#map-q)>*{margin:0;min-width:0}"
    + M + " aside:has(#map-q)>:last-child{grid-column:1/-1}"
    + M + " aside:has(#map-q)>:last-child>ul{grid-template-columns:repeat(auto-fill,minmax(11.5rem,1fr))}"
    + "}")
found = re.findall(r"^const __REV_CSS = (.*);$", s, flags=re.M)
assert len(found) == 1, len(found)
css = json.loads(found[0])
base = css.split("/*pce-mappa-affiancata*/")[0]
changed = css != base + CSS
if changed:
    s = s.replace("const __REV_CSS = " + found[0] + ";", "const __REV_CSS = " + json.dumps(base + CSS) + ";")
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", changed)
