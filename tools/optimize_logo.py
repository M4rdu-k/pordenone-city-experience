#!/usr/bin/env python3
"""Alleggerisce logo e icone (stesso aspetto, meno byte) e le reincorpora nel worker. Idempotente: richiede i file in assets/site.
full.webp 800->640 px (mostrato a max 320 px), icone PNG a 256 colori."""
import base64, io, pathlib, re
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "assets/site"; W = ROOT / "worker/worker.patched.mjs"
def png256(p):
    im = Image.open(p)
    if im.mode == "P": return
    q = im.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE) if im.mode == "RGBA" else im.quantize(colors=256)
    b = io.BytesIO(); q.save(b, format="PNG", optimize=True)
    if len(b.getvalue()) < p.stat().st_size: p.write_bytes(b.getvalue())
full = SITE / "logo/full.webp"; im = Image.open(full)
if im.size[0] > 640:
    im.convert("RGBA").resize((640, 640), Image.LANCZOS).save(full, format="WEBP", quality=80, method=6)
for f in ("logo/icon.png", "logo/apple.png", "pwa-192.png", "pwa-512.png", "pwa-maskable-512.png"): png256(SITE / f)
s = W.read_text(encoding="utf8"); b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
def sub(pattern, new, n=1):
    global s
    s, got = re.subn(pattern, lambda m: new, s); assert got == n, (pattern, got)
for key, f in {"logo-apple": "logo/apple.png", "logo-full": "logo/full.webp", "logo-icon": "logo/icon.png"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]+"' % key, '"%s": "%s"' % (key, b64(SITE / f)))
for path, f in {"/pce-icon-192.png": "pwa-192.png", "/pce-icon-512.png": "pwa-512.png", "/pce-icon-maskable-512.png": "pwa-maskable-512.png"}.items():
    sub(r'"%s": "[A-Za-z0-9+/=]{100,}"' % re.escape(path).replace("\\", "\\\\") if False else '"%s": "[A-Za-z0-9+/=]{100,}"' % path, '"%s": "%s"' % (path, b64(SITE / f)))
m = re.search(r'__BUILD_ID = "(\d+)"', s); s = s.replace(m.group(0), '__BUILD_ID = "%d"' % (int(m.group(1)) + 1), 1)
W.write_text(s, encoding="utf8"); print("ok")
