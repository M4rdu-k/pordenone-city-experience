#!/usr/bin/env python3
"""Pagina /xx/download (tools/download-page.js) con le foto 9:16 di assets/site/download, voce di menu n. 24.
Dopo questa patch rilanciare tools/apply_patch_2026-12-09a_gap.py (incorpora il menu a gruppi)."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

SLUG = "download"
NAMES = {"Media locali": "Download", "Local media": "Download", "Lokale Medien": "Download", "Lokalni mediji": "Prenosi"}
assert "__downloadPage" not in s, "patch gia' applicata"

s, n = re.subn(r'("natura-parchi",\s*"media-locali")\]', lambda m: m[1] + ', "%s"]' % SLUG, s)
assert n == 3, ("chiavi menu", n)
s, n = re.subn(r'(\\?")media-locali\\?":( ?)\\?"(Media locali|Local media|Lokale Medien|Lokalni mediji)\\?"',
               lambda m: "%s,%s%s%s:%s%s%s%s" % (m[0], m[1], SLUG, m[1], m[2], m[1], NAMES[m[3]], m[1]), s)
assert n == 4, ("etichette menu", n)
rep('__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p15.js"', '__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p16.js"', "chunk")
for ui, name in (("it", "Download"), ("en", "Download"), ("de", "Download"), ("sl", "Prenosi")):
    s, n = re.subn(r'(\{"href": "/%s/media-locali", "n": "23", "t": "[^"]*"\})' % ui,
                   lambda m: m[1] + ', {"href": "/%s/%s", "n": "24", "t": "%s"}' % (ui, SLUG, name), s)
    assert n == 1, ("atl nav", ui, n)
rep('const __SM_CORE = ["natura-parchi", "media-locali",', 'const __SM_CORE = ["natura-parchi", "media-locali", "%s",' % SLUG, "sitemap")
rep("\\n- [Media locali](https://pordenonecityexperience.com/it/media-locali)",
    "\\n- [Download](https://pordenonecityexperience.com/it/download): foto di Pordenone in formato 9:16 per cellulare\\n- [Media locali](https://pordenonecityexperience.com/it/media-locali)", "llms")

imgs = {p.name[:-4]: base64.b64encode(p.read_bytes()).decode() for p in sorted((ROOT / "assets/site/download").glob("*.jpg"))}
block = "const __DL_IMG = " + json.dumps(imgs) + ";\n" + (ROOT / "tools" / "download-page.js").read_text(encoding="utf8")
rep("var __worker_inner = {", block + "\nvar __worker_inner = {", "block")
rep("    { const __mm = /^\\/(it|en|de|sl)\\/media-locali",
    '    { const __di = __dlImage(new URL(request.url).pathname); if (__di) return __di; }\n'
    '    { const __dm = /^\\/(it|en|de|sl)\\/download\\/?$/.exec(new URL(request.url).pathname); if (__dm && (request.method === "GET" || request.method === "HEAD")) { const __dr = await __downloadPage(request, __dm[1]); if (__dr) return __dr; } }\n'
    "    { const __mm = /^\\/(it|en|de|sl)\\/media-locali", "route")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
