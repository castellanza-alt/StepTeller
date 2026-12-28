import sys; from cade import *
o=D+"forme/"; os.makedirs(o,exist_ok=True); n=0
for nome,w,h,s in K.STELLE+K.CUORI:
    im=svg(nome,w,h,s,6).resize((w*3,h*3),Image.LANCZOS)
    for l in ("giorno","sera","notte"): tinta(im,l).save(o+nome+"_"+l+".png"); tinta(im,l).save(o+nome+"_"+l+".webp",quality=88); n+=os.path.getsize(o+nome+"_"+l+".webp")
print("forme KB",n/1024)
