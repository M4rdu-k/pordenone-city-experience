#!/usr/bin/env python3
"""Cache-busting: foto della pagina Artisti (?v=11) e nuovo BUILD_ID."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
for a, b in [('<img src="/letterati/${p.img}.webp?v=10"', '<img src="/letterati/${p.img}.webp?v=11"'), ('const __BUILD_ID = "1796219030";', 'const __BUILD_ID = "1796220031";')]:
    if s.count(a) == 1: s = s.replace(a, b)
SRC.write_text(s, encoding="utf8"); print("OK")
