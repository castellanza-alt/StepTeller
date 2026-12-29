import subprocess, sys, numpy as np, cv2; from concurrent.futures import ThreadPoolExecutor
T="/Volumes/SSD/Temp/NEAT/t085/"; d=lambda k,v:"--data=%s=%s"%(k,v); a=lambda n:"--advance=%d"%n; ex=ThreadPoolExecutor(6)
def cat(q):
    n,p,v=q; f=T+"catture/moto_%s.png"%n; subprocess.run(["nice","rive",T+"rive/finale","--viewport=%dx%d"%(v,v),"--fit=contain",*p,"--screenshot="+f],capture_output=True); return cv2.imread(f,-1)[...,:3]
def salti(nome,S,da=0):
    S=np.stack(S).astype(np.int16); m=(np.abs(S-29).max(-1)>8).any(0); c=np.array([np.abs(S[i+1]-S[i]).max(-1)[m].mean() for i in range(len(S)-1)]); vic=np.array([max([c[j] for j in range(max(0,i-3),min(len(c),i+4)) if j!=i]) for i in range(len(c))]); r=c/np.maximum(vic,.6)
    print(nome,"cambio massimo %.1f"%c.max(),"; colpi oltre 1,8:",[("%.2f s"%((i+1+da)/60),round(float(r[i]),1),round(float(c[i]),1)) for i in np.argsort(-r)[:12] if r[i]>1.8])
if sys.argv[1]=="salti":
    for l,q in ((1,2),(0,1)):
        b=[d("luce",l),d("accessorio",q),a(1)]; salti("scena 1, luce %d acc %d"%(l,q),list(ex.map(cat,[("a%d"%k,b+[d("guscio",1),a(k)],560) for k in range(1,350)]))); salti("scena 4, luce %d acc %d"%(l,q),list(ex.map(cat,[("b%d"%k,[d("luce",l),d("accessorio",q),d("guscio",2),a(60),d("guscio",3),a(k)],560) for k in range(1,300)])))
if sys.argv[1]=="foglio":
    l,q=int(sys.argv[2]),int(sys.argv[3]); b=[d("luce",l),d("accessorio",q),a(1)]
    v=[("f%d"%k,b+[d("guscio",1),a(k)],1120) for k in (200,212,224,236,248,258,268,276,284,292,300,312)]+[("g%d"%k,[d("luce",l),d("accessorio",q),d("guscio",2),a(60),d("guscio",3),a(k)],1120) for k in (60,100,136,146,156,166,176,186,196,206,218,236)]
    S=[x[330:1090,130:890] for x in ex.map(cat,v)]; o=np.vstack([np.hstack(S[i:i+6]) for i in range(0,24,6)]); cv2.imwrite(T+sys.argv[4],cv2.resize(o,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA),[1,88])
if sys.argv[1]=="alba":
    v=[("l%d"%k,[d("luce",2),d("accessorio",int(sys.argv[2])),d("guscio",2),a(60),d("luce",int(sys.argv[3])),a(k)],1120) for k in (1,8,14,18,22,28,36,44)]
    S=[x[560:1090,130:890] for x in ex.map(cat,v)]; o=np.vstack([np.hstack(S[i:i+4]) for i in (0,4)]); cv2.imwrite(T+sys.argv[4],cv2.resize(o,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA),[1,88])
if sys.argv[1]=="luce_mossa":
    A=[("m%d"%k,[d("luce",1),a(1),d("guscio",1),a(168),d("luce",2),a(k)],560) for k in range(1,60)]; B=[("n%d"%k,[d("luce",2),d("guscio",2),a(60),d("guscio",3),a(140),d("luce",0),a(k)],560) for k in range(1,60)]; C=[("q%d"%k,[d("luce",1),a(1),d("guscio",1),a(225),d("luce",2),a(k)],560) for k in range(1,60)]
    r=[]
    for n,v in (("sera->notte al cambio di figura",A),("notte->giorno mentre si alza",B),("sera->notte mentre scende",C)):
        S=list(ex.map(cat,v)); salti(n,S); r.append(np.hstack([S[i][120:545,60:460] for i in range(0,48,6)]))
    cv2.imwrite(T+"m4.jpg",np.vstack(r),[1,88])
