#!/usr/bin/env python3
"""Deriva dal sigillo (assets/site/logo/sigillo.png) le icone del sito e le immagini del brano.
Uso: python3 tools/make_logo.py [poster.jpg della canzone, solo se da rigenerare]"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO, SITE = ROOT / "assets/site/logo", ROOT / "assets/site"
NAVY = (12, 22, 33)
seal = Image.open(LOGO / "sigillo.png").convert("RGBA")

def mark(size):
    return seal.resize((size, size), Image.LANCZOS)

def on_navy(w, h, size):
    c = Image.new("RGB", (w, h), NAVY)
    m = mark(size)
    c.paste(m, ((w - size) // 2, (h - size) // 2), m)
    return c

def build():
    mark(192).save(LOGO / "icon.png", optimize=True)
    on_navy(180, 180, 172).save(LOGO / "apple.png", optimize=True)
    mark(132).save(LOGO / "stemma.webp", quality=90, method=6)
    mark(800).save(LOGO / "full.webp", quality=88, method=6)
    on_navy(1200, 630, 590).save(LOGO / "og.jpg", quality=86, optimize=True)
    mark(192).save(SITE / "pwa-192.png", optimize=True)
    mark(512).save(SITE / "pwa-512.png", optimize=True)
    on_navy(512, 512, 410).save(SITE / "pwa-maskable-512.png", optimize=True)

def poster(src):
    """Locandina del brano (756x1344): sostituisce il vecchio stemma in testa con il sigillo."""
    im = Image.open(src).convert("RGB")
    assert im.size == (756, 1344)
    box = (244, 150, 512, 196)  # scritta PORDENONE; il vecchio stemma resta coperto dal sigillo
    w, h = box[2] - box[0], box[3] - box[1]
    # sfumatura tra la riga di pergamena sopra e quella sotto la scritta
    top, low = (im.crop((box[0], y, box[2], y + 1)).resize((w, h)).filter(ImageFilter.GaussianBlur(6)) for y in (box[1], box[3]))
    im.paste(Image.composite(low, top, Image.linear_gradient("L").resize((w, h))), box[:2])
    m = mark(176)
    im.paste(m, (378 - 88, 112 - 88), m)
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Regular.otf", 10)
    x, track, credit = 0, 1.2, "© MNC  PN 26/27"
    x = 601 - (sum(d.textlength(c, font=font) for c in credit) + track * (len(credit) - 1)) / 2
    for c in credit:
        d.text((x, 1243), c, font=font, fill=(112, 84, 52), anchor="lm")
        x += d.textlength(c, font=font) + track
    out = SITE / "download"
    im.save(out / "pordenone-nostra.jpg", quality=86, optimize=True, progressive=True)
    im.resize((360, 640), Image.LANCZOS).save(out / "pordenone-nostra.thumb.jpg", quality=82, optimize=True, progressive=True)

if __name__ == "__main__":
    build()
    if len(sys.argv) > 1:
        poster(sys.argv[1])
    print("ok")
