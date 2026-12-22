#!/usr/bin/env python3
"""Logo, icone, anteprima social e poster nello stesso blu scuro delle pagine (#0f213d). Rilanciabile."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, SITE = ROOT / "worker/worker.patched.mjs", ROOT / "assets/site"
s = W.read_text(encoding="utf8")
def sub(pat, new, what, **k):
    global s
    s, n = re.subn(pat, lambda m: new, s, **k); assert n == 1, (what, n)
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
for key, f in {"logo-apple": "apple.png", "logo-full": "full.webp", "logo-icon": "icon.png", "logo-stemma": "stemma.webp", "logo-og": "og.jpg"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]+"' % key, '"%s": "%s"' % (key, b64(SITE / "logo" / f)), key)
for k in ("192", "512", "maskable-512"):
    sub(r'"/pce-icon-%s\.png": "[A-Za-z0-9+/=]{100,}"' % k, '"/pce-icon-%s.png": "%s"' % (k, b64(SITE / f"pwa-{k}.png")), k)
# indirizzi nuovi, altrimenti nei browser resta in cache il logo di prima
V14 = lambda t: re.sub(r"(logo-[a-z]+\.(?:png|jpg|webp)\?v=)1[23]\b", r"\g<1>14", t)
s = V14(s).replace("3qon-egcubcce-p22.js", "3qon-egcubcce-p23.js")
for F in [ROOT / "tools/data/footer.json", ROOT / "tools/pce-skin.css", *(ROOT / "tools").glob("*.js")]:
    t = F.read_text(encoding="utf8"); n = V14(t)
    if n != t: F.write_text(n, encoding="utf8")
svgs = {p.stem: p.read_text(encoding="utf8") for p in sorted((SITE / "download").glob("*.svg"))}
sub(r"^const __DL_SVG = .*;$", "const __DL_SVG = " + json.dumps(svgs, ensure_ascii=False) + ";", "poster", flags=re.M)
m = re.search(r'__BUILD_ID = "(\d+)"', s)
s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok build", int(m.group(1)) + 1)
