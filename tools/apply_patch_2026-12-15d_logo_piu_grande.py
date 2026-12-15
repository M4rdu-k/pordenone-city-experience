#!/usr/bin/env python3
"""Logo di testata piu' visibile: 56/64px -> 64px (375-429), 72px (>=430), 88px (>=640); testata alta 5.5rem/6.5rem."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
SEL = 'a.group>img[src^="/letterati/logo-stemma.webp"]'
rep('@media (min-width:375px){%s{width:3.5rem;height:3.5rem;flex:none}}@media (min-width:640px){%s{width:4rem;height:4rem}}' % (SEL, SEL),
    '@media (min-width:375px){%s{width:4rem;height:4rem;flex:none}header.sticky>.container-page.h-20{height:5rem}}'
    '@media (min-width:430px){%s{width:4.5rem;height:4.5rem}header.sticky>.container-page.h-20{height:5.5rem}}'
    '@media (min-width:640px){%s{width:5.5rem;height:5.5rem}header.sticky>.container-page.h-20{height:6.5rem}}' % (SEL, SEL, SEL))
m = re.search(r'__BUILD_ID = "(\d+)"', s)
rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1))
SRC.write_text(s, encoding="utf8"); print("ok")
