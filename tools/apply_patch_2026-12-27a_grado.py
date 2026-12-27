#!/usr/bin/env python3
"""Toglie il marchio "Io sono Friuli Venezia Giulia" e mette una foto CC della laguna di Grado. Idempotente."""
import re, pathlib
W = pathlib.Path(__file__).resolve().parent.parent / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf8")
if "Aerial_image_of_Grado" in s:
    print("gia' applicata"); raise SystemExit
BASE = "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fb/Aerial_image_of_Grado_%28view_from_the_west%29.jpg"
IMG = BASE + "/960px-Aerial_image_of_Grado_%28view_from_the_west%29.jpg"
SET = f'{IMG} 960w, {BASE}/1920px-Aerial_image_of_Grado_%28view_from_the_west%29.jpg 1920w'
A = 'target="_blank" rel="noopener noreferrer" style="color:inherit;text-decoration:underline"'
CREDIT = ('<span lang="it">Grado</span> · Carsten Steger · '
          f'<a href="https://creativecommons.org/licenses/by-sa/4.0/" {A}>CC BY-SA 4.0</a> · '
          f'<a href="https://commons.wikimedia.org/wiki/File:Aerial_image_of_Grado_%28view_from_the_west%29.jpg" {A}>Wikimedia Commons</a>')
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a))
    s = s.replace(a, b)
rep('<img src="/letterati/fvg-io-sono.webp" width="720" height="406" alt="${E(T.ioAlt)}" loading="eager"/><figcaption>${E(T.tuN)}</figcaption>',
    f'<img src="{IMG}" srcset="{SET}" sizes="(max-width: 700px) 100vw, 50vw" width="960" height="622" alt="Veduta aerea di Grado" loading="eager" decoding="async"/><figcaption>{CREDIT}</figcaption>')
rep('"/letterati/fvg-io-sono.webp", 720, 406, T.ioAlt,', f'"{IMG}", 960, 622, "Grado",')
s, n = re.subn(r'"fvg-io-sono": "[A-Za-z0-9+/=]+", ', "", s)
assert n == 1, n
s, n = re.subn(r'ioAlt: "[^"]*",\s*', "", s)
assert n == 4, n
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
