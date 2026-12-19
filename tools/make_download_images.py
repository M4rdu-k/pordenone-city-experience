#!/usr/bin/env python3
"""Versioni 9:16 (1080x1920) delle foto con logo ufficiale, per /xx/download.
Uso: python3 tools/make_download_images.py <cartella con foto e logo> (originali non versionati)."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "."), ROOT / "assets/site/download"
W, H, TOP, PH = 1080, 1920, 300, 1520
CREDIT, MUTED = "MNC", (110, 92, 58)
BG, GOLD = (250, 247, 240), (196, 148, 58)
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
    ("peratoner-interno-rosso", "90ea22f0", (0, 1), (.5, .3)), ("leone-ghirlande", "bbe45dde", (0, .55), (.5, .0)),
    ("cassa-di-risparmio", "0b60932e", (0, 1), (.5, .35)), ("portici-panchina", "8295dd9f", (0, 1), (.5, .5)),
    ("campanile-mattoni", "a11173a9", (0, 1), (.5, .5)), ("san-marco-cielo-uno", "2f6359da", (0, 1), (.5, .5)),
    ("san-marco-cielo-due", "b48eaa93", (0, 1), (.5, .5)), ("fiume-inverno", "ee8aad8c", (0, 1), (.5, .5)),
    ("ponte-bagnato", "23ae4c09", (0, 1), (.5, .5)), ("viole-acqua", "7d03f74a", (0, 1), (.5, .5)),
    ("gabbiano-riviera", "8ce4e342", (0, 1), (.5, .5)),
]

POSTERS = {"contrada-maggiore", "duomo-campanile"}

def find(stem):
    return next(SRC.glob(stem + "*"), None)

def logo():
    seal = Image.open(ROOT / "assets/site/logo/sigillo.png").convert("RGBA").resize((272, 272), Image.LANCZOS)
    return seal

def credit(d, font, cx, y, fill, track):
    """Dicitura piccola e spaziata, centrata."""
    x = cx - (sum(d.textlength(c, font=font) for c in CREDIT) + track * (len(CREDIT) - 1)) / 2
    for c in CREDIT:
        d.text((x, y), c, font=font, fill=fill, anchor="lm")
        x += d.textlength(c, font=font) + track

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    mark = logo()
    font = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Regular.ttf", 26)
    for slug, stem, (a, b), centre in PHOTOS:
        if find(stem) is None: continue  # originale non presente in questa cartella: resta il file già pubblicato
        im = ImageOps.exif_transpose(Image.open(find(stem))).convert("RGB")
        im = im.crop((0, round(im.height * a), im.width, round(im.height * b)))
        canvas = Image.new("RGB", (W, H), BG)
        canvas.paste(mark, ((W - mark.width) // 2, (TOP - 6 - mark.height) // 2), mark)
        if slug in POSTERS:  # i testi del manifesto arrivano ai bordi: niente ritaglio
            photo = ImageOps.pad(im, (W, PH), Image.LANCZOS, color=im.getpixel((4, 4)))
        else:
            photo = ImageOps.fit(im, (W, PH), Image.LANCZOS, centering=centre)
        canvas.paste(photo, (0, TOP))
        d = ImageDraw.Draw(canvas)
        for y in (TOP - 6, TOP + PH + 1):
            d.rectangle((0, y, W, y + 5), fill=GOLD)
        credit(d, font, W / 2, (TOP + PH + H) / 2 + 3, MUTED, 9)
        canvas.save(OUT / f"{slug}.jpg", quality=82, optimize=True, progressive=True)
        canvas.resize((360, 640), Image.LANCZOS).save(OUT / f"{slug}.thumb.jpg", quality=78, optimize=True, progressive=True)
        assert Image.open(OUT / f"{slug}.jpg").size == (W, H)

if __name__ == "__main__":
    build(); print(sum(find(p[1]) is not None for p in PHOTOS), "immagini in", OUT)
