#!/usr/bin/env python3
"""Logo piu' grande: testata e pie' di pagina (44px -> 56/64px) e sigillo in home (15rem -> 22rem)."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")

def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)

rep(".pce-logo-band img{display:block;width:min(15rem,64%);height:auto}",
    '.pce-logo-band img{display:block;width:min(22rem,82%);height:auto}@media (min-width:375px){a.group>img[src^="/letterati/logo-stemma.webp"]{width:3.5rem;height:3.5rem;flex:none}}@media (min-width:640px){a.group>img[src^="/letterati/logo-stemma.webp"]{width:4rem;height:4rem}}@media (min-width:375px) and (max-width:429px){header a.group[aria-label] .font-display{font-size:17px;letter-spacing:.05em}header a.group[aria-label] .font-display+span>span[aria-hidden]{display:none!important}}')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1))
SRC.write_text(s, encoding="utf8"); print("ok")
