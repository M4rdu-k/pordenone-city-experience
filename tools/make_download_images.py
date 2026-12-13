#!/usr/bin/env python3
"""Versioni 9:16 (1080x1920) delle foto con logo ufficiale, per /xx/download.
Uso: python3 tools/make_download_images.py <cartella con foto e logo> (originali non versionati)."""
import pathlib, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = pathlib.Path(sys.argv[1]), ROOT / "assets/site/download"
W, H, TOP, PH = 1080, 1920, 300, 1520
BG, GOLD, INK = (250, 247, 240), (196, 148, 58), (20, 28, 38)
# slug, file, taglio (alto, basso) per togliere i vecchi stemmi già stampati, centratura
PHOTOS = [
    ("palazzo-1911", "791f6110", (0, 1), (.5, .55)), ("casa-rossa-busetto", "ed2fb273", (0, 1), (.4, .5)),
    ("targa-porta-trevigiana", "ed47b9c3", (0, 1), (.5, .55)), ("stemma-affrescato", "9e7fb904", (0, 1), (.5, .5)),
    ("stemma-dettaglio", "3ab88246", (0, 1), (.5, .35)), ("cantieri", "9cbcafea", (0, 1), (.35, .5)),
    ("campanile-municipio", "1d9ac723", (0, 1), (.6, .3)), ("contrada-maggiore", "10a119f3", (0, .842), (.5, .4)),
    ("duomo-campanile", "f463da0d", (0, .8), (.5, .4)), ("piazzetta-bn", "d4432a57", (.197, 1), (.55, .6)),
    ("piazzetta-colore", "5a7059ac", (.197, 1), (.55, .6)), ("palazzo-comunale-bn", "fdf75959", (.117, 1), (.45, .2)),
    ("palazzo-comunale-colore", "34afeb9b", (.117, 1), (.45, .2)), ("portici-affrescati", "fc8bcc5f", (.175, 1), (.5, .4)),
    ("fontana-leoni", "4664a2aa", (.14, 1), (.5, .3)), ("selciato", "ffe97236", (.205, 1), (.5, .5)),
    ("auto-epoca-miro", "4eb05fd2", (0, .855), (.5, .2)), ("concattedrale-san-marco", "eaede425", (.155, 1), (.5, .2)),
    ("campanile-san-marco", "95417617", (.185, 1), (.5, .0)),
]

POSTERS = {"contrada-maggiore", "duomo-campanile"}

def find(stem):
    return next(SRC.glob(stem + "*"))

def logo():
    im = Image.open(find("0668ce30")).convert("RGBA")
    flat = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    box = ImageChops.difference(flat, Image.new("RGB", im.size, "white")).convert("L").point(lambda p: 255 if p > 12 else 0).getbbox()
    mark = ImageOps.contain(flat.crop(box), (940, 230), Image.LANCZOS)
    # sfondo bianco del file -> colore della fascia (moltiplicazione)
    return ImageChops.multiply(mark, Image.new("RGB", mark.size, BG))

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    mark = logo()
    font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 27)
    for slug, stem, (a, b), centre in PHOTOS:
        im = ImageOps.exif_transpose(Image.open(find(stem))).convert("RGB")
        im = im.crop((0, round(im.height * a), im.width, round(im.height * b)))
        canvas = Image.new("RGB", (W, H), BG)
        canvas.paste(mark, ((W - mark.width) // 2, (TOP - mark.height) // 2))
        if slug in POSTERS:  # i testi del manifesto arrivano ai bordi: niente ritaglio
            photo = ImageOps.pad(im, (W, PH), Image.LANCZOS, color=im.getpixel((4, 4)))
        else:
            photo = ImageOps.fit(im, (W, PH), Image.LANCZOS, centering=centre)
        canvas.paste(photo, (0, TOP))
        d = ImageDraw.Draw(canvas)
        for y in (TOP - 6, TOP + PH + 1):
            d.rectangle((0, y, W, y + 5), fill=GOLD)
        d.text((W / 2, (TOP + PH + H) / 2 + 3), "Realizzata da MNC · curatore del sito", font=font, fill=INK, anchor="mm")
        canvas.save(OUT / f"{slug}.jpg", quality=82, optimize=True, progressive=True)
        canvas.resize((360, 640), Image.LANCZOS).save(OUT / f"{slug}.thumb.jpg", quality=78, optimize=True, progressive=True)
        assert Image.open(OUT / f"{slug}.jpg").size == (W, H)

if __name__ == "__main__":
    build(); print(len(PHOTOS), "immagini in", OUT)
