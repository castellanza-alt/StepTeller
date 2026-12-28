import json,sys; from PIL import Image
S="/Volumes/SSD/Developer/neat-design/ios/App/Strada/"; D="/Volumes/SSD/Temp/NEAT/t077/"; m=json.load(open(S+"mondo.json"))
def piano(n,l,cart=S):
    p=next(q for q in m["planes"] if q["name"]==n); o=Image.new("RGBA",(round(p["width"]*3),672*3),(0,0,0,0))
    for i,t in enumerate(p["tiles"]):
        if t["h"]>0: im=Image.open(cart+"%s_%s_%d.webp"%(n,l,i)).convert("RGBA"); o.paste(im,(i*256*3,t["y"]*3))
    return o
if __name__=="__main__":
    for n in ("monte","citta"):
        for l in ("giorno","sera","notte"):
            o=piano(n,l); b=Image.new("RGB",o.size,(170,215,240) if l=="giorno" else (245,200,170) if l=="sera" else (40,50,95)); b.paste(o,(0,0),o); b.crop((0,170*3,b.width,612*3)).save(D+"giro/oggi-%s-%s.png"%(n,l)); print(n,l,o.size,Image.open(S+"%s_%s_0.webp"%(n,l)).size)
