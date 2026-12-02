#!/usr/bin/env python3
"""Famiglia Benedetti: link alla Storia di Pordenone di Andrea Benedetti (PDF, Internet Archive)."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    if s.count(old) != 1: sys.exit(f"ANCORA NON UNIVOCA ({s.count(old)}): {label}")
    s = s.replace(old, new)
rep('sources: [b.z.manticaPalazzo, { name: "Universit\\xE0 di Siena \\u2014 Il fondo Montereale Mantica", url: "https://usiena-air.unisi.it/handle/11365/1075442" }] }];',
    'sources: [b.z.manticaPalazzo, { name: "Universit\\xE0 di Siena \\u2014 Il fondo Montereale Mantica", url: "https://usiena-air.unisi.it/handle/11365/1075442" }, { name: "Storia di Pordenone di Andrea Benedetti (PDF)", url: "https://archive.org/details/261455/page/n5/mode/1up" }] }];', "benedetti")
rep('__BUILD_ID = "1796259070"', '__BUILD_ID = "1796260071"', "build")
SRC.write_text(s, encoding="utf8")
