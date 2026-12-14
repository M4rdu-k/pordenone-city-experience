#!/usr/bin/env python3
"""Foto e testo della canzone 9:16: sostituisce la vecchia dicitura con un piccolo "MNC" (gli originali non sono nel repository)."""
import cv2, numpy as np, pathlib
from PIL import Image, ImageDraw
from make_download_images import BG, MUTED, OUT, PHOTOS, W, credit
from PIL import ImageFont

font = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Regular.ttf", 26)

def save(im, slug, size):
    im.save(OUT / f"{slug}.jpg", quality=86, optimize=True, progressive=True)
    im.resize(size, Image.LANCZOS).save(OUT / f"{slug}.thumb.jpg", quality=80, optimize=True, progressive=True)

for slug, *_ in PHOTOS:
    im = Image.open(OUT / f"{slug}.jpg").convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1828, W, 1919), fill=BG)
    credit(d, font, W / 2, 1873, MUTED, 9)
    save(im, slug, (360, 640))

# canzone: sfondo a pergamena, si ricostruisce solo sotto i caratteri della vecchia dicitura
a = cv2.imread(str(OUT / "pordenone-nostra.jpg"))
thumb = Image.open(OUT / "pordenone-nostra.thumb.jpg").size
y0, y1, x0, x1 = 1232, 1254, 545, 660
grey = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
mask = np.zeros(a.shape[:2], np.uint8)
mask[y0:y1, x0:x1] = (grey.astype(int) < int(np.median(grey)) - 14) * 255
a = cv2.inpaint(a, cv2.dilate(mask, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA)
im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
credit(ImageDraw.Draw(im), font.font_variant(size=17), 590, 1243, MUTED, 6)
save(im, "pordenone-nostra", thumb)
