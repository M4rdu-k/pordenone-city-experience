#!/usr/bin/env python3
"""Icone del sito, logo e sfondi di /download dal kit PCE (tools/logo-kit, vettoriale). Il vecchio sigillo resta solo per la locandina del brano.
Uso: python3 tools/make_logo.py [poster.jpg della canzone, solo se da rigenerare]   (serve rsvg-convert, fonttools, uharfbuzz)"""
import io, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "logo-kit"))
import build as kit
ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO, SITE = ROOT / "assets/site/logo", ROOT / "assets/site"
seal = Image.open(LOGO / "sigillo.png").convert("RGBA")

def mark(size):
    return seal.resize((size, size), Image.LANCZOS)

def raster(svg, w):
    return Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(w)], input=svg.encode(), stdout=subprocess.PIPE, check=True).stdout))

def png(im, path):
    im.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(path, optimize=True)

def build():
    body, w, h = kit.monogramma(kit.AVORIO, kit.ORO)
    # riquadro quadrato: la testata riserva 40x40 al logo, le misure della pagina non cambiano
    raster(kit.svg(w, w, f'<g transform="translate(0 {(w - h) / 2:g})">{body}</g>'), 264).save(LOGO / "stemma.webp", quality=92, method=6)
    raster(kit.svg(*(lambda b, w, h: (w, h, b))(*kit.primario(kit.AVORIO, kit.ORO))), 800).save(LOGO / "full.webp", quality=86, method=6)
    png(raster(kit.icon(512, .86, 96), 192), LOGO / "icon.png")
    png(raster(kit.icon(512, .74), 180), LOGO / "apple.png")
    png(raster(kit.icon(512, .86, 96), 192), SITE / "pwa-192.png")
    png(raster(kit.icon(512, .86, 96), 512), SITE / "pwa-512.png")
    png(raster(kit.icon(512, .56), 512), SITE / "pwa-maskable-512.png")
    raster(kit.card(1200, 630, [("intestazione", 1040, 600, 315)], "blu", 110), 1200).convert("RGB").save(LOGO / "og.jpg", quality=88, optimize=True)
    for t in kit.TONI:
        for kind, src in (("storia", "storia-9x16"), ("post", "post-4x5")):
            im = raster(kit.card(*kit.SOCIAL[f"instagram/{src}-{t}"]), 1080).convert("RGB")
            out = SITE / "download" / f"logo-{kind}-{t}"
            im.save(f"{out}.jpg", quality=88, optimize=True, progressive=True)
            im.resize((360, im.height // 3), Image.LANCZOS).save(f"{out}.thumb.jpg", quality=84, optimize=True, progressive=True)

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
