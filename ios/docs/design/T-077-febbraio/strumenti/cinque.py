"""I cinque punti dell'obiettivo, ricomposti fuori dal telefono: cinque.py <piani interi/> <uscita.png>"""
import sys; sys.path[:0]=["/Volumes/SSD/Temp/NEAT/t077/sorgenti"]
from scena import *
v,o=sys.argv[1:3]; q=Image.new("RGB",(5*330,3*545))
for r,l in enumerate(("giorno","sera","notte")):
    alt={n:Image.open(v+n+"-"+l+".png").convert("RGBA") for n in ("monte","citta")}
    for i,c in enumerate((.05,.25,.40,.60,.95)): q.paste(scena(c*m["road"],l,alt).resize((328,534),Image.LANCZOS),(i*330,r*545))
q.save(o)
