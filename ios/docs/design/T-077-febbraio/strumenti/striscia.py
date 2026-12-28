"""La citta' intera di giorno, a strisce, per guardarla: striscia.py <modulo> <uscita>"""
import sys, importlib, numpy as np; import piani_festa as P; from PIL import Image
V=importlib.import_module(sys.argv[1]); g,l=V.citta(); a=P.rendi(g,"striscia",1413)
o=a[...,:3]+(1-a[...,3:])*np.array([.42,.66,.93]); im=Image.fromarray((o*255).clip(0,255).astype(np.uint8)).crop((0,200*3,1413*3,500*3))
q=Image.new("RGB",(1420*3//2,2*905)); q.paste(im.crop((0,0,2130,900)),(0,0)); q.paste(im.crop((2110,0,4239,900)),(0,905)); q.save(sys.argv[2])
