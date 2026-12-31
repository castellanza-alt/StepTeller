"""La fila davanti della Grande Muraglia (T-089), piano `case`, solo cinese semplificato: Slo cammina sopra la Muraglia. Dietro di lei i merli, le torri di guardia, la porta ad arco, i pini.
python davanti_muraglia.py [giorno sera notte] -> t089/muraglia/case-<luce>.png. Niente tetti curvi, lanterne di carta, draghi, alberi in fiore; bandierine senza segni. Nessuna scritta, nessuna persona."""
import os, sys
sys.dont_write_bytecode = True
import numpy as np
import davanti as D, davanti_venezia as VN, muraglia_t077 as Q
from fogli import rendi, scrivi, T
from davanti import TERRA, LARGO, INK, NEVE
from davanti_venezia import arco, dentro, copre
VN.LAMPIONI = []                                                                        # niente lampioni di citta': qui la luce viene dalle torri e dai bracieri
P_M, P_O, P_L, P_R, BUIO = "#d3bd98", "#a9936b", "#eee2c8", "#948059", "#33456b"
BASE = ("#c9c3b4", "#a39c8c", "#e4dfd2")                                                # i conci grandi del piede
PASSO, MERLO, SOGLIA = 40.0, 27.0, 556.0


def mattoni(f, forma, x0, x1, y0, y1, h=7.0, l=17.0, n=.10, regola=""):
    """I filari dentro `forma`: righe sottili, giunti sfalsati, qualche mattone piu' chiaro o piu' scuro."""
    k = "mm%d" % len(f.g); f.g.append('<clipPath id="%s"><path d="%s"%s/></clipPath><g clip-path="url(#%s)">' % (k, forma, regola, k)); r = f.r; righe = int((y1 - y0) / h) + 1
    for i in range(righe):
        for x in np.arange(x0 - l + (i % 2) * l / 2, x1, l):
            q = r.random()
            if q < n: f.p("M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x, y0 + i * h, l, h, -l), (P_O, P_L)[q < n * .45], 0, opacity=.55)
    f.p("".join("M%.2f %.2fH%.2f" % (x0, y0 + i * h, x1) for i in range(righe)), w=.6, col=P_R, opacity=.75)
    f.p("".join("M%.2f %.2fv%.2f" % (x, y0 + i * h, h) for i in range(righe) for x in np.arange(x0 - l + (i % 2) * l / 2, x1, l) if r.random() < .72), w=.6, col=P_R, opacity=.75); f.g.append("</g>")


def piede(f, x0, x1, alto=16.0):
    """I blocchi di granito su cui poggia tutto."""
    f.r_(x0, TERRA - alto, x1 - x0, alto + 2, BASE[0], 1.3); x = x0 + f.r.uniform(8, 20)
    while x < x1 - 6: f.p("M%.2f %.2fv%.2f" % (x, TERRA - alto + 1, alto), w=.8, col=BASE[1]); x += f.r.uniform(22, 34)
    f.p("M%.2f %.2fH%.2f" % (x0 + 1.5, TERRA - alto + 2, x1 - 1.5), w=1.6, col=BASE[2])


def feritoia(f, x, y, w=6.0, h=9.0):
    f.r_(x - w / 2, y - h * .8, w, h * .8, BUIO, .9)


def merli(f, x0, x1, su=None):
    """Il parapetto coi merli. `su(x)`: di quanto sale in quel punto, a gradini, uno per merlo."""
    su = su or (lambda x: 0); n = round((x1 - x0) / PASSO); p = (x1 - x0) / n; m = p * MERLO / PASSO; g = (p - m) / 2; y = [SOGLIA - su(x0 + (i + .5) * p) for i in range(n)]; H = 25.0
    s = "M%.2f %.2f" % (x0, TERRA + 2)
    for i in range(n): a = x0 + i * p; s += "L%.2f %.2fL%.2f %.2fV%.2fH%.2fV%.2fH%.2f" % (a, y[i], a + g, y[i], y[i] - H, a + g + m, y[i], a + p)
    s += "V%.2fZ" % (TERRA + 2); f.p(s, P_M, 0); mattoni(f, s, x0, x1, min(y) - H, TERRA)
    for i in range(n):                                                                  # il fianco in ombra di ogni merlo e, sotto, il cordolo
        a = x0 + i * p; f.p("M%.2f %.2fv%.2fh-4.5v%.2fZ" % (a + g + m, y[i] - H, H, -H), P_R, 0, opacity=.50); f.p("M%.2f %.2fh%.2fv5h%.2fZ" % (a, y[i], p, -p), P_R, 0, opacity=.28)
    f.p(s, "none", 1.5)
    for i in range(n):
        a = x0 + i * p; f.r_(a - .3, y[i] + 11, p + .6, 4.6, P_L, 1.0); feritoia(f, a + p / 2, y[i] - 6.5); f.r_(a + g - 2, y[i] - H - 3, m + 4, 5, P_L, 1.2); f.neve(a + g - 3, a + g + m + 3, y[i] - H - 2.4, 6.0, .5, 8)
        b = a + g + m; c = b + 2 * g if i < n - 1 else x1
        if i < n - 1 and abs(y[i] - y[i + 1]) < .1: f.neve(b + .4, c - .4, y[i] + .8, 4.0, .4, 6)
    piede(f, x0, x1, 13)


def finestra(f, x, y, w, h, accesa=True):
    """Una finestra ad arco della torre: ghiera di conci, davanzale con la neve."""
    f.p(arco(x, y + 1, w + 8, h + 5, False), P_L, 1.2); r = (w + 1) / 2; cy = y - h + r
    for a in np.linspace(.35, np.pi - .35, 6): f.p("M%.2f %.2fL%.2f %.2f" % (x - r * np.cos(a), cy - r * np.sin(a), x - (r + 3.6) * np.cos(a), cy - (r + 3.6) * np.sin(a)), w=.7, col=P_R)
    q = arco(x, y, w, h, False); f.p(q, BUIO, 1.1); f.p("M%.2f %.2fV%.2fL%.2f %.2fV%.2fZ" % (x - w / 2 + .8, y, y - h + r, x - w / 2 + w * .26, y - h + r * .5, y), "#22304f", 0, opacity=.8); f.luce(q) if accesa else 0
    i = len(f.g); f.r_(x - w / 2 - 6, y, w + 12, 4.4, P_L, 1.1); f.neve(x - w / 2 - 6, x + w / 2 + 6, y + .4, 4, .4, 6); copre(f, i)


def bandiera(f, x, y, h=44.0, tinte=("#e23b3b", "#ffc62b"), verso=1, k=1.0):
    """Una bandierina a punta, senza segni, col bordo a denti."""
    f.p("M%.2f %.2fv%.2f" % (x, y, -h), w=3.0); f.p("M%.2f %.2fv%.2f" % (x, y, -h + .6), w=1.3, col="#a8683c"); f.tondo(x, y - h - 1.6, 2.4, "#ffc62b", .9); X = lambda a: x + verso * a * k; Y = lambda b: y - h + 3 + b * k
    n = 6; su, giu = [], []
    for i in range(n):                                                                  # le fiamme di stoffa lungo i due lati
        q, z = i / n, (i + 1) / n; onda = lambda v: 2.4 * np.sin(v * 5.2); su += [(1 + 42 * q, 11 * q + onda(q)), (1 + 42 * (q + .13), 11 * q - 2.2 + onda(q)), (1 + 42 * z, 11 * z + onda(z))]; giu += [(1 + 42 * q, 24 - 11 * q + onda(q)), (1 + 42 * (q + .13), 26.2 - 11 * q + onda(q)), (1 + 42 * z, 24 - 11 * z + onda(z))]
    PTS = lambda e: "M" + "L".join("%.2f %.2f" % (X(u), Y(v)) for u, v in e) + "Z"; f.p(PTS(su + giu[::-1]), tinte[1], 1.2); f.p(PTS([(1 + 34 * q, 3 + 9.4 * q + 2.4 * np.sin(q * 5.2)) for q in np.linspace(0, 1, 9)] + [(1 + 34 * q, 21 - 8.6 * q + 2.4 * np.sin(q * 5.2)) for q in np.linspace(1, 0, 9)]), tinte[0], .7)


def torre(f, x, w, top, finestre=3, porta=True, bandiere=((.5, 0),), niente=()):
    """Una torre di guardia: muri un po' a scarpa, piede di granito, finestre ad arco, cornicione, merli con la neve. Tetto piatto."""
    b, t = x + w, top + 26.0; s = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 5, TERRA + 2, x + 3, t, b - 3, b + 5, TERRA + 2)
    for u, k in bandiere: bandiera(f, x + w * u, top + 10, 52, k)
    f.p(s, P_M, 0); mattoni(f, s, x - 5, b + 5, t, TERRA, 7.4, 18.0, .12); f.p("M%.2f %.2fH%.2fL%.2f %.2fH%.2fZ" % (b - 3 - w * .16, t, b - 3, b + 5, TERRA + 2, b + 5 - w * .16), P_R, 0, opacity=.42); f.p("M%.2f %.2fH%.2fL%.2f %.2fH%.2fZ" % (x + 3, t, x + 3 + w * .07, x - 5 + w * .07, TERRA + 2, x - 5), "#fff6df", 0, opacity=.45); f.p("M%.2f %.2fH%.2fv9H%.2fZ" % (x + 3, t, b - 3, x + 3), P_R, 0, opacity=.40); f.p(s, "none", 1.6)
    zc = TERRA - 26 - (TERRA - 26 - t) * .42; q = lambda y: (x - 5 + 8 * (TERRA - y) / (TERRA - t), b + 5 - 8 * (TERRA - y) / (TERRA - t))
    for y, h in ((zc + 5, 5.4), (t + 13, 3.6)): u, v = q(y); f.r_(u - 2.5, y, v - u + 5, h, P_L, 1.2); f.p("M%.2f %.2fH%.2f" % (u + 2, y + h + 1.6, v - 2), w=2.4, col=P_R, opacity=.4); f.neve(u - 1.5, v + 1.5, y + .6, 3.2, .3, 12) if h > 4 else None
    piede(f, x - 6, b + 6, 26); f.p("M%.2f %.2fH%.2f" % (x - 5, TERRA - 13, b + 5), w=.8, col=BASE[1]); passo = w * .88 / finestre
    for j in range(finestre): finestra(f, x + w * .06 + passo * (j + .5), zc - 3, min(26, passo * .50), min((zc - t) * .66, 50), j not in niente)
    for u in (x + w * .20, b - w * .20): f.r_(u - 5, zc + 34, 10, 12, P_L, 1.0); f.r_(u - 3, zc + 36, 6, 8, BUIO, .8)
    if porta:                                                                           # la porta ad arco, col portone di legno
        u = x + w / 2; W, H = 36.0, 60.0; f.p(arco(u, TERRA + 1, W + 13, H + 7, False), BASE[2], 1.4); r = W / 2; cy = TERRA + 1 - H + r
        for a in np.linspace(.2, np.pi - .2, 8): f.p("M%.2f %.2fL%.2f %.2f" % (u - (r + 1) * np.cos(a), cy - (r + 1) * np.sin(a), u - (r + 6.4) * np.cos(a), cy - (r + 6.4) * np.sin(a)), w=.8, col=BASE[1])
        for y in (TERRA - 10, TERRA - 21, TERRA - 32): f.p("M%.2f %.2fh6M%.2f %.2fh6" % (u - W / 2 - 6, y, u + W / 2, y), w=.8, col=BASE[1])
        f.p(arco(u, TERRA + 1, W, H, False), "#a5402f", 1.4); f.p("M%.2f %.2fV%.2f" % (u, TERRA + 1, TERRA + 1 - H), w=1.3)
        for v in (-1, 1): f.p("".join("M%.2f %.2fV%.2f" % (u + v * z, TERRA, TERRA - H + 9 + z * .5) for z in (6, 11.4)), w=.8, col="#74271d"); [f.tondo(u + v * z, y, 1.35, "#ffc62b", .6) for z in (3.4, 8.8, 13.8) for y in (TERRA - 11, TERRA - 23, TERRA - 35)]
        f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (u - W / 2 + 1, cy + 2, r - 1, r - 1, u + W / 2 - 1, cy + 2), w=2.6, col="#3a1612", opacity=.45)
    n = max(4, round((w + 12) / 27)); a0, p = x - 5, (w + 10) / (n - .42); m = p * .58  # cornicione e merli
    for k in range(n): a = a0 + k * p; q = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (a, t - 4, m, -20, -m); f.p(q, P_M, 0); mattoni(f, q, a, a + m, t - 24, t - 4, 6.6, 12, .12); f.p("M%.2f %.2fh-3.6v20h3.6Z" % (a + m, t - 24), P_R, 0, opacity=.5); f.p(q, "none", 1.4); f.p("M%.2f %.2fh4.4v6h-4.4Z" % (a + m / 2 - 2.2, t - 15), BUIO, .8); f.r_(a - 1.4, t - 26, m + 2.8, 4, P_L, 1.1); f.neve(a - 2.4, a + m + 2.4, t - 25.4, 6, .5, 6)
    f.r_(x - 7, t - 5, w + 14, 6, P_L, 1.3); z = np.arange(x - 3, b, 9.0); [f.r_(v, t + 1, 4.6, 4.2, P_O, .8) for v in z]
    for k in range(n - 1): a = a0 + k * p + m; f.neve(a + .6, a + p - m - .6, t - 4.2, 3.6, .4, 5)


def porta_grande(f, x0, x1, top=448.0, cx=None, W=92.0, H=104.0):
    """La porta: un arco vero, attraverso cui si vede la valle."""
    cx = cx or (x0 + x1) / 2; r = W / 2; t = top + 26; cy = TERRA + 2 - H + r; buco = "M%.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fZ" % (cx - r, TERRA + 2, cy, r, r, cx + r, cy, TERRA + 2); s = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x0 - 6, TERRA + 2, x0 + 2, t, x1 - 2, x1 + 6, TERRA + 2)
    for u, c in ((.12, ("#ffc62b", "#e23b3b")), (.42, ("#e23b3b", "#ffc62b")), (.72, ("#ffc62b", "#e23b3b"))): bandiera(f, x0 + (x1 - x0) * u, top + 10, 52, c)
    f.p(s + buco, P_M, 0, fill_rule="evenodd"); mattoni(f, s + buco, x0 - 6, x1 + 6, t, TERRA + 2, 7.4, 18.0, .12, ' clip-rule="evenodd"'); f.p("M%.2f %.2fH%.2fL%.2f %.2fh-18Z" % (x1 - 20, t, x1 - 2, x1 + 6, TERRA + 2), P_R, 0, opacity=.42); f.p("M%.2f %.2fH%.2fv9H%.2fZ" % (x0 + 2, t, x1 - 2, x0 + 2), P_R, 0, opacity=.40); f.p(s + buco, "none", 1.6, fill_rule="evenodd")
    G = "M%.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fH%.2fV%.2fA%.2f %.2f 0 0 0 %.2f %.2fV%.2fZ" % (cx - r - 14, TERRA + 2, cy, r + 14, r + 14, cx + r + 14, cy, TERRA + 2, cx + r, cy, r, r, cx - r, cy, TERRA + 2); f.p(G, BASE[2], 1.5)
    for a in np.linspace(0, np.pi, 15): f.p("M%.2f %.2fL%.2f %.2f" % (cx - (r + 1) * np.cos(a), cy - (r + 1) * np.sin(a), cx - (r + 13) * np.cos(a), cy - (r + 13) * np.sin(a)), w=.9, col=BASE[1])
    for y in np.arange(cy + 13, TERRA, 13): f.p("M%.2f %.2fh-12M%.2f %.2fh12" % (cx - r - 1, y, cx + r + 1, y), w=.9, col=BASE[1])
    k = "pg%d" % len(f.g); f.g.append('<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)">' % (k, buco, k)); d, e = 11.0, 5.0; f.p("M%.2f %.2fh%.2fv%.2fh%.2fZM%.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fZ" % (cx - r - 20, cy - r - 20, 2 * r + 60, H + 60, -2 * r - 60, cx - r + d, TERRA + 12, cy + e, r, r, cx + r + d, cy + e, TERRA + 12), "#8a7752", 1.2, fill_rule="evenodd"); f.g.append("</g>"); f.p(buco, "none", 1.5)   # lo spessore del muro
    n = max(5, round((x1 - x0 + 12) / 27)); a0, p = x0 - 6, (x1 - x0 + 12) / (n - .42); m = p * .58
    for k in range(n): a = a0 + k * p; q = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (a, t - 4, m, -21, -m); f.p(q, P_M, 0); mattoni(f, q, a, a + m, t - 25, t - 4, 6.8, 13, .12); f.p("M%.2f %.2fh-3.8v21h3.8Z" % (a + m, t - 25), P_R, 0, opacity=.5); f.p(q, "none", 1.4); f.p("M%.2f %.2fh4.6v6.4h-4.6Z" % (a + m / 2 - 2.3, t - 15.6), BUIO, .8); f.r_(a - 1.5, t - 27, m + 3, 4, P_L, 1.1); f.neve(a - 2.5, a + m + 2.5, t - 26.4, 6, .5, 6)
    f.r_(x0 - 8, t - 5, x1 - x0 + 16, 6, P_L, 1.3); [f.r_(v, t + 1, 4.8, 4.4, P_O, .8) for v in np.arange(x0 - 4, x1 + 2, 9.6)]
    for k in range(n - 1): a = a0 + k * p + m; f.neve(a + .6, a + p - m - .6, t - 4.2, 3.8, .4, 5)
    for u in (cx - r - 32, cx + r + 32):
        if x0 + 14 < u < x1 - 14: finestra(f, u, TERRA - 56, 15, 26)
    piede(f, x0 - 7, cx - r - 13.4, 24); piede(f, cx + r + 13.4, x1 + 7, 24)


def braciere(f, x, y=TERRA + 2, k=1.0):
    """Un cesto di ferro col fuoco, su tre gambe."""
    f.p("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2fM%.2f %.2fV%.2f" % (x - 9 * k, y, x - 4 * k, y - 26 * k, x + 9 * k, y, x + 4 * k, y - 26 * k, x, y - 1, y - 26 * k), w=3.0); f.p("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (x - 6.6 * k, y - 11 * k, x + 6.6 * k, y - 11 * k, x - 6.6 * k, y - 11 * k, x + 6.6 * k, y - 11 * k), w=1.6)
    Y = y - 38 * k; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x - 9 * k, Y, x - 13 * k, Y - 11 * k, x - 6 * k, Y - 13 * k, x - 6 * k, Y - 21 * k, x - 1 * k, Y - 19 * k, x - 1 * k, Y - 25 * k, x + 1 * k, Y - 31 * k, x + 7 * k, Y - 24 * k, x + 5 * k, Y - 19 * k, x + 8 * k, Y - 15 * k, x + 12 * k, Y - 10 * k, x + 11 * k, Y - 4 * k, x + 9 * k, Y); f.p(s, "#f2762e", 1.3)
    z = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x - 5 * k, Y, x - 7 * k, Y - 9 * k, x - 1 * k, Y - 10 * k, x + 1 * k, Y - 19 * k, x + 4 * k, Y - 11 * k, x + 8 * k, Y - 8 * k, x + 5 * k, Y); f.p(z, "#ffd75e", 0); f.luce(z)
    i = len(f.g); f.p("M%.2f %.2fH%.2fL%.2f %.2fH%.2fZ" % (x - 13 * k, Y - 1, x + 13 * k, x + 7 * k, y - 25 * k, x - 7 * k), "#33425a", 1.3); f.p("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (x - 5 * k, Y, x - 3 * k, y - 26 * k, x + 5 * k, Y, x + 3 * k, y - 26 * k), w=1.0, col="#6a7c99"); f.r_(x - 14 * k, Y - 2.4, 28 * k, 3.4, "#4b5c78", 1.1); copre(f, i)


def nicchia(f, x, y):
    """Il lume a olio nel muro: sta dove l'app mette il bagliore (1662,7 · 535,3)."""
    f.p(arco(x, y + 14, 25, 35, False), P_L, 1.3); s = arco(x, y + 12, 17, 28, False); f.p(s, "#5a4a3a", 1.2); f.luce(s); i = len(f.g); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x, y - 10, x + 6, y - 2, x + 3.4, y + 3, x, y + 3.4), "#ff9a3c", 0); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x, y - 10, x + 5, y - 2, x + 3.4, y + 3, x, y + 3.4, x - 3.4, y + 3, x - 5, y - 2, x, y - 10), "#ffb347", .9)
    f.p("M%.2f %.2fh15c-1 5 -4 7 -7.5 7s-6.5 -2 -7.5 -7Z" % (x - 7.5, y + 4), "#a8683c", 1.1); f.r_(x - 14, y + 13, 28, 4.6, P_L, 1.1); f.neve(x - 14, x + 14, y + 13.4, 3.4, .4, 6); copre(f, i)


def gradini(*tratti):
    """Il parapetto sale a gradini verso le torri: (inizio, fine, da, a)."""
    def su(x):
        for a, b, p, q in tratti:
            if a <= x < b: return p + (q - p) * (x - a) / (b - a)
        return 0
    return lambda x: round(su(x) / 8) * 8


def disegno():
    f = D.Foglio(29); pino = lambda x, h, y=TERRA - 26: dentro(f, x, y, h / 62, lambda v: Q.pino(v, 0, 0, 62)); R, V_, G = ("#e23b3b", "#ffc62b"), ("#19a898", "#fff3ec"), ("#ffc62b", "#e23b3b")
    for x, h in ((18, 122), (66, 94), (212, 112), (524, 98), (566, 128), (1010, 110), (1056, 142), (1104, 104), (1496, 104), (1546, 136), (1590, 96), (1778, 124), (1818, 98), (2098, 120), (2146, 96)): pino(x, h)
    merli(f, -10, 270, gradini((-10, 60, 24, 0), (100, 270, 0, 56))); merli(f, 494, 694, gradini((494, 580, 40, 0), (600, 694, 0, 40))); merli(f, 896, 1236, gradini((896, 1010, 64, 8), (1130, 1236, 0, 40))); merli(f, 1448, 1604, gradini((1448, 1500, 32, 8), (1500, 1604, 8, 48))); merli(f, 1724, 1844, gradini((1724, 1844, 40, 16))); merli(f, 2046, 2216, gradini((2046, 2216, 56, 0)))
    f.p("M1290 604C1300 572 1322 566 1344 572S1392 560 1412 604Z", "#ffffff", 0); f.p("M1300 580C1318 568 1330 568 1346 573S1384 566 1404 582", w=1.3, col="#9dbfe2"); pino(1330, 74, 580); pino(1384, 62, 582); pino(1362, 46, 588); dentro(f, 1334, 603, .8, lambda v: Q.roccia(v, 0, 0, 34, 20))      # dentro l'arco
    torre(f, 276, 212, 392, 3, True, ((.80, R),), (1,)); torre(f, 700, 190, 404, 3, True, ((.22, G),), (2,)); porta_grande(f, 1242, 1442, 440, 1350); bastione(f, 1606, 1720, 462); torre(f, 1850, 190, 396, 3, True, ((.76, R),), (0,)); nicchia(f, 1662.7, 535.3)
    for x in (506, 1476, 2092): braciere(f, x, k=.86)
    dentro(f, 566, TERRA + 2, 1.7, lambda v: Q.capra(v, 0, 0, 1.0, 1)); dentro(f, 624, TERRA + 2, 1.05, lambda v: Q.capra(v, 0, 0, 1.0, -1, True))
    e = len(f.g); dentro(f, 662, 440, 1.15, lambda v: Q.aquilone(v, 0, 0, 1.0)); e = f.g[e:] + [g for g in f.g[:e] if any(c in g for c in ('fill="#e23b3b"', 'fill="#19a898"', 'fill="#ffc62b"', 'fill="#f2762e"')) and "ellipse" not in g]
    u = "".join; return u(f.g), u(f.l), u(f.c), "", u(e)


def bastione(f, x0, x1, top):
    """La torre bassa dei segnali: niente finestre, solo il lume nella nicchia; in cima la catasta pronta e la bandierina."""
    t = top + 26; s = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x0 - 6, TERRA + 2, x0 + 2, t, x1 - 2, x1 + 6, TERRA + 2); bandiera(f, x1 - 20, top + 12, 52)
    x = x0 + 40
    for u, v in ((-14, 0), (-5, 0), (4, 0), (13, 0), (-9.5, -8), (-.5, -8), (8.5, -8), (-5, -16), (4, -16)): f.tondo(x + u, top + 6 + v, 4.6, "#c98a58", 1.0); f.tondo(x + u, top + 6 + v, 2.2, "#e9bd8c", .6, "#8a5a3a")
    f.neve(x - 11, x + 10, top - 13, 5, .5, 7)
    f.p(s, P_M, 0); mattoni(f, s, x0 - 6, x1 + 6, t, TERRA, 7.4, 18, .12); f.p("M%.2f %.2fH%.2fL%.2f %.2fh-17Z" % (x1 - 19, t, x1 - 2, x1 + 6, TERRA + 2), P_R, 0, opacity=.42); f.p("M%.2f %.2fH%.2fv9H%.2fZ" % (x0 + 2, t, x1 - 2, x0 + 2), P_R, 0, opacity=.40); f.p(s, "none", 1.6); piede(f, x0 - 7, x1 + 7, 26)
    n = 5; a0, p = x0 - 5, (x1 - x0 + 10) / (n - .42); m = p * .58
    for k in range(n): a = a0 + k * p; q = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (a, t - 4, m, -18, -m); f.p(q, P_M, 0); mattoni(f, q, a, a + m, t - 22, t - 4, 6, 12, .12); f.p("M%.2f %.2fh-3.6v18h3.6Z" % (a + m, t - 22), P_R, 0, opacity=.5); f.p(q, "none", 1.4); f.r_(a - 1.4, t - 24, m + 2.8, 4, P_L, 1.1); f.neve(a - 2.4, a + m + 2.4, t - 23.4, 5.6, .5, 6)
    f.r_(x0 - 7, t - 5, x1 - x0 + 14, 6, P_L, 1.3); [f.r_(v, t + 1, 4.6, 4.2, P_O, .8) for v in np.arange(x0 - 3, x1, 9.0)]


if __name__ == "__main__":
    os.makedirs(T + "muraglia", exist_ok=True); g, l, c, l2, e = disegno(); L, LL, co, L2, FE = [rendi(x, "mur-davanti%d" % i, LARGO) for i, x in enumerate((g, l, c, l2, e))]; LL = LL * (1 - co[..., 3:])
    for q in sys.argv[1:] or ["giorno"]: scrivi(VN.fila(q, L, LL, FE), "case-" + q, T + "muraglia/"); print(q, flush=True)
