#!/usr/bin/env python3
"""Meteo e notizie, scheda «Mangiare e dormire»: locali al posto di pasticcerie, in 4 lingue. Idempotente."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = orig = SRC.read_text(encoding="utf8")
for old, new in (
    ("Ristoranti, pasticcerie e alloggi in città.", "Ristoranti, locali e alloggi in città."),
    ("Restaurants, pastry shops and places to stay in the city.", "Restaurants, bars and places to stay in the city."),
    ("Restaurants, Konditoreien und Unterkünfte in der Stadt.", "Restaurants, Lokale und Unterkünfte in der Stadt."),
    ("Restavracije, slaščičarne in nastanitve v mestu.", "Restavracije, lokali in nastanitve v mestu."),
):
    assert s.count(old) + s.count(new) == 1, (old, s.count(old), s.count(new))
    s = s.replace(old, new)
if s != orig:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", s != orig)
