#!/usr/bin/env python3
"""T-037 (D-057): il primo avvio di NEAT fatto da Slo, sette schermate ferme.

Genera un HTML per schermata in ./schermate (393x852, grandezza iPhone); le immagini si ricavano con Chrome senza
finestra (scatta.sh). Struttura presa dal primo avvio di Gentler Streak (il personaggio parla, un'idea per
schermata, scena ferma sotto, bottone grande in basso); personaggio, grafica e testi sono nostri.
La scena e' la strada della Home (D-053), disegnata con le funzioni di T-036 (build_strada.py).
Slo e' quella di D-056: le tre pose in asset/ sono fotogrammi della scena Rive di T-036 (ferma, saluta, braccio su).
Niente codice dell'app: sono bozzetti. I testi sono da approvare da William."""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'T-036-concetto'))
from build_strada import el, yr, road  # noqa: E402

OUT = os.path.join(QUI, 'schermate'); os.makedirs(OUT, exist_ok=True)
FONT = 'file://' + os.path.abspath(os.path.join(QUI, '..', '..', '..', 'App', 'Fonts', 'Anton-Regular.ttf'))

CSS = """
@font-face{font-family:Anton;src:url(FONT)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:393px;height:852px;overflow:hidden}
body{--paper:#fff;--ink:#141414;--red:#E5231B;--mute:#6d6d6d;--soft:#f3f1ee;--kb:#d3d5db;--key:#fff;--keyd:#acb0ba;
 background:var(--paper);color:var(--ink);position:relative;
 font-family:"Arial Rounded MT Bold","Helvetica Neue",Helvetica,Arial,sans-serif}
body.notte{--paper:#0E1430;--ink:#E2EAFF;--red:#FF3B30;--mute:#93a0c8;--soft:#1a2247;--kb:#2a2f45;--key:#596079;--keyd:#3d4359}
.st{position:absolute;top:0;left:0;right:0;height:54px;display:flex;justify-content:space-between;align-items:flex-end;
 padding:0 34px 8px;font:600 16px "Helvetica Neue",Helvetica,Arial,sans-serif;z-index:30}
.st i{display:inline-block;width:25px;height:12px;border:1.5px solid var(--ink);border-radius:4px;position:relative;opacity:.9}
.st i:after{content:"";position:absolute;inset:1.5px;background:var(--ink);border-radius:2px}
.home-ind{position:absolute;bottom:8px;left:50%;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:var(--ink);opacity:.85;z-index:40}
.salta{position:absolute;top:62px;right:22px;font-size:15px;color:var(--mute);z-index:25}
.passi{position:absolute;top:70px;left:24px;display:flex;gap:6px;z-index:25}
.passi i{width:18px;height:5px;border-radius:3px;background:var(--soft);border:1.5px solid var(--mute)}
.passi i.si{background:var(--red);border-color:var(--red)}
.dice{position:absolute;left:24px;right:24px;top:96px;z-index:20}
.dice h1{font-size:27px;line-height:1.18;font-weight:800}
.dice h1 b{color:var(--red)}
.dice p{margin-top:10px;font-size:16px;line-height:1.35;color:var(--mute)}
.dice p b{color:var(--ink)}
.slo{position:absolute;z-index:12}
body.notte .slo{filter:brightness(.93) saturate(.95)}
.btn{position:absolute;left:24px;right:24px;bottom:58px;height:56px;border-radius:28px;background:var(--red);color:#fff;
 display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:800;z-index:25;box-shadow:0 4px 0 var(--ink)}
.btn2{position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:15px;color:var(--mute);z-index:25}
.nota{position:absolute;font-family:"Bradley Hand","Chalkboard SE",cursive;font-weight:700;color:var(--red);font-size:19px;line-height:1.05;z-index:22;white-space:nowrap}
.card{position:absolute;left:24px;right:24px;border:3px solid var(--ink);border-radius:20px;background:var(--paper);z-index:20}
.opz{display:flex;align-items:center;gap:12px;padding:12px 14px;border-bottom:2px solid var(--soft)}
.opz:last-child{border-bottom:0}
.opz .o{width:24px;height:24px;border-radius:50%;border:2.5px solid var(--ink);flex:none;position:relative}
.opz.si .o{border-color:var(--red)}
.opz.si .o:after{content:"";position:absolute;inset:4px;border-radius:50%;background:var(--red)}
.opz .t{font-size:17px;font-weight:800}
.opz .e{font-size:14.5px;color:var(--mute);margin-top:2px}
.campo{position:absolute;left:24px;right:24px;top:212px;height:62px;border-bottom:3px solid var(--ink);display:flex;align-items:center;
 font-size:30px;font-weight:800;z-index:20}
.campo .cur{display:inline-block;width:3px;height:32px;background:var(--red);margin-left:3px}
.campo .vai{margin-left:auto;width:46px;height:46px;border-radius:50%;background:var(--red);color:#fff;display:grid;place-items:center;font-size:24px}
.kb{position:absolute;left:0;right:0;bottom:0;height:336px;background:var(--kb);z-index:28;padding:8px 3px 0}
.kb .r{display:flex;justify-content:center;gap:6px;margin-bottom:11px}
.kb .k{height:42px;width:33px;border-radius:5px;background:var(--key);color:var(--ink);display:grid;place-items:center;
 font:400 22px "Helvetica Neue",Helvetica,Arial,sans-serif;box-shadow:0 1px 0 rgba(0,0,0,.3)}
.kb .k.g{background:var(--keyd);width:45px;font-size:16px}
.kb .k.sp{width:186px;font-size:16px}
.kb .k.inv{width:90px;font-size:16px;background:#0a84ff;color:#fff}
.kb .sug{height:38px;display:flex;justify-content:space-around;align-items:center;color:var(--ink);font:400 16px "Helvetica Neue",Helvetica,Arial,sans-serif;margin-bottom:6px}
.stepper{display:flex;align-items:center;justify-content:space-between;padding:16px 16px 12px}
.stepper .pm{width:52px;height:52px;border-radius:50%;border:3px solid var(--ink);display:grid;place-items:center;font-size:30px;font-weight:800}
.stepper .n{font:400 46px/1 Anton,Impact,sans-serif;letter-spacing:.01em;text-align:center}
.stepper .n small{display:block;font:800 13px "Arial Rounded MT Bold",Helvetica,sans-serif;color:var(--mute);letter-spacing:.06em;text-transform:uppercase;margin-top:6px}
.chips{display:flex;gap:8px;justify-content:center;padding:0 12px 14px}
.chip{border:2.5px solid var(--ink);border-radius:999px;padding:6px 12px;font-weight:800;font-size:14px}
.chip.si{background:var(--ink);color:var(--paper)}
.notif{position:absolute;left:16px;right:16px;border-radius:22px;background:rgba(240,240,244,.92);color:#141414;padding:12px 14px;
 display:flex;gap:11px;z-index:21;box-shadow:0 6px 18px rgba(0,0,0,.18);font-family:-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif}
body.notte .notif{background:rgba(60,66,92,.92);color:#fff}
.notif .ic{width:38px;height:38px;border-radius:9px;background:#E5231B;flex:none;display:grid;place-items:center;color:#fff;font:400 22px Anton}
.notif .h{display:flex;justify-content:space-between;font-size:14px;font-weight:600}
.notif .h span{opacity:.55;font-weight:400}
.notif .b{font-size:14.5px;line-height:1.3;margin-top:2px}
"""
CSS = CSS.replace('FONT', FONT)
I, R, P = 'var(--ink)', 'var(--red)', 'var(--paper)'
# Slo: asset 576x786, piedi a 0.966 dell'altezza
SLO_W, SLO_H, PIEDI = 576, 786, 0.966


def slo(posa, x, piedi_y, alto=230):
    """Slo con i piedi (centro) a piedi_y; x = sinistra dell'immagine."""
    w = alto * SLO_W / SLO_H
    return '<img class="slo" src="../asset/slo-%s.png" style="left:%.0fpx;top:%.0fpx;width:%.0fpx">' % (posa, x, piedi_y - alto * PIEDI, w)


def strada(elementi=(), sole=True, notte=False, alto=False):
    """La strada della Home, ferma: colline lontane, strada che ondeggia, terra sotto. elementi: (tipo, x)."""
    s = '<svg viewBox="0 0 393 852" width="393" height="852" style="position:absolute;inset:0;z-index:5">'
    s += '<defs><pattern id="rt" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.1" fill="%s"/></pattern></defs>' % I
    s += '<path d="M-20,500 Q60,452 150,492 Q240,530 300,486 Q350,452 420,478" fill="none" stroke="var(--mute)" stroke-width="2.4" opacity=".7"/>'
    if sole and not notte:
        import math
        cx, cy = 300, 300
        s += '<circle cx="%d" cy="%d" r="22" fill="none" stroke="%s" stroke-width="3"/>' % (cx, cy, R)
        s += ''.join('<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % (
            cx + 30 * math.cos(a * .524), cy + 30 * math.sin(a * .524), cx + 38 * math.cos(a * .524), cy + 38 * math.sin(a * .524), R) for a in range(12))
    elif sole:
        s += '<circle cx="306" cy="300" r="22" fill="%s"/><circle cx="298" cy="293" r="5" fill="%s" opacity=".5"/>' % (I, P)
        s += ''.join('<circle cx="%d" cy="%d" r="1.6" fill="%s"/>' % ((i * 97 + 30) % 393, 250 + (i * 61) % 200, I) for i in range(9))
    s += '<path d="M%s V852 H0Z" fill="var(--soft)"/>' % road(0, 393)[1:]
    s += '<path d="%s" fill="none" stroke="%s" stroke-width="3.2"/>' % (road(0, 393), I)
    s += '<path d="M0,%.0f %s" fill="none" stroke="%s" stroke-width="2.4" stroke-dasharray="7 9" opacity=".55"/>' % (
        yr(0) + 30, ' '.join('L%d,%.1f' % (x, yr(x) + 30) for x in range(16, 394, 16)), I)
    s += ''.join(el(k, x) for k, x in elementi)
    return s + '</svg>'


def pagina(nome, corpo, notte=False):
    html = ('<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><style>' + CSS + '</style></head><body class="'
            + ('notte' if notte else '') + '"><div class="st"><span>9:41</span><i></i></div>' + corpo
            + '<div class="home-ind"></div></body></html>')
    open(os.path.join(OUT, nome + '.html'), 'w', encoding='utf-8').write(html)


def passi(n, tot=7):
    return '<div class="passi">' + ''.join('<i class="%s"></i>' % ('si' if k < n else '') for k in range(tot)) + '</div>'


def dice(titolo, sotto='', top=96):
    return '<div class="dice" style="top:%dpx"><h1>%s</h1>%s</div>' % (top, titolo, '<p>%s</p>' % sotto if sotto else '')


def btn(t, t2=''):
    return '<div class="btn">%s</div>' % t + ('<div class="btn2">%s</div>' % t2 if t2 else '')


SCENA = (('casa', 44), ('cespuglio', 330), ('fiori', 368))   # la scena fissa sotto: casa a sinistra, Slo davanti
XS = 120                                                   # sinistra dell'immagine di Slo


def tastiera(notte):
    r1, r2, r3 = 'qwertyuiop', 'asdfghjkl', 'zxcvbnm'
    k = lambda c: '<div class="k">%s</div>' % c
    return ('<div class="kb"><div class="sug"><span>Marta</span><span>Martina</span><span>Marco</span></div>'
            + '<div class="r">' + ''.join(map(k, r1)) + '</div><div class="r">' + ''.join(map(k, r2)) + '</div>'
            + '<div class="r"><div class="k g">⇧</div>' + ''.join(map(k, r3)) + '<div class="k g">⌫</div></div>'
            + '<div class="r"><div class="k g">123</div><div class="k g">☺</div><div class="k sp">spazio</div><div class="k inv">invio</div></div></div>')


def s1(notte=False, nome='Marta'):
    c = passi(1) + '<div class="salta">Salta</div>'
    c += dice('Ciao, sono <b>Slo</b>.<br>E tu come ti chiami?', 'Ti chiamo così quando camminiamo insieme.')
    c += '<div class="campo">%s<span class="cur"></span><span class="vai">→</span></div>' % nome
    c += strada(SCENA[1:], sole=False, notte=notte)
    c += slo('saluta', 150, 560, alto=250)          # piedi nascosti dalla tastiera: si vede da sopra la pancia in su
    c += tastiera(notte)
    return c


def s2(nome='Marta', scelta=1, lunghi=False):
    c = passi(2) + '<div class="salta">Salta</div>'
    t = ('Piacere, <b>%s</b>!<br>Come preferisci che ti parli?' % nome)
    sotto = 'Così so come dirti le cose.'
    if lunghi:
        sotto = 'Così so come dirti le cose quando arrivi alla tappa o al traguardo. Lo cambi quando vuoi nelle Impostazioni.'
    c += dice(t, sotto)
    ops = (('Al maschile', '«Sei arrivato!»'), ('Al femminile', '«Sei arrivata!»'), ('Senza genere', '«Ce l\'hai fatta!»'))
    if lunghi:
        ops = (('Al maschile, come un amico', '«Sei arrivato al traguardo!»'), ('Al femminile, come un\'amica', '«Sei arrivata al traguardo!»'),
               ('Senza genere, sempre neutro', '«Ce l\'hai fatta, traguardo preso!»'))
    top = 240 if not lunghi else 280
    c += '<div class="card" style="top:%dpx">' % top + ''.join(
        '<div class="opz%s"><span class="o"></span><div><div class="t">%s</div><div class="e">Slo: %s</div></div></div>' % (' si' if k == scelta else '', a, b)
        for k, (a, b) in enumerate(ops)) + '</div>'
    c += strada(SCENA, sole=False)
    c += slo('ferma', XS + 8, yr(XS + 60) + 12, alto=160)
    c += btn('Avanti')
    return c


def s3(notte=False):
    c = passi(3)
    c += dice('Tu cammini, io vado avanti.', 'Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina.')
    el3 = (('casa', 30), ('panchina', 272), ('bandierina', 332))
    c += strada(el3, notte=notte)
    c += slo('ferma', 56, yr(110) + 12, alto=190)
    # orme dietro a Slo
    c += '<div class="nota" style="left:196px;top:388px;transform:rotate(-4deg)">una tappa<br>a 2.500 passi</div>'
    c += '<svg style="position:absolute;left:226px;top:428px;z-index:22" width="60" height="96" viewBox="0 0 60 96"><path d="M14,4 C4,34 20,60 40,84 M40,84 l-14,-3 M40,84 l1,-14" fill="none" stroke="var(--red)" stroke-width="2.6" stroke-linecap="round"/></svg>'
    c += '<div class="nota" style="left:226px;top:652px;transform:rotate(3deg)">la bandierina:<br>il tuo obiettivo</div>'
    c += '<svg style="position:absolute;left:300px;top:600px;z-index:22" width="40" height="52" viewBox="0 0 40 52"><path d="M14,50 C24,34 26,18 24,4 M24,4 l-8,9 M24,4 l8,8" fill="none" stroke="var(--red)" stroke-width="2.6" stroke-linecap="round"/></svg>'
    c += btn('Ho capito')
    return c


def s4():
    c = passi(4)
    c += dice('Mi fai vedere<br>i tuoi passi?', 'Li leggo da Salute per sapere quanta strada fare. <b>Leggo e basta</b>: non scrivo niente e i dati restano nel tuo account Apple.')
    c += ('<div class="card" style="top:300px;padding:14px 16px;display:flex;gap:14px;align-items:center">'
          '<svg width="44" height="44" viewBox="0 0 44 44"><rect x="1.5" y="1.5" width="41" height="41" rx="11" fill="var(--paper)" stroke="var(--ink)" stroke-width="3"/>'
          '<path d="M22 33s-10-6-10-13a5.5 5.5 0 0 1 10-3 5.5 5.5 0 0 1 10 3c0 7-10 13-10 13z" fill="var(--red)"/></svg>'
          '<div><div style="font-size:17px;font-weight:800">Passi</div><div style="font-size:14.5px;color:var(--mute);margin-top:2px">solo lettura · niente in rete</div></div></div>')
    c += strada(SCENA, sole=False)
    c += slo('ferma', XS, yr(XS + 60) + 12, alto=190)
    c += '<div class="nota" style="left:268px;top:418px;font-size:17px;transform:rotate(-4deg)">poi te lo<br>chiede l\'iPhone</div>'
    c += btn('Va bene')
    return c


def s5(dati=True):
    c = passi(5)
    if dati:
        c += dice('Di solito fai <b>6.200</b> passi.<br>Partiamo da <b>7.000</b>?', 'Un po\' più di adesso: la strada si allunga piano piano.')
    else:
        c += dice('Quanti passi al giorno<br>proviamo a fare?', 'Scegli tu da dove partire. Lo cambi quando vuoi.')
    c += '<div class="card" style="top:270px"><div class="stepper"><span class="pm">−</span><div class="n">7.000<small>passi al giorno</small></div><span class="pm">+</span></div>'
    c += ('<div class="chips"><span class="chip">5.000</span><span class="chip si">7.000</span><span class="chip">10.000</span></div>' if not dati
          else '<div style="text-align:center;font-size:14.5px;color:var(--mute);padding:0 12px 14px">la tua media degli ultimi 30 giorni: 6.200</div>')
    c += '</div>'
    c += strada(SCENA, sole=False)
    c += slo('ferma', XS, yr(XS + 60) + 12, alto=190)
    c += btn('Partiamo da 7.000' if dati else 'Va bene così')
    return c


def s6():
    c = passi(6)
    c += dice('La sera ti dico<br>quanto manca?', 'Una notifica sola, all\'ora che vuoi tu. Se hai già fatto, festeggiamo. Se no, ti dico quanto manca.')
    c += ('<div class="card" style="top:280px;padding:12px 16px;display:flex;justify-content:space-between;align-items:center">'
          '<span style="font-size:17px;font-weight:800">Ogni sera alle</span>'
          '<span style="font:400 30px/1 Anton,Impact,sans-serif;color:var(--red);border-bottom:3px dashed var(--red);padding-bottom:2px">20:30</span></div>')
    c += ('<div class="notif" style="top:360px"><div class="ic">N</div><div style="flex:1"><div class="h">NEAT<span>20:30</span></div>'
          '<div class="b"><b>Slo:</b> mancano 1.800 passi, Marta. Un giretto dopo cena e ci siamo!</div></div></div>')
    c += strada(SCENA, sole=False)
    c += slo('ferma', XS, yr(XS + 60) + 12, alto=190)
    c += btn('Sì, avvisami', 'No, grazie')
    return c


def s7(notte=False, nome='Marta'):
    c = passi(7)
    c += dice('Pronta, <b>%s</b>?<br>Si parte!' % nome, 'La prima tappa è a 2.500 passi. Io sono già sulla strada.')
    c += strada((('casa', 34), ('fiori', 296), ('bandierina', 330)), notte=notte)
    c += slo('esulta', 84, yr(150) + 12, alto=230)
    c += btn('Andiamo!')
    return c


SCHERMATE = {
    '1-nome': (s1, {}), '1-nome-notte': (s1, {'notte': True}),
    '2-genere': (s2, {}), '2-genere-prova-lunghi': (s2, {'nome': 'Maria Vittoria', 'lunghi': True}),
    '3-strada': (s3, {}), '3-strada-notte': (s3, {'notte': True}),
    '4-salute': (s4, {}),
    '5-obiettivo': (s5, {}), '5-obiettivo-senza-dati': (s5, {'dati': False}),
    '6-promemoria': (s6, {}),
    '7-si-parte': (s7, {}), '7-si-parte-notte': (s7, {'notte': True}),
}

if __name__ == '__main__':
    for nome, (f, kw) in SCHERMATE.items():
        pagina(nome, f(**kw), notte=kw.get('notte', False))
    print(len(SCHERMATE), 'schermate in', OUT)
