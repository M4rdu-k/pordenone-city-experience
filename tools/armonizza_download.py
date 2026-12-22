#!/usr/bin/env python3
"""Poster e tavole di /download nei colori del tondo PCE. Una tantum: per rifarlo, ripartire dai file del commit 52795bb."""
import pathlib, re, sys
import numpy as np
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ritocca_logo import OUT, raster, save
BASE = {"#0c1f3d": "#0f213d", "#071b51": "#0f213d", "#c8101c": "#cb3126", "#e0ac33": "#d9b25f"}
SVG = {**BASE, "#2f7d5b": "#357a3c", "#003a9e": "#23467a", "#b85c38": "#cb3126", "#14110d": "#0a1729", "#05143d": "#0a1729", "#1d4288": "#23467a",
       "#b3162a": "#cb3126", "#8f1020": "#a5251c", "#7a1020": "#8f2019", "#4a0f17": "#6e1712",
       "#8d3a22": "#0f213d", "#f0c56a": "#d9b25f", "#e79a6b": "#cb3126",
       "#cfe0ff": "#e3e8f3", "#9fc0ff": "#bcc7e1", "#6d9cf2": "#95a6cf", "#4a7fe0": "#7085ba", "#3468c9": "#5069a6", "#2754ab": "#3a5595", "#1e438c": "#2b4684"}
ART = ["art-ascii-palazzo", "art-ascii-san-marco", "art-quadrante", "art-sillabario"]
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)

def recolour(im):
    a = np.asarray(im.convert("RGB"), np.float32); out = a.copy()
    for old, new in BASE.items():
        o, n = rgb(old), rgb(new); d = np.linalg.norm(a - o, axis=2)
        w = np.clip((40 - d) / 15, 0, 1) * (d < np.linalg.norm(a - n, axis=2))
        out += w[..., None] * (n - o)
    return Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8))

def main():
    for p in sorted(OUT.glob("poster-*.svg")):
        s = p.read_text(encoding="utf8"); t = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: SVG.get(m[0].lower(), m[0]), s)
        if t == s: continue
        p.write_text(t, encoding="utf8"); j = p.with_suffix(".jpg"); im = raster(t, 1080).convert("RGB"); save(im, j, Image.open(j))
        th = j.with_name(j.stem + ".thumb.jpg"); save(im.resize((360, 640), Image.LANCZOS), th, Image.open(th))
    for n in ART + [a + "-a4" for a in ART] + ["murale-re-bianco"]:
        for p in (OUT / f"{n}.jpg", OUT / f"{n}.thumb.jpg"):
            if not p.exists(): continue
            src = Image.open(p); src.load(); im = recolour(src)
            px = np.asarray(src.convert("RGB"), np.float32)[::4, ::4]  # si riscrive solo se i vecchi colori ci sono davvero
            if max((np.linalg.norm(px - rgb(o), axis=2) < 9).mean() for o in BASE) > .005: save(im, p, src)

if __name__ == "__main__": main()
