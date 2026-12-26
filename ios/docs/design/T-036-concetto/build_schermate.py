#!/usr/bin/env python3
"""T-036: schermate di concetto della 2.0 attorno a Slo. Genera un HTML per schermata in ./schermate
(393x852, grandezza iPhone). Le immagini si ricavano con Chrome senza finestra (vedi scatta.sh).
Niente codice dell'app: sono bozzetti per scegliere il concetto. Le frasi di Slo sono esempi di tono."""
import os, math
QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, 'schermate'); os.makedirs(OUT, exist_ok=True)
FONT = 'file://' + os.path.abspath(os.path.join(QUI, '..', '..', '..', 'App', 'Fonts', 'Anton-Regular.ttf'))
SLO, SLO_N = '../asset/slo.png', '../asset/slo-notte.png'

CSS = """
@font-face{font-family:Anton;src:url(FONT)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:393px;height:852px;overflow:hidden}
body{--paper:#fff;--ink:#141414;--red:#E5231B;--mute:#6d6d6d;--soft:#f3f1ee;background:var(--paper);color:var(--ink);
 font-family:"Arial Rounded MT Bold","Helvetica Neue",Helvetica,Arial,sans-serif;position:relative}
body.notte{--paper:#0E1430;--ink:#E2EAFF;--red:#FF3B30;--mute:#93a0c8;--soft:#1a2247}
.a{font-family:Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:.01em}
.st{position:absolute;top:0;left:0;right:0;height:54px;display:flex;justify-content:space-between;align-items:flex-end;padding:0 34px 8px;font:600 16px "Helvetica Neue",Helvetica,Arial,sans-serif;z-index:20}
.st i{display:inline-block;width:25px;height:12px;border:1.5px solid var(--ink);border-radius:4px;position:relative;opacity:.9}
.st i:after{content:"";position:absolute;inset:1.5px;background:var(--ink);border-radius:2px}
.top{position:absolute;top:62px;left:20px;right:20px;display:flex;justify-content:space-between;align-items:center;z-index:15}
.chip{display:inline-flex;align-items:center;gap:6px;border:2.5px solid var(--ink);border-radius:999px;padding:5px 11px;font-weight:800;font-size:13px;background:var(--paper)}
.chip b{color:var(--red)}
.ico{width:40px;height:40px;border:2.5px solid var(--ink);border-radius:50%;display:inline-grid;place-items:center;background:var(--paper);margin-left:8px}
.ico svg{width:20px;height:20px;stroke:var(--ink);fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.bub{position:absolute;background:var(--paper);border:3px solid var(--ink);border-radius:22px;padding:13px 16px;font-weight:700;font-size:17px;line-height:1.28;box-shadow:5px 5px 0 var(--red);z-index:12}
.bub b{color:var(--red);font-weight:800}
.bub:after{content:"";position:absolute;width:18px;height:18px;background:var(--paper);border-right:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.bub.gb:after{bottom:-12px;left:var(--tx,40px);transform:rotate(45deg)}
.bub.gt:after{top:-12px;left:var(--tx,40px);transform:rotate(225deg)}
.bub.no:after{display:none}
.slo{position:absolute;z-index:10}
.tone{background-image:radial-gradient(circle,var(--ink) 1.1px,transparent 1.3px);background-size:7px 7px}
.foot{position:absolute;left:0;right:0;bottom:26px;text-align:center;font-size:12.5px;font-weight:700;color:var(--mute);z-index:15}
.home-ind{position:absolute;bottom:8px;left:50%;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:var(--ink);opacity:.85;z-index:30}
h1.t{position:absolute;top:104px;left:22px;right:22px;font:400 34px/1 Anton;text-transform:uppercase}
.card{border:3px solid var(--ink);border-radius:20px;background:var(--paper);padding:14px 16px}
.lbl{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.rows{position:absolute;left:18px;right:18px}
.row{display:flex;justify-content:space-between;align-items:center;padding:13px 2px;border-bottom:2px solid var(--soft);font-weight:700;font-size:16px}
.row span{color:var(--mute);font-weight:700}
.row em{font-style:normal;color:var(--red);font-weight:800}
.tog{width:46px;height:28px;border-radius:14px;background:var(--red);position:relative;display:inline-block}
.tog:after{content:"";position:absolute;right:3px;top:3px;width:22px;height:22px;border-radius:50%;background:#fff}
.sec{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:16px 2px 2px}
"""
CSS = CSS.replace('FONT', FONT)

ICO_ST = '<svg viewBox="0 0 24 24"><path d="M5 20V11M12 20V4M19 20v-6"/></svg>'
ICO_SET = '<svg viewBox="0 0 24 24"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>'
ICO_BACK = '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>'

def page(name, body, notte=False, extra=''):
    html = ('<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><style>' + CSS + extra + '</style></head><body class="'
            + ('notte' if notte else '') + '"><div class="st"><span>9:41</span><i></i></div>' + body + '<div class="home-ind"></div></body></html>')
    open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8').write(html)

def top(streak=22, jolly=3, back=False):
    left = ('<span class="ico" style="margin:0">' + ICO_BACK + '</span>') if back else \
        ('<span><span class="chip"><b>●</b> %d giorni</span> <span class="chip">Jolly %d</span></span>' % (streak, jolly))
    right = '' if back else '<span><span class="ico">' + ICO_ST + '</span><span class="ico">' + ICO_SET + '</span></span>'
    return '<div class="top">' + left + right + '</div>'

def slo(x, y, w, notte=False, flip=False, rot=0, extra=''):
    tr = ('scaleX(-1) ' if flip else '') + ('rotate(%ddeg)' % rot if rot else '')
    return '<img class="slo" src="%s" style="left:%dpx;top:%dpx;width:%dpx;%s%s">' % (SLO_N if notte else SLO, x, y, w, ('transform:' + tr + ';') if tr else '', extra)

def bub(x, y, w, text, tail='gb', tx=40):
    return '<div class="bub %s" style="left:%dpx;top:%dpx;width:%dpx;--tx:%dpx">%s</div>' % (tail, x, y, w, tx, text)

def spark(x, y, s=22, c='var(--red)'):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;z-index:11" width="%d" height="%d" viewBox="0 0 24 24"><path d="M12 0l2.6 9.4L24 12l-9.4 2.6L12 24l-2.6-9.4L0 12l9.4-2.6z" fill="%s"/></svg>' % (x, y, s, s, c)

def zzz(x, y):
    return '<div class="a" style="position:absolute;left:%dpx;top:%dpx;font-size:26px;z-index:11;color:var(--ink)">z<span style="font-size:19px;position:relative;top:-12px"> z</span><span style="font-size:14px;position:relative;top:-22px"> z</span></div>' % (x, y)

def sigh(x, y):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;z-index:11" width="46" height="34" viewBox="0 0 46 34"><path d="M10 26a8 8 0 0 1 2-15 9 9 0 0 1 17-2 8 8 0 0 1 9 12 6 6 0 0 1-5 6z" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.6" stroke-linejoin="round"/></svg>' % (x, y)

def spiral(r, n, cx, cy, sw=2.4, col='var(--ink)'):
    pts = []; tm = n * 2 * math.pi
    for i in range(int(n * 40) + 1):
        t = tm * i / (n * 40); rr = r * 0.78 * (0.12 + 0.88 * t / tm); a = 0.6 - (tm - t)
        pts.append('%.1f,%.1f' % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return '<path d="M' + ' L'.join(pts) + '" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (col, sw)

def stadi(cur=3, txt='Slo è al terzo stadio. Ancora <b style="color:var(--red)">2 giorni pieni</b> e cresce.'):
    """Scheda comune: i cinque gusci, quello di oggi in rosso."""
    g = []
    for i in range(1, 6):
        r = 9 + i * 3.4; cx = 26 + (i - 1) * 62 + (i * 2); on = i == cur
        fill = 'var(--red)' if on else ('var(--paper)' if i > cur else 'var(--soft)')
        g.append('<circle cx="%.0f" cy="%.0f" r="%.1f" fill="%s" stroke="var(--ink)" stroke-width="2.6"%s/>' % (cx, 44 - r, r, fill, ' stroke-dasharray="3 5"' if i > cur else ''))
        if i > 1 and i <= cur: g.append(spiral(r, 0.6 + i * 0.45, cx, 44 - r, 2.2, '#141414' if on else 'var(--ink)'))
    return ('<div class="card"><div class="lbl">Come cresce Slo</div><svg viewBox="0 0 320 50" style="width:100%;margin:8px 0 6px">' + ''.join(g)
            + '<path d="M4 46H316" stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 7"/></svg><div style="font-weight:700;font-size:15px;line-height:1.3">' + txt + '</div></div>')

# ---------------------------------------------------------------- impostazioni (stessa lista, titolo del concetto)
def impostazioni(name, titolo, sotto):
    rows = ('<div class="sec">La giornata</div>'
            '<div class="row">Obiettivo di oggi<em>10.000 passi</em></div>'
            '<div class="row">Passo per contare i minuti<span>4 km/h</span></div>'
            '<div class="sec">Quando scrive Slo</div>'
            '<div class="row">Mattina<span>8:30 &nbsp;<i class="tog"></i></span></div>'
            '<div class="row">Metà giornata<span>13:30 &nbsp;<i class="tog"></i></span></div>'
            '<div class="row">Sera<span>20:30 &nbsp;<i class="tog"></i></span></div>'
            '<div class="sec">Il resto</div>'
            '<div class="row">Jolly<span>3 da usare</span></div>'
            '<div class="row">Aspetto<span>Segue il telefono</span></div>'
            '<div class="row">Unità<span>Chilometri</span></div>'
            '<div class="row" style="border:0">Salute<span>Collegata, solo lettura</span></div>')
    body = (top(back=True) + '<h1 class="t">' + titolo + '</h1>'
            + slo(286, 86, 84) + '<div style="position:absolute;top:150px;left:22px;right:120px;font-weight:700;color:var(--mute);font-size:14px;line-height:1.3">' + sotto + '</div>'
            + '<div class="rows" style="top:196px">' + rows + '</div>')
    page(name, body)

# ---------------------------------------------------------------- blocco schermo con tre notifiche
def blocco(name, notifiche):
    css = ('body{background:linear-gradient(160deg,#2a1216 0%,#0E1430 55%,#05070f 100%);color:#fff}.st{color:#fff}.st i{border-color:#fff}.st i:after{background:#fff}.home-ind{background:#fff}'
           '.ora{position:absolute;top:92px;left:0;right:0;text-align:center}.ora small{display:block;font:600 20px "Helvetica Neue",Helvetica,Arial,sans-serif;opacity:.85}.ora b{font:700 96px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-2px}'
           '.n{position:absolute;left:10px;right:10px;background:rgba(245,245,247,.82);color:#141414;border-radius:24px;padding:12px 14px 13px 12px;display:flex;gap:11px;backdrop-filter:blur(20px)}'
           '.n .ic{flex:none;width:42px;height:42px;border-radius:10px;background:#fff;border:2px solid #141414;overflow:hidden;display:grid;place-items:center}.n .ic img{width:36px}'
           '.n h4{font:700 15px "Helvetica Neue",Helvetica,Arial,sans-serif;display:flex;justify-content:space-between}.n h4 span{font-weight:400;color:#666;font-size:13px}.n p{font:400 15px/1.3 "Helvetica Neue",Helvetica,Arial,sans-serif;margin-top:1px}')
    body = '<div class="ora"><small>venerdì 11 dicembre</small><b>9:41</b></div>'
    y = 300
    for ora, testo in notifiche:
        h = 76 + 20 * (len(testo) // 38)
        body += '<div class="n" style="top:%dpx"><div class="ic"><img src="%s"></div><div style="flex:1"><h4>Slo<span>%s</span></h4><p>%s</p></div></div>' % (y, SLO, ora, testo)
        y += h + 10
    body += '<div style="position:absolute;bottom:44px;left:0;right:0;text-align:center;font:600 13px "Helvetica Neue",Helvetica,Arial,sans-serif;opacity:.6">Tre momenti della stessa giornata, messi insieme</div>'
    page(name, body, extra=css)

# ---------------------------------------------------------------- widget piccolo e medio
def widget(name, piccolo, medio):
    css = ('body{background:linear-gradient(170deg,#d9d6d2,#b9b5b1)}.st{color:#141414}'
           '.w{position:absolute;background:#fff;border-radius:26px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.18);color:#141414;--paper:#fff;--ink:#141414;--red:#E5231B;--mute:#6d6d6d;--soft:#f3f1ee}'
           '.wl{position:absolute;left:0;right:0;text-align:center;font:600 13px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#333}')
    body = ('<div class="w" style="left:24px;top:110px;width:170px;height:170px">' + piccolo + '</div><div class="wl" style="top:288px;right:199px">Piccolo</div>'
            '<div class="w" style="left:14px;top:360px;width:364px;height:170px">' + medio + '</div><div class="wl" style="top:538px">Medio</div>')
    page(name, body, extra=css)

# ================================================================ CONCETTO A: la strada di Slo
ROAD = [((66, 722), (300, 730), (372, 640), (236, 590)), ((236, 590), (96, 538), (30, 470), (176, 420)), ((176, 420), (322, 370), (352, 318), (262, 268))]
def bez(seg, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = seg; u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)
def road_pts(n=240):
    pts = []
    for s in ROAD:
        for i in range(n // 3): pts.append(bez(s, i / (n // 3)))
    pts.append(ROAD[-1][3]); return pts
def road_at(p):
    pts = road_pts(); d = [0]
    for i in range(1, len(pts)): d.append(d[-1] + math.dist(pts[i-1], pts[i]))
    tgt = d[-1] * p
    for i in range(1, len(pts)):
        if d[i] >= tgt: return pts[i]
    return pts[-1]
def road_d(): return 'M%d,%d ' % ROAD[0][0] + ' '.join('C%d,%d %d,%d %d,%d' % (s[1] + s[2] + s[3]) for s in ROAD)

def strada(name, p, testo, bxy, bw, tail, tx, notte=False, ora='', festa=False, dorme=False, giu=False, sotto=''):
    d = road_d(); fx, fy = ROAD[-1][3]
    sky = ('<circle cx="74" cy="196" r="26" fill="var(--ink)"/><circle cx="64" cy="188" r="5" fill="var(--paper)" opacity=".5"/>' if notte else
           '<circle cx="74" cy="196" r="27" fill="none" stroke="var(--red)" stroke-width="3"/>' + ''.join('<path d="M%.0f,%.0f L%.0f,%.0f" stroke="var(--red)" stroke-width="2.4" stroke-linecap="round"/>' % (74 + 36*math.cos(a*math.pi/6), 196 + 36*math.sin(a*math.pi/6), 74 + 46*math.cos(a*math.pi/6), 196 + 46*math.sin(a*math.pi/6)) for a in range(12)))
    svg = ('<svg viewBox="0 0 393 852" style="position:absolute;inset:0;width:393px;height:852px">'
           + sky +
           '<path d="M-10,300 C60,250 120,262 170,286 C220,246 300,236 410,290" fill="none" stroke="var(--ink)" stroke-width="2.6"/>'
           '<path d="M-10,520 C80,470 130,500 190,520" fill="none" stroke="var(--ink)" stroke-width="2.2" opacity=".5"/>'
           '<path d="M240,650 C300,620 350,640 410,670" fill="none" stroke="var(--ink)" stroke-width="2.2" opacity=".5"/>'
           # strada: bordo a inchiostro, fondo carta, tratto fatto in rosso
           '<path d="' + d + '" fill="none" stroke="var(--ink)" stroke-width="40" stroke-linecap="round"/>'
           '<path d="' + d + '" fill="none" stroke="var(--paper)" stroke-width="33" stroke-linecap="round"/>'
           '<path d="' + d + '" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-dasharray="3 13" stroke-linecap="round" opacity=".55"/>'
           '<path d="' + d + '" pathLength="100" fill="none" stroke="var(--red)" stroke-width="11" stroke-linecap="round" stroke-dasharray="%.1f 200"/>' % max(p * 100, 0.01) +
           # casa alla partenza
           '<g transform="translate(26,694)"><path d="M0,22 L22,2 L44,22 V50 H0Z" fill="var(--paper)" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/><path d="M-5,24 L22,0 L49,24" fill="none" stroke="var(--red)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="30" width="12" height="20" fill="var(--ink)"/></g>'
           # bandierina all'arrivo
           '<g transform="translate(%d,%d)"><path d="M0,0 V-64" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/><path d="M2,-62 L40,-50 L2,-36Z" fill="var(--red)" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/></g>' % (fx + 22, fy - 6) +
           '</svg>')
    x, y = road_at(min(p, 0.9)); w = 132
    sx, sy = int(x - w * 0.55), int(y - w * 0.92)
    body = top() + svg
    body += '<div class="tone" style="position:absolute;left:0;right:0;bottom:0;height:70px;opacity:.16"></div>'
    if ora: body += '<div class="lbl" style="position:absolute;top:116px;left:22px">' + ora + '</div>'
    body += slo(sx, sy, w, notte, rot=(-6 if giu else 0))
    if festa: body += spark(sx - 18, sy + 4, 26) + spark(sx + w - 4, sy - 14, 20, 'var(--ink)') + spark(sx + w + 12, sy + 50, 16) + spark(sx + 30, sy - 26, 14)
    if dorme: body += zzz(sx + w - 10, sy - 30)
    if giu: body += sigh(sx - 40, sy + 30)
    body += bub(bxy[0], bxy[1], bw, testo, tail, tx)
    body += '<div class="foot">' + sotto + '</div>'
    page(name, body, notte)

def concetto_a():
    strada('a-01-mattina', 0.03, 'Buongiorno! Ieri <b>8.120 passi</b>. Oggi la bandierina è a <b>10.000</b>: si parte piano.', (96, 540), 270, 'gb', 30, ora='Mattina', sotto='0 su 10.000 · tocca Slo per i dettagli')
    strada('a-02-indietro', 0.35, 'Siamo a <b>3.465</b>. Alla bandierina mancano circa <b>65 minuti</b> di strada. Un pezzo dopo pranzo?', (16, 314), 262, 'gb', 214, ora='Metà giornata', giu=True, sotto='3.465 su 10.000 · 4,3 km ancora')
    strada('a-03-fatto', 1.0, '<b>10.000!</b> Bandierina presa. È il giorno 23 di fila: oggi ho messo un pezzetto di guscio.', (22, 470), 290, 'gt', 236, ora='Obiettivo raggiunto', festa=True, sotto='10.240 su 10.000 · 23 giorni')
    strada('a-04-sera', 0.73, 'Oggi <b>7.300</b>. Va bene così: la strada resta qui e domani si riparte. Buonanotte.', (30, 512), 280, 'gt', 180, notte=True, ora='Sera', dorme=True, sotto='7.300 su 10.000 · domani si riparte')
    # storico: le strade fatte
    giorni = [('Oggi', 0.35, '3.465'), ('Gio', 1, '10.240'), ('Mer', 0.81, '8.120'), ('Mar', 1, '11.020'), ('Lun', 1, '10.050'), ('Dom', 0, 'Jolly'), ('Sab', 1, '12.300')]
    rows = ''
    for g, p, n in giorni:
        jolly = n == 'Jolly'
        bar = ('<svg viewBox="0 0 200 26" style="width:200px;height:26px"><path d="M6,13 H186" stroke="var(--ink)" stroke-width="12" stroke-linecap="round"/><path d="M6,13 H186" stroke="var(--paper)" stroke-width="7.5" stroke-linecap="round"/>'
               + ('' if jolly else '<path d="M6,13 H%.0f" stroke="var(--red)" stroke-width="7.5" stroke-linecap="round"/>' % (6 + 180 * p))
               + ('<path d="M190,22 V2" stroke="var(--ink)" stroke-width="2.4"/><path d="M191,3 L200,7 L191,11Z" fill="%s" stroke="var(--ink)" stroke-width="1.6"/>' % ('var(--red)' if p >= 1 else 'var(--paper)'))
               + '</svg>')
        rows += '<div class="row" style="padding:9px 2px"><span style="width:44px;color:var(--ink)">%s</span>%s<span style="width:58px;text-align:right;%s">%s</span></div>' % (g, bar, 'color:var(--red)' if p >= 1 else '', n)
    body = (top(back=True) + '<h1 class="t">Le strade fatte</h1>'
            + '<div style="position:absolute;top:156px;left:18px;right:18px">' + stadi() + '</div>'
            + '<div class="rows" style="top:330px"><div class="sec">Questa settimana</div>' + rows
            + '<div class="sec" style="margin-top:14px">Dicembre</div><div style="display:flex;gap:10px;margin-top:6px"><div class="card" style="flex:1;padding:10px 12px"><div class="lbl">Bandierine</div><div class="a" style="font-size:30px">9 su 11</div></div><div class="card" style="flex:1;padding:10px 12px"><div class="lbl">Di fila</div><div class="a" style="font-size:30px;color:var(--red)">22 giorni</div></div></div></div>')
    page('a-05-storico', body)
    impostazioni('a-06-impostazioni', 'Il viaggio', 'Dove mettere la bandierina e quando Slo si fa sentire.')
    blocco('a-07-notifiche', [('8:30', 'Si parte! Ieri 8.120 passi. La bandierina di oggi è a 10.000.'), ('13:30', 'Siamo a 3.465. Alla bandierina mancano circa 65 minuti di strada: un pezzo dopo pranzo?'), ('20:30', 'Mancano 900 passi alla bandierina. Dieci minuti e ci siamo.')])
    mini = ('<svg viewBox="0 0 170 170" style="position:absolute;inset:0"><path d="M20,150 C84,158 152,134 112,110 C78,90 76,76 130,66" fill="none" stroke="#141414" stroke-width="17" stroke-linecap="round"/><path d="M20,150 C84,158 152,134 112,110 C78,90 76,76 130,66" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
            '<path d="M20,150 C84,158 152,134 112,110 C78,90 76,76 130,66" pathLength="100" fill="none" stroke="#E5231B" stroke-width="6" stroke-linecap="round" stroke-dasharray="35 200"/><path d="M140,66 V38" stroke="#141414" stroke-width="2.6"/><path d="M141,39 L158,45 L141,51Z" fill="#E5231B" stroke="#141414" stroke-width="2"/></svg>'
            '<img src="%s" style="position:absolute;left:92px;top:92px;width:52px"><div style="position:absolute;left:14px;top:12px"><div class="a" style="font-size:26px;line-height:1">65 min</div><div style="font:700 11px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#6d6d6d">alla bandierina</div></div>' % SLO)
    med = ('<svg viewBox="0 0 364 170" style="position:absolute;inset:0"><path d="M24,128 H318" stroke="#141414" stroke-width="20" stroke-linecap="round"/><path d="M24,128 H318" stroke="#fff" stroke-width="14.5" stroke-linecap="round"/><path d="M24,128 H127" stroke="#E5231B" stroke-width="7" stroke-linecap="round"/>'
           '<path d="M332,134 V96" stroke="#141414" stroke-width="3"/><path d="M333,97 L354,105 L333,113Z" fill="#E5231B" stroke="#141414" stroke-width="2.2"/></svg>'
           '<img src="%s" style="position:absolute;left:96px;top:66px;width:66px">'
           '<div style="position:absolute;left:16px;top:14px;right:16px;font:700 15px/1.25 ui-rounded,"Helvetica Neue",Helvetica,Arial,sans-serif">«Siamo a <b style="color:#E5231B">3.465</b>. Mancano circa <b style="color:#E5231B">65 minuti</b> di strada.»</div>' % SLO)
    widget('a-08-widget', mini, med)

# ================================================================ CONCETTO B: due chiacchiere con Slo
def chat(name, msgs, notte=False, chips=('Quanto manca?', 'E ieri?', 'Oggi riposo'), festa=False, dorme=False, giu=False):
    css = ('.disc{position:absolute;left:50%;top:104px;width:230px;height:230px;margin-left:-115px;border-radius:50%;background:var(--red)}'
           '.disc:after{content:"";position:absolute;inset:0;border-radius:50%;background-image:radial-gradient(circle,#141414 1.3px,transparent 1.5px);background-size:8px 8px;opacity:.28;-webkit-mask:linear-gradient(135deg,transparent 35%,#000);mask:linear-gradient(135deg,transparent 35%,#000)}'
           '.m{position:relative;max-width:300px;margin:0 0 10px;box-shadow:4px 4px 0 var(--red)}.m.me{margin-left:auto;background:var(--ink);color:var(--paper);box-shadow:none;border-color:var(--ink)}'
           '.th{position:absolute;left:20px;right:20px;top:352px}.th small{display:block;font-size:11px;font-weight:800;color:var(--mute);letter-spacing:.06em;margin:0 4px 5px;text-transform:uppercase}'
           '.chips{position:absolute;left:14px;right:14px;bottom:40px;display:flex;gap:8px;justify-content:center}.chips span{border:2.5px solid var(--ink);border-radius:999px;padding:9px 13px;font-weight:800;font-size:13.5px;background:var(--paper);white-space:nowrap}')
    body = top() + '<div class="disc"></div>' + slo(84, 108, 226, notte, rot=(-5 if giu else 0))
    if festa: body += spark(60, 120, 30) + spark(310, 110, 24, 'var(--ink)') + spark(326, 230, 18) + spark(44, 250, 16, 'var(--ink)')
    if dorme: body += zzz(292, 96)
    if giu: body += sigh(36, 200)
    th = ''
    for who, ora, t in msgs:
        if ora: th += '<small style="%s">%s</small>' % ('text-align:right' if who == 'me' else '', ora)
        th += '<div class="bub no m %s" style="position:relative">%s</div>' % ('me' if who == 'me' else '', t)
    body += '<div class="th">' + th + '</div>'
    body += '<div class="chips">' + ''.join('<span>%s</span>' % c for c in chips) + '</div>'
    page(name, body, notte, extra=css)

def concetto_b():
    chat('b-01-mattina', [('slo', 'Slo · 8:32', 'Buongiorno! Ieri <b>8.120 passi</b>, mica male.'), ('slo', '', 'Oggi puntiamo a <b>10.000</b>. Io parto piano, come sempre.')])
    chat('b-02-indietro', [('slo', 'Slo · 13:30', 'Siamo a <b>3.465</b>. La mattina è andata lenta, succede.'), ('me', '', 'Quanto manca?'), ('slo', '', 'Mancano <b>6.535 passi</b>: circa <b>65 minuti</b> a passo tranquillo. Un pezzo dopo pranzo e uno stasera?')], giu=True, chips=('Va bene', 'E ieri?', 'Oggi riposo'))
    chat('b-03-fatto', [('slo', 'Slo · 18:47', '<b>10.000!</b> Ce l\'abbiamo fatta.'), ('slo', '', 'Sono <b>23 giorni di fila</b>. Il mio guscio ha messo un pezzetto nuovo: guarda la spirale!')], festa=True, chips=('Fammi vedere', 'E la settimana?'))
    chat('b-04-sera', [('slo', 'Slo · 21:40', 'Oggi <b>7.300</b>. Non è la bandierina, ma è strada fatta.'), ('slo', '', 'Io vado a dormire nel guscio. Domani si riparte. Buonanotte.')], notte=True, dorme=True, chips=('Buonanotte', 'Com\'è andata la settimana?'))
    # storico: il diario di Slo
    note = [('Giovedì 10', '10.240', 'Bandierina presa prima di cena. Che giornata!', 1), ('Mercoledì 9', '8.120', 'Quasi. Pioveva: a me la pioggia piace.', 0), ('Martedì 8', '11.020', 'La più lunga della settimana.', 1), ('Lunedì 7', '10.050', 'Giusta giusta, sul filo.', 1), ('Domenica 6', 'Jolly', 'Giorno di riposo. Ci voleva.', 2)]
    cards = ''
    for g, n, t, k in note:
        cards += ('<div class="card" style="margin-bottom:9px;padding:10px 14px;display:flex;gap:12px;align-items:center"><div style="flex:1"><div class="lbl">%s</div><div style="font-weight:700;font-size:15px;line-height:1.25;margin-top:2px">«%s»</div></div><div class="a" style="font-size:22px;%s">%s</div></div>'
                  % (g, t, 'color:var(--red)' if k == 1 else ('color:var(--mute)' if k == 2 else ''), n))
    body = (top(back=True) + '<h1 class="t">Il diario di Slo</h1>'
            + '<div style="position:absolute;top:156px;left:18px;right:18px">' + stadi() + '</div>'
            + '<div class="rows" style="top:328px">' + cards + '</div>')
    page('b-05-storico', body)
    impostazioni('b-06-impostazioni', 'Cose da dire a Slo', 'Quanto camminare e quando Slo può scriverti.')
    blocco('b-07-notifiche', [('8:30', 'Buongiorno! Ieri 8.120 passi, mica male. Oggi puntiamo a 10.000?'), ('13:30', 'Siamo a 3.465. Due passi dopo pranzo? Io ci sono.'), ('20:30', 'Mancano 900 passi. Te lo dico e basta: si decide insieme.')])
    mini = ('<div style="position:absolute;right:-18px;bottom:-22px;width:120px;height:120px;border-radius:50%%;background:#E5231B"></div><img src="%s" style="position:absolute;right:2px;bottom:6px;width:104px">'
            '<div style="position:absolute;left:14px;top:12px"><div class="a" style="font-size:26px;line-height:1">65 min</div><div style="font:700 11px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#6d6d6d">dice Slo</div></div>' % SLO)
    med = ('<div style="position:absolute;left:-26px;bottom:-40px;width:170px;height:170px;border-radius:50%%;background:#E5231B"></div><img src="%s" style="position:absolute;left:10px;bottom:8px;width:128px">'
           '<div class="bub no" style="left:150px;top:26px;width:196px;font-size:15px;padding:11px 13px;box-shadow:4px 4px 0 #E5231B">Siamo a <b>3.465</b>. Mancano circa <b>65 minuti</b>: un pezzo dopo pranzo?</div>' % SLO)
    widget('b-08-widget', mini, med)

# ================================================================ CONCETTO C: il giardino di Slo
def fiore(x, y, h=46, kind=0, s=1.0, ink='var(--ink)', red='var(--red)', paper='var(--paper)'):
    """Una pianta: 0 fiore rosso, 1 fiore a inchiostro, 2 fungo, 3 sasso (Jolly), 4 posto vuoto, 5 germoglio."""
    g = '<g transform="translate(%.0f,%.0f) scale(%.2f)">' % (x, y, s)
    if kind == 4: return g + '<ellipse cx="0" cy="0" rx="7" ry="2.6" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="2 4" opacity=".6"/></g>' % ink
    if kind == 3: return g + '<path d="M-10,0 Q-11,-11 0,-12 Q11,-11 10,0Z" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/></g>' % (paper, ink)
    if kind == 2: return g + '<path d="M-4,0 V-14 H4 V0Z" fill="%s" stroke="%s" stroke-width="2.4"/><path d="M-15,-13 Q0,-36 15,-13Z" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/><circle cx="-4" cy="-20" r="2.4" fill="%s"/><circle cx="5" cy="-18" r="1.8" fill="%s"/></g>' % (paper, ink, red, ink, paper, paper)
    stem = '<path d="M0,0 V-%d" stroke="%s" stroke-width="2.6" stroke-linecap="round"/><path d="M0,-%d q-12,-3 -13,-13 q12,1 13,13z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (h, ink, h * 0.35, paper, ink)
    if kind == 5: return g + stem + '<path d="M0,-%d q12,-3 13,-13 q-12,1 -13,13z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/></g>' % (h * 0.7, red, ink)
    pet = ''.join('<circle cx="%.1f" cy="%.1f" r="6.2" fill="%s" stroke="%s" stroke-width="2"/>' % (9 * math.cos(a * math.pi / 3), -h + 9 * math.sin(a * math.pi / 3), red if kind == 0 else paper, ink) for a in range(6))
    return g + stem + pet + '<circle cx="0" cy="-%d" r="4.6" fill="%s" stroke="%s" stroke-width="2"/></g>' % (h, ink if kind == 0 else red, ink)

def giardino(name, testo, oggi, notte=False, ora='', festa=False, dorme=False, giu=False, sotto='', bxy=(26, 150), bw=300, tx=150):
    """oggi: 0 seme, 1 germoglio, 2 germoglio alto, 3 fiore."""
    passati = [0, 2, 0, 1, 3, 0, 0, 2, 0, 1, 0, 0, 4, 0, 2, 0, 0, 1, 3, 0, 0, 0]   # 22 giorni: fiori, funghi, sassi, un posto vuoto
    pl = ''
    for i, k in enumerate(passati):
        row = i // 8; col = i % 8
        x = 34 + col * 46 + (row % 2) * 20; y = 640 + row * 52
        pl += fiore(x, y, 30 + (i * 7) % 12, k, 0.92)
    svg = ('<svg viewBox="0 0 393 852" style="position:absolute;inset:0;width:393px;height:852px">'
           + ('<circle cx="336" cy="330" r="22" fill="var(--ink)"/>' if notte else '')
           + '<path d="M-10,560 C80,528 150,548 200,552 C270,558 330,530 410,556 V860 H-10Z" fill="var(--soft)" stroke="var(--ink)" stroke-width="3"/>'
           + pl
           # il vaso di oggi, davanti
           + '<g transform="translate(286,548)"><path d="M-24,0 H24 L18,34 H-18Z" fill="var(--red)" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/><path d="M-28,-8 H28 V2 H-28Z" fill="var(--red)" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/></g>'
           + (fiore(286, 540, 0, 4) if oggi == 0 else fiore(286, 540, 26 if oggi == 1 else 54, 5, 1.25) if oggi < 3 else fiore(286, 540, 70, 0, 1.45))
           + '</svg>')
    body = top() + svg
    if ora: body += '<div class="lbl" style="position:absolute;top:116px;left:22px">' + ora + '</div>'
    body += slo(52, 388, 190, notte, rot=(-5 if giu else 0))
    if festa: body += spark(30, 380, 28) + spark(240, 372, 22, 'var(--ink)') + spark(330, 420, 18) + spark(250, 440, 14)
    if dorme: body += zzz(226, 372)
    if giu: body += sigh(14, 470)
    body += bub(bxy[0], bxy[1], bw, testo, 'gb', tx)
    body += '<div class="foot">' + sotto + '</div>'
    page(name, body, notte)

def concetto_c():
    giardino('c-01-mattina', 'Buongiorno! Ho messo il seme di oggi nel vaso. Con <b>10.000 passi</b> stasera è un fiore.', 0, ora='Mattina', sotto='0 su 10.000 · 22 piante nel giardino')
    giardino('c-02-indietro', 'A <b>3.465 passi</b> il germoglio ha due foglie. Per il fiore mancano circa <b>65 minuti</b> di camminata.', 1, ora='Metà giornata', giu=True, sotto='3.465 su 10.000 · 4,3 km ancora')
    giardino('c-03-fatto', '<b>10.000!</b> È sbocciato. Lo pianto in giardino con gli altri: fanno <b>23</b>.', 3, ora='Obiettivo raggiunto', festa=True, sotto='10.240 su 10.000 · 23 giorni')
    giardino('c-04-sera', 'Oggi <b>7.300</b>: il germoglio resta nel vaso e continua domani. Niente si secca qui. Buonanotte.', 2, notte=True, ora='Sera', dorme=True, sotto='7.300 su 10.000 · domani continua')
    # storico: il giardino del mese dall'alto
    mese = [0, 0, 2, 0, 3, 0, 1, 0, 0, 4, 0, 5] + [4] * 19
    cells = ''
    for i in range(31):
        col = i % 7; row = i // 7; k = mese[i] if i < 12 else 4
        x = 30 + col * 47; y = 46 + row * 56
        cells += '<text x="%d" y="%d" font-size="9" font-weight="800" fill="var(--mute)" text-anchor="middle" font-family=""Helvetica Neue",Helvetica,Arial,sans-serif">%d</text>' % (x, y + 12, i + 1)
        if i < 12: cells += fiore(x, y, 26, k, 0.8)
        else: cells += fiore(x, y - 4, 0, 4)
        if i == 11: cells += '<circle cx="%d" cy="%d" r="21" fill="none" stroke="var(--red)" stroke-width="2.4"/>' % (x, y - 14)
    body = (top(back=True) + '<h1 class="t">Il giardino</h1>'
            + '<div style="position:absolute;top:156px;left:18px;right:18px">' + stadi() + '</div>'
            + '<div class="rows" style="top:330px"><div class="sec">Dicembre, un posto al giorno</div><div class="card" style="padding:6px 4px;margin-top:6px"><svg viewBox="0 0 340 290" style="width:100%">' + cells + '</svg></div>'
            + '<div style="display:flex;gap:14px;margin-top:10px;font-size:12.5px;font-weight:700;color:var(--mute);flex-wrap:wrap"><span>Fiore: obiettivo</span><span>Fungo: sopra i 12.000</span><span>Sasso: Jolly</span><span>Vuoto: si riprova</span></div></div>')
    page('c-05-storico', body)
    impostazioni('c-06-impostazioni', 'Il giardino', 'Quanti passi per un fiore e quando Slo ti chiama.')
    blocco('c-07-notifiche', [('8:30', 'Ho messo il seme di oggi. Ieri 8.120 passi: il germoglio è ancora nel vaso.'), ('13:30', 'A 3.465 passi il germoglio ha due foglie. Per il fiore ne servono altri 6.535.'), ('20:30', 'Mancano 900 passi e sboccia. Dieci minuti di strada.')])
    mini = ('<svg viewBox="0 0 170 170" style="position:absolute;inset:0"><path d="M0,128 H170 V170 H0Z" fill="#f3f1ee" stroke="#141414" stroke-width="2.6"/><g transform="translate(126,112)"><path d="M-17,0 H17 L13,24 H-13Z" fill="#E5231B" stroke="#141414" stroke-width="2.6"/></g>'
            + fiore(126, 108, 26, 5, 1.0, '#141414', '#E5231B', '#fff') + '</svg><img src="%s" style="position:absolute;left:10px;top:66px;width:82px"><div style="position:absolute;left:14px;top:12px"><div class="a" style="font-size:26px;line-height:1">65 min</div><div style="font:700 11px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#6d6d6d">al fiore</div></div>' % SLO)
    week = ''.join(fiore(150 + i * 30, 146, 30 + (i * 5) % 9, k, 0.8, '#141414', '#E5231B', '#fff') for i, k in enumerate([0, 3, 0, 1, 0, 2, 5]))
    med = ('<svg viewBox="0 0 364 170" style="position:absolute;inset:0"><path d="M0,140 H364 V170 H0Z" fill="#f3f1ee" stroke="#141414" stroke-width="2.6"/>' + week + '</svg><img src="%s" style="position:absolute;left:14px;top:58px;width:100px">'
           '<div style="position:absolute;left:128px;top:14px;right:14px;font:700 14.5px/1.25 ui-rounded,"Helvetica Neue",Helvetica,Arial,sans-serif">«Il germoglio di oggi ha due foglie. Mancano <b style="color:#E5231B">65 minuti</b> al fiore.»</div>' % SLO)
    widget('c-08-widget', mini, med)

# ================================================================ PRIMO AVVIO (concetto A)
def uovo(cx, cy, s=1.0, crepa=False):
    return ('<g transform="translate(%d,%d) scale(%.2f)"><path d="M0,-70 C44,-70 58,-6 58,22 C58,58 32,76 0,76 C-32,76 -58,58 -58,22 C-58,-6 -44,-70 0,-70Z" fill="var(--paper)" stroke="var(--ink)" stroke-width="4"/>'
            '<circle cx="-22" cy="10" r="11" fill="var(--red)"/><circle cx="20" cy="38" r="8" fill="var(--red)"/><circle cx="16" cy="-26" r="6.5" fill="var(--red)"/>'
            % (cx, cy, s) + ('<path d="M-40,-18 L-22,-6 L-10,-22 L4,-6 L18,-20 L34,-8" fill="none" stroke="var(--ink)" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>' if crepa else '') + '</g>')

def btn(y, t, pieno=True):
    return '<div class="a" style="position:absolute;left:28px;right:28px;top:%dpx;text-align:center;font-size:21px;padding:14px;border:3px solid var(--ink);border-radius:18px;%s">%s</div>' % (y, 'background:var(--red);color:#fff;box-shadow:5px 5px 0 var(--ink)' if pieno else 'background:var(--paper)', t)

def avvio():
    strada_bg = '<svg viewBox="0 0 393 852" style="position:absolute;inset:0;width:393px;height:852px"><path d="M-10,470 C80,430 150,450 210,462 C280,476 330,440 410,468" fill="none" stroke="var(--ink)" stroke-width="2.6"/><path d="M-20,520 H420" stroke="var(--ink)" stroke-width="40"/><path d="M-20,520 H420" stroke="var(--paper)" stroke-width="33"/><path d="M-20,520 H420" stroke="var(--ink)" stroke-width="2.5" stroke-dasharray="3 13" opacity=".55"/>%s</svg>'
    page('a-09-avvio-1-uovo', (strada_bg % uovo(196, 438, 1.0, True)) + '<h1 class="t" style="top:120px;font-size:40px">C\'è un uovo<br>sulla strada.</h1>'
         + '<div style="position:absolute;top:580px;left:28px;right:28px;font-weight:700;font-size:17px;line-height:1.3;color:var(--mute);text-align:center">Si è mosso. Prova a toccarlo.</div>' + btn(700, 'Tocca l\'uovo'))
    half = '<path d="M138,470 L156,452 L172,470 L190,452 L208,470 L226,452 L244,468 C244,506 222,520 196,520 C168,520 138,506 138,470Z" fill="var(--paper)" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/><circle cx="170" cy="492" r="8" fill="var(--red)"/><circle cx="216" cy="498" r="6" fill="var(--red)"/>'
    body = (strada_bg % '') + slo(140, 356, 118) + '<svg viewBox="0 0 393 852" style="position:absolute;inset:0;width:393px;height:852px;z-index:11">' + half + '</svg>'
    body += bub(40, 150, 310, 'Ciao! Sono <b>Slo</b>. Cammino piano, ma arrivo sempre. Facciamo strada insieme?', 'gb', 150) + spark(108, 370, 22) + spark(270, 350, 18, 'var(--ink)')
    body += '<div style="position:absolute;top:580px;left:28px;right:28px;font-weight:700;font-size:15px;line-height:1.3;color:var(--mute);text-align:center">Slo cresce con i tuoi passi: cinque stadi, da così a una lumaca adulta.</div>' + btn(700, 'Piacere, Slo')
    page('a-10-avvio-2-slo', body)
    body = (top(back=True) + slo(128, 120, 138) + bub(34, 290, 324, 'Per sapere quanti passi fai devo leggere <b>Salute</b>. Leggo soltanto: non scrivo niente e dal telefono non esce niente.', 'gt', 150)
            + '<div class="rows" style="top:468px"><div class="row">Leggo i passi<span>sì</span></div><div class="row">Scrivo in Salute<span>mai</span></div><div class="row" style="border:0">Account, rete, classifiche<span>non ci sono</span></div></div>'
            + btn(664, 'Collega Salute') + btn(736, 'Più tardi', False))
    page('a-11-avvio-3-salute', body)
    chips = ''.join('<div class="a" style="flex:1;text-align:center;font-size:22px;padding:14px 0;border:3px solid var(--ink);border-radius:16px;%s">%s</div>' % ('background:var(--red);color:#fff;box-shadow:4px 4px 0 var(--ink)' if n == '8.000' else '', n) for n in ['6.000', '8.000', '10.000'])
    body = (top(back=True) + slo(128, 120, 138) + bub(34, 290, 324, 'Dove mettiamo la <b>bandierina</b>? Si può spostare quando vuoi. Io consiglio di partire con calma.', 'gt', 150)
            + '<div style="position:absolute;top:452px;left:24px;right:24px;display:flex;gap:10px">' + chips + '</div>'
            + '<div style="position:absolute;top:540px;left:28px;right:28px;font-weight:700;font-size:15px;line-height:1.35;color:var(--mute);text-align:center">8.000 passi sono circa 80 minuti di camminata in tutta la giornata.<br>Slo ti scrive tre volte al giorno: mattina, metà giornata, sera.</div>'
            + btn(700, 'Si parte'))
    page('a-12-avvio-4-obiettivo', body)

if __name__ == '__main__':
    concetto_a(); concetto_b(); concetto_c(); avvio()
    print(len([f for f in os.listdir(OUT) if f.endswith('.html')]), 'schermate')
