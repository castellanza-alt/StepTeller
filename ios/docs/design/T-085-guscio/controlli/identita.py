"""Con guscio a 0 il file nuovo deve dare gli stessi pixel di quello di oggi: stesse mosse, stessi istanti, confronto punto per punto."""
import subprocess, sys; from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
T="/Volumes/SSD/Temp/NEAT/t085/"; d=lambda k,v:"--data=%s=%s"%(k,v); a=lambda n:"--advance=%d"%n
P=[]
for l in (0,1,2):
    for n in (1,95,247,563): P.append(("ferma, luce %d, %d"%(l,n),[d("luce",l),a(n)]))
    for q in (0,1,2):
        P.append(("passo luce %d acc %d"%(l,q),[d("luce",l),d("accessorio",q),a(5),d("cammina","true"),a(61+7*q)])); P.append(("dorme luce %d acc %d"%(l,q),[d("luce",l),d("accessorio",q),d("dorme","true"),a(140+50*l)]))
        for g in ("saluta","esulta","tocco","annuisce"): P.append(("%s luce %d acc %d"%(g,l,q),[d("luce",l),d("accessorio",q),a(30),d(g,1),a(22+17*q)]))
P+=[("corsa",[d("cammina","true"),d("corre","true"),a(77)]),("da corsa a ferma",[d("cammina","true"),d("corre","true"),a(77),d("cammina","false"),d("corre","false"),a(11)]),("dorme e si sveglia",[d("dorme","true"),a(200),d("dorme","false"),a(12)]),("si addormenta, meta'",[a(100),d("dorme","true"),a(14)]),
    ("saluta poi esulta",[a(20),d("saluta",1),a(25),d("esulta",1),a(9)]),("esulta poi tocco",[a(20),d("esulta",1),a(31),d("tocco",1),a(6)]),("saluta due volte",[a(20),d("saluta",1),a(25),d("saluta",1),a(9)]),("tocco mentre cammina",[d("cammina","true"),a(33),d("tocco",1),a(20),a(60)]),("tocco mentre dorme",[d("dorme","true"),a(90),d("tocco",1),a(18)]),("dopo il tocco dorme",[d("dorme","true"),a(90),d("tocco",1),a(170)]),
    ("dopo il saluto",[a(20),d("saluta",1),a(200)]),("dopo la festa",[d("luce",2),a(20),d("esulta",1),a(260)]),("parla",[d("parla","true"),a(66)]),("parla e cammina",[d("parla","true"),d("cammina","true"),a(140)]),("smette di parlare",[d("parla","true"),a(66),d("parla","false"),a(5)]),
    ("da giorno a sera",[a(40),d("luce",1),a(17)]),("da sera a notte",[d("luce",1),a(40),d("luce",2),a(17)]),("da notte a giorno",[d("luce",2),d("accessorio",2),a(40),d("luce",0),a(17)]),("mette il cappuccio",[a(40),d("accessorio",2),a(1)])]
def uno(q):
    i,(nome,p)=q; o=[]
    for c in ("oggi","finale"):
        f=T+"catture/id_%s_%d.png"%(c,i); subprocess.run(["nice","rive",T+"rive/"+c,"--viewport=1120x1120","--fit=contain",*p,"--screenshot="+f],capture_output=True); o.append(cv2.imread(f,-1).astype(int))
    e=np.abs(o[0]-o[1]).max(-1); return nome,int((e>0).sum()),int(e.max())
with ThreadPoolExecutor(5) as ex: r=list(ex.map(uno,enumerate(P)))
for n,k,m in r:
    if k: print("DIVERSO  %-28s %d punti, al piu' %d su 255"%(n,k,m))
print(len(r),"situazioni,",sum(k==0 for _,k,_ in r),"identiche punto per punto")
