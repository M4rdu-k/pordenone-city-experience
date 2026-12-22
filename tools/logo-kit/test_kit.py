"""Controlli del kit: python3 -m unittest -v  (dopo build.py)"""
import json, math, re, unittest
from pathlib import Path
from PIL import Image
import build as b
D=b.OUT
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def contrasto(x,y): a,c=sorted((lum(x),lum(y)),reverse=True); return (a+.05)/(c+.05)
class Kit(unittest.TestCase):
    def test_contrasto_wcag(self):
        self.assertGreaterEqual(contrasto(b.AVORIO,b.BLU),4.5); self.assertGreaterEqual(contrasto(b.ORO,b.BLU),4.5)
    def test_svg_sicuri(self):
        for f in D.rglob("*.svg"):
            s=f.read_text(); self.assertIsNone(re.search(r"<script|<foreignObject|\son\w+=|href=|<text",s),f); self.assertIn("aria-label",s)
    def test_dimensioni(self):
        for n,a in b.SOCIAL.items():
            f=D/n; self.assertEqual(Image.open(f.with_name("pce-"+f.name+".png")).size,a[:2],n)
        for f in D.glob("youtube/*.png"): self.assertLess(f.stat().st_size,(6 if "banner" in f.name else 4)*2**20,f)
    def test_zone_sicure(self):
        for n,(W,H,items,*_) in b.SOCIAL.items():
            for logo,w,cx,cy in items:
                _,lw,lh=b.LOGHI[logo](); h=lh*w/lw
                if "profilo" in n: self.assertLess(w,1080,n)
                if "youtube/banner" in n: self.assertTrue(w*1.2<=1235 and h*1.32<=338 and (cx,cy)==(1280,720),n)
    def test_circolare_instagram(self):
        im=Image.open(D/"instagram/pce-circolare.png").convert("RGB"); blu=tuple(int(b.BLU[i:i+2],16) for i in (1,3,5))
        self.assertEqual(im.size,(1080,1080)); self.assertEqual(im.getpixel((3,3)),blu)
        # niente di importante fuori dal cerchio che Instagram ritaglia
        out=[im.getpixel((x,y)) for x in range(0,1080,9) for y in range(0,1080,9) if math.hypot(x-540,y-540)>540]; self.assertEqual(set(out),{blu})
        self.assertEqual(Image.open(D/"instagram/pce-circolare-trasparente.png").getpixel((2,2))[3],0)
    def test_manifest(self):
        for i in json.loads((D/"sito-web/site.webmanifest").read_text())["icons"]: self.assertTrue((D/"sito-web"/i["src"][1:]).exists())
if __name__=="__main__": unittest.main()
