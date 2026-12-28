import sys; from PIL import Image; O="/Volumes/SSD/Temp/NEAT/t077/scatti/"
p,luci,h,o=sys.argv[1],sys.argv[2].split(","),int(sys.argv[3]),sys.argv[4]; r=[]
for l in luci: r.append([Image.open(O+"%s-%s-%s.png"%(p,l,q)).convert("RGB") for q in (5,25,40,60,95)])
w=round(r[0][0].width*h/r[0][0].height); f=Image.new("RGB",(5*(w+8),len(luci)*(h+8)),"white")
for j,x in enumerate(r):
    for i,im in enumerate(x): f.paste(im.resize((w,h),Image.LANCZOS),(i*(w+8),j*(h+8)))
f.save(o)
