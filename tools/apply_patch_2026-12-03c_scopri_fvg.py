#!/usr/bin/env python3
"""Sottopagina "Scopri il Friuli Venezia Giulia" (it/en/de/sl) + scheda di collegamento nella pagina Scopri."""
import base64, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)
b64 = lambda p: base64.b64encode((ROOT / p).read_bytes()).decode()
rep('const __LIT_IMG = {', 'const __LIT_IMG = {"fvg-logo-regione": "%s", "fvg-io-sono": "%s", ' % (b64("assets/site/fvg-logo-regione.webp"), b64("assets/site/fvg-io-sono.webp")), "img")
page = (ROOT / "tools/fvg-page.js").read_text(encoding="utf8")
rep('const __OR_STYLE = `', page + '\nconst __OR_STYLE = `', "page")
rep('rt[1] !== "origini" && rt[1] !== "privacy"', 'rt[1] !== "origini" && rt[1] !== "fvg" && rt[1] !== "privacy"', "loc")
rep('kind === "origini" ? __OR_SLUG :', 'kind === "origini" ? __OR_SLUG : kind === "fvg" ? __FVG_SLUG :', "slugs")
rep('kind === "origini" ? __orPageHtml(loc, css) :', 'kind === "origini" ? __orPageHtml(loc, css) : kind === "fvg" ? __fvgPageHtml(loc, css) :', "html")
rep('"/it/origini-della-citta": ["it", "origini"],', '"/it/origini-della-citta": ["it", "origini"], "/it/scopri-il-friuli-venezia-giulia": ["it", "fvg"], "/en/discover-friuli-venezia-giulia": ["en", "fvg"], "/en/scopri-il-friuli-venezia-giulia": ["en", "fvg"],', "routes")
rep('["origini-della-citta", "city-origins"],', '["origini-della-citta", "city-origins"], ["scopri-il-friuli-venezia-giulia", "discover-friuli-venezia-giulia"],', "sitemap")
js = (ROOT / "tools/fvg-link-client.js").read_text(encoding="utf8")
rep('\nconst __WEBCAM_JS = ', '\nconst __FVGLINK_JS = ' + json.dumps(js) + ';\nconst __WEBCAM_JS = ', "linkjs")
rep('+ __BUSLINES_JS + "</script>"', '+ __BUSLINES_JS + "</script><script>" + __FVGLINK_JS + "</script>"', "chain")
import re
m = re.search(r'__BUILD_ID = "(\d+)"', s); nb = str(int(m.group(1)) + 1001)
rep(m.group(0), '__BUILD_ID = "%s"' % nb, "build")
SRC.write_text(s, encoding="utf8"); print("ok", nb)
