"""La strada a tante percentuali di giorno, per vedere dove il fondo resta scoperto: passo.py <piani interi/> <uscita.png> <percentuali...>"""
import sys; sys.path[:0]=["/Volumes/SSD/Temp/NEAT/t077/sorgenti"]
from scena import *
from PIL import ImageDraw
v,o=sys.argv[1:3]; c=[float(q) for q in sys.argv[3:]]; alt={n:Image.open(v+n+"-giorno.png").convert("RGBA") for n in ("monte","citta")}; n=min(4,len(c)); q=Image.new("RGB",(n*500,((len(c)+n-1)//n)*470))
for i,p in enumerate(c):
    q.paste(scena(p/100*m["road"],"giorno",alt,k=3).crop((0,600,1179,1700)).resize((497,464),Image.LANCZOS),((i%n)*500,i//n*470)); ImageDraw.Draw(q).text(((i%n)*500+8,i//n*470+8),"%g%%"%p,fill="white")
q.save(o)
