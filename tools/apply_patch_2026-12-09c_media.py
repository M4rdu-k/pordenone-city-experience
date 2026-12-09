#!/usr/bin/env python3
"""Pagina /xx/media-locali (tools/media-page.js), voce di menu n. 23 in tutte le lingue,
gruppo «Media locali» del menu italiano (tools/gap-client.js) e scheda Gigi Di Meo in «Volti e storie».
Dopo questa patch rilanciare tools/apply_patch_2026-12-09a_gap.py (incorpora il menu a gruppi)."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

SLUG = "media-locali"
NAMES = {"it": "Media locali", "en": "Local media", "de": "Lokale Medien", "sl": "Lokalni mediji"}
assert "__mediaPage" not in s, "patch gia' applicata"

# 1) chiavi del menu (server e chunk client) ed etichette
s, n = re.subn(r'("transport",\s*"natura-parchi")\]', lambda m: m[1] + ', "%s"]' % SLUG, s)
assert n == 3, ("chiavi menu", n)
def label(m):
    q, sp, v = m[1], m[2], m[3]
    name = NAMES["en"] if v == "Nature and parks" else NAMES["it"] if v == "Natura e parchi" else NAMES["de"] if v == "Natur und Parks" else NAMES["sl"]
    assert v in ("Nature and parks", "Natura e parchi", "Natur und Parks", "Narava in parki"), v
    return "%s,%s%s%s:%s%s%s%s" % (m[0], q, SLUG, q, sp, q, name, q)
s, n = re.subn(r'(\\?")natura-parchi\\?":( ?)\\?"((?:(?!\\?").)*)\\?"', label, s)
assert n == 4, ("etichette menu", n)
rep('__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p14.js"', '__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p15.js"', "chunk")

# 2) menu e footer delle pagine Atlante
for ui, name in NAMES.items():
    s, n = re.subn(r'(\{"href": "/%s/natura-parchi", "n": "22", "t": "[^"]*"\})' % ui,
                   lambda m: m[1] + ', {"href": "/%s/%s", "n": "23", "t": "%s"}' % (ui, SLUG, name), s)
    assert n == 1, ("atl nav", ui, n)

# 3) sitemap e llms.txt
rep('const __SM_CORE = ["natura-parchi", "",', 'const __SM_CORE = ["natura-parchi", "%s", "",' % SLUG, "sitemap")
rep("\\n- [Almanacco di Pordenone](https://pordenonecityexperience.com/it/almanacco)",
    "\\n- [Media locali](https://pordenonecityexperience.com/it/media-locali): testate editoriali locali, radio e televisione locale Il13\\n- [Almanacco di Pordenone](https://pordenonecityexperience.com/it/almanacco)", "llms")

# 4) pagina e rotta
block = (ROOT / "tools" / "media-page.js").read_text(encoding="utf8")
rep("var __worker_inner = {", block + "\nvar __worker_inner = {", "block")
rep("    { const __nm = /^\\/(it|en|de|sl)\\/natura-parchi",
    '    { const __mm = /^\\/(it|en|de|sl)\\/media-locali\\/?$/.exec(new URL(request.url).pathname); if (__mm && (request.method === "GET" || request.method === "HEAD")) { const __mr = await __mediaPage(request, __mm[1]); if (__mr) return __mr; } }\n'
    "    { const __nm = /^\\/(it|en|de|sl)\\/natura-parchi", "route")

# 5) foto di Gigi Di Meo (servita da /letterati/)
b64 = base64.b64encode((ROOT / "assets/site/media-di-meo.webp").read_bytes()).decode()
rep("const __LIT_IMG = {", 'const __LIT_IMG = {"media-di-meo": "%s", ' % b64, "img")
m = re.search(r'__LIT_VER = "(\d+)"', s); LV = int(m.group(1)) + 1; rep(m.group(0), '__LIT_VER = "%d"' % LV, "lit-ver")

# 6) «Volti e storie di Pordenone»: gruppo Giornalisti e media + scheda
rep('let u = ["families", "artists", "writers", "scientists", "music", "sport", "artisans", "politics"];',
    'let u = ["families", "artists", "writers", "scientists", "music", "sport", "artisans", "politics", "media"];', "gruppi")
rep('"families":"Historic families"}', '"families":"Historic families","media":"Journalists and media"}', "g-en")
rep('"families":"Famiglie storiche"}', '"families":"Famiglie storiche","media":"Giornalisti e media"}', "g-it")
rep('\\"families\\": \\"Historische Familien\\"}', '\\"families\\": \\"Historische Familien\\", \\"media\\": \\"Journalisten und Medien\\"}', "g-de")
rep('\\"families\\": \\"Zgodovinske dru\\u017eine\\"}', '\\"families\\": \\"Zgodovinske dru\\u017eine\\", \\"media\\": \\"Novinarji in mediji\\"}', "g-sl")
alt = {"it": "Gigi Di Meo, con occhiali scuri, giacca beige e braccia incrociate, davanti al pannello di Il13",
       "en": "Gigi Di Meo, wearing dark glasses and a beige jacket, arms crossed, in front of the Il13 panel",
       "de": "Gigi Di Meo mit dunkler Brille und beiger Jacke, die Arme verschränkt, vor der Il13-Tafel",
       "sl": "Gigi Di Meo s temnimi očali in bež jakno, prekrižanih rok, pred panojem Il13"}
bio = {"it": "Giornalista e conduttore del telegiornale di Il13, la televisione locale di Pordenone, di cui è direttore. Presenta notiziari, interviste e approfondimenti su attualità, economia e territorio del Friuli Venezia Giulia.",
       "en": "Journalist and news anchor at Il13, Pordenone's local television channel, which he directs. He presents news bulletins, interviews and in-depth reports on current affairs, the economy and the territory of Friuli Venezia Giulia.",
       "de": "Journalist und Nachrichtensprecher bei Il13, dem lokalen Fernsehsender von Pordenone, den er leitet. Er präsentiert Nachrichtensendungen, Interviews und Hintergrundberichte zu Zeitgeschehen, Wirtschaft und Region Friaul-Julisch Venetien.",
       "sl": "Novinar in voditelj dnevnika na Il13, lokalni televiziji v Pordenonu, ki jo vodi. Predstavlja poročila, intervjuje in poglobljene prispevke o aktualnem dogajanju, gospodarstvu in območju Furlanije - Julijske krajine."}
person = {"id": "di-meo", "name": "Gigi Di Meo", "group": "media",
          "photo": {"src": "/letterati/media-di-meo.webp?v=%d" % LV, "pos": "50% 20%", "alt": alt},
          "bio": bio,
          "sources": [{"name": "Il13, il telegiornale di Pordenone (archivio, 2018)", "url": "http://www.udine20.it/il13tv-news-21-agosto-2018/"},
                      {"name": "Ministero delle Imprese — numerazione LCN in Friuli Venezia Giulia (Il13, canale 14)", "url": "https://www.mimit.gov.it/images/stories/documenti/AT06_-_FRIULI_VENEZIA_GIULIA_-_AGGIORNAMENTO_NUMERAZIONI_LCN_2.pdf"}]}
rep('let c = [{"id": "bottecchia"', "let c = [" + json.dumps(person) + ', {"id": "bottecchia"', "persona")

m = re.search(r'__BUILD_ID = "(\d+)"', s)
if m: s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
SRC.write_text(s, encoding="utf8"); print("ok")
