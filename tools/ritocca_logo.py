#!/usr/bin/env python3
"""Immagini di /download: il vecchio sigillo diventa il logo PCE. Una tantum sui JPG pubblicati (gli originali non sono nel repository).
Testata crema: logo completo. Sigillo in basso: bollo blu con PCE, stesso centro. Poster: ridisegnati dall'SVG, senza perdita."""
import io, pathlib, re, subprocess, sys
from PIL import Image, JpegImagePlugin
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "logo-kit"))
import build as kit
SITE = HERE.parent / "assets/site"; OUT = SITE / "download"
CREMA = "#faf7f0"

def raster(svg, w):
    return Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(w)], input=svg.encode(), stdout=subprocess.PIPE, check=True).stdout)).convert("RGBA")

def bollo_svg():
    """Bollo tondo in coordinate 0..100."""
    body, w, h = kit.monogramma(kit.AVORIO, kit.ORO); k = 70 / w
    return (f'<circle cx="50" cy="50" r="50" fill="{kit.ORO}"/><circle cx="50" cy="50" r="48" fill="{kit.BLU}"/>'
            f'<g transform="translate(15 {47.5 - h * k / 2:.2f}) scale({k:.5f})">{body}</g>')

def save(im, path, src):
    # stesse tabelle di compressione dell'originale: i blocchi non toccati restano praticamente identici
    im.save(path, qtables=src.quantization, subsampling=JpegImagePlugin.get_sampling(src), optimize=True, progressive=True)

def main():
    bollo = kit.svg(100, 100, bollo_svg())
    raster(bollo, 512).save(SITE / "logo/bollo.png", optimize=True)
    body, w, h = kit.primario(kit.BLU, kit.OCRA); logo = raster(kit.svg(w, h, body), 280)
    logo.save(SITE / "logo/testata.png", optimize=True)
    n = {}
    for p in sorted(OUT.glob("*.jpg")):
        if ".thumb" in p.name or p.name.startswith(("logo-", "poster-", "video-", "murale-re-bianco")): continue  # il murale non ha mai avuto il sigillo
        src = Image.open(p); im = src.convert("RGB"); W, H = im.size
        if p.stem == "pordenone-nostra": spot = (378, 112, 184)
        elif p.name.startswith("art-") or p.stem in WALLS: k = W / 1080; spot = (W / 2, H - 170 * k, 110 * k)
        elif max(abs(a - b) for a, b in zip(im.getpixel((200, 150)), (250, 247, 240))) < 12:
            im.paste(CREMA, (300, 0, 780, 289)); im.paste(logo, ((W - logo.width) // 2, 22), logo); spot = None
        else: spot = (540, 1707, 158)
        if spot:
            x, y, d = spot; b = raster(bollo, round(d)); im.paste(b, (round(x - d / 2), round(y - d / 2)), b)
        n[bool(spot)] = n.get(bool(spot), 0) + 1
        save(im, p, src)
        t = p.with_name(p.stem + ".thumb.jpg")
        if t.exists():
            ts = Image.open(t); save(im.resize(ts.size, Image.LANCZOS) if W / H < .6 else im, t, ts)
    for p in sorted(OUT.glob("poster-*.svg")):
        s = p.read_text(encoding="utf8")
        s, c = re.subn(r'<g transform="translate\(920 64\) scale\(0\.96\)">.*?(?=<g fill="[^"]*"><path transform="translate\([\d.]+ 1874\))', lambda m: f'<g transform="translate(920 64) scale(0.96)">{bollo_svg()}</g>', s, flags=re.S)
        assert c == 1, p.name
        p.write_text(s, encoding="utf8")
        j = p.with_suffix(".jpg"); im = raster(s, 1080).convert("RGB"); save(im, j, Image.open(j))
        t = j.with_name(j.stem + ".thumb.jpg"); save(im.resize((360, 640), Image.LANCZOS), t, Image.open(t))
    print("bolli", n.get(True), "testate", n.get(False), "poster", len(list(OUT.glob("poster-*.svg"))))

WALLS = {"natale-arco", "portici-luci", "galleria-biciclette", "palazzo-orologio", "san-marco-noncello", "borgo-meduna", "santissima"}
if __name__ == "__main__": main()
