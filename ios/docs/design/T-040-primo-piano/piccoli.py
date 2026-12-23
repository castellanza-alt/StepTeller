"""I bottoni piccoli (T-040, D3): scaglia di carta e freccia rossa come guscio visto dall'alto. Stesso ingombro di oggi."""
import math
from guscio import D
INK='#141414'
def hexa(cx,cy,w,h,t,r):
    """esagono coricato (punte a sinistra e destra), punte lunghe t, angoli arrotondati r"""
    P=[(cx-w/2,cy),(cx-w/2+t,cy-h/2),(cx+w/2-t,cy-h/2),(cx+w/2,cy),(cx+w/2-t,cy+h/2),(cx-w/2+t,cy+h/2)]
    d='';n=len(P)
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]
        def u(p,q,l):
            m=math.dist(p,q); return (p[0]+(q[0]-p[0])*l/m,p[1]+(q[1]-p[1])*l/m)
        s,e=u(b,a,r),u(b,c,r); d+=('L' if i else 'M')+'%.2f,%.2f Q%.2f,%.2f %.2f,%.2f '%(*s,*b,*e)
    return d+'Z'
def circ(cx,cy,r): return 'M%g,%g a%g,%g 0 1,0 %g,0 a%g,%g 0 1,0 %g,0 Z'%(cx-r,cy,r,r,2*r,r,r,-2*r)
def bars(x,y): return ''.join('<path d="M%g,%g v%g"/>'%(x+d,y+8,-h) for d,h in((-6.5,8),(0,16),(6.5,11)))
def slid(x,y): return ''.join('<path d="M%g,%g H%g M%g,%g H%g"/><circle cx="%g" cy="%g" r="3"/>'%(x-9,y+d,x+k-3,x+k+3,y+d,x+9,x+k,y+d) for d,k in((-4.5,3.5),(4.5,-3.5)))
def chev(x,y): return '<path d="M%g,%g l-7,7.5 l7,7.5"/>'%(x+3,y-7.5)
def plus(x,y): return '<path d="M%g,%g h16 M%g,%g v16"/>'%(x-8,y,x,y-8)
def minus(x,y): return '<path d="M%g,%g h16"/>'%(x-8,y)
def freccia(x,y,c): return '<path d="M%g,%g h16 M%g,%g l7,7 l-7,7" fill="none" stroke="%s" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'%(x-8,y,x+1,y-7,c)
def carta(d,base=2.5,l=2.5,extra='',notte=False):
    a,b=('#EFE4CF','#DCCDB1') if notte else ('#FFFEF9','#F6ECD8')
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" transform="translate(0,%g)"/><path d="%s" fill="url(#%s)" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>%s'%(d,INK,INK,l,base,d,'cn' if notte else 'ca',INK,l,extra)
DF='''<defs><linearGradient id="ca" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFEF9"/><stop offset="1" stop-color="#F6ECD8"/></linearGradient><linearGradient id="cn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFE4CF"/><stop offset="1" stop-color="#DCCDB1"/></linearGradient>
<radialGradient id="ro" cx=".36" cy=".15" r=".9"><stop offset="0" stop-color="#F2483E"/><stop offset=".45" stop-color="#E5231B"/><stop offset="1" stop-color="#A50F0A"/></radialGradient></defs>'''
def ic(g): return '<g fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">%s</g>'%(INK,g)
TONDI = D['piccoli']


def tondo(cx, cy, lato, g, notte=False):
    """RoundButton: cornice lato x lato, dentro la scaglia."""
    q = TONDI[str(lato)]; l = 2.5
    return carta(hexa(cx, cy + q['giu'], lato - l, q['alto'] - l, q['punta'], q['angolo']), q['fondo'], l, ic(g(cx, cy + q['giu'])), notte)


def raggi(cx,cy,R,r,rot=0): # guscio visto dall'alto: esagono interno e sei righe
    v=[(cx+r*math.cos(math.radians(a+rot)),cy+r*math.sin(math.radians(a+rot))) for a in range(0,360,60)]; w=[(cx+R*math.cos(math.radians(a+rot)),cy+R*math.sin(math.radians(a+rot))) for a in range(0,360,60)]
    return 'M'+' L'.join('%.2f,%.2f'%p for p in v)+' Z '+' '.join('M%.2f,%.2f L%.2f,%.2f'%(*p,*q) for p,q in zip(v,w))
def rosso(cx,cy,tipo):
    R=22.6; c=circ(cx,cy,R); o='<path d="%s" fill="%s" transform="translate(0,3.5)" stroke="%s" stroke-width="2.6"/><path d="%s" fill="url(#ro)"/>'%(c,INK,INK,c)
    if tipo: o+='<path d="%s" fill="none" stroke="%s" stroke-width="1.8" stroke-linejoin="round"/>'%(raggi(cx,cy,R,15.5),INK)
    o+='<ellipse cx="%g" cy="%g" rx="7" ry="3.4" fill="#fff" opacity=".4" transform="rotate(-24 %g %g)"/>'%(cx-8,cy-16,cx-8,cy-16)
    return o+'<path d="%s" fill="none" stroke="%s" stroke-width="2.6"/>'%(c,INK)+freccia(cx,cy,'#FFF8EC')
def small(x,y,w,t,sc,notte=False,s=15,fr=0):
    d=hexa(x+w/2,y+18,w-2,34,10,5) if sc else 'M%g,%g h%g a17,17 0 0,1 0,34 h%g a17,17 0 0,1 0,-34 Z'%(x+18,y+1,w-36,-(w-36))
    return carta(d,2.5,2,'',notte)+'<text x="%g" y="%g" font-family="NeatTondo" font-weight="700" font-size="%g" text-anchor="middle" fill="%s">%s</text>'%(x+w/2-(6 if fr else 0),y+23.4,s,INK,t)+(ic('<path d="M%g,%g l5,5 l-5,5"/>'%(x+w-21,y+13)) if fr else '')
