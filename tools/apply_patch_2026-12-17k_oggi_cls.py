#!/usr/bin/env python3
"""Home: riserva lo spazio della fascia «Oggi a Pordenone» (CSS ::before sul main, classe messa da uno script in head) per azzerare lo scatto di layout
(CLS 0,32). La fascia, costruita dopo l'idratazione, prende il posto dello spazio riservato. Idempotente."""
import json, re, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"
CSS = ('/*pce-oggi*/:root{--pce-oggi-h:34.4rem}@media(min-width:381px){:root{--pce-oggi-h:33.2rem}}@media(min-width:600px){:root{--pce-oggi-h:30rem}}'
       '@media(min-width:900px){:root{--pce-oggi-h:19.4rem}}@media(min-width:1100px){:root{--pce-oggi-h:15.2rem}}'
       'html.pce-oggi-wait main::before{content:"Oggi a Pordenone";content:"Oggi a Pordenone" / "";display:block;box-sizing:border-box;height:var(--pce-oggi-h);padding:1rem;background:#0c1621;color:#f6d27a;border-bottom:2px solid #d9a441;font:600 .75rem/1.2 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase}'
       'html[lang=en].pce-oggi-wait main::before{content:"Today in Pordenone";content:"Today in Pordenone" / ""}html[lang=de].pce-oggi-wait main::before{content:"Heute in Pordenone";content:"Heute in Pordenone" / ""}html[lang=sl].pce-oggi-wait main::before{content:"Danes v Pordenonu";content:"Danes v Pordenonu" / ""}')
HEADJS = '<script>if(/^\\/(it|en|de|sl)\\/?$/.test(location.pathname)){var h=document.documentElement;h.classList.add("pce-oggi-wait");setTimeout(function(){h.classList.remove("pce-oggi-wait")},10000)}</script>'
s = W.read_text(encoding="utf-8")
if "/*pce-oggi*/" not in s:
    i = s.index("const __REV_CSS = "); j = s.index("\n", i)
    line = s[i:j]; m = re.match(r"const __REV_CSS = (.*);$", line)
    css = json.loads(m.group(1)) + CSS
    s = s[:i] + "const __REV_CSS = " + json.dumps(css) + ";" + s[j:]
    old = "const __REV_HEAD = '<meta name=\"color-scheme\" content=\"light\"/>"
    assert s.count(old) == 1
    s = s.replace(old, "const __REV_HEAD = '" + HEADJS.replace("\\", "\\\\").replace("'", "\\'") + "<meta name=\"color-scheme\" content=\"light\"/>")
W.write_text(s, encoding="utf-8")
subprocess.run([sys.executable, str(ROOT / "tools/apply_patch_2026-12-16a_oggi_home.py")], check=True)  # rigenera __OGGI_JS dal client e aggiorna la build
