#!/usr/bin/env python3
"""4 loghi delle fonti di notizie locali -> riquadri tutti 480x240 (WebP)."""
import sys
from PIL import Image, ImageFilter
import numpy as np
W, H = 480, 240
def bbox(im, bg, tol=40, box=None):
    a = np.asarray(im.convert("RGB")).astype(int)
    d = np.abs(a - np.array(bg)).sum(2) > tol
    if box: m = np.zeros_like(d); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = d[y0:y1, x0:x1]; d = m
    ys, xs = np.where(d); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
def fit(im, w, h, resample=Image.LANCZOS):
    s = min(w / im.width, h / im.height); return im.resize((round(im.width * s), round(im.height * s)), resample)
def on_white(logo, maxw, maxh):
    t = Image.new("RGB", (W, H), "white"); l = fit(logo, maxw, maxh); t.paste(l, ((W - l.width) // 2, (H - l.height) // 2)); return t
src = dict(zip(["today", "oggi", "gazzettino", "messaggero"], sys.argv[1:5]))
out = sys.argv[5]
# Pordenone Today: banda rossa sopra, bianco sotto; si estende ai lati
im = Image.open(src["today"]).convert("RGB"); red = im.getpixel((5, 5)); split = next(y for y in range(im.height) if sum(im.getpixel((5, y))) > 700)
l = fit(im, W, H); t = Image.new("RGB", (W, H), "white")
sy = next(y for y in range(l.height) if sum(l.getpixel((2, y))) > 720)   # riga in cui il logo passa da rosso a bianco
red = l.getpixel((l.width // 2, 4)); sy = next(y for y in range(l.height) if sum(l.getpixel((l.width // 2 - 150, y))) > 720) if False else sy; t.paste(Image.new("RGB", (W, sy), red), (0, 0)); t.paste(l, ((W - l.width) // 2, (H - l.height) // 2)); t.save(out + "/news-pordenone-today.webp", quality=90, method=6)
# Pordenone Oggi: riempie il riquadro (cover), come nell'immagine originale
im = Image.open(src["oggi"]).convert("RGB"); s = max(W / im.width, H / im.height)
c = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); x = (c.width - W) // 2; y = (c.height - H) // 2 + 6
c.crop((x, y, x + W, y + H)).filter(ImageFilter.UnsharpMask(1.2, 60, 2)).save(out + "/news-pordenone-oggi.webp", quality=90, method=6)
# Il Gazzettino: ritaglio del solo logo
im = Image.open(src["gazzettino"]).convert("RGB"); b = bbox(im, (255, 255, 255), 120, (30, 30, 700, 150)); pad = 4
on_white(im.crop((b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)), 440, 130).save(out + "/news-il-gazzettino.webp", quality=92, method=6)
# Messaggero Veneto
im = Image.open(src["messaggero"]).convert("RGB"); b = bbox(im, (255, 255, 255), 90, (12, 0, im.width, im.height)); pad = 6   # 12px a sinistra: filo scuro presente nell'originale
on_white(im.crop((b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)), 440, 130).save(out + "/news-messaggero-veneto.webp", quality=92, method=6)
