import sys; D="/Volumes/SSD/Temp/NEAT/t077/"; S=D+"sorgenti/ios/docs/design/"; sys.path[:0]=[S+"T-037-primo-avvio/animato",S+"T-036-concetto/rive/slo-in-piedi"]
from concurrent.futures import ThreadPoolExecutor
from riprendi_b import scatta, argomenti
from PIL import Image, ImageDraw
P={"fermo":([],[],40),"orecchio":([],[],566),"passo":(["cammina=true"],[],84),"corsa":(["cammina=true","corre=true"],[],66),"dorme":(["dorme=true"],[],160),"saluta":([],[(10,"saluta=1")],68),"esulta":([],[(10,"esulta=1")],40),"tocco":([],[(10,"tocco=1")],26)}
def fai(nome,lav,col=4,lato=460,scena="slo-prova"):
    def uno(q):
        i,(s,a,l)=q; p,ev,F=P[s]; f=D+"giro/.v%s%d.png"%(nome,i); scatta(D+"rive/"+scena,f,["--viewport=1680x1680","--fit=contain"]+argomenti(p+["accessorio=%d"%a,"luce=%d"%l],ev,F)); im=Image.open(f).convert("RGB"); return im.crop((300,150,1300,1150)).resize((lato,lato),Image.LANCZOS)
    with ThreadPoolExecutor(5) as ex: ims=list(ex.map(uno,enumerate(lav)))
    r=(len(lav)+col-1)//col; fo=Image.new("RGB",(col*lato,r*lato))
    for i,(im,(s,a,l)) in enumerate(zip(ims,lav)): ImageDraw.Draw(im).text((6,6),"%s acc%d luce%d"%(s,a,l),fill=(200,0,0)); fo.paste(im,(i%col*lato,i//col*lato))
    fo.save(D+"giro/v-%s.png"%nome)
if __name__=="__main__":
    fai("maschera",[("fermo",1,0),("passo",1,1),("corsa",1,2),("dorme",1,2),("saluta",1,0),("esulta",1,1),("tocco",1,0),("fermo",1,2)])
    fai("cappuccio",[("fermo",2,0),("orecchio",2,0),("corsa",2,1),("dorme",2,2),("saluta",2,0),("esulta",2,1),("tocco",2,0),("fermo",2,2)])
