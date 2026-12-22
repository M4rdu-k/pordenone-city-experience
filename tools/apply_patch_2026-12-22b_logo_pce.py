#!/usr/bin/env python3
"""Nuovo logo PCE (campanile di San Marco e porfido): icone, testata, home, og:image, pelle grafica e sezione Download.
Prima: python3 tools/make_logo.py. Rilanciabile: immagini, CSS e blocco Download vengono sostituiti."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, SITE = ROOT / "worker/worker.patched.mjs", ROOT / "assets/site"
s = W.read_text(encoding="utf8")
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
def sub(pattern, new, label, n=1, flags=0):
    global s
    s, got = re.subn(pattern, lambda m: new, s, flags=flags)
    assert got == n, (label, got)
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:80], s.count(old)); s = s.replace(old, new)

for key, f in {"logo-apple": "apple.png", "logo-full": "full.webp", "logo-icon": "icon.png", "logo-stemma": "stemma.webp", "logo-og": "og.jpg"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]+"' % key, '"%s": "%s"' % (key, b64(SITE / "logo" / f)), key)
for k in ("192", "512", "maskable-512"):
    sub(r'"/pce-icon-%s\.png": "[A-Za-z0-9+/=]{100,}"' % k, '"/pce-icon-%s.png": "%s"' % (k, b64(SITE / f"pwa-{k}.png")), k)

if "logo-stemma.webp?v=10" in s:  # solo la prima volta: indirizzi nuovi, altrimenti resta in cache il vecchio logo
    s = re.sub(r"(letterati/logo-[a-z]+\.(?:png|jpg|webp))\?v=10", r"\1?v=11", s)
    rep("3qon-egcubcce-p19.js", "3qon-egcubcce-p20.js")
    rep('width="800" height="800" alt="\' + T[m[1]]', 'width="800" height="684" alt="\' + T[m[1]]')
    rep("Logo ufficiale di Pordenone City Experience: stemma e scritta Pordenone City Experience", "Logo PCE, Pordenone City Experience, pordenonecityexperience.com: la P è il campanile di San Marco")
    rep("Official Pordenone City Experience logo: coat of arms and wordmark", "PCE logo, Pordenone City Experience, pordenonecityexperience.com: the P is St Mark’s bell tower")
    rep("Offizielles Logo von Pordenone City Experience: Wappen und Schriftzug", "PCE-Logo, Pordenone City Experience, pordenonecityexperience.com: Das P ist der Campanile von San Marco")
    rep("Uradni logotip Pordenone City Experience: grb in napis", "Logotip PCE, Pordenone City Experience, pordenonecityexperience.com: črka P je zvonik sv. Marka")

# blu del logo in tutto il sito (sorgenti in tools/ gia' allineati)
PALETTE = {"#0c1621": "#13294b", "#15263a": "#1c3760", "#10202f": "#183257", "#0f2237": "#1a3762", "#1d3a5c": "#23467a", "#09111a": "#0e2039"}
for a, b in PALETTE.items(): s = re.sub(a, b, s, flags=re.I)
s = re.sub(r"rgba\(12, ?22, ?33", "rgba(19,41,75", s)

css = (ROOT / "tools/pce-skin.css").read_text(encoding="utf8"); assert "</style" not in css
sub(r"^const __PCE_SKIN = .*\n", "const __PCE_SKIN = " + json.dumps(css, ensure_ascii=False) + ";\n", "pelle", flags=re.M)

page = (ROOT / "tools/download-page.js").read_text(encoding="utf8")
start, end = s.index("// ==== Pagina \"Download\""), "// ==== fine Download ====\n"
s = s[:start] + page.rstrip("\n") + "\n" + s[s.index(end, start) + len(end):]
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
