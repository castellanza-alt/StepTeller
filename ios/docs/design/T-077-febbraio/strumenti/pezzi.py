"""Rende i pezzi in una luce e per una definizione, e li ritaglia: Pezzo di accessori_rive."""
from anteprima import *; import disegni as G, accessori_rive as A
TINTE=dict(giorno=(1,1,1),sera=(.998,.915,.82),notte=(.775,.77,.845))
def tinta(im,l):
    a=np.asarray(im).astype(np.float32); t=np.array(TINTE[l],np.float32); lum=a[...,:3].max(-1,keepdims=True)/255; k=np.clip(lum/.25,0,1); a[...,:3]*=1-k*(1-t); return Image.fromarray((a+.5).clip(0,255).astype(np.uint8))
def ritaglio(im,k,m=4):
    x0,y0,x1,y1=im.getchannel("A").point(lambda v:255 if v>1 else 0).getbbox(); x0,y0,x1,y1=max(0,x0-m),max(0,y0-m),min(im.width,x1+m),min(im.height,y1+m); return im.crop((x0,y0,x1,y1)),X0+(x0+x1)/2/k,Y0+(y0+y1)/2/k
def rendi_bene(svg,nome,k):
    q=3 if k<1 else 2; im=rendi(svg,nome,k*q); a=np.asarray(im).astype(np.float32)/255; a[...,:3]*=a[...,3:]; w,h=int(round(W*k)),int(round(H*k)); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]=np.where(a[...,3:]>1e-3,a[...,:3]/np.maximum(a[...,3:],1e-3),0); return Image.fromarray((a.clip(0,1)*255+.5).astype(np.uint8))
def gruppi(k,luci,gira=None):
    gira=gira or {}
    def P(nome,svg,**kw):
        im,cx,cy=ritaglio(rendi_bene(svg,"p-%s-%d"%(nome,k*100),k),k); return A.Pezzo(nome,{l:tinta(im,l) for l in luci},cx,cy,1/k,gira=gira.get(nome),**kw)
    return [("mascherina",[P("maschera",G.mascherina(piume=False)),P("piume",G.SOLO_PIUME(),perno=G.PERNO_P)]),
            ("cappuccio",[P("orecchio",G.cappuccio(parti=("orecchio",)),perno=G.VICINO[0]),P("cappuccio",G.cappuccio(parti=("davanti",))),P("interno",G.cappuccio(parti=("dietro",)),dietro=True)])]
