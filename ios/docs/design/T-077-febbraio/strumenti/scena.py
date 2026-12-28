"""La strada dell'app ricomposta fuori dal telefono, con le stesse misure di PaintedRoad: per provare un piano nuovo."""
import json,sys; from PIL import Image
sys.path[:0]=["/Volumes/SSD/Temp/NEAT/t077/sorgenti"]; from piani_oggi import piano,S,m,D
Z=1.06
def scena(cam,l,altri={},w=393,h=640,senza=(),k=3):
    """altri: {nome piano: immagine intera 3x}. Uscita a k px per punto di schermo."""
    o=Image.new("RGB",(round(w/Z*3),round(h/Z*3)),(120,190,235)); y0=m["feet"]-601.0/ (1) ; top=601-0
    # sullo schermo i piedi stanno a feet; qui si guarda la fascia y 0..640 del mondo ingrandita
    for p in m["planes"]:
        n=p["name"]
        if n in senza: continue
        im=altri.get(n) or piano(n,l); x=m["slo"]/Z-(m["slo"]+(cam+m["before"])*p["speed"]); 
        if n=="cielo" : pass
        o.paste(im,(round(x*3),0),im)
        if n=="citta":
            t=m["train"]; b=m["water"]["box"]; w0=Image.open(S+"acqua_%s_0.webp"%l).convert("RGBA").resize((b["w"]*3,b["h"]*3)); sp=.8; o.paste(w0,(round((m["slo"]/Z-(m["slo"]+(cam+m["before"])*sp)+b["x"])*3),round(b["y"]*3)),w0)
    return o.resize((round(w*k),round(h*k)),Image.LANCZOS)
if __name__=="__main__":
    v=sys.argv[1] if len(sys.argv)>1 else ""; l=sys.argv[2] if len(sys.argv)>2 else "giorno"; alt={n:Image.open(v+n+"-"+l+".png").convert("RGBA") for n in ("monte","citta")} if v else {}
    cc=(0,250,500,900,1120,1350,1700,2100); q=Image.new("RGB",(len(cc)*300,490))
    for i,c in enumerate(cc): q.paste(scena(c,l,alt).resize((298,485),Image.LANCZOS),(i*300,0))
    q.save(D+"giro/scena-%s.png"%(l if v else "oggi")); b=Image.new("RGB",(3*800,1300))
    for i,c in enumerate((180,1120,1700)): b.paste(scena(c,l,alt,k=2).resize((798,1300),Image.LANCZOS),(i*800,0))
    b.save(D+"giro/scena-%s-vicino.png"%l)
