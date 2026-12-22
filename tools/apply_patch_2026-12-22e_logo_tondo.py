#!/usr/bin/env python3
"""Logo PCE nel tondo (campanile, C biancorossa, E neroverde), blu del tondo in tutto il sito.
Prima: python3 tools/make_logo.py, tools/make_porfido.py, tools/ritocca_logo.py. Rilanciabile."""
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

if "logo-stemma.webp?v=11" in s:  # solo la prima volta: indirizzi nuovi, altrimenti resta in cache il logo precedente
    s = re.sub(r"(letterati/logo-[a-z]+\.(?:png|jpg|webp))\?v=11", r"\1?v=12", s)
    rep("3qon-egcubcce-p20.js", "3qon-egcubcce-p21.js")
    rep('width="800" height="684" alt="\' + T[m[1]]', 'width="800" height="800" alt="\' + T[m[1]]')

# blu del logo in tutto il sito (sorgenti in tools/ gia' allineati)
PALETTE = {"#13294b": "#071b51", "#1c3760": "#122d6b", "#183257": "#0e275f", "#1a3762": "#123070", "#23467a": "#1d4288", "#0e2039": "#05143d"}
for a, b in PALETTE.items(): s = re.sub(a, b, s, flags=re.I)
# stessa lunghezza: i dati di pagina di React contano i byte, un carattere in meno rompe il caricamento
s = re.sub(r"rgba\((?:19|7)(, ?)(?:41|27)(, ?)(?:75|81)\b", r"rgba(07\g<1>27\g<2>81", s)

svgs = {p.stem: p.read_text(encoding="utf8") for p in sorted((SITE / "download").glob("*.svg"))}
sub(r"^const __DL_SVG = .*;$", "const __DL_SVG = " + json.dumps(svgs, ensure_ascii=False) + ";", "poster", flags=re.M)
css = (ROOT / "tools/pce-skin.css").read_text(encoding="utf8"); assert "</style" not in css
sub(r"^const __PCE_SKIN = .*\n", "const __PCE_SKIN = " + json.dumps(css, ensure_ascii=False) + ";\n", "pelle", flags=re.M)

page = (ROOT / "tools/download-page.js").read_text(encoding="utf8")
start, end = s.index("// ==== Pagina \"Download\""), "// ==== fine Download ====\n"
s = s[:start] + page.rstrip("\n") + "\n" + s[s.index(end, start) + len(end):]
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
