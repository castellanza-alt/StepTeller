import sys; from anteprima import *; import cadono as K; from pezzi import tinta
def svg(nome,w,h,s,k,bordo=0):
    f,o=L+nome+".html",L+nome+".png"; W2,H2=round(w*k),round(h*k); open(f,"w").write('<!doctype html><meta charset="utf-8"><style>body{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %g %g">%s</svg>'%(W2,H2,w,h,s)); pr=os.path.getmtime(o) if os.path.exists(o) else 0
    subprocess.run([CH,"--headless=new","--disable-gpu","--hide-scrollbars","--no-first-run","--user-data-dir="+L+"chrome","--default-background-color=00000000","--window-size=%d,%d"%(max(W2,500),max(H2,500)),"--screenshot="+o,"file://"+f],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90); assert os.path.getmtime(o)>pr; return Image.open(o).convert("RGBA").crop((0,0,W2,H2))
if __name__=="__main__":
    fo=Image.new("RGB",(1500,1180),(150,205,235)); x=30
    for n,w,h,s in K.STELLE+K.CUORI:
        im=svg(n,w,h,s,8); y=30
        fo.paste(im,(x,y),im); x+=im.width+24
    x=30; y=720
    for l,c in (("giorno",(150,205,235)),("sera",(240,190,150)),("notte",(38,52,96))):
        fo.paste(c,(x-30,y,x+470,1180)); xx=x
        for n,w,h,s in K.STELLE+K.CUORI:
            im=tinta(svg(n,w,h,s,3),l); fo.paste(im,(xx,y+30),im); xx+=im.width+8
        x+=500
    fo.save(D+"giro/cade.png")
