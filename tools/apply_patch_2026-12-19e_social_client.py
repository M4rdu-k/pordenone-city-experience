#!/usr/bin/env python3
"""Social nel piede: lo script /pce-social.js rimette il blocco dove React ridisegna il piede (home). Idempotente."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s = W.read_text(encoding="utf8")
if "const __SOC_JS = " in s:
    print("gia' applicata"); raise SystemExit
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b, 1)
js = (ROOT / "tools/social-client.js").read_text(encoding="utf8")
rep("// ==== fine Social ====\n", "// ==== fine Social ====\nconst __SOC_JS = " + json.dumps(js) + ";\n")
rep('  if (!lang || at < 0 || html.includes("data-social")) return html;',
    '  if (!lang) return html;\n  if (!html.includes("pce-social.js")) html = html.replace("</body>", \'<script defer src="/pce-social.js"></script></body>\');\n  if (at < 0 || html.includes("data-social")) return html;')
rep('  if (read && path === "/pce-gap.js")',
    '  if (read && path === "/pce-social.js") return plain(__SOC_JS, "text/javascript");\n  if (read && path === "/pce-gap.js")')
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
