"""Rive contro il video: stesso istante, stessa luce, stesso accessorio. confronta.py <uscita.jpg> <luce> <acc 0|1|2> scena:secondi ...   (scena 1,2,2b,3,4)"""
import sys, subprocess, os; sys.path[:0]=["/Volumes/SSD/Developer/neat-design/ios/docs/design/T-085-guscio"]
import numpy as np, cv2, sdraiata as D, pose as P, scene_sdraiata as S
from concurrent.futures import ThreadPoolExecutor
T="/Volumes/SSD/Temp/NEAT/t085/"; K=.284566; BOX=(480-280/K,1280-512/K,480+280/K,1280+48/K); LU=("giorno","sera","notte"); AC=(None,"mascherina","cappuccio")
RIVE=os.environ.get("RIVE",T+"rive/finale")
def rive(nome,*passi):
    f=T+"catture/"+nome+".png"; r=subprocess.run(["nice","rive",RIVE,"--viewport=1120x1120","--fit=contain",*passi,"--screenshot="+f],capture_output=True,text=True)
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED); assert im is not None, r.stderr+r.stdout; return im.astype(np.float32)/255
def passi(sc,s,luce,acc):
    n=round(s*60); b=["--data=luce=%d"%luce,"--data=accessorio=%d"%acc]
    return {"1":b+["--advance=1","--data=guscio=1","--advance=%d"%max(n,1)],"2":b+["--advance=1","--data=guscio=1","--advance=%d"%(327+4+n)],"2b":b+["--data=guscio=2","--advance=%d"%(72+n+1)],
            "3":b+["--data=guscio=2","--advance=1","--data=tocco=1","--advance=%d"%max(n,1)],"4":b+["--data=guscio=2","--advance=1","--data=guscio=3","--advance=%d"%max(n,1)]}[sc]
import xml.etree.ElementTree as ET
_r=ET.parse(T+"rive/oggi/scene.rml").getroot(); _b={e.get("id"):e.get("name") for e in _r.iter("ImageAsset")}; KR={_b[i.get("assetId")]:float(i.get("scaleX","1")) for i in _r.iter("Image") if i.get("assetId") in _b}
def di_sera(t):
    """I pezzi di oggi alla luce della sera sono solo nello slo.riv dell'app, piu' piccoli: si riportano alla misura di quelli del giorno."""
    vecchio=t.img
    def img(n):
        if n not in t.c:
            for f in ("slo_"+n+"_sera",n+"_sera"):
                g=T+"rive/oggi/"+f+".webp"
                if os.path.exists(g):
                    im=cv2.imread(g,-1)[...,[2,1,0,3]].astype(np.float32)/255; im[...,:3]*=im[...,3:]; z=KR[f]/(5/9 if n[:3]=="acc" else P.kT if "sciarpa" in n else P.P0[n]["scala"]); t.c[n]=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); return t.c[n]
        return vecchio(n)
    t.img=img
def vero(sc,s,luce,acc):
    t=P.Tela(2*K,*BOX,LU[luce],T+"pezzi",2); a=AC[acc]
    if luce==1: di_sera(t)
    if sc=="1": S.scena1(t,s,acc=a)
    elif sc=="2": S.scena2(t,s,acc=a)
    elif sc=="2b": S.scena2(t,s,sospiro=False,acc=a)
    elif sc=="3": S.scena3(t,s,acc=a)
    else: S.scena4(t,s,acc=a)
    return cv2.resize(t.o,(1120,1120),interpolation=cv2.INTER_AREA)
FO={0:(.85,.78,.66),1:(.55,.52,.68),2:(.42,.30,.24)}      # BGR
G=29/255
def su(im): return im[...,[2,1,0]]+G*(1-im[...,3:])
if __name__=="__main__":
    out,luce,acc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); v=[a.split(":") for a in sys.argv[4:]]
    with ThreadPoolExecutor(4) as ex: r=list(ex.map(lambda q:rive("c%d%d_%s_%s"%(luce,acc,q[0],q[1]),*passi(q[0],float(q[1]),luce,acc)),v))
    o=[]
    for (sc,s),a in zip(v,r):
        b=vero(sc,float(s),luce,acc); A,B=a[...,:3],su(b); d=np.abs(A-B); m=(np.abs(A-G).max(-1)>.02)|(b[...,3]>.02)
        print("scena %s a %5.2f s: differenza media sul disegno %.2f%%, oltre il 10%%: %.2f%% dei punti"%(sc,float(s),100*d[m].mean(),100*(d.max(-1)[m]>.1).mean()),flush=True)
        t=np.hstack([A,B,np.clip(d*4,0,1)])[100:1120]; t=cv2.resize(t,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); t=(t.clip(0,1)*255).astype(np.uint8).copy(); cv2.putText(t,"%s:%s"%(sc,s),(8,28),0,.8,(255,255,255),2); o.append(t)
    if len(o)%2: o.append(o[0]*0)
    cv2.imwrite(T+out,np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]),[1,88])
