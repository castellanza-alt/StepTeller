import subprocess, json, numpy as np, cv2; from concurrent.futures import ThreadPoolExecutor
T="/Volumes/SSD/Temp/NEAT/t085/"; d=lambda k,v:"--data=%s=%s"%(k,v); a=lambda n:"--advance=%d"%n; ex=ThreadPoolExecutor(6)
def cat(q):
    n,p=q; f=T+"catture/te_%s.png"%n; subprocess.run(["nice","rive",T+"rive/finale","--viewport=1120x1120","--fit=contain",*p,"--screenshot="+f],capture_output=True,check=True); return cv2.imread(f,-1)[...,:3].astype(int)
def cima(i,x0=0,x1=1120):          # pt nel riquadro 280 x 280
    m=(np.abs(i-29).max(-1)>40)[:,x0:x1]; y=np.where(m.sum(1)>=3)[0]; return round(float(y[0])/4,1)
out={}
for q,nome in enumerate(("niente","mascherina","cappuccio")):
    b=[d("luce",0),d("accessorio",q),a(1)]
    su=cat(("su%d"%q,b+[a(30)])); giu=[cat(("giu%d_%d"%(q,k),[d("luce",0),d("accessorio",q),d("guscio",2),a(72+k)])) for k in range(0,204,17)]
    out[nome]={"in piedi":cima(su,0,780),"a terra (min)":min(cima(i,0,796) for i in giu),"a terra (max)":max(cima(i,0,796) for i in giu),"z piu' alta":min(cima(i,800) for i in giu)}
    if q==0:
        for t,i in (("in piedi",su),("a terra",giu[0])):
            m=np.abs(i-29).max(-1)>40; y=int(np.where(m[:,:780].any(1))[0][0]); x=np.where(m[y+4,:780])[0]; print("centro della cima,",t,round(float(x.mean())/4,1))
print(json.dumps(out,ensure_ascii=False,indent=1))
K1=list(range(0,340,12)); K4=list(range(0,276,12)); b=[d("luce",0),a(1)]
s1=[cima(i,0,796) for i in ex.map(cat,[("p%d"%k,b+[d("guscio",1),a(k+1)]) for k in K1])]; s4=[cima(i,0,796) for i in ex.map(cat,[("r%d"%k,[d("luce",0),d("guscio",2),a(60),d("guscio",3),a(k+1)]) for k in K4])]
print("scena 1:"," ".join("%.1f=%.0f"%(k/60,v) for k,v in zip(K1,s1))); print("scena 4:"," ".join("%.1f=%.0f"%(k/60,v) for k,v in zip(K4,s4)))
json.dump({"scena1":[[k/60,v] for k,v in zip(K1,s1)],"scena4":[[k/60,v] for k,v in zip(K4,s4)],"cime":out},open(T+"testa.json","w"),ensure_ascii=False,indent=1)
