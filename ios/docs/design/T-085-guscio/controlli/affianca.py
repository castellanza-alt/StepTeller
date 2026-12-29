"""Affianca il video accettato e la ripresa dell'app, sincronizzati sul movimento di Slo.  affianca.py <ripresa.mov> <uscita.mp4>"""
import subprocess, sys, numpy as np, cv2
T="/Volumes/SSD/Temp/NEAT/t085/"; F="/opt/homebrew/bin/ffmpeg"
def curva(f,box,ss=0,t=None):
    x,y,w,h=box; c=[F,"-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",f,"-vf","fps=60,scale=1178:-2,crop=%d:%d:%d:%d,scale=%d:%d,format=gray"%(w,h,x,y,w//4,h//4),"-f","rawvideo","-"]
    a=np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.uint8).reshape(-1,h//4,w//4).astype(np.int16); return np.abs(np.diff(a,axis=0)).mean((1,2)),a
mov,out=sys.argv[1:3]; box=(40,1400,640,800)
a,_=curva(T+"T-085-si-sdraia-2.mp4",box); b,_=curva(mov,box,5)
from numpy.lib.stride_tricks import sliding_window_view as sw
sel=np.r_[60:380,1160:1420]        # scene 1 e 4
s=np.array([np.corrcoef(a[sel],b[o:o+len(a)][sel])[0,1] for o in range(len(b)-len(a))]); o=int(s.argmax()); print("ripresa: inizio a %.3f s, somiglianza del movimento %.3f"%(5+o/60,s[o]))
for n,q in (("scena 1",np.r_[60:380]),("scena 4",np.r_[1160:1420])):
    v=[np.corrcoef(a[q],b[o+k:o+k+len(a)][q])[0,1] for k in range(-15,16)]; print(n,"sfasamento",(int(np.argmax(v))-15),"fotogrammi, somiglianza %.3f"%max(v))
ini=5+o/60; open(T+"ripresa/inizio.txt","w").write("%.4f"%ini)
import os
et=T+"ripresa/etichette.png"
from PIL import Image, ImageDraw, ImageFont
im=Image.new("RGB",(1660,90),(18,18,20)); d=ImageDraw.Draw(im); f=ImageFont.truetype("/System/Library/Fonts/SFNS.ttf",38)
for x,s_ in ((415,"Video accettato"),(1245,"Dall'app, file definitivo")): d.text((x,45),s_,font=f,fill=(240,240,240),anchor="mm")
im.save(et)
subprocess.run(["nice",F,"-y","-v","error","-i",T+"T-085-si-sdraia-2.mp4","-ss","%.4f"%ini,"-t","24.75","-i",mov,"-loop","1","-framerate","60","-i",et,"-filter_complex","[0:v]fps=60,scale=820:-2,crop=820:1776:0:0,setsar=1[a];[1:v]fps=60,scale=820:-2,crop=820:1776:0:0,setsar=1[b];[a]pad=830:1776:0:0:0x121214[a1];[b]pad=830:1776:10:0:0x121214[b1];[a1][b1]hstack[v];[2:v][v]vstack=shortest=1[o]","-map","[o]","-t","24.75","-r","60","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",out],check=True); print(os.path.getsize(out)/1e6,"MB")
