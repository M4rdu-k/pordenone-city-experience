#!/usr/bin/env python3
"""Il riscrittore HTML usa il nome del chunk menu da __NAV_CHUNK_NEW (prima era scritto a mano: 404 dopo il bump)."""
import pathlib
SRC = pathlib.Path(__file__).resolve().parent.parent / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
old = 'TO = "3qon-egcubcce-p13.js"'
assert s.count(old) == 1, s.count(old)
SRC.write_text(s.replace(old, 'TO = __NAV_CHUNK_NEW.split("/").pop()'), encoding="utf8"); print("ok")
