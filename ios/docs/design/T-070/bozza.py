import subprocess, math
from PIL import Image, ImageDraw, ImageFont
SRC='/Volumes/SSD/Temp/NEAT/t046/T-046-B-primo-avvio.jpg'
ANTON='/Volumes/SSD/Developer/StepTeller/ios/App/Fonts/Anton-Regular.ttf'
im=Image.open(SRC).convert('RGB'); W0,H0=im.size
# celle: colonne e righe non scure
def runs(vals,least):
    out=[];s=None
    for i,v in enumerate(vals+[False]):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s>least: out.append((s,i))
            s=None
    return out
dark=lambda p: max(p)<45 and abs(p[0]-p[1])<12
cols=runs([sum(not dark(im.getpixel((x,y))) for y in range(100,H0,97))>5 for x in range(W0)],300)
rows=runs([sum(not dark(im.getpixel((x,y))) for x in range(20,W0,41))>10 for y in range(H0)],600)
print(cols,rows)
cell=lambda c,r: im.crop((cols[c][0],rows[r][0],cols[c][1],rows[r][1]))
goal,road=cell(0,1),cell(2,0); w,h=goal.size; u=w/393; print(w,h,h/u)
# il bottone «Ho capito» dalla schermata della strada
y0,y1=int(750*u),int(838*u); goal.paste(road.crop((0,y0,w,y1)),(0,y0))
K=2.4; goal.resize((round(w*K),round(h*K)),Image.LANCZOS).save('base.png'); PW,PH=round(w*K),round(h*K)
INK='#141414'
FL="M21,1 Q21.72,5.36 25.11,8.89 Q28.50,12.42 31.89,16.78 Q35.28,21.14 36.00,28.00 Q36.45,33.55 34.52,37.81 Q32.58,42.08 28.81,44.52 Q25.05,46.95 20.00,47.00 Q14.95,46.95 11.19,44.69 Q7.42,42.42 5.48,38.48 Q3.55,34.55 4.00,29.50 Q4.31,26.31 5.44,23.91 Q6.58,21.50 7.89,19.09 Q9.19,16.69 10.00,13.50 Q11.24,14.50 12.09,15.52 Q12.93,16.54 13.44,17.65 Q13.96,18.75 14.20,20.00 Q15.87,17.75 17.32,14.85 Q18.77,11.96 19.75,8.48 Q20.73,5.00 21.00,1.00 Z"
FH="M20.5,21.5 Q21.12,24.18 23.02,26.28 Q24.92,28.38 26.65,30.72 Q28.38,33.07 28.50,36.50 Q28.48,39.01 27.41,40.80 Q26.33,42.58 24.43,43.54 Q22.52,44.49 20.00,44.50 Q17.48,44.49 15.57,43.56 Q13.67,42.62 12.59,40.94 Q11.52,39.26 11.50,37.00 Q11.55,35.03 12.31,33.55 Q13.08,32.07 14.02,30.72 Q14.95,29.37 15.50,27.80 Q16.34,28.40 16.89,28.95 Q17.44,29.50 17.77,30.05 Q18.11,30.60 18.30,31.20 Q18.95,29.95 19.40,28.46 Q19.86,26.98 20.13,25.24 Q20.40,23.50 20.50,21.50 Z"
def flame(x,y,k): return f'<g transform="translate({x},{y}) scale({k})" stroke-linejoin="round"><path d="{FL}" transform="translate(2.2,3.2)" fill="{INK}" stroke="{INK}" stroke-width="2.6"/><path d="{FL}" fill="url(#fl)" stroke="{INK}" stroke-width="2.6"/><path d="{FH}" fill="#FFC629"/></g>'
star=' '.join(f'{12+math.sin(i*math.pi/5)*(7.6 if i%2==0 else 3.4):.2f},{17-math.cos(i*math.pi/5)*(7.6 if i%2==0 else 3.4):.2f}' for i in range(10))
def jolly(x,y,k,t=6): return f'<g transform="translate({x},{y}) rotate({t}) scale({k})" stroke="{INK}" stroke-width="2.6"><rect x="2.5" y="3.5" width="24" height="34" rx="4" fill="{INK}"/><rect width="24" height="34" rx="4" fill="#E5231B"/><rect x="3" y="3" width="18" height="28" rx="2" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1"/><polygon points="{star}" fill="#FFC629" stroke-width="1.8" stroke-linejoin="round"/></g>'
T=lambda s,x,y,z,wt=800,col=INK,a='start':f'<text x="{x}" y="{y}" font-family="Tondo" font-weight="{wt}" font-size="{z}" fill="{col}" text-anchor="{a}">{s}</text>'
R=lambda s:f'<tspan fill="#C81B14" font-weight="800">{s}</tspan>'
def dashes(red,n):
    return ''.join(f'<path d="M{20+25*i},72 h20 l-3,9 h-20 Z" fill="{"#E5231B" if i<red else "#fff"}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>' for i in range(n))
def bubble():
    x,y,W,H=17.5,205,359,127;r=24
    d=f'M{x+r},{y} H{x+W-r} Q{x+W},{y} {x+W},{y+r} V{y+H-r} Q{x+W},{y+H} {x+W-r},{y+H} H209 Q203,{y+H+11} 183,{y+H+18} Q185,{y+H+9} 178,{y+H} H{x+r} Q{x},{y+H} {x},{y+H-r} V{y+r} Q{x},{y} {x+r},{y} Z'
    return f'<path d="{d}" transform="translate(0,3)" fill="{INK}" opacity=".9"/><path d="{d}" fill="url(#pa)" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'+T('Ci vediamo anche domani?',35.5,239,23.5)+T(f'Ogni volta che arrivi all\'obiettivo, la {R("serie")}',35.5,266,16.2,600,'#4A4744')+T('si allunga di un giorno. E se un giorno salta,',35.5,287.5,16.2,600,'#4A4744')+T(f'ci pensa un {R("Jolly")}.',35.5,309,16.2,600,'#4A4744')
def card(): return f'<rect x="24" y="602" width="345" height="145" rx="17" fill="{INK}"/><rect x="24" y="598" width="345" height="145" rx="17" fill="#FFFEF9" stroke="{INK}" stroke-width="2.6"/>'
def A():
    return card()+flame(38,609,1.12)+T('Serie',96,630,18.5)+T('I giorni di fila in cui arrivi all\'obiettivo.',96,651,14.4,600,'#5C5853')+f'<path d="M38,672.5 H355" stroke="{INK}" stroke-opacity=".25" stroke-width="1.6" stroke-dasharray="5 4"/>'+jolly(48,687,1.18)+T('Jolly',96,697,18.5)+T('Ne guadagni uno ogni 15 giorni di fila.',96,716,14.4,600,'#5C5853')+T('Salva la serie da solo.',96,733.5,14.4,600,'#5C5853')
def B():
    s=card();p=(345-28)/7
    for i,g in enumerate('LMMGVSD'):
        x=38+p*(i+.5)
        if i==3: s+=f'<rect x="{x-p/2+1}" y="606" width="{p-2}" height="70" rx="10" fill="#FFE9B0"/>'+jolly(x-11.5,613,.96,6)
        else: s+=flame(x-17,611,.84)
        s+=T(g,x,670,13.5,800,INK if i!=3 else '#C81B14','middle')
    s+=f'<path d="M38,683 H355" stroke="{INK}" stroke-opacity=".25" stroke-width="1.6" stroke-dasharray="5 4"/>'
    return s+T('Giovedì hai saltato: il Jolly ha salvato la serie.',196.5,704,14.4,800,INK,'middle')+T('Ne guadagni uno ogni 15 giorni di fila.',196.5,725,14.4,600,'#5C5853','middle')
def page(f): return f'''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:Tondo;font-weight:100 900;src:url(file:///System/Library/Fonts/SFNSRounded.ttf)}}body{{margin:0;width:{PW}px;height:{PH}px;background:url(base.png);overflow:hidden}}</style><svg width="{PW}" height="{PH}" viewBox="0 0 393 {PH/PW*393:.2f}"><defs><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0372B"/><stop offset="1" stop-color="#FF8A3C"/></linearGradient><linearGradient id="pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFEF9"/><stop offset="1" stop-color="#F6EFE2"/></linearGradient></defs>{dashes(6,8)}{bubble()}{f()}</svg>'''
for n,f in(('A',A),('B',B)):
    open(n+'.html','w').write(page(f))
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--allow-file-access-from-files','--hide-scrollbars','--no-first-run',f'--user-data-dir=/Volumes/SSD/Temp/NEAT/t070/chrome',f'--window-size={PW},{PH}','--force-device-scale-factor=1',f'--screenshot={n}.png',f'file:///Volumes/SSD/Temp/NEAT/t070/lavoro/{n}.html'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
f=ImageFont.truetype(ANTON,60);s=Image.new('RGB',(PW*2+120,PH+150),'#FFF6E3');d=ImageDraw.Draw(s)
for i,(n,t) in enumerate((('A','A · DUE RIGHE'),('B','B · LA SETTIMANA'))):
    x=40+i*(PW+40);d.text((x,62),t,font=f,fill=INK,anchor='lm');s.paste(Image.open(n+'.png').convert('RGB'),(x,120))
s.save('../T-070-serie-e-jolly.jpg',quality=92);print(s.size)
