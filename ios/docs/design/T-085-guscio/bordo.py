import sys; sys.path[:0]=[__import__("os").path.dirname(__import__("os").path.abspath(__file__))]
import pose as P, numpy as np
T="/Volumes/SSD/Temp/NEAT/t085/"
def a(f):
    t=P.Tela(.25,-300,-60,1300,1340,"notte",T+"pezzi",1); f(t); return t.o[...,3]
for dy in (560,585,610):
  for dx in (0,20,40):
    h=a(lambda t:t.metti("testa",P.attorno(*P.PERNO_T,dx,dy,3))); r=[]
    for g in (-6,-4,-2,0):
        for su in range(0,300,10):
            d=a(lambda t:t.metti("guscio_davanti",P.attorno(0,1200,0,-su,g)))
            if (d*h).sum()<2: r.append((g,su)); break
        else: r.append((g,None))
    print(dy,dx,r,flush=True)
