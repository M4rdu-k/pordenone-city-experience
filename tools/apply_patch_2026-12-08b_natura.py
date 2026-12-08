#!/usr/bin/env python3
"""Pagina /xx/natura-parchi (tools/natura-page.js) e voce di menu n. 22 in tutte le lingue."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

SLUG = "natura-parchi"
NAMES = {"it": "Natura e parchi", "en": "Nature and parks", "de": "Natur und Parks", "sl": "Narava in parki"}
assert "__naturaPage" not in s, "patch gia' applicata"

# menu pagine Next: elenco chiavi (server e chunk client) ed etichette
s, n = re.subn(r'("fiere",\s*"gallery",\s*"guide",\s*"transport")\]', lambda m: m[1] + ', "%s"]' % SLUG, s)
assert n == 3, ("chiavi menu", n)
def label(m):
    q = m[1]  # virgolette, con o senza escape
    v = m[2]
    name = {"Fairs": NAMES["en"], "Fiere": NAMES["it"]}.get(v) or (NAMES["de"] if v.startswith("Messe") else NAMES["sl"])
    return "%s%s%s:%s%s%s%s,%s" % (q, SLUG, q, m[3], q, name, q, m[0])
s, n = re.subn(r'(\\?")fiere\\?":( ?)\\?"((?:(?!\\?").)*)\\?"', lambda m: "%s%s%s:%s%s%s%s,%s%s" % (
    m[1], SLUG, m[1], m[2], m[1],
    NAMES["it"] if m[3] == "Fiere" else NAMES["en"] if m[3] == "Fairs" else NAMES["de"] if re.match("Mess", m[3]) else NAMES["sl"],
    m[1], m[2], m[0]), s)
assert n == 4, ("etichette menu", n)
rep('__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p13.js"', '__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p14.js"', "chunk")

# menu e footer delle pagine Atlante
for ui, name in NAMES.items():
    s, n = re.subn(r'(\{"href": "/%s/transport", "n": "21", "t": "[^"]*"\})' % ui,
                   lambda m: m[1] + ', {"href": "/%s/%s", "n": "22", "t": "%s"}' % (ui, SLUG, name), s)
    assert n == 1, ("atl nav", ui, n)

rep('const __SM_CORE = ["", "discover",', 'const __SM_CORE = ["%s", "", "discover",' % SLUG, "sitemap")
rep("[Almanacco di Pordenone](https://pordenonecityexperience.com/it/almanacco)",
    "[Natura e parchi](https://pordenonecityexperience.com/it/natura-parchi): fauna del territorio, parchi e riserve del Friuli Venezia Giulia, Museo di Storia Naturale Silvia Zenari\\n- [Almanacco di Pordenone](https://pordenonecityexperience.com/it/almanacco)", "llms")

# la pagina Almanacco riscriveva anche la voce di menu «Radio»: ora solo il selettore lingua
rep(""".replace(/\\/(it|en|de|sl)\\/radio"/g, '/$1/almanacco"');""",
    """.replace(/(<a hreflang="[^>]*href="\\/(?:it|en|de|sl)\\/)radio"/g, '$1almanacco"');""", "radio fix")

block = (ROOT / "tools" / "natura-page.js").read_text(encoding="utf8")
rep("var __worker_inner = {", block + "\nvar __worker_inner = {", "block")
rep('    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n',
    '    if (new URL(request.url).pathname === "/llms.txt") return __llmsResponse(request);\n'
    '    { const __nm = /^\\/(it|en|de|sl)\\/natura-parchi\\/?$/.exec(new URL(request.url).pathname); if (__nm && (request.method === "GET" || request.method === "HEAD")) { const __nr = await __naturaPage(request, __nm[1], env); if (__nr) return __nr; } }\n', "route")
m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
