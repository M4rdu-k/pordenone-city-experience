#!/usr/bin/env python3
"""Pagina Musei e mostre: pulsante Instagram di Pordenone Musei accanto al sito ufficiale. Rilanciabile."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = W.read_text(encoding="utf8")
OLD = '${E(T.official)}<span class="sr-only"> (${T.ext})</span></a></div>'
NEW = OLD[:-len("</div>")] + '<a class="mm-btn" href="https://www.instagram.com/pordenonemusei/" target="_blank" rel="noopener noreferrer">Instagram Pordenone Musei<span class="sr-only"> (${T.ext})</span></a></div>'
if NEW not in s:
    assert s.count(OLD) == 1, s.count(OLD)
    s = s.replace(OLD, NEW)
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    W.write_text(s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1), encoding="utf8")
print("ok")
