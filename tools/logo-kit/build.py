"""Genera il kit PCE in dist/: tondo blu con campanile, C biancorossa ed E neroverde. Uso: python3 build.py (fonttools brotli uharfbuzz pillow, rsvg-convert)"""
import io, json, shutil, subprocess
from math import pi, sin, cos, degrees
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
from mark import tower, fan, ce, c_ring, e_shape, e_green, rect

HERE=Path(__file__).parent; OUT=HERE/"dist"
BLU,AVORIO,ORO,ROSSO,VERDE,NERO,OLIVO="#0f213d","#f9e9d6","#d9b25f","#cb3126","#357a3c","#000000","#55602e"
NAME,URL="Pordenone City Experience","pordenonecityexperience.com"

class Font:
    def __init__(s,f):
        t=TTFont(HERE/"font"/f); t.flavor=None; b=io.BytesIO(); t.save(b)
        s.gs,s.order,s.upm=t.getGlyphSet(),t.getGlyphOrder(),t["head"].unitsPerEm; s.hb=hb.Font(hb.Face(b.getvalue()))
    def glyphs(s,txt,size,track=0):
        buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(s.hb,buf,{"kern":True,"liga":False}); k=size/s.upm; x=0; o=[]
        for i,p in zip(buf.glyph_infos,buf.glyph_positions): w=p.x_advance*k; o.append((s.order[i.codepoint],x,w)); x+=w+track
        return o,x-track,k
    def text(s,txt,x,y,size,track=0):
        """Testo in tracciati: (path, larghezza). y = linea di base."""
        gl,w,k=s.glyphs(txt,size,track); pen=SVGPathPen(s.gs,lambda v:f"{v:.2f}")
        for g,gx,_ in gl: s.gs[g].draw(TransformPen(pen,(k,0,0,-k,x+gx,y)))
        return pen.getCommands(),w
    def arc(s,txt,r,size,track=0,sotto=False):
        """Testo su un arco di centro 0,0: sopra, o sotto e leggibile da sinistra."""
        gl,w,k=s.glyphs(txt,size,track); pen=SVGPathPen(s.gs,lambda v:f"{v:.2f}")
        for g,gx,gw in gl:
            a=(gx+gw/2-w/2)/r
            if sotto: t,bx,by=-a,r*sin(a),r*cos(a)
            else: t,bx,by=a,r*sin(a),-r*cos(a)
            c,d=cos(t),sin(t); h=gw/2
            s.gs[g].draw(TransformPen(pen,(k*c,k*d,k*d,-k*c,bx-h*c,by-h*d)))
        return pen.getCommands()
SERIF,SANS=Font("cormorant-garamond-latin-600-normal.woff2"),Font("league-spartan-latin-600-normal.woff2")

def P(d,c,extra=""): return f'<path fill="{c}" fill-rule="evenodd"{extra} d="{d}"/>'
def G(body,x=0,y=0,s=1): return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})">{body}</g>'

def sigla():
    """PCE a colori, 0..970 x 0..646, filetto oro."""
    f=f' stroke="{ORO}" stroke-width="7" stroke-linejoin="miter" paint-order="stroke"'
    b=P(fan(),ORO)+P(tower(),ORO,f)+P(rect(0,203,100,408),BLU)+P(tower(),AVORIO)
    b+=P(c_ring(108,225),BLU,f)+P(c_ring(186,225)+c_ring(108,138),ROSSO)+P(c_ring(143,181),AVORIO)
    b+=P(e_shape(),NERO,f)+P(e_green(),VERDE)
    return G(b,8,3)
SW,SH=980,649
def mono(c): return G(P(tower()+fan()+ce(),c),8,3)

def tondo(testo=True):
    """Tondo 0..1000. Senza scritte per le misure piccole: sigla piu' grande."""
    b=f'<circle cx="500" cy="500" r="499" fill="{ORO}"/><circle cx="500" cy="500" r="{495 if testo else 487}" fill="{BLU}"/>'
    k=(520 if testo else 730)/SW
    b+=G(sigla(),500-SW*k/2,(490 if testo else 470)-SH*k*.57,k)
    if testo: b+=G(P(SERIF.arc(NAME,432,92,1.5),AVORIO,f' stroke="{AVORIO}" stroke-width="1.6"'),500,578)+G(P(SANS.arc(URL,455,72,1,True),AVORIO),500,432)
    return b,1000,1000
def monogramma(): return sigla(),SW,SH
def orizzontale(ink=AVORIO,oro=ORO):
    b,_,_=tondo(False); n,w=SERIF.text(NAME,1090,520,270); u,_=SANS.text(URL,1100,720,132)
    return b+P(n,ink)+P(u,ink),1090+w,1000

def svg(w,h,body,title=f"PCE, {NAME}, {URL}"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
def png(src,dst,w): subprocess.run(["rsvg-convert","-w",str(w),str(src),"-o",str(dst)],check=True)
def save(path,s,w=None):
    path.parent.mkdir(parents=True,exist_ok=True); path.with_suffix(".svg").write_text(s)
    if w: png(path.with_suffix(".svg"),path.with_suffix(".png"),w)

def paving(W,H,R,tone):
    """Posa a ventaglio della piazza: cubetti su fuga scura, il ventaglio sotto copre quello sopra."""
    o=[]; row=R*.5; j=-1
    while j*row<H+R*1.2:
        for i in range(-1,int(W/(2*R))+2):
            x,y=i*2*R+(R if j%2 else 0),j*row
            o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{R:g}" fill="{tone[0]}"/>')
            for k in range(1,6):
                r=R*(k-.5)/5; n=max(5,round(2*pi*r/(R*.27))); c=2*pi*r/n
                o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:.1f}" fill="none" stroke="{tone[1]}" stroke-width="{R*.175:.1f}" stroke-dasharray="{c*.9:.2f} {c*.1:.2f}"/>')
        j+=1
    return "".join(o)
# fuga, cubetto
TONI={"blu":("#0a1729","#1d3659"),"avorio":("#f7eddc","#ead9bd"),"olivo":("#454f24","#5d6935")}
LOGHI={"tondo":tondo,"orizzontale":orizzontale,"monogramma":monogramma}
def card(W,H,items,tone="blu",R=110):
    """items: [(logo, larghezza, cx, cy)] in pixel, sul porfido."""
    s=paving(W,H,R,TONI[tone])
    for logo,w,cx,cy in items:
        b,lw,lh=LOGHI[logo](); k=w/lw
        if logo=="orizzontale":  # targa blu piena: le scritte non stanno mai sui cubetti
            p=lh*k*.16; h=lh*k+2*p; s+=f'<rect x="{cx-w/2-p:.1f}" y="{cy-h/2:.1f}" width="{w+2*p+h*.2:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{BLU}" stroke="{ORO}" stroke-width="3"/>'
        s+=G(b,cx-w/2,cy-lh*k/2,k)
    return svg(W,H,f'<clipPath id="c"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#c)">{s}</g>')
def icon(k,rx=0):
    """Icona 512: solo la P, che resta leggibile a 16 px. k = quota d'altezza."""
    s=k*512/540; x,y=256-149*s,256-310*s
    return svg(512,512,f'<rect width="512" height="512" rx="{rx}" fill="{BLU}"/>'+G(P(tower(True),AVORIO)+P(fan(True),ORO),x,y,s))

def circolare(testo=True):
    """Foto profilo per i ritagli in cerchio (Instagram): fondo pieno, il bordo oro resta appena dentro il ritaglio."""
    b,w,h=tondo(testo); return svg(1080,1080,f'<rect width="1080" height="1080" fill="{BLU}"/>'+G(b,30,30,1.02))

SOCIAL={}
for t in TONI:
    for p in ("instagram","facebook","youtube","gmail"): SOCIAL[f"{p}/profilo-{t}"]=(1080,1080,[("tondo",950,540,540)],t,120)
    SOCIAL[f"instagram/post-4x5-{t}"]=(1080,1350,[("tondo",900,540,675)],t,135)
    SOCIAL[f"instagram/storia-9x16-{t}"]=(1080,1920,[("tondo",920,540,960)],t,135)
    # centro sicuro: Facebook taglia i lati su telefono; YouTube su telefono mostra solo 1235x338 al centro
    SOCIAL[f"facebook/copertina-{t}"]=(1640,624,[("tondo",560,820,312)],t,130)
    SOCIAL[f"youtube/banner-{t}"]=(2560,1440,[("orizzontale",980,1280,720)],t,200)

def main():
    shutil.rmtree(OUT,ignore_errors=True); L=OUT/"loghi"
    save(L/"pce-tondo",svg(1000,1000,tondo()[0]),2000); save(L/"pce-bollo",svg(1000,1000,tondo(False)[0]),1000)
    save(L/"pce-monogramma-colore",svg(SW,SH,sigla()),2000)
    for n,(i,o) in {"fondo-scuro":(AVORIO,ORO),"fondo-chiaro":(BLU,ORO)}.items():
        b,w,h=orizzontale(i,o); save(L/f"pce-orizzontale-{n}",svg(round(w),h,b),2400)
    for n,c in {"blu":BLU,"nero":"#000000","bianco":"#ffffff"}.items(): save(L/f"pce-monogramma-{n}",svg(SW,SH,mono(c)),2000)
    for n,a in SOCIAL.items(): f=OUT/n; save(f.with_name("pce-"+f.name),card(*a),a[0])
    save(OUT/"instagram/pce-circolare",circolare(),1080); save(OUT/"instagram/pce-circolare-solo-sigla",circolare(False),1080)
    save(OUT/"instagram/pce-circolare-trasparente",svg(1000,1000,tondo()[0]),1080)
    save(OUT/"youtube/pce-filigrana-video",svg(1000,1000,tondo(False)[0]),150)
    b,w,h=orizzontale(); k=1100/w; H=round(h*k+80)
    save(OUT/"gmail/pce-firma",svg(1200,H,f'<rect width="1200" height="{H}" fill="{BLU}"/>'+G(b,50,40,k)),1200)
    (OUT/"gmail/firma.html").write_text(f'''<!doctype html><html lang="it"><meta charset="utf-8"><title>Firma e-mail PCE</title>
<!-- Gmail > Impostazioni > Firma: inserisci pce-firma.png come immagine e collegala a https://{URL} -->
<a href="https://{URL}"><img src="pce-firma.png" width="420" height="{round(H*.35)}" alt="PCE, {NAME}, {URL}" style="display:block;border:0"></a></html>
''')
    web=OUT/"sito-web"; save(web/"favicon",icon(.86,96)); save(web/"icona-app",icon(.74)); save(web/"icona-maskable",icon(.56))
    for f,src,s in (("favicon-32.png","favicon",32),("favicon-48.png","favicon",48),("apple-touch-icon.png","icona-app",180),("icon-192.png","icona-app",192),("icon-512.png","icona-app",512),("icon-maskable-512.png","icona-maskable",512)): png(web/f"{src}.svg",web/f,s)
    png(web/"favicon.svg",web/"t.png",256); Image.open(web/"t.png").save(web/"favicon.ico",sizes=[(16,16),(32,32),(48,48)]); (web/"t.png").unlink()
    for f in ("icona-app.svg","icona-maskable.svg"): (web/f).unlink()
    save(web/"og-image",og(),1200); (web/"og-image.svg").unlink()
    (web/"site.webmanifest").write_text(json.dumps({"name":NAME,"short_name":"PCE","start_url":"/","display":"standalone","theme_color":BLU,"background_color":BLU,"icons":[
        {"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},indent=2))
def og(): return card(1200,630,[("tondo",580,600,315)],"blu",110)
if __name__=="__main__": main()
