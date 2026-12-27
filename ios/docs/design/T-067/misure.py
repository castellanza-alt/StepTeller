import math, subprocess, sys, random
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFont
from bozze import text, head, HOURS, INK, IOS, SH
ANTON=IOS+'/App/Fonts/Anton-Regular.ttf'
wide=lambda s,z,sp=0: ImageFont.truetype(ANTON,1000).getlength(s)*z/1000+sp*len(s)
NIGHT={**HOURS,18:460,19:380,20:90,21:130}; assert sum(NIGHT.values())==7300
D=dict(
 giorno=dict(h=HOURS,now=17,t='17:41',n='6.240',s=6240,g=[('0','#FFF4A2'),('.14','#FFEB72'),('.36','#FFBB37'),('.62','#FF8A2D'),('.84','#FF6936'),('1','#FF573B')],top='#AFE47E',mid='#7FCB67',bot='#60B55E',hill1='#8FD571',hill2='#6CBC5E',dot='#3E7F42',ray='#3F8B45',zero='#FFF9DD',zedge='#2E5B34',late='#4F6B55',lab='#173A22',ring='#FFFBEA'),
 notte=dict(h=NIGHT,now=21,t='21:41',n='7.300',s=7300,g=[('0','#81F8E6'),('.16','#83E0F6'),('.36','#91AEFF'),('.55','#A590FF'),('.75','#CD79FF'),('1','#FF5CB8')],top='#2B4676',mid='#15265A',bot='#0B1540',hill1='#24396F',hill2='#13214F',dot='#4C66A8',ray='#4564B0',zero='#ECF5FF',zedge='#7F93C4',late='#6A7591',lab='#E7EEFF',ring='#FFF8E0'))
def ribbon(s,x,y,z,turn,fill=None,most=340):
    W=wide(s,z)+24;h=z*1.55;k=min(1,most/(W+20));o=''
    for x0,v in((0,-1),(W,1)):
        o+='<polygon points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in[(x0-v*9,5),(x0+v*10,5),(x0+v*5,5+h/2),(x0+v*10,5+h),(x0-v*9,5+h)])+f'" fill="#D9D0BF" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
    o+=f'<rect width="{W:.1f}" height="{h:.1f}" fill="#FFFEF9"/>'
    if fill is not None:
        o+=f'<rect width="{W*min(1,fill):.1f}" height="{h:.1f}" fill="#FFC629"/>'
        for q in(.25,.5,.75): o+=f'<path d="M{W*q:.1f},{h-3.6:.1f} V{h:.1f}" stroke="{INK}" stroke-width="1.8"/>'
    o+=f'<rect width="{W:.1f}" height="{h:.1f}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    return f'<g transform="translate({x:.2f},{y:.2f}) rotate({turn}) scale({k:.3f})">{o}{text(s,W/2,h*.78,z)}</g>'
def number(c,fill=None):
    s=c['n'];z=min(80,80*200/wide(s,80));w=wide(s,z,1);x=wide(s,z)+14;sm=min(27,27*(393-22-16-x)/wide('PASSI',27))
    L=lambda q,X,Y,Z,col,e=0,sp=0,ex='':f'<text x="{X:.2f}" y="{Y:.2f}" font-family="Anton" font-size="{Z:.2f}" letter-spacing="{sp}" fill="{col}" {f"""stroke="{INK}" stroke-width="{e}" stroke-linejoin="round" paint-order="stroke" """ if e else ""}{ex}>{q}</text>'
    d='';step=4.6;rows=int(84/step*2)+2
    for r in range(rows):
        t=r/rows;k=step*.5*max(0,(t-.38)/.62)**.8;y=-80+r*step/2
        if k<=.15: continue
        X=step/2 if r%2 else 0
        while X<w+8: d+=f'<circle cx="{X:.2f}" cy="{y:.2f}" r="{k:.2f}"/>';X+=step
    o=L(s,3,5,z,INK,10,1)+L(s,0,0,z,'#fff',9,1)+f'<clipPath id="n">{L(s,0,0,z,"#000",0,1)}</clipPath><g clip-path="url(#n)" fill="#A9ACB8">{d}</g>'+L('PASSI',x+2,-31,sm,INK,7)+L('PASSI',x,-34,sm,'#fff',6.5)
    return f'<g transform="translate(22,729) rotate(-4) matrix(1 0 {math.tan(math.radians(-6)):.5f} 1 0 0)">{o}</g>'+ribbon('su 10.000',22+x+7,729-(x+40)*.07-24,14.5,-4,fill,393-16-(22+x+7))
def ground(c):
    rnd=random.Random(4);rays='';
    for side in(0,1):
        for i in range(17):
            y=664+i*7.2+rnd.uniform(-2,2);l=rnd.uniform(26,62);hh=rnd.uniform(1.6,3.8);tip=y+(712-y)*.3
            X=lambda v:v if not side else 393-v
            yy=y-(16 if side else 0);rays+=f'<polygon points="{X(-2)},{yy-hh:.1f} {X(l):.1f},{tip-(12 if side else 0):.1f} {X(-2)},{yy+hh:.1f}"/>'
    dots=''.join(f'<circle cx="{x+(3 if r%2 else 0)}" cy="{640+r*3}" r=".75"/>' for r in range(74) for x in range(0,396,6))
    return f'''<defs><linearGradient id="gr" gradientUnits="userSpaceOnUse" x1="0" y1="650" x2="0" y2="854"><stop offset="0" stop-color="{c['top']}"/><stop offset=".45" stop-color="{c['mid']}"/><stop offset="1" stop-color="{c['bot']}"/></linearGradient><clipPath id="m"><path d="M-5,673 L398,645 V870 H-5 Z"/></clipPath></defs>
<g clip-path="url(#m)"><rect x="-5" y="630" width="410" height="240" fill="url(#gr)"/><path d="M-5,692 Q90,668 190,700 T398,722 V752 Q300,722 200,744 T-5,742 Z" fill="{c['hill1']}" opacity=".55"/><path d="M120,746 Q230,742 300,722 T398,706 V738 Q300,752 230,752 T120,746 Z" fill="{c['hill2']}" opacity=".5"/><g fill="{c['dot']}" opacity=".2">{dots}</g><g fill="{c['ray']}" opacity=".5">{rays}</g></g>
<path d="M-10,669 L403,641" stroke="{INK}" stroke-width="13"/><path d="M-10,669 L403,641" stroke="#fff" stroke-width="7"/>'''
def sun(x,y):
    p=' '.join(f'{x+math.sin(i*math.pi/12)*(16.5 if i%2==0 else 11):.2f},{y-math.cos(i*math.pi/12)*(16.5 if i%2==0 else 11):.2f}' for i in range(24))
    return f'<polygon points="{p}" fill="#FFA62E" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><circle cx="{x}" cy="{y}" r="8.4" fill="#FFE663" stroke="{INK}" stroke-width="1.6"/>'
def moon(x,y):
    return f'<g transform="translate({x},{y})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-3,-14 A14.5,14.5 0 1 0 14,3 A12,12 0 0 1 -3,-14 Z" fill="#FFF2B3"/><path d="M7,-15 Q7.8,-9.8 13,-9 Q7.8,-8.2 7,-3 Q6.2,-8.2 1,-9 Q6.2,-9.8 7,-15 Z" fill="#FFF2B3" stroke="none"/></g>'
def chart(c,m,start,x0,x1,w,line,mid,half,slo,ore=True):
    n=24-start;p=(x1-x0)/n;X=lambda h:x0+(h-start+.5)*p;top=max(c['h'].values());s=''
    s+=f'<defs><linearGradient id="cap" gradientUnits="userSpaceOnUse" x1="0" y1="{mid+half}" x2="0" y2="{mid-half}">'+''.join(f'<stop offset="{o}" stop-color="{k}"/>' for o,k in c['g'])+'</linearGradient><filter id="glow" x="-100%" y="-30%" width="300%" height="160%"><feGaussianBlur stdDeviation="3"/></filter></defs>'
    for h in range(start,25,6) if ore else (): s+=f'<path d="M{x0+(h-start)*p:.2f},{mid-half-1} V{mid+half+4}" stroke="{c["lab"]}" stroke-opacity=".3" stroke-width=".8" stroke-dasharray="1.2 3.4" stroke-linecap="round"/>'
    peak=0
    for h in range(start,24):
        v=c['h'].get(h,0);x=X(h)
        if h>c['now']: s+=f'<circle cx="{x:.2f}" cy="{mid}" r="{w*.24:.2f}" fill="{c["late"]}"/>';continue
        if not v: s+=f'<circle cx="{x:.2f}" cy="{mid}" r="{w*.31:.2f}" fill="{c["zero"]}" stroke="{c["zedge"]}" stroke-width="1.2"/>';continue
        H=max(w*.6,2*half*(v/top)**.62);W=min(w,H) if H<w else w;r=W/2;y=mid-H/2
        if H<w: W=H=max(w*.6,min(w,H));r=W/2;y=mid-H/2
        box=lambda e,ex:f'<rect x="{x-W/2-e:.2f}" y="{y-e:.2f}" width="{W+2*e:.2f}" height="{H+2*e:.2f}" rx="{r+e:.2f}" {ex}/>'
        if m=='notte': s+=box(1,'fill="url(#cap)" opacity=".6" filter="url(#glow)"')
        elif slo: s+=f'<g transform="translate(.8,2.6)">{box(line/2,f"""fill="{INK}" opacity=".25" """)}</g>'
        if h==c['now']: s+=box(line/2+2.4,f'fill="{c["ring"]}"'); peak=(x,y)
        s+=box(0,f'fill="url(#cap)" stroke="{INK}" stroke-width="{line}"')
    for h in range(start,25,6) if ore else ():
        q=str(h);s+=f'<text x="{x0+(h-start)*p:.2f}" y="{mid+half+14.5}" text-anchor="middle" font-family="Tondo" font-weight="600" font-size="9.5" fill="{c["lab"]}" fill-opacity=".72">{q}</text>'
    return s
def note(x,y):          # i minuti, dove c'era il sole
    return f'<g transform="translate({x},{y}) rotate(-4)"><rect x="2" y="3" width="62" height="30" rx="3" fill="{INK}"/><rect width="62" height="30" rx="3" fill="#FFFEF9" stroke="{INK}" stroke-width="2.2"/>{text("38 minuti",31,15,12.8)}{text("di camminata",31,25.8,8.8)}</g>'
def base(m,g):
    c=D[m];return ground(c)+g+number(c,c['s']/10000)+(note(317,683) if m=='giorno' else '')
def fini(m): return base(m,chart(D[m],m,6,27,366,13.6,2,789,34,True))
def senza(m): return base(m,chart(D[m],m,6,27,366,13.6,2,793,39,True,False))
def page(fn,m):
    c=D[m];clock=f'<div style="position:absolute;left:150px;top:60px;width:200px;height:76px;background:url(cielo-{m}.png);background-size:100% 100%"></div><div style="position:absolute;left:150px;top:60px;width:200px;text-align:center;color:#fff;font:600 55px/76px system-ui,Helvetica">{c["t"]}</div>'
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:Anton;src:url(file://{ANTON})}}@font-face{{font-family:Tondo;font-weight:100 900;src:url(file:///System/Library/Fonts/SFNSRounded.ttf)}}body{{margin:0;width:1320px;height:2868px;position:relative;overflow:hidden;background:url(file://{SH}/{m}.png)}}</style>{clock}<svg style="position:absolute;left:0;top:0" width="1320" height="2868" viewBox="0 0 393 853.88"><g transform="translate(0,1.88)">{fn(m)}</g></svg>'''
def shot(j):
    k,fn,m=j;f=f'{k}-{m}';open(f+'.html','w').write(page(fn,m))
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--allow-file-access-from-files','--hide-scrollbars','--no-first-run',f'--user-data-dir=/Volumes/SSD/Temp/NEAT/t067/chrome/{f}','--window-size=1320,2868','--force-device-scale-factor=1',f'--screenshot={f}.png','file:///Volumes/SSD/Temp/NEAT/t067/lavoro/'+f+'.html'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: list(ex.map(shot,[(k,f,m) for k,f in(('fini',fini),('senza',senza)) for m in D]))
    from PIL import ImageDraw
    y0=2140;h=2868-y0;H=100;f=ImageFont.truetype(ANTON,56)
    rows=[('1 · ORE PIÙ FINI','fini'),('2 · SENZA ORE','senza')]
    for m in D:
        s=Image.new('RGB',(1320,2*(h+H)),'#FFF6E3');d=ImageDraw.Draw(s)
        for i,(n,k) in enumerate(rows):
            d.text((40,i*(h+H)+H/2),n,font=f,fill='#141414',anchor='lm');s.paste(Image.open(f'{k}-{m}.png').convert('RGB').crop((0,y0,1320,2868)),(0,i*(h+H)+H))
        s.save(f'../T-067-ore-confronto-{m}.jpg',quality=92)
        for _,k in rows: Image.open(f'{k}-{m}.png').convert('RGB').save(f'../T-067-ore-{k}-{m}.jpg',quality=92)
    s=Image.new('RGB',(2660,1656),'white')
    for j,m in enumerate(D): s.paste(Image.open(f'../T-067-ore-confronto-{m}.jpg'),(j*1340,0))
    s.save('controllo.png')
    s=Image.new('RGB',(4*1340,2868),'white')
    for i,(k,m) in enumerate((k,m) for k in('fini','senza') for m in D): s.paste(Image.open(f'{k}-{m}.png').convert('RGB'),(i*1340,0))
    s.resize((2144,1147),Image.LANCZOS).save('intere.png')
