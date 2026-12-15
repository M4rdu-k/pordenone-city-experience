#!/usr/bin/env python3
"""Poster tipografici vettoriali 9:16 a tema Pordenone, per /xx/download.
Il testo è convertito in tracciati (SVG autonomo, senza font esterni); il JPG è il render dell'SVG.
Uso: python3 tools/make_posters.py   (richiede fontTools, uharfbuzz, playwright; font OFL di sistema)"""
import io, math, pathlib
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/site/download"
W, H = 1080, 1920
NAVY, GOLD, RED, CREAM, BLUE, INK = "#0c1f3d", "#e0ac33", "#c8101c", "#f6f1e6", "#003a9e", "#14110d"
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
FONTS = {"anton": GF + "anton/Anton-Regular.ttf", "cardo": GF + "cardo/Cardo-Regular.ttf",
         "italic": GF + "cardo/Cardo-Italic.ttf", "inter": "/usr/share/fonts/opentype/inter/Inter-Medium.otf"}
_cache = {}

def font(name):
    if name not in _cache:
        data = pathlib.Path(FONTS[name]).read_bytes()
        tt = TTFont(io.BytesIO(data))
        _cache[name] = (hb.Font(hb.Face(data)), tt.getGlyphSet(), tt.getGlyphOrder(), tt["head"].unitsPerEm, tt["OS/2"].sCapHeight)
    return _cache[name]

def shape(s, f):
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(font(f)[0], buf)
    return list(zip(buf.glyph_infos, buf.glyph_positions))

def width(s, f, size, track=0):
    return sum(p.x_advance for _, p in shape(s, f)) * size / font(f)[3] + track * (len(s) - 1)

def text(s, f, size, x, y, fill, anchor="middle", track=0, fit=None, cap=None):
    """Testo -> <path>. fit: larghezza esatta; cap: altezza delle maiuscole (compone il carattere in altezza)."""
    if fit:
        size *= (fit - track * (len(s) - 1)) / (width(s, f, size, track) - track * (len(s) - 1))
    _, glyphs, order, upm, caps = font(f)
    k, total, d = size / upm, width(s, f, size, track), []
    ky = cap / caps if cap else k
    cx = x - {"start": 0, "middle": total / 2, "end": total}[anchor]
    for info, pos in shape(s, f):
        pen = SVGPathPen(glyphs, lambda v: f"{v:.0f}")
        glyphs[order[info.codepoint]].draw(pen)
        if pen.getCommands():
            d.append(f'<path transform="translate({cx + pos.x_offset * k:.1f} {y}) scale({k:.5f} {-ky:.5f})" d="{pen.getCommands()}"/>')
        cx += pos.x_advance * k + track
    return f'<g fill="{fill}">{"".join(d)}</g>'

def mark(x=920, y=64, s=96):
    """Logo minimale: scudo della città in un anello d'oro (coordinate 0..100)."""
    shield = "M24 22H76V58C76 74 64 84 50 84S24 74 24 58Z"
    return (f'<g transform="translate({x} {y}) scale({s / 100})">'
            f'<circle cx="50" cy="50" r="48" fill="{NAVY}" stroke="{GOLD}" stroke-width="3"/>'
            f'<clipPath id="sc"><path d="{shield}"/></clipPath><g clip-path="url(#sc)"><path fill="#e30613" d="M20 20h60v70H20z"/>'
            f'<path fill="#fff" d="M20 44h60v14H20z"/><path fill="{GOLD}" d="M32 45l6-4v27l-6-4zM68 45l-6-4v27l6 4z"/>'
            f'<path fill="#fff" stroke="#000" stroke-width="1.2" d="M38 68V36l4-3v3l5-3v-4l3-2 3 2v4l5 3v-3l4 3v32h-4V47c0-11-16-11-16 0v21z"/>'
            f'<path fill="{BLUE}" d="M20 71q5 5 10 0t10 0 10 0 10 0 10 0 10 0V90H20z"/>'
            f'<path fill="none" stroke="#fff" stroke-width="2" d="M20 76q5 5 10 0t10 0 10 0 10 0 10 0 10 0"/></g>'
            f'<path fill="none" stroke="#000" stroke-width="1.6" d="{shield}"/></g>')

def svg(title, bg, body, ink):
    foot = text("MNC", "cardo", 26, W / 2, 1874, ink, track=9)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">'
            f'<title>{title}</title><rect width="{W}" height="{H}" fill="{bg}"/>{body}{mark()}{foot}</svg>')

def waves(y, rows, gap, colour, amp=22, sw=10):
    return "".join(f'<path fill="none" stroke="{colour}" stroke-width="{max(2, sw - i)}" d="M-60 {y + i * gap}q60 {-amp} 120 0' + " t120 0" * 9 + '"/>' for i in range(rows))

def portus():
    b = text("IL NOME DELLA CITTÀ", "inter", 26, 80, 120, INK, "start", 6)
    b += text("Portus", "cardo", 300, W / 2, 520, NAVY, fit=920) + text("Naonis", "cardo", 300, W / 2, 800, NAVY, fit=920)
    b += f'<path stroke="{GOLD}" stroke-width="6" d="M80 890H1000"/>'
    b += text("il porto sul Noncello", "italic", 76, W / 2, 1010, RED)
    b += waves(1140, 12, 52, BLUE, 30, 14)
    return "PORTUS NAONIS, il porto sul Noncello", svg("Portus Naonis", CREAM, b + f'<rect y="1800" width="{W}" height="120" fill="{CREAM}"/>', INK)

def noncello():
    shades = ["#f6f1e6", "#cfe0ff", "#9fc0ff", "#6d9cf2", "#4a7fe0", "#3468c9", "#2754ab", "#1e438c"]
    b = text("IL FIUME DI", "inter", 30, 80, 130, GOLD, "start", 8)
    word = "NONCELLO"
    size = 920 / width(word, "anton", 1)
    for row, colour in enumerate(shades):
        x = 80
        for i, ch in enumerate(word):
            dy = math.sin(i * .8 + row * .7) * 18
            b += text(ch, "anton", size, x, round(360 + row * 192 + dy, 1), colour, "start", cap=146)
            x += width(ch, "anton", size)
    b += text("Pordenone", "italic", 64, W / 2, 1810, CREAM)
    return "NONCELLO, il fiume di Pordenone", svg("Noncello", NAVY, b, CREAM)

def sillabe():
    b = ""
    for i, (s, c) in enumerate([("POR", CREAM), ("DE", GOLD), ("NO", CREAM), ("NE", GOLD)]):
        b += text(s, "anton", 300, 80, 530 + i * 360, c, "start", fit=920, cap=320)
    b += text("45°57′ N   12°39′ E", "inter", 30, 80, 130, CREAM, "start", 3)
    b += text("Friuli Venezia Giulia", "italic", 60, W / 2, 1795, CREAM)
    return "PORDENONE scomposta in sillabe, Friuli Venezia Giulia", svg("Pordenone", RED, b, CREAM)

def portici():
    b = text("Sotto i", "italic", 150, 80, 330, CREAM, "start") + text("PORTICI", "anton", 300, 80, 660, CREAM, "start", fit=920)
    for i, col in enumerate(["#f0c56a", "#f6f1e6", "#e79a6b"]):
        x = 80 + i * 320
        b += f'<path fill="{col}" d="M{x} 1560V990a140 140 0 0 1 280 0V1560z"/><path fill="{INK}" d="M{x + 46} 1560V1010a94 94 0 0 1 188 0V1560z"/>'
        b += f'<g transform="rotate(-90 {x + 140} 1290)">{text(["PASSEGGIARE", "GUARDARE", "SOSTARE"][i], "anton", 84, x + 140, 1320, col, track=10)}</g>'
    b += f'<path stroke="{CREAM}" stroke-width="10" d="M60 1565H1020"/>'
    b += text("CORSO VITTORIO EMANUELE II", "inter", 40, W / 2, 1680, CREAM, fit=920, track=6)
    return "Sotto i PORTICI di Corso Vittorio Emanuele II: passeggiare, guardare, sostare", svg("Portici", "#8d3a22", b, CREAM)

def affreschi():
    cols, b = [RED, GOLD, NAVY, "#2f7d5b", "#b85c38", BLUE], ""
    for r in range(9):
        for c in range(8):
            x, y, col = c * 135 + 67, r * 135 + 290, cols[(r * 3 + c * 5 + r * c) % len(cols)]
            b += f'<path fill="{col}" d="M{x} {y - 62}l62 62-62 62-62-62z"/>' if (r + c) % 2 else f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="{col}" stroke-width="16"/>'
    b += f'<rect x="60" y="690" width="960" height="520" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>'
    b += text("La città", "italic", 160, W / 2, 860, INK) + text("DIPINTA", "anton", 270, W / 2, 1160, RED, fit=840, cap=230)
    b += text("Facciate affrescate", "italic", 70, W / 2, 1610, INK) + text("NEL CENTRO STORICO DI PORDENONE", "inter", 30, W / 2, 1700, INK, track=5)
    return "La città DIPINTA: facciate affrescate nel centro storico di Pordenone", svg("La città dipinta", CREAM, b, INK)

def campanile():
    """Calligramma: il campanile fatto di parole giustificate."""
    b = f'<path stroke="{GOLD}" stroke-width="8" d="M540 190v90M515 222h50"/>'
    for i, (s, w) in enumerate([("SAN", 130), ("MARCO", 230), ("CAMPANILE", 360), ("PORDENONE", 520)]):
        b += text(s, "anton", 60, W / 2, [350, 440, 540, 660][i], CREAM, fit=w, cap=70)
    b += f'<path stroke="{GOLD}" stroke-width="8" d="M260 700H820"/>'
    y = 760
    for row in ["CONCATTEDRALE", "PIAZZA SAN MARCO", "CENTRO STORICO", "PIETRA E MATTONI", "SOPRA I TETTI", "SOPRA I PORTICI", "IN RIVA AL NONCELLO", "PORTUS NAONIS", "CUORE ANTICO", "PORDENONE"]:
        b += text(row, "anton", 60, W / 2, y + 66, CREAM, fit=520, cap=64)
        y += 92
    b += f'<path fill="{GOLD}" d="M240 {y + 24}h600v18H240zM180 {y + 56}h720v18H180z"/>'
    return "Il campanile di San Marco composto con le parole della città", svg("Campanile di San Marco", NAVY, b, CREAM)

def cultura():
    b = text("PORDENONE", "anton", 200, 80, 390, NAVY, "start", fit=920, cap=170)
    b += text("20", "anton", 800, W / 2, 1010, NAVY, fit=920, cap=560) + text("27", "anton", 800, W / 2, 1620, CREAM, fit=920, cap=560)
    b += text("Capitale italiana della cultura", "italic", 70, W / 2, 1745, NAVY, fit=920)
    return "PORDENONE 2027, Capitale italiana della cultura", svg("Pordenone 2027", GOLD, b, NAVY)

def pittore():
    b = f'<rect x="50" y="200" width="980" height="1590" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    b += text("il", "italic", 190, W / 2, 470, CREAM) + text("Porde", "cardo", 340, W / 2, 800, CREAM, fit=880) + text("none", "cardo", 340, W / 2, 1080, CREAM, fit=880)
    b += text("PITTORE", "inter", 54, W / 2, 1250, GOLD, track=34)
    b += f'<path stroke="{GOLD}" stroke-width="4" d="M390 1330h300"/>'
    b += text("Giovanni Antonio de’ Sacchis", "italic", 66, W / 2, 1460, CREAM) + text("1483/1484 – 1539", "cardo", 56, W / 2, 1570, CREAM)
    b += text("maestro del Rinascimento", "italic", 50, W / 2, 1690, GOLD)
    return "Il Pordenone, pittore: Giovanni Antonio de’ Sacchis, 1483/1484–1539", svg("Il Pordenone pittore", "#4a0f17", b, CREAM)

def mandi():
    b = text("IN FRIULANO SI DICE", "inter", 28, 80, 130, GOLD, "start", 7)
    b += text("Mandi", "anton", 700, W / 2, 1000, CREAM, fit=920, cap=640)
    b += f'<path stroke="{GOLD}" stroke-width="6" d="M80 1110H1000"/>'
    b += text("ciao, e arrivederci", "italic", 80, W / 2, 1240, CREAM)
    b += text("da", "italic", 70, W / 2, 1500, GOLD) + text("PORDENONE", "anton", 200, W / 2, 1690, GOLD, fit=920, cap=150)
    return "MANDI, ciao e arrivederci in friulano, da Pordenone", svg("Mandi da Pordenone", "#7a1020", b, CREAM)

def teatro():
    b = ""
    for i in range(9):
        b += f'<path fill="{"#8f1020" if i % 2 else "#b3162a"}" d="M{i * 120} 0h120V1460q-60 -60 -120 0z"/>'
    b += f'<rect y="0" width="{W}" height="150" fill="{NAVY}"/><path stroke="{GOLD}" stroke-width="8" d="M0 150H1080"/>'
    b += text("SIPARIO SU PORDENONE", "inter", 30, 480, 96, GOLD, track=9, fit=700)
    b += f'<rect x="70" y="560" width="940" height="560" fill="{NAVY}" stroke="{GOLD}" stroke-width="6"/>'
    b += text("Teatro", "italic", 150, W / 2, 740, CREAM) + text("VERDI", "anton", 330, W / 2, 1060, GOLD, fit=820, cap=260)
    b += f'<rect y="1460" width="{W}" height="460" fill="{INK}"/><path stroke="{GOLD}" stroke-width="6" d="M0 1466H1080"/>'
    b += text("Si spengono le luci,", "italic", 74, W / 2, 1620, CREAM) + text("comincia la città.", "italic", 74, W / 2, 1720, GOLD)
    return "Teatro VERDI: sipario su Pordenone", svg("Teatro Verdi", INK, b, CREAM)

POSTERS = {"portus-naonis": portus, "noncello": noncello, "sillabe": sillabe, "portici": portici,
           "citta-dipinta": affreschi, "campanile": campanile, "pordenone-2027": cultura, "il-pordenone": pittore, "mandi": mandi, "teatro-verdi": teatro}

def build():
    with sync_playwright() as p:
        browser = p.chromium.launch(); page = browser.new_page(viewport={"width": W, "height": H})
        for slug, make in POSTERS.items():
            _, source = make()
            (OUT / f"poster-{slug}.svg").write_text(source, encoding="utf8")
            page.goto((OUT / f"poster-{slug}.svg").as_uri())
            im = Image.open(io.BytesIO(page.screenshot(type="png"))).convert("RGB")
            assert im.size == (W, H)
            im.save(OUT / f"poster-{slug}.jpg", quality=88, optimize=True, progressive=True)
            im.resize((360, 640), Image.LANCZOS).save(OUT / f"poster-{slug}.thumb.jpg", quality=80, optimize=True, progressive=True)
        browser.close()

if __name__ == "__main__":
    build(); print(len(POSTERS), "poster in", OUT)
