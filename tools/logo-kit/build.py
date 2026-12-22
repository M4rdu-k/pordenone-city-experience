"""Genera tutto il kit in dist/. Uso: python3 build.py  (richiede fonttools brotli uharfbuzz pillow e rsvg-convert)"""
import io, json, shutil, subprocess
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
from mark import tower, fan, ce, poly

HERE=Path(__file__).parent; OUT=HERE/"dist"
BLU,AVORIO,ORO,OCRA,OLIVO="#13294B","#FBF6E9","#F4C95D","#B47A14","#55602E"
NAME,URL="Pordenone City Experience","pordenonecityexperience.com"

class Font:
    def __init__(s,f):
        t=TTFont(HERE/"font"/f); t.flavor=None; b=io.BytesIO(); t.save(b)
        s.gs,s.order,s.upm=t.getGlyphSet(),t.getGlyphOrder(),t["head"].unitsPerEm; s.hb=hb.Font(hb.Face(b.getvalue()))
    def text(s,txt,x,y,size,track=0):
        """Testo in tracciati: (path, larghezza). y = linea di base."""
        buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(s.hb,buf,{"kern":True,"liga":False})
        k=size/s.upm; pen=SVGPathPen(s.gs,lambda v:f"{v:.2f}"); cx=x
        for i,p in zip(buf.glyph_infos,buf.glyph_positions):
            s.gs[s.order[i.codepoint]].draw(TransformPen(pen,(k,0,0,-k,cx+p.x_offset*k,y))); cx+=p.x_advance*k+track
        return pen.getCommands(),cx-x-track
SERIF,SANS=Font("young-serif-latin-400-normal.woff2"),Font("alegreya-sans-latin-700-normal.woff2")
def fit(font,txt,x,y,width): return font.text(txt,x,y,width/font.text(txt,0,0,1)[1])[0]

def zig(x0,x1,y,h=11,t=6,step=12.5):
    n=max(2,round((x1-x0)/step)); p=[(x0+(x1-x0)*i/n,y+(h if i%2 else 0)) for i in range(n+1)]
    return poly(p+[(a,b+t) for a,b in p[::-1]])
def P(d,c,x=0,y=0,s=1):
    t=f' transform="translate({x:g} {y:g}) scale({s:g})"' if (x,y,s)!=(0,0,1) else ""
    return f'<path fill="{c}" fill-rule="evenodd"{t} d="{d}"/>'

# Ogni logo: funzione(ink, oro) -> (corpo svg, larghezza, altezza), senza margini
def monogramma(a,b): return P(tower()+ce(),a,6)+P(fan(),b,6),968,640
def simbolo(a,b): return P(tower(),a,6)+P(fan(),b,6),276,640
def primario(a,b):
    body,w,_=monogramma(a,b); u,uw=SANS.text(URL,0,0,50); 
    return body+P(fit(SERIF,NAME,2,740,w-4),a)+P(u,a,w-uw,814)+P(zig(0,w-uw-24,790),b),w,828
def orizzontale(a,b):
    body,_,_=simbolo(a,b); x=330; n,w=SERIF.text("Pordenone",x,340,200)
    u,uw=SANS.text(URL,0,0,72); 
    return body+P(n,a)+P(fit(SERIF,"City Experience",x+3,506,w-4),a)+P(u,a,x+4,632)+P(zig(x+uw+30,x+w,602,14,8,17),b),x+w,640
def intestazione(a,b):
    body,_,_=monogramma(a,b); x=1040; n,w=SERIF.text(NAME,x,440,196); u,uw=SANS.text(URL,0,0,120)
    return body+P(n,a)+P(u,a,x+4,630)+P(zig(x+uw+44,x+w,582,22,12,26),b),x+w,640+18
def esteso(a,b):
    n,w=SERIF.text(NAME,0,100,120); u,uw=SANS.text(URL,2,190,62)
    return P(n,a)+P(u,a)+P(zig(uw+26,w,165,12,7,15),b),w,206
LOGOS=dict(primario=primario,orizzontale=orizzontale,intestazione=intestazione,monogramma=monogramma,simbolo=simbolo,esteso=esteso)
# nome: (inchiostro, oro, fondo)
COLORI={"colore":(BLU,OCRA,None),"negativo":(AVORIO,ORO,None),"mono-blu":(BLU,BLU,None),"mono-nero":("#000000","#000000",None),
        "mono-bianco":("#FFFFFF","#FFFFFF",None),"su-blu":(AVORIO,ORO,BLU),"su-avorio":(BLU,OCRA,AVORIO),"su-olivo":(AVORIO,ORO,OLIVO)}

def svg(w,h,body,title=f"{NAME} — PCE"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
def png(src,dst,w): subprocess.run(["rsvg-convert","-w",str(w),str(src),"-o",str(dst)],check=True)
def save(path,s,w=None):
    path.parent.mkdir(parents=True,exist_ok=True); path.with_suffix(".svg").write_text(s)
    if w: png(path.with_suffix(".svg"),path.with_suffix(".png"),w)

def paving(W,H,R,tone):
    """Posa a ventaglio della piazza, tono su tono."""
    o=[]; row=R*.5; j=-1
    while j*row<H+R*1.2:
        for i in range(-1,int(W/(2*R))+2):
            x,y=i*2*R+(R if j%2 else 0),j*row
            o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{R:g}" fill="{tone[0]}"/>')
            for k in range(1,6):
                r=R*(k-.5)/5; n=max(5,round(2*3.14159*r/(R*.27))); c=2*3.14159*r/n
                o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:.1f}" fill="none" stroke="{tone[1]}" stroke-width="{R*.165:.1f}" stroke-dasharray="{c*.86:.2f} {c*.14:.2f}"/>')
        j+=1
    # si disegna dal basso: ogni ventaglio copre quello sotto
    return "".join(o)
TONI={"blu":(BLU,"#1A335A",AVORIO,ORO),"avorio":(AVORIO,"#F3EBD6",BLU,OCRA),"olivo":(OLIVO,"#5D6935",AVORIO,ORO)}
def card(W,H,items,tone="blu",R=None):
    """items: [(logo, larghezza, cx, cy)] in pixel, su fondo a ventaglio."""
    bg,t2,a,b=TONI[tone]; s=f'<rect width="{W}" height="{H}" fill="{bg}"/>'
    if R: s+=paving(W,H,R,(bg,t2))
    for logo,w,cx,cy in items:
        body,lw,lh=LOGOS[logo](a,b); k=w/lw; s+=f'<g transform="translate({cx-w/2:.1f} {cy-lh*k/2:.1f}) scale({k:.4f})">{body}</g>'
    return svg(W,H,f'<clipPath id="c"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#c)">{s}</g>')
def icon(size,k,rx=0):
    """Icona semplificata: k = quota dell'altezza occupata dal segno."""
    s=k*512/540; w=298*s
    return svg(512,512,f'<rect width="512" height="512" rx="{rx}" fill="{BLU}"/>'+P(tower(True),AVORIO,256-w/2,256-310*s,s)+P(fan(True),ORO,256-w/2,256-310*s,s))

AV={t:(1080,1080,[("primario",690,540,530)],t) for t in TONI}; AP={t:(1080,1080,[("monogramma",790,540,495)],t) for t in TONI}
SOCIAL={
 **{f"{p}/profilo-completo-{t}":AV[t] for p in ("instagram","facebook","youtube","gmail") for t in TONI},
 **{f"{p}/profilo-pce-{t}":AP[t] for p in ("instagram","facebook","youtube","gmail") for t in TONI},
 **{f"instagram/post-4x5-{t}":(1080,1350,[("primario",780,540,675)],t,135) for t in TONI},
 **{f"instagram/storia-9x16-{t}":(1080,1920,[("primario",780,540,960)],t,135) for t in TONI},
 # centro sicuro: Facebook taglia i lati su telefono; YouTube mostra solo 1235x338 al centro su telefono
 **{f"facebook/copertina-{t}":(1640,624,[("intestazione",1060,820,312)],t,130) for t in TONI},
 **{f"youtube/banner-{t}":(2560,1440,[("intestazione",1160,1280,720)],t,200) for t in TONI},
 **{f"gmail/firma-{t}":(1200,300,[("intestazione",1080,600,150)],t) for t in TONI},
}

def main():
    shutil.rmtree(OUT,ignore_errors=True)
    for n,f in LOGOS.items():
        for c,(a,b,bg) in COLORI.items():
            body,w,h=f(a,b); m=h*.14 if bg and h<300 else 90 if bg else 0
            if bg: body=f'<rect width="{w+2*m:g}" height="{h+2*m:g}" fill="{bg}"/><g transform="translate({m:g} {m:g})">{body}</g>'
            save(OUT/"loghi"/n/f"pce-{n}-{c}",svg(round(w+2*m,1),round(h+2*m,1),body),800 if n=="simbolo" else 2400)
    for n,a in SOCIAL.items():
        f=OUT/n; save(f.with_name("pce-"+f.name),card(*a),a[0])
    for f in OUT.glob("gmail/*firma*.svg"): f.unlink()
    save(OUT/"youtube/pce-filigrana-video",icon(512,.86,96),150)
    (OUT/"gmail/firma.html").write_text(f'''<!-- Apri nel browser, seleziona tutto, copia e incolla in Gmail > Impostazioni > Firma. Prima inserisci l'immagine pce-firma-avorio.png in Gmail se il sito non la ospita ancora. -->
<!doctype html><html lang="it"><meta charset="utf-8"><title>Firma e-mail PCE</title>
<table role="presentation" cellpadding="0" cellspacing="0"><tr><td><a href="https://{URL}"><img src="pce-firma-avorio.png" width="420" height="105" alt="PCE, {NAME}, {URL}" style="display:block;border:0"></a></td></tr></table></html>
''')
    web=OUT/"sito-web"; save(web/"favicon",icon(512,.86,96)); save(web/"icona-app",icon(512,.74)); save(web/"icona-maskable",icon(512,.56))
    for f,src,s in (("favicon-32.png","favicon",32),("favicon-48.png","favicon",48),("apple-touch-icon.png","icona-app",180),("icon-192.png","icona-app",192),("icon-512.png","icona-app",512),("icon-maskable-512.png","icona-maskable",512)): png(web/f"{src}.svg",web/f,s)
    png(web/"favicon.svg",web/"t.png",256); Image.open(web/"t.png").save(web/"favicon.ico",sizes=[(16,16),(32,32),(48,48)]); (web/"t.png").unlink()
    (web/"icona-app.svg").unlink(); (web/"icona-maskable.svg").unlink()
    save(web/"og-image",card(1200,630,[("intestazione",1040,600,315)],"blu",110),1200); (web/"og-image.svg").unlink()
    shutil.copy(OUT/"loghi/intestazione/pce-intestazione-negativo.svg",web/"logo-header-scuro.svg"); shutil.copy(OUT/"loghi/intestazione/pce-intestazione-colore.svg",web/"logo-header-chiaro.svg")
    (web/"site.webmanifest").write_text(json.dumps({"name":NAME,"short_name":"PCE","start_url":"/","display":"standalone","theme_color":BLU,"background_color":AVORIO,"icons":[
        {"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},indent=2))
    (web/"head.html").write_text(f'''<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="{BLU}">
<meta property="og:image" content="https://{URL}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}">
<!-- Header: <a href="/"><img src="/logo-header-scuro.svg" alt="{NAME}" height="48"></a> -->
''')
if __name__=="__main__": main()
