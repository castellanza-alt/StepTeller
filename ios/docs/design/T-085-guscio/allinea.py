import sys; sys.path[:0]=[__import__("os").path.dirname(__import__("os").path.abspath(__file__))]
import pose as P, scene_guscio as S, numpy as np, cv2
T="/Volumes/SSD/Temp/NEAT/t085/"
v=cv2.imread(T+"vera/slo-giorno.png")[1300:2250,100:750].astype(np.float32)
best=[]
for k in np.arange(.500,.540,.002):
    t=P.Tela(float(k),40,900,900,1290,"giorno",T+"pezzi",1); S.in_piedi(t); o=t.o; a=o[...,3]; c=(o[...,:3][...,::-1]*255) if o.max()<=1.01 else o[...,:3][...,::-1]
    m=(a>.98).astype(np.float32); 
    r=cv2.matchTemplate(v,c.astype(np.float32),cv2.TM_SQDIFF,mask=np.repeat(m[...,None],3,2)); r=r/m.sum(); y,x=np.unravel_index(np.argmin(r),r.shape)
    # origine: pixel schermo di (480,1280)
    best.append((float(r.min())**.5,round(float(k),4),100+x+(480-t.x0)*k,1300+y+(1280-t.y0)*k))
for b in sorted(best)[:4]: print(b)
