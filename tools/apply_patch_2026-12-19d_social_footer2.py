#!/usr/bin/env python3
"""Social nel piede: vale anche per il piede delle pagine principali (nav con note legali). Sostituisce il blocco di tools/social-footer.js nel worker. Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; SRC = (ROOT / "tools/social-footer.js").read_text(encoding="utf8").strip() + "\n"
s = W.read_text(encoding="utf8")
a = s.index("// ==== Social: Instagram"); b = s.index("// ==== fine Social ====") + len("// ==== fine Social ====\n")
if s[a:b] != SRC:
    s = s[:a] + SRC + s[b:]
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    print("build", int(m.group(1)) + 1)
W.write_text(s, encoding="utf8"); print("ok")
