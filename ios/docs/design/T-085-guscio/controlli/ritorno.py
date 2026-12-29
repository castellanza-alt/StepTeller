import subprocess, numpy as np, cv2; from concurrent.futures import ThreadPoolExecutor
T="/Volumes/SSD/Temp/NEAT/t085/"; d=lambda k,v:"--data=%s=%s"%(k,v); a=lambda n:"--advance=%d"%n
def cat(q):
    c,p,n=q; f=T+"catture/rit_%s.png"%n; subprocess.run(["nice","rive",T+"rive/"+c,"--viewport=560x560",*p,"--screenshot="+f],capture_output=True); return cv2.imread(f,-1)[...,:3].astype(int)
ex=ThreadPoolExecutor(6)
giri={"giro intero, notte":[d("luce",2),a(1),d("guscio",1),a(420),d("guscio",3),a(330),d("guscio",0),a(60)],"torna su a meta', cappuccio":[d("luce",1),d("accessorio",2),a(1),d("guscio",1),a(250),d("guscio",0),a(160)],
      "tocco e poi si alza, mascherina, giorno":[d("luce",0),d("accessorio",1),d("guscio",2),a(60),d("tocco",1),a(40),d("guscio",3),a(520),d("guscio",0),a(30)],"subito in piedi":[d("luce",2),d("guscio",2),a(200),d("guscio",4),a(70)]}
for n,p in giri.items():
    l=[x for x in p if "luce" in x or "accessorio" in x]; b=cat(("finale",p,"b")); v=list(ex.map(cat,[("oggi",l+[a(k)],"o%d"%k) for k in range(1,420,4)])); e=[np.abs(x-b).sum() for x in v]; k=1+4*int(np.argmin(e)); v=list(ex.map(cat,[("oggi",l+[a(j)],"p%d"%j) for j in range(max(1,k-5),k+6)])); e=[int((np.abs(x-b).max(-1)>0).sum()) for x in v]; print("%-42s punti diversi da oggi: %d (allo stesso istante del respiro)"%(n,min(e)),flush=True)
# da che fotogramma un «esulta» ha effetto
import sys; sys.exit() if "solo" in sys.argv else None
for n,p in {"da torna su (era sdraiata)":[d("guscio",2),a(60),d("guscio",0)],"da torna su (mattina a 3 s)":[d("guscio",2),a(30),d("guscio",3),a(180),d("guscio",0)],"da subito in piedi (4)":[d("guscio",2),a(60),d("guscio",4)]}.items():
    o=[]
    def prova(k): x=cat(("finale",p+[a(k),d("esulta",1),a(20)],"e%d"%k)); y=cat(("finale",p+[a(k),d("parla","false"),a(20)],"f%d"%k)); return np.abs(x-y).max()>40
    r=dict(zip(range(1,110,4),ex.map(prova,range(1,110,4)))); print(n,"-> il gesto prende da",min([k for k in r if all(r[j] for j in r if j>=k)] or [999])/60,"s")
