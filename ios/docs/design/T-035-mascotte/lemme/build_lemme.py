#!/usr/bin/env python3
"""Genera Lemme, la lumaca, in SVG a livelli: cinque stadi, due stili.
Uso: python3 build_lemme.py   (scrive in ./svg)
Ogni file ha gli stessi gruppi con gli stessi id, nello stesso ordine: e' lo scheletro comune.
I pezzi che a uno stadio non ci sono ancora restano nel file con display="none"."""
import math, os

W, H, G = 480, 400, 330          # tela e linea di terra
STILI = {
 'manga':    dict(ink='#141414', corpo='#FFFFFF', guscio='#E5231B', spira='#141414', guancia='#E5231B',
                  luce='#FFFFFF', scia='#141414', ombra='#141414', ombra_op=.12, sw=5, sfondo='#FFFFFF', punto='#FFFFFF', molle='#F9C4C1'),
 'pastello': dict(ink='#8A5A44', corpo='#FFE9D6', guscio='#FF9E8A', spira='#D9634F', guancia='#FFB0A8',
                  luce='#FFFFFF', scia='#E7B9A3', ombra='#8A5A44', ombra_op=.12, sw=4, sfondo='#FFF7EF', punto='#FFF1E6', molle='#FFD9D0'),
}
# L lunghezza corpo, bh altezza corpo, hr raggio testa, R raggio guscio, a lunghezza antenne, n giri di spirale
STADI = {
 1: dict(L=112, bh=30, hr=44, R=30, a=0,  n=0.0, nome='neonata'),
 2: dict(L=150, bh=34, hr=46, R=46, a=16, n=1.0, nome='piccola'),
 3: dict(L=190, bh=38, hr=48, R=62, a=30, n=1.75, nome='ragazzina'),
 4: dict(L=232, bh=42, hr=50, R=78, a=44, n=2.5, nome='giovane'),
 5: dict(L=274, bh=46, hr=52, R=94, a=58, n=3.25, nome='adulta'),
}
NO = ' display="none"'
MOLLE_S = ' stroke-dasharray="3 9"'
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

def spirale(cx, cy, R, n, fine=35):
    if n <= 0: return ''
    tmax = n * 2 * math.pi; pts = []
    steps = int(n * 48)
    for i in range(steps + 1):
        t = tmax * i / steps
        r = R * 0.80 * (0.10 + 0.90 * t / tmax)
        ang = math.radians(fine) - (tmax - t)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)

def lemme(stadio, stile, sfondo=True, dx=0, solo_gruppo=False):
    s, c = STADI[stadio], STILI[stile]
    L, bh, hr, R, a, n = s['L'], s['bh'], s['hr'], s['R'], s['a'], s['n']
    sw = c['sw']; ink = c['ink']
    x0 = W / 2 - L / 2 - 6 + dx; x1 = x0 + L
    top = G - bh
    hx, hy = x1 - hr * 0.50, top - hr * 0.50            # centro testa
    cx, cy = x0 + L * 0.37, top - R * 0.62               # centro guscio
    st = f'stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    o = []
    # scia
    o.append(f'<g id="scia"><path id="scia-linea" d="M{f(x0-70)},{G-3} L{f(x0-8)},{G-3}" fill="none" stroke="{c["scia"]}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="2 14"/></g>')
    # ombra
    o.append(f'<g id="ombra"><ellipse cx="{f(x0+L/2)}" cy="{G+5}" rx="{f(L*0.52)}" ry="7" fill="{c["ombra"]}" opacity="{c["ombra_op"]}"/></g>')
    # corpo
    coda = 0.20 if stadio > 1 else 0.10
    d = (f'M{f(x0)},{G-2} Q{f(x0+L*coda)},{f(top-2)} {f(x0+L*(coda+0.14))},{f(top)} '
         f'L{f(hx-hr*0.5)},{f(top)} L{f(hx+hr*0.55)},{f(top)} Q{f(x1+8)},{f(top+bh*0.35)} {f(x1+2)},{f(G-8)} '
         f'Q{f(x1)},{G} {f(x1-10)},{G} L{f(x0+8)},{G} Q{f(x0-4)},{G} {f(x0)},{G-2} Z')
    orlo_n = max(3, int(L / 34))
    orlo = 'M' + ' '.join((f'{f(x0+L*0.2+i*(L*0.62/orlo_n))},{G-9} q{f(L*0.31/orlo_n)},7 {f(L*0.62/orlo_n)},0' if i == 0
                           else f'q{f(L*0.31/orlo_n)},7 {f(L*0.62/orlo_n)},0') for i in range(orlo_n))
    o.append(f'<g id="corpo"><path id="corpo-base" d="{d}" fill="{c["corpo"]}" {st}/>'
             f'<path id="corpo-orlo" d="{orlo}" fill="none" stroke="{ink}" stroke-width="{f(sw*0.6)}" stroke-linecap="round"{"" if stadio>=4 else NO}/></g>')
    # guscio
    molle = stadio == 1
    g = [f'<g id="guscio">']
    g.append(f'<circle id="guscio-base" cx="{f(cx)}" cy="{f(cy)}" r="{R}" fill="{c["molle"] if molle else c["guscio"]}" {st}{MOLLE_S if molle else ""}/>')
    sp = spirale(cx, cy, R, n)
    if sp: g.append(f'<path id="guscio-spirale" d="{sp}" fill="none" stroke="{c["spira"]}" stroke-width="{f(sw*0.9)}" stroke-linecap="round" stroke-linejoin="round"/>')
    else:  g.append(f'<circle id="guscio-spirale" cx="{f(cx)}" cy="{f(cy)}" r="3" fill="{c["spira"]}"/>')
    # disegno del guscio: puntini sul giro esterno dallo stadio 4, doppia fila allo stadio 5
    pt = []
    if stadio >= 4:
        for k in range(5 if stadio == 4 else 7):
            ang = math.radians(200 + k * (26 if stadio == 4 else 22))
            pt.append(f'<circle cx="{f(cx+R*0.90*math.cos(ang))}" cy="{f(cy+R*0.90*math.sin(ang))}" r="{f(R*0.045)}" fill="{c["punto"]}"/>')
    g.append(f'<g id="guscio-disegno"{"" if pt else NO}>{"".join(pt)}</g>')
    # bordo dell'apertura: solo da adulta
    a1, a2 = math.radians(28), math.radians(72)
    g.append(f'<path id="guscio-bordo" d="M{f(cx+R*math.cos(a1))},{f(cy+R*math.sin(a1))} A{R},{R} 0 0 1 {f(cx+R*math.cos(a2))},{f(cy+R*math.sin(a2))}" fill="none" stroke="{ink}" stroke-width="{f(sw*1.7)}" stroke-linecap="round"{"" if stadio==5 else NO}/>')
    g.append(f'<path id="guscio-luce" d="M{f(cx-R*0.62)},{f(cy-R*0.42)} Q{f(cx-R*0.42)},{f(cy-R*0.72)} {f(cx-R*0.12)},{f(cy-R*0.78)}" fill="none" stroke="{c["luce"]}" stroke-width="{f(sw*1.1)}" stroke-linecap="round" opacity="0.9"/>')
    g.append('</g>'); o.append(''.join(g))
    # testa
    t = ['<g id="testa">']
    def antenna(idn, bx, ang, lung):
        if lung <= 0:   # gemma: non ancora spuntata
            return f'<g id="{idn}"><path id="{idn}-stelo" d="M{f(bx)},{f(hy-hr*0.86)} l0,-1" fill="none" {st}{NO}/><circle id="{idn}-punta" cx="{f(bx)}" cy="{f(hy-hr*0.93)}" r="4.5" fill="{c["corpo"]}" {st}/></g>'
        r = math.radians(ang); by = hy - hr * 0.86
        ex, ey = bx + lung * math.sin(r), by - lung * math.cos(r)
        return (f'<g id="{idn}"><path id="{idn}-stelo" d="M{f(bx)},{f(by)} L{f(ex)},{f(ey)}" fill="none" {st}/>'
                f'<circle id="{idn}-punta" cx="{f(ex)}" cy="{f(ey)}" r="{f(5+lung*0.06)}" fill="{c["corpo"]}" {st}/></g>')
    t.append(antenna('antenna-sx', hx - hr * 0.34, -14, a))
    t.append(antenna('antenna-dx', hx + hr * 0.30, 12, a))
    t.append(f'<circle id="testa-base" cx="{f(hx)}" cy="{f(hy)}" r="{hr}" fill="{c["corpo"]}" {st}/>')
    er = hr * (0.20 if stadio < 5 else 0.17)             # occhi: da adulta un po' piu' piccoli
    ey = hy + hr * 0.06; exs, exd = hx - hr * 0.22, hx + hr * 0.50
    t.append(f'<g id="guance"><ellipse id="guancia-sx" cx="{f(exs-hr*0.30)}" cy="{f(ey+hr*0.36)}" rx="{f(hr*0.17)}" ry="{f(hr*0.11)}" fill="{c["guancia"]}"/>'
             f'<ellipse id="guancia-dx" cx="{f(exd+hr*0.26)}" cy="{f(ey+hr*0.36)}" rx="{f(hr*0.13)}" ry="{f(hr*0.11)}" fill="{c["guancia"]}"/></g>')
    def occhio(idn, x):
        return (f'<g id="{idn}"><circle id="{idn}-pupilla" cx="{f(x)}" cy="{f(ey)}" r="{f(er)}" fill="{c["ink"]}"/>'
                f'<circle id="{idn}-luce" cx="{f(x+er*0.32)}" cy="{f(ey-er*0.36)}" r="{f(er*0.36)}" fill="#FFFFFF"/>'
                f'<circle id="{idn}-luce2" cx="{f(x-er*0.36)}" cy="{f(ey+er*0.40)}" r="{f(er*0.16)}" fill="#FFFFFF"/></g>')
    t.append(f'<g id="occhi">{occhio("occhio-sx", exs)}{occhio("occhio-dx", exd)}</g>')
    def palp(idn, x):
        return (f'<g id="{idn}"><circle cx="{f(x)}" cy="{f(ey)}" r="{f(er+2)}" fill="{c["corpo"]}"/>'
                f'<path d="M{f(x-er)},{f(ey+1)} q{f(er)},{f(er*0.7)} {f(er*2)},0" fill="none" stroke="{ink}" stroke-width="{f(sw*0.8)}" stroke-linecap="round"/></g>')
    t.append(f'<g id="palpebre" display="none">{palp("palpebra-sx", exs)}{palp("palpebra-dx", exd)}</g>')
    mx, my = (exs + exd) / 2 + hr * 0.04, ey + hr * 0.36
    t.append(f'<path id="bocca" d="M{f(mx-hr*0.10)},{f(my)} q{f(hr*0.10)},{f(hr*0.11)} {f(hr*0.20)},0" fill="none" stroke="{ink}" stroke-width="{f(sw*0.8)}" stroke-linecap="round"/>')
    t.append('</g>'); o.append(''.join(t))
    corpo = f'<g id="lemme" data-stadio="{stadio}" data-stile="{stile}">' + '\n'.join(o) + '</g>'
    if solo_gruppo: return corpo
    bg = f'<rect id="sfondo" width="{W}" height="{H}" fill="{c["sfondo"]}"/>' if sfondo else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<title>Lemme, stadio {stadio} ({s["nome"]}), {stile}</title>\n{bg}\n{corpo}\n</svg>\n')

def tavola(stile):
    """I cinque stadi insieme, per guardarli (non e' il file da animare): tre sopra, due sotto, stessa scala."""
    c = STILI[stile]; sc = 0.8; pw, ph = W * sc, H * sc
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(pw*3)} {f(ph*2)}" width="{f(pw*3)}" height="{f(ph*2)}">',
             f'<rect width="100%" height="100%" fill="{c["sfondo"]}"/>']
    pos = {1: (0, 0), 2: (pw, 0), 3: (pw*2, 0), 4: (pw*0.5, ph), 5: (pw*1.5, ph)}
    for i in range(1, 6):
        g = lemme(i, stile, solo_gruppo=True).replace('id="', f'id="s{i}-')
        parts.append(f'<g transform="translate({f(pos[i][0])},{f(pos[i][1])}) scale({sc})">{g}</g>')
    parts.append('</svg>')
    return '\n'.join(parts)

CSS_ANTEPRIMA = """<style>
#guscio,#testa,#antenna-sx,#antenna-dx,#corpo{transform-box:fill-box}
#guscio{transform-origin:50% 100%;animation:respiro 3.2s ease-in-out infinite}
#testa{animation:testa 3.2s ease-in-out infinite}
#antenna-sx{transform-origin:50% 100%;animation:antenna 2.6s ease-in-out infinite alternate}
#antenna-dx{transform-origin:50% 100%;animation:antenna 2.6s ease-in-out -1.1s infinite alternate}
#palpebre{opacity:0;animation:ciglia 4.2s linear infinite}
#scia-linea{animation:scia 1.6s linear infinite}
@keyframes respiro{0%,100%{transform:scale(1)}50%{transform:scale(1.03)}}
@keyframes testa{0%,100%{transform:translateY(0)}50%{transform:translateY(-2.5px)}}
@keyframes antenna{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
@keyframes ciglia{0%,93%{opacity:0}94%,98%{opacity:1}100%{opacity:0}}
@keyframes scia{from{stroke-dashoffset:0}to{stroke-dashoffset:16}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

def anteprima(stadio, stile):
    """Lo stato di riposo che si muove (respiro, ciglia, antenne, scia): solo per farsi un'idea nel browser."""
    s = lemme(stadio, stile).replace('<g id="palpebre" display="none">', '<g id="palpebre">')
    s = s.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', 'viewBox="50 160 380 200"', 1)   # inquadratura stretta
    return s.replace('</title>', '</title>\n' + CSS_ANTEPRIMA, 1)

if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg'); os.makedirs(d, exist_ok=True)
    for stile in STILI:
        for i in STADI:
            open(os.path.join(d, f'lemme-s{i}-{stile}.svg'), 'w', encoding='utf-8').write(lemme(i, stile))
        open(os.path.join(d, f'lemme-s3-{stile}-anteprima.svg'), 'w', encoding='utf-8').write(anteprima(3, stile))
        open(os.path.join(d, f'lemme-stadi-{stile}.svg'), 'w', encoding='utf-8').write(tavola(stile))
    print('ok', len(os.listdir(d)), 'file')
