# foglio di fasi di Slo sola: python foglio.py uscita.png n colonne lato [zoom x y] [moto]
import sys,subprocess
Q="/Volumes/SSD/Developer/neat-design/ios/docs/design/T-044-stampa"
out,n,c,l=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); z,x,y=[float(v) for v in (sys.argv[5:8] or [1,0,0])]; moto=sys.argv[8] if len(sys.argv)>8 else "1"; fa=sys.argv[9] if len(sys.argv)>9 else "i/%d"%n
r=-(-n//c); w=240/z
js='''ST=STILI.P2;V="A";C=CFG.A;tinta("slo");let h="";for(let i=0;i<%d;i++){const f=%s;h+=`<svg width="%d" height="%d" viewBox="%f %f %f %f" style="background:${i%%2?"#5E8CC4":"#8E6BB8"}"><path d="M-200,0H200" stroke="#fff" stroke-width="1"/><g>${Array.from({length:9},(_,k)=>`<path d="M${(k*20-f*VELO)%%180-60},0v6" stroke="#000" stroke-width="2"/>`).join("")}</g>${passo({fase:f,moto:%s,chiuso:+(window.CHI||[0])[i%%(window.CHI||[0]).length],bocca:+(window.BOC||[0])[i%%(window.BOC||[0]).length]})}<text x="%f" y="%f" font-size="%f" fill="#fff">${f.toFixed(3)}</text></svg>`}document.body.innerHTML=h;window.pronta=true;'''%(n,fa,l,l,-110+x,-205+y,w,w,moto,-106+x,-205+y+w*.07,w*.06)
f="/Volumes/SSD/Temp/NEAT/t044/giro/foglio.html"
open(f,"w").write('<!doctype html><meta charset="utf-8"><style>*{margin:0}body{width:%dpx;font-size:0}</style><svg id="scena"></svg>'%(c*l)+"".join('<script src="%s"></script>'%s for s in [Q+"/slo.js","../pezzi/misure.js",Q+"/stampa.js",Q+"/stili.js",Q+"/pop.js",Q+"/passo.js"])+"<script>%s;%s</script>"%(__import__("os").environ.get("PRE",""),js))
sys.exit(subprocess.run(["node",Q+"/scatta.mjs",f,out,str(c*l),str(r*l),"1"]).returncode)
