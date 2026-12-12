#!/usr/bin/env python3
"""T-036 secondo e terzo giro (D-053, D-054): la strada che scorre verso destra, con tappe; Slo è una tartaruga.
Genera in ./schermate: r3-*.html (schermate 393x852), r3-striscia.html (la giornata intera, 2000x852)
e, con l'argomento «video», i fotogrammi del trascinamento (r3-f-NNN.html). Bozzetti, non codice dell'app."""
import math, os, sys
from build_schermate import CSS, OUT, SLO, SLO_N, top, bub, spark, zzz

W = 2000; X0, X1 = 140, 1840           # casa e bandierina, nel mondo
TAPPE = [(0.25, 'panchina', 'Panchina'), (0.50, 'fontana', 'Fontana'), (0.75, 'ponte', 'Ponte')]
def xp(p): return X0 + (X1 - X0) * p
def yr(x): return 612 + 10 * math.sin(x / 150.0)
def road(a, b): return 'M' + ' L'.join('%d,%.1f' % (x, yr(x)) for x in list(range(int(a), int(b), 16)) + [int(b)])

I, R, P = 'var(--ink)', 'var(--red)', 'var(--paper)'
S = 'stroke="%s" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"' % I
def el(kind, x, fatto=False):
    y = yr(x) - 19
    g = '<g transform="translate(%d,%.0f)">' % (x, y)
    if kind == 'albero': g += '<path d="M0,0 V-46" %s/><circle cx="0" cy="-66" r="30" fill="%s" %s/><circle cx="0" cy="-66" r="30" fill="url(#rt)" opacity=".35"/><circle cx="-9" cy="-74" r="5" fill="%s"/><circle cx="11" cy="-58" r="4" fill="%s"/>' % (S, P, S, R, R)
    elif kind == 'cespuglio': g += '<path d="M-30,0 Q-34,-22 -14,-22 Q-8,-40 8,-28 Q30,-32 28,0Z" fill="%s" %s/><circle cx="-8" cy="-12" r="3.5" fill="%s"/><circle cx="10" cy="-16" r="3.5" fill="%s"/>' % (P, S, R, R)
    elif kind == 'fungo': g += '<path d="M-6,0 V-18 H6 V0Z" fill="%s" %s/><path d="M-22,-17 Q0,-52 22,-17Z" fill="%s" %s/><circle cx="-6" cy="-28" r="3.4" fill="%s"/><circle cx="8" cy="-24" r="2.6" fill="%s"/>' % (P, S, R, S, P, P)
    elif kind == 'fiori':
        for dx, h in ((-16, 22), (2, 32), (18, 20)):
            g += '<path d="M%d,0 V-%d" %s/>' % (dx, h, S) + ''.join('<circle cx="%.1f" cy="%.1f" r="4.4" fill="%s" stroke="%s" stroke-width="2"/>' % (dx + 6 * math.cos(a * 1.257), -h + 6 * math.sin(a * 1.257), R, I) for a in range(5)) + '<circle cx="%d" cy="-%d" r="3" fill="%s"/>' % (dx, h, I)
    elif kind == 'cartello': g += '<path d="M0,0 V-58" %s/><path d="M-4,-56 H34 L46,-46 L34,-36 H-4Z" fill="%s" %s/><path d="M6,-46 H28" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (S, P, S, R)
    elif kind == 'mulino':
        g += '<path d="M-20,0 L-12,-70 H12 L20,0Z" fill="%s" %s/><rect x="-6" y="-20" width="12" height="20" fill="%s"/>' % (P, S, I)
        g += ''.join('<path d="M0,-74 L%.0f,%.0f L%.0f,%.0f Z" fill="%s" %s/>' % (44 * math.cos(a), -74 + 44 * math.sin(a), 40 * math.cos(a + .32), -74 + 40 * math.sin(a + .32), R, S) for a in (0.4, 1.97, 3.54, 5.11)) + '<circle cx="0" cy="-74" r="5" fill="%s"/>' % I
    elif kind == 'casa': g += '<path d="M-34,0 V-40 L0,-72 L34,-40 V0Z" fill="%s" %s/><path d="M-42,-36 L0,-76 L42,-36" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><rect x="-9" y="-30" width="18" height="30" fill="%s"/><rect x="14" y="-36" width="12" height="12" fill="%s" stroke="%s" stroke-width="2.4"/>' % (P, S, R, I, P, I)
    elif kind == 'panchina': g += '<path d="M-34,-20 H34 M-34,-34 H34 M-34,-44 H34" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M-26,0 V-46 M26,0 V-46" %s/><path d="M-38,-20 H38" stroke="%s" stroke-width="3"/>' % (R, S, I)
    elif kind == 'fontana': g += '<path d="M-36,0 H36 L30,-18 H-30Z" fill="%s" %s/><path d="M-5,-18 V-46 H5 V-18" fill="%s" %s/><path d="M-20,-46 H20 L14,-56 H-14Z" fill="%s" %s/><path d="M0,-58 V-74 M-4,-70 Q-22,-74 -22,-50 M4,-70 Q22,-74 22,-50" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (P, S, P, S, R, S, R)
    elif kind == 'ponte':
        g += '<path d="M-64,4 Q0,-52 64,4" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M-64,4 Q0,-52 64,4" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="1 9" stroke-linecap="round"/>' % (R, P)
        g += ''.join('<path d="M%d,6 V%d" %s/>' % (dx, -int(28 * (1 - (dx / 64.0) ** 2)) - 2, S) for dx in (-44, -22, 0, 22, 44))
        g += '<path d="M-24,62 q8,-8 16,0 t16,0 t16,0 M-34,80 q8,-8 16,0 t16,0 t16,0 t16,0 M-30,98 q8,-8 16,0 t16,0 t16,0" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" opacity=".7"/>' % I
    elif kind == 'bandierina': g += '<path d="M0,2 V-92" stroke="%s" stroke-width="5" stroke-linecap="round"/><path d="M3,-90 L58,-72 L3,-52Z" fill="%s" %s/>' % (I, R, S)
    if kind in ('panchina', 'fontana', 'ponte'):   # segnatappa: gagliardetto pieno se presa
        g += '<g transform="translate(%d,0)"><path d="M0,0 V-70" stroke="%s" stroke-width="3" stroke-linecap="round"/><path d="M1,-69 L22,-61 L1,-53Z" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/></g>' % (-52 if kind != 'ponte' else -78, I, R if fatto else P, I)
    return g + '</g>'

SCENA = [(230, 'albero'), (330, 'fiori'), (430, 'cespuglio'), (680, 'fungo'), (790, 'albero'), (880, 'cartello'), (1100, 'fiori'),
         (1210, 'mulino'), (1310, 'cespuglio'), (1560, 'albero'), (1660, 'fiori'), (1740, 'fungo')]

def orme(a, b):
    o = ''
    for i, x in enumerate(range(int(a), int(b), 13)):
        y = yr(x) + (6 if i % 2 else -6)
        o += '<ellipse cx="%d" cy="%.1f" rx="4.6" ry="3.2" fill="%s"/>' % (x, y, R) + ''.join('<circle cx="%.1f" cy="%.1f" r="1.3" fill="%s"/>' % (x + 6.2, y + d, R) for d in (-2.6, 0, 2.6))
    return o

def mondo(p, tutto=False, notte=False):
    """Ritorna (lontano, vicino): due SVG larghi W. Oltre la prossima tappa gli elementi sono sagome."""
    pp = min(p, 1.0); xs = xp(pp)
    nxt = next((f for f, _, _ in TAPPE if f > pp + 1e-6), 1.0)
    limite = W + 1 if tutto else xp(nxt) + 70
    far = ('<svg width="%d" height="852" viewBox="0 0 %d 852" style="position:absolute;top:0"><path d="M-20,470 ' % (W + 400, W + 400)
           + ' '.join('Q%d,%d %d,470' % (i * 260 + 130, 380 + (i * 37) % 60, (i + 1) * 260) for i in range(10)) + '" fill="none" stroke="%s" stroke-width="2.4" opacity=".45"/>' % I
           + ''.join('<g transform="translate(%d,%d)" opacity=".55"><path d="M0,0 q4,-16 20,-12 q8,-14 24,-4 q16,-4 16,16 z" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/></g>' % (140 + i * 330, 200 + (i * 53) % 90, P, I) for i in range(7)) + '</svg>')
    els = [(X0 - 70, 'casa', False)] + [(x, k, False) for x, k in SCENA] + [(xp(f), k, pp >= f - 1e-6) for f, k, _ in TAPPE] + [(X1 + 40, 'bandierina', False)]
    chiari = ''.join(el(k, x, f) for x, k, f in els if x <= limite)
    sagome = ''.join(el(k, x, f) for x, k, f in els if x > limite)
    near = ('<svg width="%d" height="852" viewBox="0 0 %d 852" style="position:absolute;top:0"><defs><pattern id="rt" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.1" fill="%s"/></pattern></defs>' % (W, W, I)
            + '<path d="M0,%.0f ' % yr(0) + ' '.join('L%d,%.1f' % (x, yr(x)) for x in range(0, W + 1, 16)) + ' V852 H0Z" fill="var(--soft)"/>'
            + chiari + '<g style="filter:%s">' % ('brightness(0) invert(1) opacity(.3)' if notte else 'brightness(0) opacity(.16)') + sagome + '</g>'
            + '<path d="%s" fill="none" stroke="%s" stroke-width="40" stroke-linecap="round"/><path d="%s" fill="none" stroke="%s" stroke-width="33" stroke-linecap="round"/>' % (road(-30, W + 30), I, road(-30, W + 30), P)
            + '<path d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="3 13" stroke-linecap="round" opacity=".5"/>' % (road(max(0, xs - 60), W + 30), I)
            + (orme(X0 - 30, xs - 96) if xs - 96 > X0 - 30 else '')
            + '</svg>')
    return far, near

def cielo(ora, notte):
    if notte: return '<svg viewBox="0 0 393 852" style="position:absolute;inset:0"><circle cx="318" cy="210" r="24" fill="%s"/><circle cx="309" cy="202" r="5" fill="%s" opacity=".5"/>%s</svg>' % (I, P, ''.join('<circle cx="%d" cy="%d" r="1.6" fill="%s"/>' % ((i * 97) % 393, 130 + (i * 61) % 250, I) for i in range(16)))
    cx, cy = {'mattina': (70, 215), 'giorno': (200, 200), 'pomeriggio': (318, 250)}[ora]
    return '<svg viewBox="0 0 393 852" style="position:absolute;inset:0"><circle cx="%d" cy="%d" r="24" fill="none" stroke="%s" stroke-width="3"/>%s</svg>' % (cx, cy, R, ''.join('<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % (cx + 32 * math.cos(a * .524), cy + 32 * math.sin(a * .524), cx + 41 * math.cos(a * .524), cy + 41 * math.sin(a * .524), R) for a in range(12)))

def mappa(p, testo):
    pp = min(p, 1.0); d = ''.join('<circle cx="%.0f" cy="10" r="5" fill="%s" stroke="%s" stroke-width="2.4"/>' % (14 + 300 * f, R if pp >= f - 1e-6 else P, I) for f, _, _ in TAPPE)
    return ('<div style="position:absolute;left:0;right:0;bottom:22px;z-index:15;text-align:center"><svg viewBox="0 0 340 22" width="340" height="22"><path d="M14,10 H314" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M14,10 H314" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % (I, P)
            + '<path d="M14,10 H%.0f" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % (14 + 300 * pp, R) + d + '<path d="M318,16 V0" stroke="%s" stroke-width="2.4"/><path d="M319,1 L331,5 L319,9Z" fill="%s" stroke="%s" stroke-width="1.6"/>' % (I, R, I)
            + '<circle cx="%.0f" cy="10" r="3.2" fill="%s"/></svg><div style="font-size:12.5px;font-weight:700;color:var(--mute);margin-top:2px">%s</div></div>' % (14 + 300 * pp, I, testo))

def pagina(nome, corpo, notte=False, w=393, extra=''):
    css = CSS.replace('html,body{width:393px', 'html,body{width:%dpx' % w) + extra
    h = '<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><style>' + css + '</style></head><body class="' + ('notte' if notte else '') + '">' + corpo + '</body></html>'
    open(os.path.join(OUT, nome + '.html'), 'w', encoding='utf-8').write(h)

def chips(*t): return '<div style="position:absolute;left:0;right:0;bottom:78px;display:flex;gap:8px;justify-content:center;z-index:15">' + ''.join('<span class="chip" style="padding:8px 13px;font-size:13.5px">%s</span>' % c for c in t) + '</div>'

def scena(nome, p, testo='', ora='giorno', notte=False, dx=0, festa=False, dorme=False, posa='cammina-1', sotto='', etichetta='', dito=None, risposte=('Quanto manca?', 'Guarda avanti →'), bw=290):
    xs = xp(min(p, 1.0)); cam0 = max(0, min(W - 393, xs - 230)); cam = max(0, min(W - 393, cam0 + dx))
    far, near = mondo(p, notte=notte)
    c = cielo(ora, notte) + '<div style="position:absolute;inset:0;overflow:hidden"><div style="position:absolute;top:0;left:%.0fpx">%s</div><div style="position:absolute;top:0;left:%.0fpx">%s</div>' % (-cam * 0.5, far, -cam, near)
    sx = xs - cam - 150; sy = yr(xs - 86) + 10 - 119
    c += '<img class="slo" src="../asset/tarta-%s%s.png" style="left:%.0fpx;top:%.0fpx;width:%dpx;transform:translateY(-100%%)">' % (posa, '-notte' if notte else '', sx, yr(xs - 86) + 14, 124 if posa != 'festa' else 104)
    if festa: c += spark(sx - 22, sy - 4, 24) + spark(sx + 112, sy - 22, 18, I) + spark(sx + 128, sy + 40, 14) + spark(sx + 24, sy - 34, 13)
    
    c += '</div><div class="st"><span>9:41</span><i></i></div>' + top()
    if etichetta: c += '<div class="lbl" style="position:absolute;top:116px;left:22px;z-index:15">' + etichetta + '</div>'
    guarda = abs(dx) > 100
    if testo and not guarda: c += bub(int(max(16, min(393 - bw - 16, sx - 10))), 318, bw, testo, 'gb', int(max(30, min(bw - 40, sx + 60 - max(16, min(393 - bw - 16, sx - 10))))))
    if guarda: c += '<div class="chip" style="position:absolute;left:16px;top:%dpx;z-index:16;background:var(--ink);color:var(--paper);padding:9px 14px;font-size:14px">%s Torna da Slo</div>' % (150, '←' if dx > 0 else '→')
    if dito: c += '<div style="position:absolute;left:%dpx;top:%dpx;width:54px;height:54px;border-radius:50%%;background:rgba(20,20,20,.18);border:3px solid rgba(20,20,20,.45);z-index:18"></div>' % dito
    if not guarda and risposte: c += chips(*risposte)
    c += mappa(p, sotto) + '<div class="home-ind"></div>'
    pagina(nome, c, notte)

def striscia():
    far, near = mondo(0.5, tutto=True)
    c = '<div style="position:absolute;top:0;left:-140px">%s</div><div style="position:absolute;top:0;left:0">%s</div>' % (far, near)
    xs = xp(0.5); c += '<img class="slo" src="../asset/tarta-cammina-1.png" style="left:%.0fpx;top:%.0fpx;width:124px;transform:translateY(-100%%)">' % (xs - 150, yr(xs - 86) + 14)
    for x, t, s2 in [(X0 - 70, 'Casa', 'mattina, 0 passi')] + [(xp(f), n, '%s passi' % ('{:,}'.format(int(10000 * f)).replace(',', '.'))) for f, _, n in TAPPE] + [(X1 + 40, 'Bandierina', '10.000 passi')]:
        c += '<div style="position:absolute;left:%.0fpx;top:700px;width:200px;margin-left:-100px;text-align:center"><div class="a" style="font-size:26px">%s</div><div style="font-weight:700;color:var(--mute);font-size:15px">%s</div></div>' % (x, t, s2)
    for cx, cy in ((150, 300), (1000, 170), (1850, 280)): c += '<svg style="position:absolute;left:%dpx;top:%dpx" width="100" height="100" viewBox="-50 -50 100 100"><circle r="24" fill="none" stroke="%s" stroke-width="3"/>%s</svg>' % (cx - 50, cy - 50, R, ''.join('<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % (32 * math.cos(a * .524), 32 * math.sin(a * .524), 41 * math.cos(a * .524), 41 * math.sin(a * .524), R) for a in range(12)))
    c += '<div class="a" style="position:absolute;left:40px;top:40px;font-size:40px">Una giornata di Slo: la strada intera</div><div style="position:absolute;left:40px;top:96px;font-weight:700;color:var(--mute);font-size:18px">Sul telefono se ne vede un quinto alla volta. Qui Slo è a metà: orme rosse dietro, strada da fare davanti.</div>'
    pagina('r3-striscia', c, w=W)

def storico():
    """A sinistra della casa: i giorni passati, uno per tratto corto, sulla stessa strada."""
    g = [('Sab', 1, '12.300'), ('Dom', 2, 'Jolly'), ('Lun', 1, '10.050'), ('Mar', 1, '11.020'), ('Mer', 0, '8.120'), ('Gio', 1, '10.240')]
    yb = 560; s = '<svg viewBox="0 0 393 852" style="position:absolute;inset:0"><path d="M-20,%d H420" stroke="%s" stroke-width="40"/><path d="M-20,%d H420" stroke="%s" stroke-width="33"/><path d="M-20,%d H330" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % (yb, I, yb, P, yb, R)
    for i, (d, k, n) in enumerate(g):
        x = 28 + i * 56
        if k == 2: s += '<path d="M%d,%d q-1,-16 12,-17 q13,1 12,17z" fill="%s" %s/>' % (x - 12, yb - 20, P, S)
        else: s += '<path d="M%d,%d V%d" stroke="%s" stroke-width="3.4" stroke-linecap="round"/><path d="M%d,%d l26,9 l-26,9z" fill="%s" %s/>' % (x, yb - 18, yb - 74, I, x + 1, yb - 73, R if k == 1 else P, S)
        s += '<text x="%d" y="%d" text-anchor="middle" font-family="Helvetica Neue,Arial" font-weight="800" font-size="12" fill="%s">%s</text>' % (x, yb + 46, 'var(--mute)', d)
        if i == 4: s += '<circle cx="%d" cy="%d" r="34" fill="none" stroke="%s" stroke-width="2.6" stroke-dasharray="4 5"/>' % (x + 8, yb - 54, R)
    s += '<g transform="translate(356,%d)"><path d="M-22,0 V-26 L0,-48 L22,-26 V0Z" fill="%s" %s/><path d="M-28,-24 L0,-52 L28,-24" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></svg>' % (yb - 19, P, S, R)
    c = s + '<div class="st"><span>9:41</span><i></i></div>' + top() + '<div class="lbl" style="position:absolute;top:116px;left:22px">I giorni fatti · a sinistra della casa</div>'
    c += bub(40, 300, 300, 'Mercoledì: <b>8.120 passi</b>, fino al ponte. Pioveva, a me piace.', 'gb', 200)
    c += '<div class="chip" style="position:absolute;right:16px;top:150px;z-index:16;background:var(--ink);color:var(--paper);padding:9px 14px;font-size:14px">Torna a oggi →</div>'
    c += '<div style="position:absolute;left:18px;right:18px;top:640px;display:flex;gap:10px"><div class="card" style="flex:1;padding:10px 12px"><div class="lbl">Dicembre</div><div class="a" style="font-size:20px">9 su 11</div></div><div class="card" style="flex:1;padding:10px 12px"><div class="lbl">Di fila</div><div class="a" style="font-size:20px;color:var(--red);white-space:nowrap">22 giorni</div></div><div class="card" style="flex:1;padding:10px 12px"><div class="lbl">Slo</div><div class="a" style="font-size:20px">Stadio 3</div></div></div>'
    c += '<div class="foot">Una bandierina per giorno: rossa presa, bianca no, sasso Jolly. Tocca un giorno e Slo lo racconta.</div><div class="home-ind"></div>'
    pagina('r2-07-storico', c)

def tutte():
    scena('r3-01-mattina', 0.09, dx=-63, testo= 'Buongiorno! Prima tappa: una <b>panchina</b>, a 2.500 passi. Il resto si scopre.', ora='mattina', etichetta='Mattina', sotto='900 su 10.000 · prossima tappa a 2.500')
    scena('r3-02-vicino-tappa', 0.44, 'Siamo a <b>4.400</b>. La fontana è lì: ancora <b>600 passi</b>, sei minuti.', etichetta='Vicino a una tappa', sotto='4.400 su 10.000 · fontana a 5.000')
    scena('r3-03-arrivo-tappa', 0.50, '<b>Fontana!</b> Metà strada: 5.000 passi. Bevo un sorso e si riparte.', etichetta='Arrivo a una tappa', festa=True, posa='festa', sotto='5.000 su 10.000 · prossima: a 7.500', risposte=('Cosa c\'è dopo?', 'Guarda avanti →'))
    scena('r3-04-dito-avanti', 0.44, dx=290, etichetta='', dito=(150, 430), sotto='Più avanti si vede solo la sagoma: la sorpresa resta.')
    scena('r3-05-bandierina', 1.0, '<b>10.000!</b> Bandierina presa, giorno 23 di fila. Oggi il guscio ha messo un giro.', ora='pomeriggio', etichetta='Bandierina', festa=True, posa='festa', sotto='10.240 su 10.000 · tre tappe su tre', risposte=('E la settimana?', '← Guarda la strada'), bw=280)
    scena('r3-06-sera', 0.73, 'Oggi <b>7.300</b>: fino a un passo dal ponte. Dormo qui, domani strada nuova.', notte=True, etichetta='Sera', dorme=True, posa='sonno', sotto='7.300 su 10.000 · due tappe su tre', risposte=('Buonanotte', '← I giorni fatti'))
    striscia()

def video(n=66):
    for i in range(n):
        t = i / (n - 1.0)
        if t < .12: k = 0
        elif t < .5: u = (t - .12) / .38; k = u * u * (3 - 2 * u)
        elif t < .68: k = 1
        else: u = (t - .68) / .32; k = 1 - u * u * (3 - 2 * u)
        dito = (int(280 - 190 * k), 430) if .08 < t < .66 else None
        scena('r3-f-%03d' % i, 0.44, 'Siamo a <b>4.400</b>. La fontana è lì: ancora <b>600 passi</b>, sei minuti.', dx=int(470 * k), dito=dito, sotto='4.400 su 10.000 · fontana a 5.000')

if __name__ == '__main__':
    tutte()
    if 'video' in sys.argv: video()
    print('fatto')
