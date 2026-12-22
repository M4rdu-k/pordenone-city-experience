"""Geometria: P = campanile di San Marco + ventaglio di porfido; C = archi bianco-rossi; E = strisce neroverdi."""
from math import cos, sin, pi
def poly(p): return "M"+"L".join(f"{x:.2f} {y:.2f}" for x,y in p)+"Z"
def rect(x,y,w,h): return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def arch(x,y,w,h):
    r=w/2; return f"M{x} {y+h}V{y+r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h}Z"
def sett(cx,cy,r0,r1,a0,a1):
    p=lambda r,a:(cx+r*cos(a),cy+r*sin(a)); a,b,c,d=p(r1,a0),p(r1,a1),p(r0,a1),p(r0,a0); l=int(a1-a0>pi)
    return f"M{a[0]:.2f} {a[1]:.2f}A{r1} {r1} 0 {l} 1 {b[0]:.2f} {b[1]:.2f}L{c[0]:.2f} {c[1]:.2f}A{r0} {r0} 0 {l} 0 {d[0]:.2f} {d[1]:.2f}Z"
CX,CY=114,346
def tower(small=False):
    if small:
        return poly([(56,40),(96,172),(16,172)])+rect(0,190,112,390)
    d=poly([(47.5,0),(52.5,0),(52.5,11),(62,11),(62,16),(52.5,16),(52.5,43),(80,150),(20,150),(47.5,43),(47.5,16),(38,16),(38,11),(47.5,11)])
    d+=rect(16,157,68,26)
    z=[(100*i/8,(322 if i%2 else 306)) for i in range(9)]
    d+=poly([(-5,190),(105,190),(105,202),(100,202)]+z[::-1]+[(0,202),(-5,202)])
    for x in (19,43,67): d+=arch(x,222,14,58)
    d+=poly([(x,y+11) for x,y in z]+[(100,612),(0,612)])
    for x in (21,45,69): d+=arch(x,362,10,222)
    return d+rect(-6,619,112,21)
def fan(small=False):
    if small: return sett(132,356,104,166,-pi/2,pi/2)+sett(132,356,34,84,-pi/2,pi/2)
    d=""
    for r0,r1,n in ((122,156,9),(85,115,7),(50,78,5)):
        g=7/((r0+r1)/2); s=(pi+g)/n
        for i in range(n): d+=sett(CX,CY,r0,r1,-pi/2+i*s,-pi/2+(i+1)*s-g)
    return d
def ce():
    # C: tre archi concentrici come la posa del porfido. E: vuoti ad arcata.
    cx,cy,o=530,415,.80; d=""
    for r0,r1 in ((187,225),(142,180),(108,135)): d+=sett(cx,cy,r0,r1,o,2*pi-o)
    x,w=744,218
    def notch(y,h):
        r=h/2; return f"V{y}H{x+92+r}A{r} {r} 0 0 0 {x+92+r} {y+h}"
    d+=f"M{x} 190H{x+w}"+notch(268,111)+f"H{x+w-34}"+notch(451,111)+f"H{x+w}V640H{x}Z"
    for g in (27,61): d+=rect(x+g,190,7,450)
    return d

def c_ring(r0,r1,o=.80): return sett(530,415,r0,r1,o,2*pi-o)
EX,EW=744,220
def e_shape():
    r=55.5; n=lambda y: f"V{y}H{EX+92+r}A{r} {r} 0 0 0 {EX+92+r} {y+111}"
    return f"M{EX} 190H{EX+EW}"+n(268)+f"H{EX+EW-34}"+n(451)+f"H{EX+EW}V640H{EX}Z"
def e_green():
    """Seconda e quarta striscia di cinque; la quarta segue la curva dei vuoti."""
    w=EW/5; a,b=EX+3*w,EX+4*w; cx,r=EX+147.5,55.5; dy=(r*r-(cx-a)**2)**.5; d=rect(EX+w,190,w,450)
    d+=f"M{a} 190H{b}V268H{cx}A{r} {r} 0 0 0 {a} {323.5-dy:.2f}Z"
    d+=f"M{a} {323.5+dy:.2f}A{r} {r} 0 0 0 {cx} 379H{b}V451H{cx}A{r} {r} 0 0 0 {a} {506.5-dy:.2f}Z"
    return d+f"M{a} {506.5+dy:.2f}A{r} {r} 0 0 0 {cx} 562H{b}V640H{a}Z"
