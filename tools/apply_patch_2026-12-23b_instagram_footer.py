#!/usr/bin/env python3
"""Rimette Instagram (link e icona) nel piede, prima di YouTube: piede dinamico, script client e piedi pronti (__FOOT, tools/data/footer.json). Annulla 2026-12-21b. Idempotente."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
s0 = s = W.read_text(encoding="utf8")
src = (ROOT / "tools/social-footer.js").read_text(encoding="utf8").strip()
js = (ROOT / "tools/social-client.js").read_text(encoding="utf8")
soc = json.loads(re.search(r"const __SOC = (\{.*\});", src)[1].replace("instagram:", '"instagram":').replace("youtube:", '"youtube":'))
icons = json.loads(re.search(r"const __SOC_I = (\{.*\});", src)[1])

def add(html):
    if soc["instagram"] in html: return html
    m = re.search(r"<li>(?:(?!<li>).)*" + re.escape(soc["youtube"]) + r".*?</li>", html); assert m
    li = m[0].replace(icons["YouTube"], icons["Instagram"]).replace(soc["youtube"], soc["instagram"]).replace("YouTube", "Instagram")
    return html[:m.start()] + li + html[m.start():]

fp = ROOT / "tools/data/footer.json"
foot0 = fp.read_text(encoding="utf8"); foot = {k: add(v) for k, v in json.loads(foot0).items()}
m = re.search(r"const __FOOT = (\{.*\});\n", s)
s = s.replace(m[0], "const __FOOT = " + json.dumps({k: add(v) for k, v in json.loads(m[1]).items()}, ensure_ascii=False) + ";\n")
a = s.index("// ==== Social: "); b = s.index("// ==== fine Social ====")
s = s[:a] + src.replace("// ==== fine Social ====", "").rstrip() + "\n" + s[b:]
s, n = re.subn(r"const __SOC_JS = .*;\n", lambda _: "const __SOC_JS = " + json.dumps(js) + ";\n", s); assert n == 1
if s == s0: print("gia' applicata"); raise SystemExit
fp.write_text(json.dumps(foot, ensure_ascii=False, indent=1 if "\n " in foot0 else None) + ("\n" if foot0.endswith("\n") else ""), encoding="utf8")
v = int(re.search(r'__BUILD_ID = "(\d+)"', s)[1]); s = s.replace(f'__BUILD_ID = "{v}"', f'__BUILD_ID = "{v + 1}"', 1)
W.write_text(s, encoding="utf8"); print("ok build", v + 1)
