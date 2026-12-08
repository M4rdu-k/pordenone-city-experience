#!/usr/bin/env python3
"""Audit 2026-12-08: rifinitura SEO/link (tools/seo-fix.js), testo "undefined" in Autorita' de/sl, link morti."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)
assert "__seoFix" not in s, "patch gia' applicata"

rep("const T = { ...__ATL_TXT[loc], ...__AUT_TXT[loc] }", "const T = { ...__ATL_TXT[loc], ...__YC_TXT[loc], ...__AUT_TXT[loc] }", "autorita")
block = (ROOT / "tools" / "seo-fix.js").read_text(encoding="utf8")
rep("var __worker_inner = {", block + "\nvar __worker_inner = {", "block")
rep("__secHeaders(request, await __worker_inner.fetch(request, env, ctx))",
    "__secHeaders(request, await __seoFix(request, await __worker_inner.fetch(request, env, ctx)))", "pipeline")

# link morti (404): le schede del Comune passano alla pagina delle copie d'archivio
s, n = re.subn(r'https://(?:biblioteca|farmacie|puntoeuropa)\.comune\.pordenone\.it/citta/[^"\\\s]+',
               lambda m: "https://web.archive.org/web/*/" + m[0], s)
assert n >= 7, ("schede comune", n)
rep("https://tplfvg.it/en/il-viaggio/mobile-app/", "https://tplfvg.it/en/", "tpl", s.count("https://tplfvg.it/en/il-viaggio/mobile-app/"))
rep("https://www.kayak.co.uk/Cheap-Pordenone-Car-Hire.16974.cars.ksp", "https://www.kayak.co.uk/", "kayak", s.count("https://www.kayak.co.uk/Cheap-Pordenone-Car-Hire.16974.cars.ksp"))

m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok, schede:", n)
