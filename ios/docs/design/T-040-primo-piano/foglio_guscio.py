"""La tavola unica del guscio (T-040, D3): stati, movimento, scritte lunghe, schermate, Home e feste, piccoli. -> D3-guscio.png"""
import sys
sys.dont_write_bytecode = True
from guscio import svg
from pagina import scatta
import piccoli as pc
from fermi import CSS
T = "/Volumes/SSD/Temp/NEAT/t040/"
A = "/Volumes/SSD/Temp/NEAT/t039/"
PRATO, NOTTE = "#E5E6C4", "#8798AE"
W = 1640
h = ""


def box(x, y, w, a, col, dentro="", r=18):
    return '<div style="position:absolute;left:%gpx;top:%gpx;width:%gpx;height:%gpx;background:%s;border-radius:%dpx;overflow:hidden">%s</div>' % (x, y, w, a, col, r, dentro)


def scr(x, y, t, q=17, peso=600, col="#5f574c", w=None, al="left"):
    return '<div style="position:absolute;left:%gpx;top:%gpx;font:%d %gpx/1.25 NeatTondo;color:%s;%stext-align:%s">%s</div>' % (x, y, peso, q, col, "width:%gpx;" % w if w else "white-space:nowrap;", al, t)


def titolo(y, n, t, s):
    return scr(30, y, "%s&ensp;%s" % (n, t), 32, 800, "#141414") + scr(30, y + 42, s, 19)


def dis(o, w=10, a=10):
    return '<svg style="position:absolute;left:0;top:0;overflow:visible" width="%d" height="%d">%s%s</svg>' % (w, a, pc.DF, o)


# 1. stati
y = 24
h += titolo(y, 1, "Riposo, premuto, spento", "Spento è pietra chiara con la scritta scura: si legge, ma non chiama il dito.")
for r, (col, l) in enumerate(((PRATO, "giorno"), (NOTTE, "notte"))):
    for i, (st, t, nome) in enumerate((("riposo", "Conosciamoci", "a riposo"), ("premuto", "Conosciamoci", "premuto"), ("spento", "Avanti", "spento"))):
        h += box(30 + i * 400, y + 80 + r * 160, 385, 146, col, svg(t, st, x=20, y=20, luce=l) + scr(14, 121, nome if not r else nome + ", notte", 14, 700, "#141414"))
    h += box(1230, y + 80 + r * 160, 380, 146, col, svg("Avanti", "spento" if not r else "riposo", 327, 76, 26, 26, luce=l) + scr(14, 121, "iPhone SE", 14, 700, "#141414"))
# 2. entrata
y = 430
h += titolo(y, 2, "Entra dal prato, 0,6 s", "Prima l'erba, poi sale da sotto il prato, si allunga un filo e si posa. Con «Riduci movimento» appare in dissolvenza e basta.")
h += box(30, y + 80, 1580, 130, PRATO, "".join(svg("Conosciamoci", W=345 * .86, H=96 * .86, x=14 + i * 314, y=24, corpo=19, erba_s=.86, **k) + scr(20 + i * 314, 107, t, 14, 700, "#141414") for i, (t, k) in enumerate((
    ("0,10 s", dict(giu=1)), ("0,16 s", dict(giu=.5, p=-.2)), ("0,22 s", dict(giu=.15, p=-.2)), ("0,30 s", dict(p=-.2)), ("0,60 s", dict())))))
# 3. scritte
y = 670
h += titolo(y, 3, "Scritte lunghe", "Il riquadro azzurro è il campo di testo: tutto nella scaglia centrale. Una riga che si stringe, poi due. Traduzioni di prova, non definitive.")
LU = (("Partiamo da 10.000", 22, 21.6, None), ("Kennenlernen, los geht's", 18.3, 17.3, None), ("On commence à 10 000", 19, 18, None), ("Vamos começar com 10.000", 17, 15, ["Vamos começar", "com 10.000"]))
for i, (t, q, qs, rr) in enumerate(LU):
    h += box(30 + i * 400, y + 80, 385, 240, PRATO, svg(t, x=20, y=16, corpo=q, righe=rr, campo=True) + svg(t, W=327, H=76, x=29, y=134, corpo=qs, campo=True) + scr(14, 216, "sopra iPhone, sotto SE", 13, 700, "#141414"))
# 4. schermate
y = 1020
h += titolo(y, 4, "Il posto: niente si sposta", "Stessa altezza ovunque; nella 6 sta 32 punti più su, per «No, grazie». Schede e comandi ci stanno anche su SE, nella 2, nella 5 e nella 6.")
for i, n in enumerate(("2-spento", "5", "6", "4-notte")):
    h += '<img src="file://%sfermi/iphone-%s.png" style="position:absolute;left:%gpx;top:%gpx;width:300px;border-radius:26px">' % (T, n, 30 + i * 427, y + 84)
for i, n in enumerate(("2-spento", "5", "6", "4-notte")):
    h += '<img src="file://%sfermi/se-%s.png" style="position:absolute;left:%gpx;top:%gpx;width:300px;border-radius:14px">' % (T, n, 30 + i * 427, y + 84 + 668)
# 5. home e feste
y = 2340
h += titolo(y, 5, "Home e feste", "Nelle feste sotto c'è il prato: guscio intero, stesso posto. Nella scheda della Home una versione bassa, senza erba: dentro la carta il prato non c'è.")
SK = 304 / 402


def telefono(x, img, w, a, dentro, k):
    return ('<div style="position:absolute;left:%gpx;top:%gpx;width:%gpx;height:%gpx;overflow:hidden;border-radius:24px"><div style="position:absolute;transform-origin:0 0;transform:scale(%g);width:%gpx;height:%gpx">'
            '<img src="file://%s" style="position:absolute;width:%gpx">%s</div></div>') % (x, y + 84, w * k, a * k, k, w, a, img, w, dentro)


def copri(x, yy, w, a, col):
    return '<div style="position:absolute;left:%gpx;top:%gpx;width:%gpx;height:%gpx;background:%s"></div>' % (x, yy, w, a, col)


def casa(notte):
    if notte:
        w, a, img, cy = 402, 874, A + "app/h-nodati.png", copri(0, 722, 402, 152, NOTTE) + copri(284, 66, 118, 52, "linear-gradient(#1A2150,#1E2557)")
    else:
        w, a, img, cy = 393, 852, A + "fermi/home-8-senza-dati.png", copri(0, 676, 393, 176, PRATO) + copri(276, 62, 117, 56, "#FFF8EE")
    ca = "#EFE4CF 0%,#E6D9C0 60%,#DCCDB1 100%" if notte else "#FFFEF9 0%,#FFF8EA 60%,#F6ECD8 100%"
    alto = 14 + 40 + 10 + 56 + 14
    top = a - 34 - alto
    d = cy + '<div class="carta" style="left:16px;right:16px;top:%gpx;height:%gpx;border-radius:24px;background:radial-gradient(120%% 90%% at 30%% 20%%,%s)"><div style="position:absolute;left:14px;right:14px;top:11px;text-align:center;font:700 16px/20px NeatTondo">Impostazioni → Privacy e sicurezza → Salute → NEAT</div>%s</div>' % (
        top, alto, ca, svg("Apri Impostazioni", W=w - 64, H=56, x=13.5, y=61.5, forma="bassa", prato=False))
    return telefono(30 if not notte else 349, img, w, a, d + dis(pc.tondo(w - 90, 86 if not notte else 92, 44, pc.bars, notte) + pc.tondo(w - 38, 86 if not notte else 92, 44, pc.slid, notte)), SK if notte else 304 / 393)


h += casa(False) + casa(True)
h += telefono(668, A + "app/festa-obiettivo.png", 402, 874, copri(0, 745, 402, 129, PRATO) + svg("Evviva!", W=354, H=96, x=24, y=874 - 20 - 96), SK)
h += telefono(987, A + "app/festa-usato.png", 402, 874, copri(0, 745, 402, 129, NOTTE) + svg("Grazie, Slo!", W=354, H=96, x=24, y=874 - 20 - 96, luce="notte"), SK)
h += telefono(1306, A + "se/2festa.png", 375, 667, copri(0, 580, 375, 87, PRATO) + svg("Evviva!", W=327, H=76, x=24, y=583), 304 / 375)
# 6. piccoli
y = 3115
h += titolo(y, 6, "I piccoli", "La freccia rossa è un guscio visto dall'alto. I bottoni di carta diventano una scaglia: stesso ingombro e stessa zona di tocco di oggi. Le targhette restano tonde: non si toccano.")
for r, (col, no) in enumerate((("#FFF8EA", False), ("#3E4884", True))):
    o = pc.rosso(56, 46, 1)
    for i, (g, l) in enumerate(((pc.bars, 44), (pc.slid, 44), (pc.chev, 44), (pc.minus, 48), (pc.plus, 48))):
        o += pc.tondo(140 + i * 66, 46, l, g, no)
    o += pc.small(480, 28, 134, "Guarda avanti", True, no, fr=1) + "".join(pc.small(640 + i * 88, 28, w, t, True, no) for i, (t, w) in enumerate((("5.000", 75), ("7.000", 75), ("10.000", 80))))
    o += pc.small(926, 28, 66, "Fine", True, no)
    k = 1.55
    h += box(30, y + 84 + r * 158, 1580, 146, col, '<div style="transform-origin:0 0;transform:scale(%g);position:absolute">%s</div>' % (k, dis(o)))
scatta('<style>%s</style><body style="background:#FFF3DF;width:%dpx;height:3530px;font-family:NeatTondo">%s' % (CSS.replace("overflow:hidden", ""), W, h), T + "D3-guscio.png", W, 3530, 1.5)
