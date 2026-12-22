#!/usr/bin/env python3
"""Video di /download: i quadri col vecchio stemma diventano le stesse foto col logo nuovo. Una tantum: per rifarlo, ripartire dai video del commit 52795bb.
Uso: python3 tools/aggiorna_video.py <cartella con i video originali>"""
import pathlib, subprocess, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ritocca_logo import OUT, kit, raster
SRC, W, H = pathlib.Path(sys.argv[1]), 1080, 1920
# (primo fotogramma, ultimo, immagine), contando da 1
SHOTS = {
    "video-fontana-colore": [(167, 172, "TONDO"), (173, 174, "duomo-campanile"), (175, 180, "piazzetta-colore"), (181, 182, "contrada-maggiore"), (183, 184, "palazzo-comunale-bn"),
                             (185, 186, "palazzo-comunale-colore"), (187, 188, "portici-affrescati"), (189, 190, "TONDO"), (191, 192, "fontana-leoni"), (193, 194, "auto-epoca-miro")],
    "video-bianco-nero": [(55, 56, "TONDO"), (57, 58, "contrada-maggiore"), (59, 60, "piazzetta-bn"), (61, 62, "duomo-campanile"), (63, 66, "piazzetta-bn"), (67, 70, "palazzo-comunale-bn"), (71, 72, "portici-affrescati"),
                          (73, 74, "fontana-leoni"), (75, 76, "selciato"), (77, 80, "auto-epoca-miro"), (81, 82, "concattedrale-san-marco"), (83, 86, "campanile-san-marco"), (87, 88, "TONDO"), (93, 106, "TONDO")],
}

def still(name, grey):
    if name == "TONDO":
        im = Image.new("RGB", (W, H), "#071b51"); t = raster(kit.svg(1000, 1000, kit.tondo()[0]), 900); im.paste(t, (90, 510), t)
    else: im = Image.open(OUT / f"{name}.jpg").convert("RGB")
    assert im.size == (W, H), name
    return (im.convert("L").convert("RGB") if grey else im).tobytes()

for v, shots in SHOTS.items():
    read = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC / f"{v}.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    write = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow",
                              "-b:v", "6M", "-maxrate", "9M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", OUT / f"{v}.mp4"], stdin=subprocess.PIPE)
    n = 0; cache = {}
    while len(f := read.stdout.read(W * H * 3)) == W * H * 3:
        n += 1
        hit = next(((a, name) for a, b, name in shots if a <= n <= b), None)
        # nel bianco e nero la chiusura (quadro lungo) resta a colori
        if hit: f = cache.setdefault(hit, None) or cache.__setitem__(hit, still(hit[1], v == "video-bianco-nero" and hit[0] != 93)) or cache[hit]
        write.stdin.write(f)
    write.stdin.close(); assert write.wait() == 0 and read.wait() == 0; print(v, n, "fotogrammi")
# copertina: fontana e campanile (prima: la corsia di un supermercato)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.75", "-i", OUT / "video-fontana-colore.mp4", "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4", OUT / "video-fontana-colore-poster.jpg"], check=True)
