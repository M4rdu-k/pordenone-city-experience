#!/usr/bin/env python3
"""Ventaglio di porfido in SVG ripetibile (stessa costruzione del logo): cubetti in quattro toni di blu. Scrive --pce-fan in tools/pce-skin.css."""
import pathlib, re
from math import pi
from urllib.parse import quote
CSS = pathlib.Path(__file__).resolve().parent / "pce-skin.css"
R, FUGA, TONI = 96, "#071b51", ("#1b3669", "#213e73", "#183060", "#27457c")
def tile():
    o = []
    for j in range(0, 4):
        for i in range(0, 3):
            x, y = i * 2 * R - (R if j % 2 else 0), j * R / 2
            if x - R >= 2 * R or x + R <= 0 or y - R >= R: continue
            o.append(f"<circle cx='{x}' cy='{y:g}' r='{R}' fill='{FUGA}' stroke='none'/>")
            for k in range(1, 6):
                r = R * (k - .5) / 5; n = max(6, round(2 * pi * r / (R * .25))); c = 2 * pi * r / n
                for t, (col, ogni, salto) in enumerate(zip(TONI, (1, 3, 4, 7), (0, 1, 2, 5))):
                    if ogni > n / 2: continue
                    off = f" stroke-dashoffset='{-(salto + (k + i + j) % ogni) * c:.1f}'" if ogni > 1 else ""
                    o.append(f"<circle cx='{x}' cy='{y:g}' r='{r:g}' stroke='{col}' stroke-dasharray='{c * .87:.1f} {c * (ogni - .87):.1f}'{off}/>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{2 * R}' height='{R}' fill='none' stroke-width='16.5'>" + "".join(o) + "</svg>"
if __name__ == "__main__":
    s, n = re.subn(r'--pce-fan:url\("[^"]*"\)', lambda m: '--pce-fan:url("data:image/svg+xml,' + quote(tile(), safe="=:/ '-.,()") + '")', CSS.read_text(encoding="utf8"))
    assert n == 1; CSS.write_text(s, encoding="utf8"); print("ok", len(tile()), "byte")
