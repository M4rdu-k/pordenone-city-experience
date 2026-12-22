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
        for n,(bg,_,ink,oro) in b.TONI.items():
            self.assertGreaterEqual(contrasto(ink,bg),4.5,n); self.assertGreaterEqual(contrasto(oro,bg),3,n)
    def test_svg_sicuri(self):
        for f in D.rglob("*.svg"):
            s=f.read_text(); self.assertIsNone(re.search(r"<script|<foreignObject|\son\w+=|href=|<text",s),f); self.assertIn("aria-label",s)
    def test_dimensioni(self):
        for n,a in b.SOCIAL.items():
            f=D/n; self.assertEqual(Image.open(f.with_name("pce-"+f.name+".png")).size,a[:2],n)
        for f in D.glob("youtube/*.png"): self.assertLess(f.stat().st_size,(6 if "banner" in f.name else 1)*2**20*(1 if "banner" in f.name else 4),f)
    def test_zone_sicure(self):
        for n,(W,H,items,*_) in b.SOCIAL.items():
            for logo,w,cx,cy in items:
                _,lw,lh=b.LOGOS[logo]("#000000","#000000"); h=lh*w/lw
                if "profilo" in n:  # angoli del segno dentro il cerchio (la guglia occupa solo la sinistra)
                    top=cy-h/2+h*(196/lh); self.assertLess(math.hypot(w/2,max(540-top,cy+h/2-540)),540,n)
                if "youtube/banner" in n: self.assertTrue(w<=1235 and h<=338 and (cx,cy)==(1280,720),n)
    def test_manifest(self):
        for i in json.loads((D/"sito-web/site.webmanifest").read_text())["icons"]: self.assertTrue((D/"sito-web"/i["src"][1:]).exists())
if __name__=="__main__": unittest.main()
