#!/usr/bin/env python3
"""Icone oro minimal accanto ai link Instagram e YouTube del piede (server e script client). Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf8")
if "hover:text-gold\" style=\"display:inline-flex" in s or "hover:text-gold\" style=\"display" in s:
    print("gia' applicata"); raise SystemExit
src = (ROOT / "tools/social-footer.js").read_text(encoding="utf8").strip()
js = (ROOT / "tools/social-client.js").read_text(encoding="utf8")
a = s.index("// ==== Social: Instagram"); b = s.index("// ==== fine Social ====")
s = s[:a] + src.replace("// ==== fine Social ====", "").rstrip() + "\n" + s[b:]
s, n = re.subn(r"const __SOC_JS = .*;\n", lambda m: "const __SOC_JS = " + json.dumps(js) + ";\n", s, count=1)
assert n == 1
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
