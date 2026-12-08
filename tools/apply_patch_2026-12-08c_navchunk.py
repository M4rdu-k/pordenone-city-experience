#!/usr/bin/env python3
"""Il riscrittore HTML usa il nome del chunk menu da __NAV_CHUNK_NEW (prima era scritto a mano: 404 dopo il bump)."""
import pathlib, re
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
old = 'TO = "3qon-egcubcce-p13.js"'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, 'TO = __NAV_CHUNK_NEW.split("/").pop()')
# la cache edge delle pagine e' indicizzata per BUILD_ID: va cambiato per non servire HTML vecchio
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
