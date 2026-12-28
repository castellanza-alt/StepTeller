import sys; D="/Volumes/SSD/Temp/NEAT/t077/"; S=D+"sorgenti/ios/docs/design/"
sys.path[:0]=[S+"T-037-primo-avvio/animato",S+"T-036-concetto/rive/slo-in-piedi",S+"T-040-primo-piano"]
from concurrent.futures import ThreadPoolExecutor
from riprendi_b import scatta, argomenti
from PIL import Image, ImageDraw
ST={"fermo":([],[],40),"passo":(["cammina=true"],[],70),"corsa":(["cammina=true","corre=true"],[],66),"dorme":(["dorme=true"],[],160),"saluta":([],[(10,"saluta=1")],60),"esulta":([],[(10,"esulta=1")],44),"tocco":([],[(10,"tocco=1")],40),"annuisce":([],[(10,"annuisce=1")],24),"parla":(["parla=true"],[],50)}
lav=[(s,a) for a in range(3) for s in ST]
def uno(q):
    s,a=q; p,ev,F=ST[s]; f=D+"giro/.in-%s%d.png"%q; scatta(D+"rive/slo-prova",f,argomenti(p+["accessorio=%d"%a,"luce=%d"%a],ev,F)); im=Image.open(f).convert("RGB").crop((80,60,480,540)).resize((200,240)); ImageDraw.Draw(im).text((4,4),"%s %d"%q,fill=(255,0,0)); return im
with ThreadPoolExecutor(6) as ex: ims=list(ex.map(uno,lav))
fo=Image.new("RGB",(9*200,3*240+240+430))
for i,im in enumerate(ims): fo.paste(im,(i%9*200,i//9*240))
# il cambio a meta' dell'esultanza: 0 -> 1 -> 2 -> 0, e la luce insieme
ev=[(10,"esulta=1"),(30,"accessorio=1"),(50,"accessorio=2"),(60,"luce=2"),(110,"accessorio=0")]
for i,F in enumerate((28,31,44,51,58,100,109,112,125)):
    f=D+"giro/.cambio%d.png"%F; scatta(D+"rive/slo-prova",f,argomenti([],ev,F)); im=Image.open(f).convert("RGB").crop((80,60,480,540)).resize((200,240)); ImageDraw.Draw(im).text((4,4),"cambio f%d"%F,fill=(255,0,0)); fo.paste(im,(i*200,720))
for i,(a,no,F) in enumerate([(a,no,F) for a,no in ((0,"false"),(1,"false"),(2,"true")) for F in (100,170,239)]):
    f=D+"giro/.en%d.png"%i; scatta(D+"rive/entrata-prova",f,argomenti(["accessorio=%d"%a,"notte="+no],[],F)); im=Image.open(f).convert("RGB").resize((196,425)); fo.paste(im,(i*200,962))
fo.save(D+"giro/accessori.png")
