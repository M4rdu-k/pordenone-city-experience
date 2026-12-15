#!/usr/bin/env python3
"""Pagina /xx/scuole-circoli (tools/scuole-page.js + data/scuole.json) e voce di menu n. 25 in tutte le lingue.
Prima rilanciare tools/build_scuole.py se i dati cambiano. Dopo questa patch rilanciare tools/apply_patch_2026-12-09a_gap.py (menu a gruppi)."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

SLUG = "scuole-circoli"
NAMES = {"it": "Scuole e circoli", "en": "Schools and clubs", "de": "Schulen und Klubs", "sl": "\\u0160ole in klubi"}  # sl: escape JSON come nel resto del file
assert "__sclPage" not in s, "patch gia' applicata"

s, n = re.subn(r'("media-locali",\s*"download")\]', lambda m: m[1] + ', "%s"]' % SLUG, s)
assert n == 3, ("chiavi menu", n)
order = iter(["en", "it", "de", "sl"])  # ordine dei dizionari etichette nel file
s, n = re.subn(r'(\\?")download\\?":( ?)\\?"(?:Download|Prenosi)\\?"',
               lambda m: m[0] + "," + m[2] + m[1] + SLUG + m[1] + ":" + m[2] + m[1] + NAMES[next(order)] + m[1], s)
assert n == 4, ("etichette menu", n)
rep('__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p17.js"', '__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p18.js"', "chunk")
for ui, name in (("it", "Scuole e circoli"), ("en", "Schools and clubs"), ("de", "Schulen und Klubs"), ("sl", "Šole in klubi")):
    s, n = re.subn(r'(\{"href": "/%s/download", "n": "24", "t": "[^"]*"\})' % ui,
                   lambda m: m[1] + ', {"href": "/%s/%s", "n": "25", "t": "%s"}' % (ui, SLUG, name), s)
    assert n == 1, ("atl nav", ui, n)
rep('const __SM_CORE = ["natura-parchi", "media-locali", "download",', 'const __SM_CORE = ["natura-parchi", "media-locali", "download", "%s",' % SLUG, "sitemap")
rep("\\n- [Download](https://pordenonecityexperience.com/it/download)",
    "\\n- [Scuole e circoli](https://pordenonecityexperience.com/it/scuole-circoli): scuole di teatro, musica, arte, fotografia e mosaico, club del libro, circoli culturali, bar, enoteche e pub\\n- [Download](https://pordenonecityexperience.com/it/download)", "llms")

data = json.dumps(json.loads((ROOT / "data" / "scuole.json").read_text(encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
block = "const __SCL_DATA = " + data + ";\n" + (ROOT / "tools" / "scuole-page.js").read_text(encoding="utf8")
rep("var __worker_inner = {", block + "\nvar __worker_inner = {", "block")
rep("    { const __dm = /^\\/(it|en|de|sl)\\/download",
    '    { const __sm = /^\\/(it|en|de|sl)\\/scuole-circoli\\/?$/.exec(new URL(request.url).pathname); if (__sm && (request.method === "GET" || request.method === "HEAD")) { const __sr = await __sclPage(request, __sm[1]); if (__sr) return __sr; } }\n'
    "    { const __dm = /^\\/(it|en|de|sl)\\/download", "route")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
