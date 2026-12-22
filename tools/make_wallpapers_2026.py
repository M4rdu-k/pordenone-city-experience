#!/usr/bin/env python3
"""Sfondi 9:16 dalle foto e poster tipografici / ASCII / pixel art (9:16 e A4) per /xx/download.
Uso: python3 tools/make_wallpapers_2026.py <cartella con le foto già ritoccate (persone/oggetti rimossi, non versionate)>"""
import math, pathlib, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT, SRC = ROOT / "assets/site/download", pathlib.Path(sys.argv[1])
SITE = "www.pordenonecityexperience.com"
NAVY, GOLD, RED, CREAM, BLUE, INK = (15, 33, 61), (217, 178, 95), (203, 49, 38), (246, 241, 230), (0, 58, 158), (20, 17, 13)
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
SEAL = Image.open(ROOT / "assets/site/logo/bollo.png").convert("RGBA")

def F(name, size):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if name == "mono" else GF + name
    return ImageFont.truetype(path, size)
def serif(s): return F("cardo/Cardo-Regular.ttf", s)
def italic(s): return F("cardo/Cardo-Italic.ttf", s)
def anton(s): return F("anton/Anton-Regular.ttf", s)
def load(stem): return ImageOps.exif_transpose(Image.open(next(SRC.glob(stem + "*")))).convert("RGB")

def line(d, cx, y, text, font, fill, track=0):
    x = cx - (sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)) / 2
    for c in text:
        d.text((x, y), c, font=font, fill=fill, anchor="lm")
        x += d.textlength(c, font=font) + track

def fitted(im, text, box, fill, font=anton):
    """Testo che riempie esattamente il riquadro (x, y, w, h)."""
    f = font(400); l, t, r, b = f.getbbox(text)
    m = Image.new("L", (r - l, b - t)); ImageDraw.Draw(m).text((-l, -t), text, font=f, fill=255)
    x, y, w, h = map(round, box)
    im.paste(fill, (x, y), m.resize((w, h), Image.LANCZOS))

def signature(im, ink, accent, author="MNC · 2026"):
    """Sigillo piccolo, indirizzo e firma, centrati in basso."""
    W, H = im.size; k = W / 1080; d = ImageDraw.Draw(im)
    s = round(104 * k)
    mark = SEAL.resize((s, s), Image.LANCZOS)
    im.paste(mark, ((W - s) // 2, round(H - 222 * k)), mark)
    line(d, W / 2, H - 82 * k, SITE, italic(round(34 * k)), ink, k)
    line(d, W / 2, H - 38 * k, author, serif(round(19 * k)), accent, 5 * k)

def save(im, slug, q=85):
    im.save(OUT / f"{slug}.jpg", quality=q, optimize=True, progressive=True)
    ImageOps.fit(im, (360, 640), Image.LANCZOS).save(OUT / f"{slug}.thumb.jpg", quality=78, optimize=True, progressive=True)

# slug, foto, centratura
WALLS = [("natale-arco", "f118eda3", (.45, .5)), ("portici-luci", "4a3a53fd", (.5, .4)), ("galleria-biciclette", "fa365058", (.4, .5)),
         ("palazzo-orologio", "e4ea7b91", (.5, .4)), ("san-marco-noncello", "46e6673c", (.32, .5)),
         ("borgo-meduna", "a2a055c0", (.2, .5)), ("santissima", "ad94e8d1", (.4, .5))]

def walls():
    shade = Image.linear_gradient("L").resize((1080, 420)).point(lambda v: min(215, v * 1.35))
    for slug, stem, centre in WALLS:
        im = ImageOps.fit(load(stem), (1080, 1920), Image.LANCZOS, centering=centre)
        im.paste((8, 12, 24), (0, 1500), shade)
        signature(im, CREAM, GOLD, "foto MNC · 2026")
        save(im, slug)

# ---- poster: ognuno disegna su una tela W x H (9:16 oppure A4), lasciando libero il piede ----
def canvas(W, H, bg):
    return Image.new("RGB", (W, H), bg), W / 1080

def sillabario(W, H):
    im, k = canvas(W, H, CREAM)
    top, bottom = 90 * k, H - 260 * k
    words = ["PORDENONE"] * 7
    band = 100 * k
    h = (bottom - top - band) / 7
    for i, w in enumerate(words):
        fitted(im, w, (60 * k, top + i * h + (band if i > 3 else 0), 960 * k, h - 18 * k), RED if i == 3 else NAVY)
    d = ImageDraw.Draw(im)
    y = top + 4 * h - 9 * k + band / 2
    d.rectangle((0, y - 34 * k, W, y + 34 * k), fill=GOLD)
    line(d, W / 2, y, "PORTUS NAONIS · IL PORTO SUL NONCELLO", serif(round(34 * k)), INK, 3 * k)
    signature(im, INK, RED)
    return im

def quadrante(W, H):
    """Le parole della città disposte come l'orologio del Palazzo Comunale."""
    im, k = canvas(W, H, NAVY)
    cx, cy = W / 2, max((H - 230 * k) / 2 + 40 * k, 765 * k)  # in A4 il cerchio non deve finire sotto il titolo
    d = ImageDraw.Draw(im)
    def ring(text, r, size, fill):
        f = serif(round(size * k))
        widths = [f.getlength(c) for c in text]
        extra = (2 * math.pi * r * k - sum(widths)) / len(text)
        a = -math.pi / 2
        for c, w in zip(text, widths):
            a += (w + extra) / 2 / (r * k)
            g = Image.new("L", (round(size * 2 * k),) * 2)
            ImageDraw.Draw(g).text((g.width / 2, g.height / 2), c, font=f, fill=255, anchor="mm")
            g = g.rotate(-math.degrees(a + math.pi / 2), Image.BICUBIC)
            im.paste(fill, (round(cx + r * k * math.cos(a) - g.width / 2), round(cy + r * k * math.sin(a) - g.height / 2)), g)
            a += (w + extra) / 2 / (r * k)
    ring("CONTRADA MAGGIORE • PIAZZETTA CAVOUR • PIAZZA SAN MARCO • ", 480, 40, CREAM)
    ring("NONCELLO • MEDUNA • PORTICI • AFFRESCHI • FUMETTO • ", 405, 40, GOLD)
    ring("PORTUS NAONIS • PORTUS NAONIS • ", 325, 46, CREAM)
    for n in range(12):
        a = n * math.pi / 6 - math.pi / 2
        d.text((cx + 250 * k * math.cos(a), cy + 250 * k * math.sin(a)), str(n or 12), font=serif(round(52 * k)), fill=CREAM, anchor="mm")
    for a, r, w in ((-math.pi / 2 + .9, 150, 14), (-math.pi / 2 - .6, 205, 8)):
        d.line((cx, cy, cx + r * k * math.cos(a), cy + r * k * math.sin(a)), fill=GOLD, width=round(w * k))
    d.ellipse((cx - 26 * k, cy - 26 * k, cx + 26 * k, cy + 26 * k), fill=GOLD)
    fitted(im, "PORDENONE", (60 * k, 70 * k, 960 * k, 170 * k), CREAM)
    signature(im, CREAM, GOLD)
    return im

def ascii_art(stem, title, bg, ink, accent, centre, box=(0, 0, 1, 1)):
    """Foto resa con le lettere di PORDENONE: la luminosità decide peso e intensità del carattere."""
    def draw(W, H):
        im, k = canvas(W, H, bg)
        cols, cw = 90, 11.0 * k
        ch = cw * 1.55
        rows = int((H - 500 * k) / ch)
        photo = load(stem)
        photo = photo.crop(tuple(round(v * photo.size[i % 2]) for i, v in enumerate(box)))
        src = ImageOps.fit(photo, (round(cols * cw), round(rows * ch)), Image.LANCZOS, centering=centre).resize((cols, rows), Image.BOX)
        g = ImageOps.autocontrast(ImageOps.grayscale(src), 2)
        d, f = ImageDraw.Draw(im), F("mono", round(18 * k))
        ramps = " .':-=+*oxP#D@"
        x0 = (W - cols * cw) / 2
        for r in range(rows):
            for c in range(cols):
                red, _, blue = src.getpixel((c, r))
                if blue > red + 22: continue  # cielo
                v = g.getpixel((c, r)) / 255
                if bg == CREAM: v = (1 - v) ** .6
                i = int(v * (len(ramps) - 1))
                if not i: continue
                glyph = "PORDENONE"[(r * cols + c) % 9] if i > 7 else ramps[i]
                col = tuple(round(b + (a - b) * (.35 + .65 * v)) for a, b in zip(ink, bg))
                d.text((x0 + c * cw, 220 * k + r * ch), glyph, font=f, fill=col)
        fitted(im, title, (60 * k, 60 * k, 960 * k, 120 * k), accent)
        signature(im, ink, accent)
        return im
    return draw

def pixel_art(stem, title, caption, centre):
    """Foto ridotta a griglia di pixel con 20 colori, ingrandita senza sfumature."""
    def draw(W, H):
        im, k = canvas(W, H, INK)
        px = 8 * k
        cols, rows = 135, int((H - 260 * k) / px)
        src = ImageOps.fit(load(stem), (cols * 8, rows * 8), Image.LANCZOS, centering=centre).resize((cols, rows), Image.BOX)
        src = ImageEnhance.Color(ImageEnhance.Contrast(src).enhance(1.2)).enhance(1.35)
        src = src.quantize(20, Image.MEDIANCUT, dither=Image.NONE).convert("RGB")
        im.paste(src.resize((W, round(rows * px)), Image.NEAREST), (0, 0))
        def pix(text, y, width, fill):
            f = F("mono", 14); l, t, r, b = f.getbbox(text)
            m = Image.new("1", (r - l, b - t)); ImageDraw.Draw(m).text((-l, -t), text, font=f, fill=1)
            s = max(1, int(width * k / m.width)); m = m.resize((m.width * s, m.height * s), Image.NEAREST)
            x, y = (W - m.width) // 2, round(y * k)
            im.paste(INK, (x + s, y + s), m); im.paste(fill, (x, y), m)
        pix(title, 70, 940, CREAM)
        pix(caption, H / k - 350, 700, GOLD)
        signature(im, CREAM, GOLD)
        return im
    return draw

def peratoner(W, H):
    """Omaggio alla pasticceria: cornice di marmo (dalla facciata), vetrina ad arco, due medaglioni."""
    k = W / 1080
    def px(*v): return [round(n * k) for n in v]
    def crop(stem, box):
        p = load(stem)
        return p.crop(tuple(round(v * p.size[i % 2]) for i, v in enumerate(box)))
    tile = ImageOps.fit(crop("b85c6590", (.056, .15, .112, .46)), tuple(px(270, 480)), Image.LANCZOS)
    im = Image.new("RGB", (W, H))
    for x in range(0, W, tile.width):
        for y in range(0, H, tile.height):
            t = ImageOps.mirror(tile) if (x // tile.width) % 2 else tile
            im.paste(ImageOps.flip(t) if (y // tile.height) % 2 else t, (x, y))
    d = ImageDraw.Draw(im)
    bottom = H - round(14 * k)
    d.rectangle((*px(34, 34), W - round(34 * k), bottom), fill=CREAM, outline=GOLD, width=round(6 * k))
    wine = (122, 30, 28)
    line(d, W / 2, 98 * k, "PASTICCERIA · GELATERIA", serif(round(34 * k)), INK, 8 * k)
    line(d, W / 2, 225 * k, "Peratoner", ImageFont.truetype(str(ROOT / "tools/Federant-Regular.ttf"), round(190 * k)), wine)
    line(d, W / 2, 350 * k, "DAL 1873 · PORDENONE", serif(round(34 * k)), INK, 6 * k)
    x0, y0, x1 = px(100, 405, 980); y1 = H - round(420 * k); ry = round(130 * k)
    mask = Image.new("L", (x1 - x0, y1 - y0))
    m = ImageDraw.Draw(mask); m.ellipse((0, 0, x1 - x0 - 1, 2 * ry), fill=255); m.rectangle((0, ry, x1 - x0, y1 - y0), fill=255)
    # ritaglio largo quanto serve per avere l'insegna intera
    im.paste(ImageOps.fit(crop("b85c6590", (.05, .06 if H / k > 1700 else .1, .965, .8 if H / k > 1700 else .7)), mask.size, Image.LANCZOS, centering=(1, .2)), (x0, y0), mask)
    d.arc((x0, y0, x1, y0 + 2 * ry), 180, 360, fill=GOLD, width=round(8 * k))
    d.line((x0, y0 + ry, x0, y1, x1, y1, x1, y0 + ry), fill=GOLD, width=round(8 * k))
    size = round(300 * k)
    round_mask = Image.new("L", (size * 3,) * 2); ImageDraw.Draw(round_mask).ellipse((0, 0, size * 3, size * 3), fill=255)
    round_mask = round_mask.resize((size, size), Image.LANCZOS)
    for cx, stem, box in ((270, "77d6484d", (.03, .48, .77, .88)), (810, "63ae1222", (.1, .47, .57, .79))):
        x, y = round(cx * k) - size // 2, y1 - round(160 * k)
        d.ellipse((x - 14 * k, y - 14 * k, x + size + 14 * k, y + size + 14 * k), fill=CREAM, outline=GOLD, width=round(7 * k))
        im.paste(ImageOps.fit(crop(stem, box), (size, size), Image.LANCZOS), (x, y), round_mask)
    signature(im, INK, wine, "foto MNC · 2026")
    return im

ART = {
    "peratoner": peratoner,
    "sillabario": sillabario,
    "quadrante": quadrante,
    "ascii-san-marco": ascii_art("46e6673c", "SAN MARCO", NAVY, CREAM, GOLD, (.5, .3), (.1, .05, .65, .66)),
    "ascii-palazzo": ascii_art("e4ea7b91", "IL PALAZZO", CREAM, INK, RED, (.5, .35)),
    "pixel-santissima": pixel_art("ad94e8d1", "PORDENONE", "LA SANTISSIMA", (.4, .5)),
    "pixel-natale": pixel_art("f118eda3", "PORDENONE", "NATALE 2026", (.45, .5)),
}

if __name__ == "__main__":
    walls()
    for slug, draw in ART.items():
        save(draw(1080, 1920), "art-" + slug, 88)
        a4 = draw(2480, 3508)
        a4.save(OUT / f"art-{slug}-a4.jpg", quality=88, optimize=True, progressive=True, dpi=(300, 300))
    print("ok")
