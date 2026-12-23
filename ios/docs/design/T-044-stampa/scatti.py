# cerca gli scatti: per ogni zona, quanto cambia ogni quadro rispetto al precedente e quanto il cambio stesso salta
import cv2, numpy as np, sys
c=cv2.VideoCapture(sys.argv[1]); Z={"cielo":(150,700,0,1178),"viadotto":(700,900,0,1178),"fumetto":(890,1160,50,740),"slo":(1130,1720,60,640),"mondo dx":(920,1650,740,1178),"strada":(1650,1830,0,1178),"numero":(1840,2280,30,1060),"stradina":(2150,2400,30,1100),"sotto":(2400,2556,0,1178)}
p=None; D={k:[] for k in Z}
while 1:
    ok,f=c.read()
    if not ok: break
    f=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None:
        for k,(a,b,l,r) in Z.items(): D[k].append(np.abs(f[a//2:b//2,l//2:r//2]-p[a//2:b//2,l//2:r//2]).mean())
    p=f
for k,v in D.items():
    v=np.array(v); m=np.median(v); med=np.array([np.median(v[max(0,i-6):i+7]) for i in range(len(v))]); s=v/(med+.3); T=[(i+1,round(float(s[i]),1)) for i in np.argsort(-s)[:6] if s[i]>1.6]
    print("%-10s mediana %.2f  max %.2f  scatti"%(k,m,v.max()),T, " quadri fermi", int((v<.02).sum()))
