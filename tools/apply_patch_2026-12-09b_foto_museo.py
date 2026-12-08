#!/usr/bin/env python3
"""Museo di Storia Naturale: foto storta del mammut sostituita con la facciata di Palazzo Amalteo
(Commons, Geobia, CC BY-SA 4.0; metadati verificati il 2026-12-09). Rilanciabile."""
import json, pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = original = W.read_text(encoding="utf8")
N = "4384PordenoneMuseoStoriaNaturale.JPG"
T960, FULL = f"/img/wc/thumb/a/ad/{N}/960px-{N}", f"/img/wc/a/ad/{N}"
PAGE, LIC = "https://commons.wikimedia.org/wiki/File:" + N, "https://creativecommons.org/licenses/by-sa/4.0"
ALT = {"it": "La facciata di Palazzo Amalteo, sede del Museo Civico di Storia Naturale",
       "en": "The façade of Palazzo Amalteo, home of the Civic Museum of Natural History",
       "de": "Die Fassade des Palazzo Amalteo, Sitz des Städtischen Naturkundemuseums",
       "sl": "Pročelje palače Amalteo, sedeža Mestnega naravoslovnega muzeja"}
dec = json.JSONDecoder()

def edit(key, marker, change):
    """riscrive ogni oggetto JSON "key": {...} che contiene marker"""
    global s
    pos = 0
    while (i := s.find(f'"{key}": {{', pos)) >= 0:
        a = s.index("{", i)
        try:
            obj, end = dec.raw_decode(s, a)
        except ValueError:
            pos = a; continue
        if marker in obj:
            change(obj)
            new = json.dumps(obj)
            s = s[:a] + new + s[end:]
            end = a + len(new)
        pos = end

def registry(o):
    o.update(title="Pordenone - Palazzo Amalteo, Museo di Storia Naturale", width=1280, height=960, ratio=1.3333,
             srcset={"960": T960, "1280": FULL}, license="CC BY-SA 4.0", licenseUrl=LIC, artist="Geobia", page=PAGE, desc=ALT["it"])

def gallery(o):
    o["alt"] = ALT
    o["p"] = {"s": {"960": T960, "1280": FULL}, "w": 1280, "h": 960, "l": "CC BY-SA 4.0", "lu": LIC, "a": "Geobia", "pg": PAGE}

edit("storia-naturale", "srcset", registry)
edit("famiglie", "p", gallery)
assert "Museo_Civico_di_Storia_Naturale.JPG" not in s, "restano riferimenti alla vecchia foto"
if s != original:
    b = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(b.group(0), '__BUILD_ID = "%d"' % (int(b.group(1)) + 1), 1)
    W.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "byte")
