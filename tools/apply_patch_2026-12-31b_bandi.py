#!/usr/bin/env python3
"""Pagina /xx/carburanti-energia-bandi (menu n. 27, Guida pratica) e rimando dalla pagina Friuli Venezia Giulia.
Rilanciabile: dopo ogni modifica a data/bandi.json o tools/bandi-page.js basta rieseguirlo."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "worker" / "worker.patched.mjs"
s = original = SRC.read_text(encoding="utf8")
def rep(old, new, label, n=1):
    global s
    assert s.count(old) == n, (label, s.count(old)); s = s.replace(old, new)

data = json.dumps(json.loads((ROOT / "data" / "bandi.json").read_text(encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
block = "const __BND_DATA = " + data + ";\n" + (ROOT / "tools" / "bandi-page.js").read_text(encoding="utf8")
SLUG, END = "carburanti-energia-bandi", "// ==== fine Carburanti energia bandi ====\n"
NAMES = {"it": "Carburanti, energia e bandi", "en": "Fuel, energy and grants", "de": "Kraftstoff, Energie, Zuschüsse", "sl": "Gorivo, energija in razpisi"}

if "__bndPage" in s:
    a = s.index("const __BND_DATA = ")
    s = s[:a] + block + s[s.index(END, a) + len(END):]
else:
    rep('"scuole-circoli", "sport-asd"]', '"scuole-circoli", "sport-asd", "%s"]' % SLUG, "chiavi menu", 3)
    order = iter(["en", "it", "de", "sl"])
    s, n = re.subn(r'(\\?")sport-asd\\?":( ?)\\?"(?:Sport and clubs|Sport e ASD|Sport und Vereine|(?:\\u0160|Š)port in dru(?:\\u0161|š)tva)\\?"',
                   lambda m: m[0] + "," + m[2] + m[1] + SLUG + m[1] + ":" + m[2] + m[1] + json.dumps(NAMES[next(order)])[1:-1] + m[1], s)
    assert n == 4, ("etichette menu", n)
    chunk = re.search(r'__NAV_CHUNK_NEW = "/_next/static/chunks/3qon-egcubcce-p(\d+)\.js"', s)
    rep(chunk[0], chunk[0].replace("-p%s.js" % chunk[1], "-p%d.js" % (int(chunk[1]) + 1)), "chunk")
    for ui, name in NAMES.items():
        s, n = re.subn(r'(\{"href": "/%s/sport-asd", "n": "26", "t": "[^"]*"\})' % ui,
                       lambda m: m[1] + ', {"href": "/%s/%s", "n": "27", "t": "%s"}' % (ui, SLUG, name), s)
        assert n == 1, ("atl nav", ui, n)
        s, n = re.subn(r'(<li><a class=\\"[^"\\]*\\" href=\\"/%s/)sport-asd(\\">)[^<]*(</a></li>)' % ui,
                       lambda m: m[0] + m[1] + SLUG + m[2] + name + m[3], s)
        assert n == 1, ("footer statico", ui, n)
    rep('"scuole-circoli", "sport-asd", "media-locali", "radio"]', '"scuole-circoli", "sport-asd", "%s", "media-locali", "radio"]' % SLUG, "footer")
    rep('"scuole-circoli", "sport-asd", "",', '"scuole-circoli", "sport-asd", "%s", "",' % SLUG, "sitemap")
    rep("\\n- [Download](https://pordenonecityexperience.com/it/download)",
        "\\n- [Carburanti, energia e bandi](https://pordenonecityexperience.com/it/%s): tessera carburanti FVG digitale con QR code, bonus bollette e aiuti alle famiglie, contributi comunali e regionali per energia, sicurezza della casa, aziende e nuove attività a Pordenone\\n- [Download](https://pordenonecityexperience.com/it/download)" % SLUG, "llms")
    rep("var __worker_inner = {", block + "var __worker_inner = {", "block")
    rep("    { const __sp = /^\\/(it|en|de|sl)\\/sport-asd",
        '    { const __bn = /^\\/(it|en|de|sl)\\/carburanti-energia-bandi\\/?$/.exec(new URL(request.url).pathname); if (__bn && (request.method === "GET" || request.method === "HEAD")) { const __pr = await __bndPage(request, __bn[1]); if (__pr) return __pr; } }\n'
        "    { const __sp = /^\\/(it|en|de|sl)\\/sport-asd", "route")
    # rimando dalla pagina Friuli Venezia Giulia, sezione «Riferimenti istituzionali» (anche in tools/fvg-page.js)
    rep('<p class="fv-pt" style="margin-bottom:1.2rem">${E(T.inIn)}</p>',
        '<p class="fv-pt" style="margin-bottom:1.2rem">${E(T.inIn)}</p><p style="margin-bottom:1.4rem"><a class="mm-btn p" href="/${loc}/${__BND_SLUG}">${E(__BND_TXT[loc].title)}</a></p>', "pagina FVG")

m = re.search(r'^const __GP_JS = ("(?:[^"\\]|\\.)*");', s, re.M)
js = json.loads(m[1])
if SLUG not in js:
    old = '["Guida pratica", ["guide", '
    assert js.count(old) == 1
    s = s[:m.start(1)] + json.dumps(js.replace(old, old + '"%s", ' % SLUG)) + s[m.end(1):]

if s != original:
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m[0], '__BUILD_ID = "%d"' % (int(m[1]) + 1), 1)
    SRC.write_text(s, encoding="utf8")
print("ok", len(s) - len(original), "byte")
