"""Esce a meta' dalle scene e misura quanto cambia il disegno fra un fotogramma e il dopo. Un salto e' un cambio molto piu' grande dei vicini."""
import subprocess, sys, pickle; from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
T="/Volumes/SSD/Temp/NEAT/t085/"; d=lambda k,v:"--data=%s=%s"%(k,v); a=lambda n:"--advance=%d"%n; f=lambda s:a(round(s*60)); G=29
B=[d("luce",2),a(1)]; CASI={}
for s in ((.05,.12,.2) if "breve" in sys.argv else (.05,.12,.8,1.4,2.2,3.05,3.25,3.7,4.1,4.45,4.75,5.1,5.4)): CASI["si sdraia, a %.2f torna su"%s]=(B+[d("guscio",1),f(s)],[d("guscio",0)],85)
for s in (.5,1.7,3.0): CASI["dorme, a %.1f torna su"%s]=(B+[d("guscio",2),f(s)],[d("guscio",0)],85); CASI["dorme, a %.1f si alza"%s]=(B+[d("guscio",2),f(s)],[d("guscio",3)],40); CASI["dorme, a %.1f tocco"%s]=(B+[d("guscio",2),f(s)],[d("tocco",1)],40)
CASI["primo respiro, a 1.6 torna su"]=(B+[d("guscio",1),f(7.05)],[d("guscio",0)],85); CASI["primo respiro, a 1.6 tocco"]=(B+[d("guscio",1),f(7.05)],[d("tocco",1)],40)
for s in (.1,.8,1.95,2.5): CASI["un occhio, a %.2f torna su"%s]=(B+[d("guscio",2),f(1),d("tocco",1),f(s)],[d("guscio",0)],85)
for s in (.3,1.6,2.35,2.6,2.9,3.4,3.75,3.95,4.3): CASI["si alza, a %.2f subito in piedi"%s]=(B+[d("guscio",2),f(1),d("guscio",3),f(s)],[d("guscio",0)],85)
def cattura(q):
    nome,i,p=q; o=T+"catture/int_%s_%d.png"%(abs(hash(nome))%10**8,i); subprocess.run(["nice","rive",T+"rive/finale","--viewport=560x560",*p,"--screenshot="+o],capture_output=True); return cv2.imread(o,-1)[...,:3].astype(np.int16)
def serie(nome,prima,evento,n):
    v=[(nome,-3+k,prima[:-1]+[a(int(prima[-1].split("=")[1])-2+k)]) for k in range(3)]+[(nome,k,prima+evento+([a(k)] if k else [])) for k in range(n)]
    with ThreadPoolExecutor(6) as ex: return np.stack(list(ex.map(cattura,v)))
if __name__=="__main__":
    fuori={}
    for nome,(p,e,n) in CASI.items():
        if "breve" in sys.argv and not ("si alza, a" in nome or nome[:13] in ("si sdraia, a ",) and "0." in nome[:16]): continue
        S=serie(nome,p,e,n); m=(np.abs(S-G).max(-1)>8).any(0); c=np.array([np.abs(S[i+1]-S[i]).max(-1)[m].mean() for i in range(len(S)-1)])
        vic=np.array([max([c[j] for j in range(max(0,i-3),min(len(c),i+4)) if j!=i]) for i in range(len(c))]); r=c/np.maximum(vic,.6); i=int(r.argmax()); fuori[nome]=(S.astype(np.uint8),c)
        print("%-34s cambio piu' grande %5.1f; colpo %.1fx i vicini al fotogramma %+d (%.1f)%s"%(nome,c.max(),r[i],i-2,c[i],"   <<<" if r[i]>1.8 and c[i]>1.5 else ""),flush=True)
    pickle.dump(fuori,open(T+"interruzioni.pkl","wb"))
