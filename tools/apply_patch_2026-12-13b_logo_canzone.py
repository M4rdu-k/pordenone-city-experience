#!/usr/bin/env python3
"""Nuovo sigillo del sito (tools/make_logo.py) ovunque e blocco Download aggiornato (canzone + player).
Rilanciabile: sostituisce le immagini e il blocco; le modifiche al markup avvengono una sola volta."""
import base64, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, SITE = ROOT / "worker" / "worker.patched.mjs", ROOT / "assets/site"
s = SRC.read_text(encoding="utf8")
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

def sub(pattern, new, label, n=1):
    global s
    s, got = re.subn(pattern, lambda m: new, s)
    assert got == n, (label, got)

for key, file in {"logo-apple": "apple.png", "logo-full": "full.webp", "logo-icon": "icon.png",
                  "logo-stemma": "stemma.webp", "logo-og": "og.jpg"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]+"' % key, '"%s": "%s"' % (key, b64(SITE / "logo" / file)), key)
for path, file in {"/pce-icon-192.png": "pwa-192.png", "/pce-icon-512.png": "pwa-512.png",
                   "/pce-icon-maskable-512.png": "pwa-maskable-512.png"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]{100,}"' % path, '"%s": "%s"' % (path, b64(SITE / file)), path)

if "logo-stemma.webp?v=9" in s:  # solo la prima volta
    s = re.sub(r'(letterati/logo-[a-z]+\.(?:png|jpg|webp))\?v=9', r'\1?v=10', s)
    # sigillo quadrato 40x40: stessa larghezza del vecchio stemma, la testata mobile non si stringe
    s, n = re.subn(r'(width(?:: ?|=\\?"))40((?:, ?|\\?" )height(?:: ?|=\\?"))49', r'\g<1>40\g<2>40', s)
    assert n == 8, ("misure header/footer", n)
    sub(r'width="1000" height="447"', 'width="800" height="800"', "banda home")
    sub(r'width:min\(34rem,100%\);height:auto\}', 'width:min(20rem,100%);height:auto}', "banda css")
    sub(r'3qon-egcubcce-p16\.js', "3qon-egcubcce-p17.js", "chunk")
    m = re.search(r'__BUILD_ID = "(\d+)"', s)
    s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)

svgs = {p.name[:-4]: p.read_text(encoding="utf8") for p in sorted((SITE / "download").glob("*.svg"))}
block = "const __DL_SVG = " + json.dumps(svgs) + ";\n" + (ROOT / "tools" / "download-page.js").read_text(encoding="utf8")
start = s.index("const __DL_IMG = " if "const __DL_IMG = " in s else "const __DL_SVG = ")
end = "// ==== fine Download ====\n"
s = s[:start] + block + s[s.index(end, start) + len(end):]
s = s.replace("foto di Pordenone in formato 9:16 per cellulare", "foto, poster tipografici (JPG e SVG) e testo con video della canzone Pordenone Nostra, in formato 9:16")
s = s.replace("const __di = __dlImage(new URL(request.url).pathname);", "const __di = await __dlImage(new URL(request.url).pathname, env);")
# sigillo in home più raccolto, per non rubare la scena all'hero
s = s.replace("width:min(20rem,100%);height:auto}", "width:min(15rem,64%);height:auto}")
SRC.write_text(s, encoding="utf8"); print("ok")
