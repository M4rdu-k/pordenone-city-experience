#!/usr/bin/env python3
"""Home: sotto «Oggi a Pordenone» aggiunge «Eventi in regione oggi» (primi 5 da /api/fvg-eventi, link «Vedi tutti» alla sezione eventi della pagina FVG).
Client: tools/oggi-client.js. Rigenera __OGGI_JS (16a), riserva lo spazio (--pce-reg-h) e aggiunge la route /api/fvg-eventi. Idempotente."""
import json, re, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
subprocess.run([sys.executable, str(ROOT / "tools/apply_patch_2026-12-16a_oggi_home.py")], check=True)
s = W.read_text(encoding="utf-8")
if "/*pce-reg*/" not in s:
    i = s.index("const __REV_CSS = "); j = s.index("\n", i)
    m = re.match(r"const __REV_CSS = (.*);$", s[i:j]); css = json.loads(m.group(1))
    old = "height:var(--pce-oggi-h);"
    assert css.count(old) == 1
    css = css.replace(old, "height:calc(var(--pce-oggi-h) + var(--pce-reg-h));")
    css += "/*pce-reg*/:root{--pce-reg-h:25rem}@media(min-width:900px){:root{--pce-reg-h:16.5rem}}"
    s = s[:i] + "const __REV_CSS = " + json.dumps(css) + ";" + s[j:]
if "async function __fvgEventiApi" not in s:
    fn = '''async function __fvgEventiApi() {
  const ev = await __fvgEvents(), today = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Rome" }).format(new Date());
  const list = (ev.ev || []).filter((e) => e && e.t && e.u && /^https:\\/\\//.test(e.u) && e.d >= today).sort((a, b) => (a.d < b.d ? -1 : a.d > b.d ? 1 : 0)).slice(0, 12).map((e) => ({ t: e.t, d: e.d, p: e.p || "", u: e.u }));
  return new Response(JSON.stringify({ updated: ev.updated || null, ev: list }), { headers: { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=300" } });
}
'''
    anchor = "const __FVGEV_SNAP = "
    assert s.count(anchor) == 1
    s = s.replace(anchor, fn + anchor)
    old = '    if (request.method === "GET" && new URL(request.url).pathname === "/api/fvg-news") return __fvgNewsApi(request);\n'
    assert s.count(old) == 1
    s = s.replace(old, old + '    if (request.method === "GET" && new URL(request.url).pathname === "/api/fvg-eventi") return __fvgEventiApi();\n')
W.write_text(s, encoding="utf-8")
print("ok")
