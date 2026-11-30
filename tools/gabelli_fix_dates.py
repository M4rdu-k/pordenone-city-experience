from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys
SRC='/mnt/user-data/uploads/e53b6d81-image.png'
OUT='/home/claude/gabelli/gabelli-infografica-corretta.png'
FONT=sys.argv[1]
im=Image.open(SRC).convert('RGB'); a=np.array(im).astype(int)
gold=(a[:,:,0]>190)&(a[:,:,1]>150)&(a[:,:,2]<150)
cards={'A':(15,340,'(1830–1891)'),'P':(355,680,'(1801–1880)'),'F':(692,1010,'(1832–1889)')}
Y0,Y1=645,681   # riga delle date
S=4
for k,(x0,x1,txt) in cards.items():
    m=gold[Y0:Y1,x0+25:x1-25]; 
    ys=np.where(m.sum(axis=1)>0)[0]; xs=np.where(m.sum(axis=0)>0)[0]+25
    top,bot=ys.min()+Y0,ys.max()+Y0; l,r=xs.min()+x0,xs.max()+x0
    gc=tuple(int(v) for v in a[Y0:Y1,x0+25:x1-25][m].mean(axis=0))
    cx=(l+r)/2; h=bot-top+1; w=r-l+1
    print(k,'bbox',(l,top,r,bot),'w',w,'h',h,'gold',gc)
    # cancella: riempi con il blu di ogni riga campionato a sinistra del testo
    pad=7
    for y in range(top-pad,bot+pad+1):
        col=tuple(a[y,max(x0+8,l-22)])
        for x in range(l-pad,r+pad+1): im.putpixel((x,y),col)
    # nuovo testo a 4x, poi riduzione
    size=40
    f=ImageFont.truetype(FONT,size*S)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    bb=f.getbbox(txt,features=['lnum']); tw=(bb[2]-bb[0])/S; th=(bb[3]-bb[1])/S
    scale=w/tw
    f=ImageFont.truetype(FONT,int(size*S*scale))
    try: f.set_variation_by_axes([700])
    except Exception: pass
    bb=f.getbbox(txt,features=['lnum']); tw=(bb[2]-bb[0])/S; th=(bb[3]-bb[1])/S
    W,H=int(tw+16),int(th+16)
    layer=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(layer)
    d.text((8*S-bb[0],8*S-bb[1]),txt,font=f,fill=255,features=['lnum'])
    layer=layer.resize((W,H),Image.LANCZOS)
    px=int(round(cx-W/2)); py=int(round((top+bot)/2-H/2))
    solid=Image.new('RGB',(W,H),gc); im.paste(solid,(px,py),layer)
    print('  new width',round(tw),'vs',w)
im.save(OUT); print('saved')
