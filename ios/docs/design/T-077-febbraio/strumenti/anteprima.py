import sys,os,subprocess,json; D="/Volumes/SSD/Temp/NEAT/t077/"; sys.path[:0]=["/Volumes/SSD/Developer/neat-design/ios/docs/design/T-077-febbraio"]
import numpy as np, cv2
from PIL import Image
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; L=D+"lavoro/"; os.makedirs(L,exist_ok=True)
X0,Y0,W,H=20,-120,1040,900                       # la tela, px di Slo
def rendi(svg,nome,k=1.8):
    f,o=L+nome+".html",L+nome+".png"; w,h=int(round(W*k)),int(round(H*k)); open(f,"w").write('<!doctype html><meta charset="utf-8"><style>body{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%d %d %d %d">%s</svg>'%(w,h,X0,Y0,W,H,svg)); pr=os.path.getmtime(o) if os.path.exists(o) else 0
    subprocess.run([CH,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--no-first-run","--user-data-dir="+L+"chrome","--default-background-color=00000000","--window-size=%d,%d"%(w,h),"--screenshot="+o,"file://"+f],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90); assert os.path.getmtime(o)>pr; return Image.open(o).convert("RGBA")
P=json.load(open("/Volumes/SSD/Temp/NEAT/t040/slo/pezzi.json"))
def pezzo(o,n,k,l=""):
    im=Image.open("/Volumes/SSD/Temp/NEAT/t040/slo/%s%s.webp"%(n,l)).convert("RGBA"); q=P[n]; w,h=im.width*q["scala"],im.height*q["scala"]; im=im.resize((round(w*k),round(h*k)),Image.LANCZOS); o.alpha_composite(im,(round((q["cx"]-w/2-X0)*k),round((q["cy"]-h/2-Y0)*k)))
def testa(davanti,dietro=None,k=1.8,occhi="occhio",bocca="bocca_chiusa",fondo=(214,226,226,255),l=""):
    o=Image.new("RGBA",(int(round(W*k)),int(round(H*k))),fondo)
    if dietro: o.alpha_composite(dietro)
    pezzo(o,"testa",k,l)
    if davanti: o.alpha_composite(davanti)
    for n in (bocca,occhi+"_s",occhi+"_d"): pezzo(o,n,k,l)
    return o.convert("RGB")
