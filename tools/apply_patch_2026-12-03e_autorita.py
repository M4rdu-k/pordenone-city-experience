#!/usr/bin/env python3
"""Sottopagina "Autorita di Pordenone" + riquadri nella pagina Giunta (Giunta regionale, Eventi regionali, Autorita)."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label):
    global s
    assert s.count(old) == 1, (label, s.count(old)); s = s.replace(old, new)
rep('\nconst __OR_STYLE = `', '\n' + (ROOT / "tools/aut-page.js").read_text(encoding="utf8") + '\nconst __OR_STYLE = `', "module")
rep('rt[1] !== "fvg" &&', 'rt[1] !== "fvg" && rt[1] !== "aut" &&', "loc")
rep('kind === "fvg" ? __FVG_SLUG :', 'kind === "fvg" ? __FVG_SLUG : kind === "aut" ? __AUT_SLUG :', "slugs")
rep('kind === "fvg" ? __fvgPageHtml(loc, css, await __fvgEvents()) :', 'kind === "fvg" ? __fvgPageHtml(loc, css, await __fvgEvents()) : kind === "aut" ? __autPageHtml(loc, css) :', "html")
rep('"/it/scopri-il-friuli-venezia-giulia": ["it", "fvg"],', '"/it/scopri-il-friuli-venezia-giulia": ["it", "fvg"], "/it/autorita-di-pordenone": ["it", "aut"], "/en/pordenone-authorities": ["en", "aut"], "/en/autorita-di-pordenone": ["en", "aut"],', "routes")
rep('["scopri-il-friuli-venezia-giulia", "discover-friuli-venezia-giulia"],', '["scopri-il-friuli-venezia-giulia", "discover-friuli-venezia-giulia"], ["autorita-di-pordenone", "pordenone-authorities"],', "sitemap")
rep('</figure></div></section><section id="in-primo-piano"', '</figure></div></section>${__giSubSection(loc)}<section id="in-primo-piano"', "giunta")
rep('<h3 class="fv-k" style="margin:2rem 0 1rem">${E(T.gjT)}</h3>', '<h3 class="fv-k" id="giunta" style="margin:2rem 0 1rem;scroll-margin-top:6rem">${E(T.gjT)}</h3>', "anchor")
m = re.search(r'__BUILD_ID = "(\d+)"', s); rep(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 11), "build")
SRC.write_text(s, encoding="utf8"); print("ok")
