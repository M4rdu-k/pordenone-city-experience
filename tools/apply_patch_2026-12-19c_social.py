#!/usr/bin/env python3
"""Instagram e YouTube di Pordenone City Experience: riga «Seguici» nel piede di ogni pagina (4 lingue) e sameAs nell'Organization JSON-LD. Idempotente."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "worker/worker.patched.mjs"; SRC = (ROOT / "tools/social-footer.js").read_text(encoding="utf8").strip() + "\n"
s = W.read_text(encoding="utf8")
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b, 1)
if "// ==== Social: Instagram" not in s:
    rep("// Ritocchi alle pagine HTML gia' esistenti.\nfunction __gpHtml(html, pathname, daily, build) {",
        SRC + "// Ritocchi alle pagine HTML gia' esistenti.\nfunction __gpHtml(html, pathname, daily, build) { return __gpSocial(__gpHtml0(html, pathname, daily, build)); }\nfunction __gpHtml0(html, pathname, daily, build) {")
    rep('url: site, logo: __LOGO_OG, founder:', 'url: site, logo: __LOGO_OG, sameAs: [__SOC.instagram, __SOC.youtube], founder:')
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
    print("build", int(m.group(1)) + 1)
W.write_text(s, encoding="utf8"); print("ok")
