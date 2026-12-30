"""La fila davanti di Venezia (T-089), piano `case`: palazzi sull'acqua con le finestre a punta, il ponte di pietra, il campiello con le maschere; davanti gondole e pali.
python davanti_venezia.py [giorno sera notte] -> t089/venezia/case-<luce>.png. Tutto inventato e tutto a forme: nessuna scritta, nessuna croce, nessuna persona. Misure come in davanti.py."""
import os, sys
sys.dont_write_bytecode = True
import numpy as np
import davanti as D, venezia_t077 as V
from fogli import rendi, scrivi, accendi, T
from davanti import C, M, S, TERRA, LARGO, INK
A, RIVA = 574.0, 597.0                                                                  # l'acqua ai piedi dei palazzi; il bordo di pietra della riva, dove cammina Slo
PIETRA, PIETRA_S, VETRO, VETRO_C, LEGNO = "#fbf4e4", "#d3cbbd", "#2a466d", "#6f9ac6", "#6b4330"
MURI = dict(mattone=("#cf6d55", "#a94f3e", "#e58a70"), ocra=("#efc070", "#cf9446", "#f8d798"), rosa=("#eeb0a4", "#cf8a80", "#f8cec4"), crema=("#f4e2c0", "#d8c096", "#fdf2da"), salmone=("#f0a27f", "#cc7857", "#f9c0a2"), vinaccia=("#bb5a5c", "#933f47", "#d67c7a"), cotto=("#e08a5c", "#b8653c", "#f0ab84"))
LAMPIONI = [(478, .19), (752, .19), (1834, .19), (2050, .19)]


def dentro(f, x, y, k, disegna, giro=1):
    """Un disegno di T-077 (`V`) a un'altra misura, coi suoi tratti in proporzione."""
    v = V.Foglio(int(abs(x) * 7) % 97 + 1); disegna(v); t = '<g transform="translate(%.2f %.2f) scale(%.3f %.3f)">%%s</g>' % (x, y, k * giro, k); f.g.append(t % "".join(v.g).replace('id="p', 'id="q%dp' % (int(x) + 900)).replace("url(#p", "url(#q%dp" % (int(x) + 900))); f.l.append(t % "".join(v.l)) if v.l else 0


def arco(x, y, w, h, punta=True): return V.arco(x, y, w, h, punta)


def acqua(f, x0, x1, sfuma=False, muri=()):
    """La striscia d'acqua fra i palazzi e la riva. `sfuma`: in alto si perde in quella del piano dietro."""
    i = "a%d" % int(x0 + 500); f.g.append('<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f97ab" stop-opacity="%d"/><stop offset=".5" stop-color="#23809b"/><stop offset="1" stop-color="#17607f"/></linearGradient></defs>' % (i, 0 if sfuma else 1)); f.p("M%.2f %.2fH%.2fV%.2fH%.2fZ" % (x0, A - (6 if sfuma else 0), x1, RIVA + 4, x0), "url(#%s)" % i)
    for a, w, c in muri:                                                                # i muri che tremano nell'acqua
        for k in range(5): y = A + 3 + k * 3.8; z = w * (.95 - .09 * k); m = a + w / 2 + f.r.uniform(-3, 3); f.p("M%.2f %.2fq%.2f %.2f %.2f 0t%.2f 0t%.2f 0t%.2f 0" % (m - z / 2, y, z / 8, f.r.choice([-1.6, 1.6]), z / 4, z / 4, z / 4, z / 4), w=2.4 - .2 * k, col=c, opacity=.55 - .08 * k)
    for _ in range(int((x1 - x0) / 9)): y = f.r.uniform(A + (8 if sfuma else 2), RIVA - 1); w = f.r.uniform(9, 22); f.p("M%.2f %.2fq%.2f %.2f %.2f 0t%.2f 0" % (f.r.uniform(x0, x1 - w), y, w / 4, -1.7, w / 2, w / 2), w=1.2, col="#d3f4fa" if f.r.random() < .6 else "#0f4d69", opacity=.75)


def bordo(f, x0, x1):
    """Il ciglio di pietra d'Istria della riva, con la neve."""
    f.r_(x0, RIVA, x1 - x0, TERRA - RIVA + 4, PIETRA, 1.2); f.p("M%.2f %.2fH%.2f" % (x0, RIVA + 5.4, x1), w=1.0, col="#b3a890")
    for x in np.arange(x0 + 31, x1, 46.0): f.p("M%.2f %.2fv6" % (x, RIVA), w=.8, col="#9a8f78")
    f.neve(x0 - 4, x1 + 4, RIVA + .8, 3.4, .5, 16)


def copre(f, i):
    """Quello che e' disegnato da `i` in poi sta davanti ai vetri: di sera la luce non ci passa sopra."""
    f.c += f.g[i:]


def finestra(f, x, y, w, h, punta=True, accesa=None, scuri=None, fiori=False):
    """Alta e stretta, con la cornice di pietra bianca; di giorno il vetro a piombo, di sera la luce."""
    if scuri:
        for v in (-1, 1):
            a = x + v * (w / 2 + 3.4) - (w * .5 if v < 0 else 0); H = h * .80; f.r_(a, y - H, w * .5, H, scuri[0], 1.0)
            for q in np.arange(y - H + 3.4, y - 2, 3.4): f.p("M%.2f %.2fh%.2f" % (a + 1.4, q, w * .5 - 2.8), w=.8, col=scuri[1])
    f.p(arco(x, y + 1.4, w + 6.4, h + 5.2, punta), PIETRA, 1.2); f.p(arco(x, y, w + 1.6, h + 1.2, punta), PIETRA_S, 0); g = arco(x, y, w, h, punta); f.p(g, VETRO, .9); s = y - h + w * .95; f.g.append('<clipPath id="f%d%d"><path d="%s"/></clipPath><g clip-path="url(#f%d%d)">' % (int(x * 10) + 9000, int(y), g, int(x * 10) + 9000, int(y)))
    f.p("M%.2f %.2fL%.2f %.2f" % (x - w * .9, y - h * .25, x + w * .5, y - h * .95), w=w * .24, col=VETRO_C, opacity=.55); i = len(f.g); f.p("M%.2f %.2fV%.2f" % (x, y, y - h + w * .3), w=1.1, col="#e9dcc4")
    for q in np.arange(y - (h - w * .8) / 3, y - h + w * .5, -(h - w * .8) / 3): f.p("M%.2f %.2fh%.2f" % (x - w / 2, q, w), w=1.0, col="#e9dcc4")
    copre(f, i); f.g.append("</g>"); i = len(f.g); f.r_(x - w / 2 - 4.6, y + .8, w + 9.2, 3.0, PIETRA, 1.0); f.neve(x - w / 2 - 4.8, x + w / 2 + 4.8, y + 1.0, 2.2, .4, 6)
    if accesa if accesa is not None else f.r.random() < .55: f.luce(g)
    if fiori:
        f.r_(x - w / 2 - 3, y - 4, w + 6, 6, "#a8613c", 1.0)
        for k in range(5): u = x - w / 2 + k * w / 4; f.tondo(u, y - 5.6, 3.4, "#3f8a4d", .7); f.tondo(u + .6, y - 7.6, 2.3, ("#e8283c", "#ff8fa9", "#fff3ec")[k % 3], .7)
    copre(f, i)


def balcone(f, x0, x1, y):
    """Il balcone di pietra a colonnine, su mensole."""
    f.r_(x0, y - 15, x1 - x0, 2.8, PIETRA, 1.1); f.r_(x0 + 1.5, y - 12.2, x1 - x0 - 3, 11, "#8d93a6", 0); n = max(4, int((x1 - x0) / 6.6)); p = (x1 - x0 - 3) / n
    for k in range(n): q = x0 + 1.5 + p * (k + .5); f.p("M%.2f %.2fc-2.6 2.4 -2.6 5 -.9 6.6v3.6h2.4v-3.6c1.7 -1.6 1.7 -4.2 -.9 -6.6Z" % (q, y - 12), PIETRA, .8)
    f.r_(x0 - 1.5, y - 1.8, x1 - x0 + 3, 3.6, PIETRA, 1.1)
    for q in np.linspace(x0 + 6, x1 - 6, max(2, int((x1 - x0) / 34) + 1)): f.p("M%.2f %.2fh7l-1.4 6.4h-4.2Z" % (q - 3.5, y + 1.8), PIETRA_S, 1.0)
    f.neve(x0 - 1.4, x1 + 1.4, y - 14.8, 3.6, .5, 8)


def polifora(f, mx, y, n, p, h, accese=(1, 3)):
    """La fila di archi a punta fra colonnine, coi quadrilobi sopra: il segno di Venezia."""
    x0, x1 = mx - n * p / 2, mx + n * p / 2; f.r_(x0 - 4, y - h - 9, x1 - x0 + 8, h + 10, PIETRA, 1.2)
    for k in range(n):
        x = x0 + p * (k + .5); g = arco(x, y, p - 4.6, h - 3); f.p(g, VETRO, 1.0); f.p("M%.2f %.2fl%.2f %.2f" % (x - p * .24, y - h * .18, p * .30, -h * .30), w=1.6, col=VETRO_C, opacity=.7); i = len(f.g); f.p("M%.2f %.2fV%.2fM%.2f %.2fh%.2f" % (x, y, y - h + 9, x - p / 2 + 2.6, y - h * .36, p - 5.2), w=1.0, col="#e9dcc4"); copre(f, i); f.luce(g) if k in accese or n < 4 else 0
    i = len(f.g)
    for k in range(n + 1):
        x = x0 + p * k; f.r_(x - 1.5, y - h * .58, 3.0, h * .58, "#fffdf6", .8); f.r_(x - 2.6, y - h * .58 - 3, 5.2, 3.2, PIETRA, .8); f.r_(x - 2.4, y - 3, 4.8, 3, PIETRA, .8)
        if 0 < k < n:
            for u, v in ((0, -1.8), (0, 1.8), (-1.8, 0), (1.8, 0)): f.tondo(x + u, y - h - 1.4 + v, 1.7, VETRO, 0)
            f.g.append('<circle cx="%.2f" cy="%.2f" r="4.4" fill="none" stroke="%s" stroke-width=".8"/>' % (x, y - h - 1.4, INK))
    copre(f, i)


def lume(f, x, y, vetro="#ffe2c8"):
    """La lanterna di ferro accanto alle porte."""
    f.p("M%.2f %.2fV%.2f" % (x, y - 14, y - 9), w=2.0); f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 5, y - 6, x - 2.4, y - 10, x + 2.4, x + 5, y - 6), "#33425a", 1.0); g = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 4.2, y - 6, x - 2.8, y + 4, x + 2.8, x + 4.2, y - 6); f.p(g, vetro, 1.0); f.luce(g); f.r_(x - 2.4, y + 4, 4.8, 2, "#33425a", .8)


def porta(f, x, w=30.0, h=48.0, col=("#7a4630", "#58301f")):
    """La porta d'acqua: arco a punta, due battenti di legno, lunetta accesa, gradini nell'acqua."""
    f.p(arco(x, A, w + 12, h + 8), PIETRA, 1.3); f.p(arco(x, A, w + 5, h + 3), PIETRA_S, .8); g = arco(x, A, w, h); f.p(g, col[1], 1.1); y = A - h * .60; f.r_(x - w / 2, y, w, A - y, col[0], 1.0); f.p("M%.2f %.2fV%.2f" % (x, y, A), w=1.2)
    for v in (-1, 1):
        for q in (.10, .56): f.r_(x + v * w * .25 - w * .17, y + 2.4 + q * (A - y), w * .34, (A - y) * .36, col[1], .7)
        f.tondo(x + v * 2.6, y + (A - y) * .5, 1.2, "#ffc62b", .6)
    t = y - h * .5; l = "M%.2f %.2fV%.2fQ%.2f %.2f %.2f %.2fQ%.2f %.2f %.2f %.2fV%.2fZ" % (x - w * .40, y - 2, y - h * .14, x - w * .30, y - h * .24, x, y - h * .33, x + w * .30, y - h * .24, x + w * .40, y - h * .14, y - 2); f.p(l, "#e9c58c", .9); f.luce(l); i = len(f.g); f.p("M%.2f %.2fV%.2fM%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (x, y - 2, y - h * .33, x, y - 2, x - w * .26, y - h * .24, x, y - 2, x + w * .26, y - h * .24), w=1.0); copre(f, i)
    for k in range(3): f.r_(x - w * .62 - k * 4, A - 3 + k * 3.4, w * 1.24 + k * 8, 3.6, PIETRA if k < 2 else "#9fb7a4", .9)


def portico(f, x0, x1, n, terra):
    """Archi tondi sull'acqua: dentro e' scuro, con una lanterna accesa."""
    p = (x1 - x0) / n; f.r_(x0, A - terra + 5, x1 - x0, terra - 5, PIETRA, 1.2)
    for k in range(n):
        m = x0 + p * (k + .5); f.p(arco(m, A, p - 8, terra - 14, False), "#25304a", 1.2); f.p(arco(m, A, p - 18, terra - 24, False), "#3b3f5e", .8); f.p("M%.2f %.2fV%.2f" % (m, A - terra + 15, A - terra + 24), w=1.2); g = "M%.2f %.2fh5l1.2 7h-7.4Z" % (m - 2.5, A - terra + 24); f.p(g, "#ffe2a8", .9); f.luce(g); f.p("M%.2f %.2fl4 -5l4 5" % (m - 4, A - terra + 13.4), PIETRA_S, .9)
    for k in range(1, n): f.r_(x0 + p * k - 5.4, A - terra * .56, 10.8, 3.6, PIETRA_S, 1.0)


def drappo(f, x, y, w, h, tinte=("#7a35c4", "#9c5be0", "#ffc62b"), maschera=True):
    """Il drappo della festa steso dal balcone, col bordo d'oro e una mascherina ricamata."""
    a, c, o = tinte; s = "M%.2f %.2fh%.2fv%.2fl%.2f 8l%.2f -8Z" % (x - w / 2, y, w, h, -w / 2, -w / 2); f.p(s, a, 1.3); f.p("M%.2f %.2fv%.2f" % (x - w * .22, y + 1, h), w=w * .16, col=c, opacity=.7); f.p("M%.2f %.2fv%.2fl%.2f 6.2l%.2f -6.2v%.2f" % (x - w / 2 + 2.6, y + .6, h - 1.6, w / 2 - 2.6, w / 2 - 2.6, 1.6 - h), w=1.6, col=o); f.neve(x - w / 2, x + w / 2, y + .4, 2.2, .4, 6)
    if maschera: mascherina(f, x, y + h * .50, w * .34, (o, "#fff3c8", a), piume=False)


def mascherina(f, x, y, r, tinte=("#e8283c", "#ff8f8a", "#ffc62b"), piume=True, gira=0):
    """La mascherina di carnevale: da sola, mai su un volto. `r`: meta' larghezza."""
    k = r / 20.0; a, c, o = tinte; f.g.append('<g transform="translate(%.2f %.2f) rotate(%.1f) scale(%.3f)">' % (x, y, gira, k))
    if piume:
        for u, v, g, t in ((-13, -9, -34, "#19a898"), (-9, -10, -14, "#ffc62b"), (-4, -10, 6, "#e8283c")): f.g.append('<g transform="translate(%d %d) rotate(%d)"><path d="M0 0C-6 -6 -5 -17 0 -22C5 -17 6 -6 0 0Z" fill="%s" stroke="%s" stroke-width="%.2f"/><path d="M0 0V-17" stroke="%s" stroke-width=".9"/></g>' % (u, v, g, t, INK, 1.1 / k, INK))
    s = "M0 -5C4 -9 12 -12 21 -12C21 -2 17 8 9 8C5 8 3 3 0 2C-3 3 -5 8 -9 8C-17 8 -21 -2 -21 -12C-12 -12 -4 -9 0 -5Z"; f.p(s, a, 1.3 / k); f.p("M-19 -10C-12 -10 -4 -7 0 -3C4 -7 12 -10 19 -10", w=1.8, col=o)
    for v in (-1, 1): f.p("M%d -1C%d -6 %d -6 %d -4C%d 2 %d 4 %d -1Z" % (4 * v, 6 * v, 12 * v, 15 * v, 13 * v, 7 * v, 4 * v), "#231a30", .9 / k)
    f.p("M0 -6l2.2 3l-2.2 3l-2.2 -3Z", o, .8 / k); f.g.append("</g>")


def palazzo(f, x, w, muro, piani=2, terra="porta", centro=("polifora", 4), sopra=3, scuri=None, mattoni=False, altana=False, camini=(.2,), festa=None, fiori=()):
    """Un palazzo sull'acqua: piano terra di 62 punti, piano nobile di 64, un secondo piano di 54."""
    c, cs, cc = MURI[muro]; t = A - 62 - 64 - (54 if piani > 1 else 0) - 4; h = A - t; f.r_(x, t, w, h, c, 1.4); mx = x + w / 2; f.r_(x + 1, t + 1, w * .16, h - 2, cc, 0, opacity=.55); f.r_(x + w * .86, t + 1, w * .14 - 1, h - 2, cs, 0, opacity=.55)
    f.g.append('<clipPath id="m%d"><path d="M%.2f %.2fh%.2fv%.2fh%.2fZ"/></clipPath><g clip-path="url(#m%d)">' % (int(x) + 90, x + 9, t, w - 18, h, 18 - w, int(x) + 90))
    if mattoni:
        for r, y in enumerate(np.arange(t + 6, A, 6.0)):
            f.p("M%.2f %.2fH%.2f" % (x, y, x + w), w=.6, col=cs, opacity=.75)
            for q in np.arange(x + (r % 2) * 7, x + w, 14.0): f.p("M%.2f %.2fv6" % (q, y), w=.6, col=cs, opacity=.75)
    for _ in range(5 if not mattoni else 0):                                            # intonaco caduto: sotto ci sono i mattoni
        q, z = x + f.r.uniform(.08, .86) * w, f.r.uniform(t + 20, A - 14); n = int(f.r.integers(3, 6))
        for r in range(n):
            for j in range(int(f.r.integers(2, 4))): f.r_(q + j * 8.4 + (r % 2) * 4 + f.r.uniform(-1, 1), z + r * 4.4, 7.4, 3.4, "#c96a50", .6, opacity=.9)
    f.r_(x, A - 22, w, 22, cs, 0, opacity=.42); f.p("M%.2f %.2fh%.2f" % (x, A - 3, w), w=6, col="#5f8a68", opacity=.75); f.g.append("</g>")
    for a, v in ((x, 1), (x + w, -1)):                                                  # i cantonali
        for k, y in enumerate(np.arange(t + 5, A - 8, 11.0)): l = 9.5 if k % 2 else 6.5; f.r_(a if v > 0 else a - l, y, l, 10.0, PIETRA, .8)
    for y in [A - 62] + ([A - 126] if piani > 1 else []): f.r_(x - 1.5, y - 2, w + 3, 4.6, PIETRA, 1.1); f.neve(x - 1, x + w + 1, y - 1.8, 2.2, .3, 12)
    if terra == "portico": portico(f, x + 12, x + w - 12, 3, 62)
    else:
        q = mx + (0 if terra == "porta" else (-.20 if terra == "sin" else .20) * w); porta(f, q); lati = [v for v in (x + w * .15, x + w * .85, x + w * .62, x + w * .38) if abs(v - q) > 38][:2]
        for v in lati:
            f.r_(v - 10.5, A - 42, 21, 22, PIETRA, 1.1); s = "M%.2f %.2fh14v15h-14Z" % (v - 7, A - 38.5); f.p(s, VETRO, .9); f.luce(s) if f.r.random() < .7 else 0; i = len(f.g)
            for u in (-3.5, 0, 3.5): f.p("M%.2f %.2fv15" % (v + u, A - 38.5), w=1.1)
            f.p("M%.2f %.2fh14M%.2f %.2fh14" % (v - 7, A - 33.5, v - 7, A - 28.5), w=.9); copre(f, i)
        for v in (-1, 1): lume(f, q + v * 27, A - 32)
    y = A - 62 - 7; tipo, n = centro; nx = 0
    if tipo == "polifora":
        p = 19.0; nx = n * p / 2 + 6; polifora(f, mx, y, n, p, 40); L = [v for v in (x + (w / 2 - nx) * .52, x + w - (w / 2 - nx) * .52)] if w / 2 - nx > 22 else []
        for v in L: finestra(f, v, y, 13, 40, True, scuri=None)
        i = len(f.g); balcone(f, mx - nx - 2, mx + nx + 2, y + 3)
        if festa: drappo(f, mx, y - 10, 30, 27, festa)
        copre(f, i)
    else:
        for k in range(n): v = x + w * (k + .5) / n; finestra(f, v, y, 16, 42, True, scuri=scuri, fiori=k in fiori)
        if festa: drappo(f, mx, y - 2, 28, 26, festa)
    if piani > 1:
        y = A - 126 - 6
        for k in range(sopra): finestra(f, x + w * (k + .5) / sopra, y, 14, 34, sopra != 2, scuri=scuri if sopra < 4 else None)
    dentro(f, x, t, 2.0, lambda v: [V.camino(v, w / 2 * q, -5, 7 + 3 * (i % 2)) for i, q in enumerate(camini)]); tetto(f, x, x + w, t)
    if altana: dentro(f, x + w * .36, t - 15, 2.0, terrazza)


def tetto(f, x0, x1, y, h=25.0):
    """La falda bassa di coppi, coperta di neve a lembi morbidi: sotto spunta il rosso."""
    a, b, c, d = x0 - 6, x1 + 6, x0 + 25, x1 - 25; f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (a, y, c, y - h, d, b, y), "#d8663f", 1.4); n = int((b - a) / 6.4)
    for i in range(1, n): u = i / n; f.p("M%.2f %.2fL%.2f %.2f" % (a + (b - a) * u, y - .6, c + (d - c) * u, y - h), w=1.0, col="#a8452b")
    f.p("".join("M%.2f %.2fq%.2f 3.4 %.2f 0" % (a + (b - a) * i / n, y - .4, (b - a) / n / 2, (b - a) / n) for i in range(n)), "#e98a62", .9)
    m = max(5, int((x1 - x0) / 17)); q = np.linspace(0, m, m * 10 + 1); r = f.r.uniform(.40, .86, m + 1); i = np.clip(q.astype(int), 0, m - 1); u = q - i; e = r[i] + (r[i + 1] - r[i]) * (u * u * (3 - 2 * u)); v = q / m; X = (c + (d - c) * v) * (1 - e) + (a + (b - a) * v) * e; Y = y - h + h * e; lem = "L".join("%.2f %.2f" % z for z in zip(X[::-1], Y[::-1]))
    f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fL" % (c - 2, y - h + 1, c + 4, y - h - 7, d - 4, y - h - 7, d + 2, y - h + 1) + lem + "Z", "#fcfeff", 1.3); f.p("M" + "L".join("%.2f %.2f" % (a_, b_ - 2.8) for a_, b_ in list(zip(X, Y))[4:-4]), w=2.6, col="#bcd6f0")
    f.r_(a + 1, y - .6, b - a - 2, 4.6, PIETRA, 1.2); f.p("M%.2f %.2fH%.2f" % (x0, y + 6, x1), w=3.6, col=INK, opacity=.16)


def terrazza(v):
    """L'altana: la terrazza di legno sul tetto."""
    for q in np.linspace(1, 33, 4): v.p("M%.2f 4V-10" % q, w=1.6); v.p("M%.2f 4V-10" % q, w=.8, col="#a8683c")
    v.rett(-1, -1.5, 36, 1.8, "#b9774a", .4); v.rett(-.5, -10.5, 35, 1.2, "#b9774a", .4); v.rett(-.5, -6, 35, .9, "#b9774a", .4); V.neve(v, -1, 35, -10.3, 1.7, .5)


def gondola(f, x, L=176.0, verso=1, y=None, telo=None):
    """Grande, vuota e legata: scafo nero, ferro d'argento a prua, cuscini rossi, fregi d'oro. `telo`: coperta per la notte."""
    y = y or RIVA - 5; k = L / 104.0; f.p("M%.2f %.2fq%.2f 5 %.2f 0" % (x - L * .40, y + 2.5, L * .40, L * .80), w=5, col="#0b3b52", opacity=.55); f.g.append('<g transform="translate(%.2f %.2f) scale(%.3f %.3f)">' % (x, y, k * verso, k)); I = 1.4 / k
    f.p("M-52 -17C-49 -8 -40 0 -28 2.4C-10 5 14 5 30 2.4C42 .2 48 -8 50.4 -23L47.6 -23.4C45.4 -13 40 -7.4 28 -6.4L-28 -6.4C-38 -7 -46 -11 -50 -17.6Z", "#1d212c", I); f.p("M-48 -13C-42 -4.6 -32 -1.4 -20 -.8L22 -.8C36 -1.6 43 -6 47 -15", w=1.0, col="#d9ae4c"); f.p("M-28 -6.4H28", w=1.4, col="#4b3a2e"); f.p("M-44 -9.6C-34 -3.6 -10 -2.6 10 -2.8", w=1.1, col="#4d5570", opacity=.9)
    if telo: f.p("M-34 -7C-24 -15 -12 -16 0 -15.4C12 -15 22 -13 30 -7Z", telo[0], I); f.p("M-22 -8C-14 -13 -8 -13.6 -2 -13.4M6 -8C10 -11 16 -11 20 -9.6", w=1.1, col=telo[1]); g_ = "M-22 -13C-12 -17.6 6 -17.4 16 -13C8 -12 2 -14 -4 -12.6C-10 -11.4 -16 -14 -22 -13Z"; f.p(g_, "#fcfeff", I * .8)
    else:
        f.p("M-16 -6.6V-15C-14 -19 -4 -19 -2 -15V-6.6Z", "#d8262f", I); f.p("M-14 -8V-14C-12 -16.6 -6 -16.6 -4 -14V-8Z", "#ef5a55", 0); f.p("M-17 -15C-15 -20.6 -3 -20.6 -1 -15", w=1.5, col="#ffc62b"); f.p("M4 -6.6V-10.4H16V-6.6Z", "#d8262f", I); f.p("M-1.5 -6.6V-8.8H4", w=1.2, col="#ffc62b"); f.p("M22 -6.8V-9.4H29V-6.8Z", "#8a5a3a", I * .8)
    s = "M49 -23C52.6 -23.4 54.6 -20.6 53.4 -17.2C52 -13.6 49.4 -12 48.6 -8.6C48 -5.4 46 -1.6 41 .6"; f.p(s, w=3.6); f.p(s, w=2.1, col="#e8eef6")                       # il ferro
    for q in range(6): f.p("M%.2f %.2fh4.6" % (49.6 - q * .5, -14.6 + q * 1.9), w=1.7); f.p("M%.2f %.2fh4.2" % (49.8 - q * .5, -14.6 + q * 1.9), w=.9, col="#e8eef6")
    f.p("M-52 -17c-2.4 -1.6 -3 -4 -1.4 -5.6", w=1.8); f.g.append("</g>")


def palo(f, x, h=104.0, tinte=("#e8283c", "#fffaf0"), y=None, cappello="#ffc62b"):
    """Il palo da ormeggio a strisce, col pomo d'oro e la neve."""
    y = y or RIVA - 3; w = 8.4; i = "o%d" % int(x * 10 + 900); f.r_(x - w / 2, y - h, w, h, tinte[1], 0); f.g.append('<clipPath id="%s"><path d="M%.2f %.2fh%.2fv%.2fh%.2fZ"/></clipPath><g clip-path="url(#%s)">' % (i, x - w / 2, y - h, w, h, -w, i))
    for k in range(int(h / 13) + 3): f.p("M%.2f %.2fl%.2f -8" % (x - w / 2 - 1, y - h + k * 13 + 4, w + 2), w=6.4, col=tinte[0])
    f.r_(x + w * .16, y - h, w * .34, h, "#1b2340", 0, opacity=.22); f.g.append("</g>"); f.r_(x - w / 2, y - h, w, h, "none", 1.3); f.r_(x - w / 2 - 1.4, y - h - 3, w + 2.8, 4.4, cappello, 1.1); f.tondo(x, y - h - 7.4, 4.4, cappello, 1.1); f.neve(x - 4.6, x + 4.6, y - h - 9.0, 4.2, .4, 4); f.p("M%.2f %.2fh15" % (x - 7.5, y + 1), w=1.8, col="#d3f4fa")


def ponte(f, x0, x1):
    """Il ponte a schiena d'asino: un arco solo, mattoni e pietra bianca, gradini e balaustra. Sotto passa l'acqua."""
    m = (x0 + x1) / 2; L = (x1 - x0) / 2; su = lambda x: 560 - 58 * np.cos(np.clip((x - m) / L, -1, 1) * np.pi / 2) ** 1.15; xs = np.linspace(x0, x1, 61); r = L * .66; Y = TERRA + 3; hy = 74.0; ar = lambda q: "M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r - q, RIVA + 2, r + q, hy + q, m + r + q, RIVA + 2)
    corpo = "M%.2f %.2fL" % (x0, Y) + "L".join("%.2f %.2f" % (x, su(x)) for x in xs) + "L%.2f %.2fH%.2fV%.2fA%.2f %.2f 0 0 0 %.2f %.2fV%.2fZ" % (x1, Y, m + r, RIVA + 2, r, hy, m - r, RIVA + 2, Y); f.p(corpo, "#cf6d55", 1.5); f.g.append('<clipPath id="pv"><path d="%s"/></clipPath><g clip-path="url(#pv)">' % corpo)
    for k, y in enumerate(np.arange(506, Y, 6.0)):
        f.p("M%.2f %.2fH%.2f" % (x0, y, x1), w=.6, col="#a04a39")
        for x in np.arange(x0 + (k % 2) * 7, x1, 14.0): f.p("M%.2f %.2fv6" % (x, y), w=.6, col="#a04a39")
    f.p(ar(7), w=16); f.p(ar(7), w=13.4, col=PIETRA)
    for a in np.linspace(0, np.pi, 29): f.p("M%.2f %.2fL%.2f %.2f" % (m - (r + .6) * np.cos(a), RIVA + 2 - (hy + .6) * np.sin(a), m - (r + 14) * np.cos(a), RIVA + 2 - (hy + 14) * np.sin(a)), w=.8, col="#a79a80")
    f.r_(x0, RIVA - 12, x1 - x0, 20, "#5f8a68", 0, opacity=.35); f.g.append("</g>"); f.p(ar(0), w=1.6); f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2fL%.2f %.2fA%.2f %.2f 0 0 0 %.2f %.2fZ" % (m - r, RIVA + 2, r, hy, m + r, RIVA + 2, m + r - 12, RIVA + 2, r - 6, hy - 7, m - r, RIVA + 2), "#141a2a", 0, opacity=.28)
    f.p("M%.2f %.2fl9 -4l9 4v11q-9 7 -18 0Z" % (m - 9, RIVA - hy - 12), PIETRA, 1.3)                                                          # la chiave dell'arco: liscia, senza stemmi
    c = lambda d, q=xs: "L".join("%.2f %.2f" % (x, su(x) + d) for x in q); f.p("M" + c(-3) + "L" + c(5, xs[::-1]) + "Z", PIETRA, 1.3)
    for x in np.arange(x0 + 8, x1 - 4, 9.0): f.p("M%.2f %.2fc-3.4 3 -3.4 7 -1.2 9v6h3.6v-6c2.2 -2 2.2 -6 -1.2 -9Z" % (x, su(x) - 18), PIETRA, .9)
    f.p("M" + c(-22) + "L" + c(-17, xs[::-1]) + "Z", PIETRA, 1.3); b = f.r.uniform(.4, 1, len(xs)); f.p("M" + "L".join("%.2f %.2f" % (x, su(x) - 22 - 4.6 * v) for x, v in zip(xs, b)) + "L" + "L".join("%.2f %.2f" % (x, su(x) - 21 + 1.6 * v) for x, v in zip(xs[::-1], b)) + "Z", "#fcfeff", 1.1)
    for x in (x0 + 2, m - L * .5, m, m + L * .5, x1 - 2): y = su(np.clip(x, x0, x1)); f.r_(x - 6, y - 25, 12, 27, PIETRA, 1.2); f.r_(x - 7.6, y - 28, 15.2, 4, PIETRA, 1.1); f.neve(x - 8, x + 8, y - 27.6, 4, .4, 6)
    return su


def fanale(f, x, y, h=66.0):
    """Il lampione a tre lanterne di vetro rosa."""
    f.p("M%.2f %.2fV%.2f" % (x, y, y - h), w=5.4); f.p("M%.2f %.2fV%.2f" % (x, y, y - h), w=2.8, col="#4b5c78"); f.r_(x - 6, y - 10, 12, 10, "#33425a", 1.1); s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fM%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x, y - h + 14, x - 10, y - h + 20, x - 17, y - h + 14, x - 17, y - h + 6, x, y - h + 14, x + 10, y - h + 20, x + 17, y - h + 14, x + 17, y - h + 6); f.p(s, w=4.2); f.p(s, w=1.8, col="#4b5c78")
    for u, v, k in ((-17, 0, 1), (17, 0, 1), (0, -9, 1.2)):
        X, Z = x + u, y - h + v; g = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (X - 4 * k, Z + 6, X - 6.4 * k, Z - 7 * k, X + 6.4 * k, X + 4 * k, Z + 6); f.p(g, "#ffc9cf", 1.2); f.luce(g); f.p("M%.2f %.2fV%.2f" % (X, Z + 6, Z - 7 * k), w=.9); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (X - 7.6 * k, Z - 7 * k, X, Z - 14 * k, X + 7.6 * k, Z - 7 * k), "#33425a", 1.1); f.neve(X - 6 * k, X + 6 * k, Z - 10 * k, 3.6, .4, 5)


def pozzo(f, x, y=TERRA):
    """La vera da pozzo del campiello."""
    f.r_(x - 31, y - 6, 62, 7, PIETRA_S, 1.2); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fH%.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x - 21, y - 6, x - 26, y - 18, x - 25, y - 28, x - 22, y - 36, x + 22, x + 25, y - 28, x + 26, y - 18, x + 21, y - 6), PIETRA, 1.4); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fL%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x + 21, y - 6, x + 26, y - 18, x + 25, y - 28, x + 22, y - 36, x + 12, y - 36, x + 14, y - 26, x + 14, y - 16, x + 11, y - 6), PIETRA_S, 0)
    for u in (-13, 0, 12): f.p(arco(x + u, y - 9, 8, 20, False), "none", 1.0, "#a79a80")
    f.r_(x - 26, y - 42, 52, 7, PIETRA, 1.3); f.neve(x - 27, x + 27, y - 41.6, 6, .5, 9); s = "M%.2f %.2fV%.2fq26 -26 52 0V%.2f" % (x - 26, y - 38, y - 72, y - 38); f.p(s, w=4.2); f.p(s, w=1.8, col="#4b5c78"); f.p("M%.2f %.2fv22" % (x, y - 84), w=1.0); f.p("M%.2f %.2fh10l-1.6 10h-6.8Z" % (x - 5, y - 62), "#a8683c", 1.0)


def bancarella(f, x, y=TERRA, w=108.0):
    """Il banco delle maschere: tenda a strisce, maschere appese e piume. Nessuna persona, nessuna scritta."""
    f.r_(x + 5, y - 104, 5, 104, "#8a5a3a", 1.1); f.r_(x + w - 10, y - 104, 5, 104, "#8a5a3a", 1.1); s = "M%.2f %.2fh%.2fv62h%.2fZ" % (x + 10, y - 96, w - 20, 20 - w); f.p(s, "#4a2a63", 1.0); f.p("M%.2f %.2fh%.2f" % (x + 10, y - 66, w - 20), w=1.2, col="#2c1840")
    for i, (u, v, r, t, g) in enumerate(((26, -78, 11.5, ("#e8283c", "#ff8f8a", "#ffc62b"), -6), (54, -80, 12.5, ("#fff3ec", "#ffffff", "#ffc62b"), 0), (82, -78, 11.5, ("#19a898", "#7fe0d2", "#ffc62b"), 6), (39, -51, 10.5, ("#ffc62b", "#fff0b0", "#e8283c"), 5), (69, -51, 10.5, ("#3f6fe0", "#9ab8ff", "#ffc62b"), -5))): mascherina(f, x + u, y + v, r, t, i < 3, g)
    f.r_(x, y - 34, w, 34, "#a8683c", 1.4)
    for k in range(1, 6): f.p("M%.2f %.2fv30" % (x + k * w / 6, y - 32), w=.9, col="#7a4630")
    f.r_(x - 3, y - 38, w + 6, 6, "#c98a58", 1.2); p = w + 14; n = 9; a = x - 7
    for k, c in enumerate(("#e8283c", "#ffc62b", "#19a898", "#fff3ec", "#7a35c4", "#ffc62b")): f.tondo(x + 14 + k * 16, y - 41, 4.6, c, .9, ry=3.4)
    for k in range(n): q = p / n; f.p("M%.2f %.2fL%.2f %.2fh%.2fL%.2f %.2fv5q%.2f 7 %.2f 0Z" % (a + 7 + k * (p - 14) / n, y - 126, a + k * q, y - 104, 0, a + k * q, y - 104, q / 2, q), ("#7a35c4", "#ffd35c")[k % 2], 0); f.p("M%.2f %.2fL%.2f %.2fv5q%.2f 7 %.2f 0v-5L%.2f %.2fZ" % (a + 7 + k * (p - 14) / n, y - 126, a + k * q, y - 104, q / 2, q, a + 7 + (k + 1) * (p - 14) / n, y - 126), ("#7a35c4", "#ffd35c")[k % 2], 1.1)
    f.neve(a + 4, a + p - 4, y - 125.6, 6, .6, 11)


def bandierine(f, x0, y0, x1, y1, cala, n):
    """Il filo di triangoli di carta del carnevale."""
    col = ("#e8283c", "#ffc62b", "#7a35c4", "#19a898", "#fff3ec"); P = lambda q: (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + 4 * cala * q * (1 - q)); f.p("M" + "L".join("%.2f %.2f" % P(q) for q in np.linspace(0, 1, 41)), w=1.3, col="#3a2a2c")
    for i in range(n): (a, b), (c, d) = P((i + .10) / n), P((i + .90) / n); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (a, b, c, d, (a + c) / 2, (b + d) / 2 + (c - a) * .98), col[i % 5], 1.1)


CASE = [(-10, 176, dict(muro="mattone", mattoni=True, centro=("polifora", 4), sopra=4, camini=(.2, .8), festa=("#7a35c4", "#9c5be0", "#ffc62b"))), (166, 158, dict(muro="ocra", piani=1, terra="portico", centro=("finestre", 4), altana=True, camini=(.18,), fiori=(1, 2))), (324, 150, dict(muro="rosa", centro=("finestre", 3), sopra=3, scuri=("#2f8a6a", "#1f6249"), camini=(.76,), fiori=(0, 2))),
        (768, 158, dict(muro="crema", piani=1, centro=("finestre", 3), scuri=("#3f78b0", "#2a5683"), camini=(.24,), fiori=(0, 1, 2), terra="des")), (926, 168, dict(muro="vinaccia", terra="portico", centro=("polifora", 5), sopra=4, camini=(.16, .84), festa=("#e8283c", "#ff6a62", "#ffc62b"))),
        (1506, 156.7, dict(muro="cotto", centro=("polifora", 4), sopra=3, camini=(.22,), scuri=("#2f8a6a", "#1f6249"))), (1662.7, 156, dict(muro="rosa", piani=1, terra="portico", centro=("finestre", 4), camini=(.72,), altana=False, fiori=(1, 2))), (2068, 168, dict(muro="ocra", centro=("polifora", 4), sopra=4, camini=(.2,), festa=("#7a35c4", "#9c5be0", "#ffc62b")))]


def disegno():
    f = D.Foglio(23)
    for x, w, k in CASE: palazzo(f, x, w, **k)
    i, j = len(f.g), len(f.l)
    acqua(f, -4, 474, muri=[(x, w, MURI[k["muro"]][0]) for x, w, k in CASE[:3]]); acqua(f, 474, 768, True); acqua(f, 768, 1094, muri=[(x, w, MURI[k["muro"]][0]) for x, w, k in CASE[3:5]]); acqua(f, 1094, 1506, True); acqua(f, 1506, 1819, muri=[(x, w, MURI[k["muro"]][0]) for x, w, k in CASE[5:7]]); acqua(f, 1819, 2068, True); acqua(f, 2068, 2212, muri=[(2068, 168, MURI["ocra"][0])])
    gondola(f, 1296, 150, 1, RIVA - 7); ponte(f, 1112, 1486)
    R, B = ("#e8283c", "#fffaf0"), ("#2a62c4", "#fffaf0")
    for x, h, t in ((36, 96, R), (228, 92, B), (300, 104, B), (462, 98, R), (520, 112, B), (742, 104, R), (800, 96, B), (1002, 100, R), (1090, 92, R), (1530, 98, B), (1640, 92, B), (1808, 104, R), (2090, 98, R)): palo(f, x, h, t)
    for x, L, v, q in ((130, 172, 1, None), (384, 164, -1, ("#2a62c4", "#5f8fe6")), (628, 196, 1, None), (900, 172, -1, None), (1584, 160, 1, None), (1748, 150, -1, ("#c9362c", "#f0736a")), (2170, 170, 1, None)): gondola(f, x, L, v, telo=q)
    for x, h, t in ((560, 78, R), (706, 84, B), (966, 82, B)): palo(f, x, h, t, RIVA - 1)
    bordo(f, -4, 2214); fanale(f, 1112, 560 - 22, 60); fanale(f, 1486, 560 - 22, 60)
    f.r_(1826, 566, 238, TERRA - 564, "#e9dcc0", 0); D.parapetto(f, 1824, 2064, 570); pozzo(f, 1890); e = len(f.g); bancarella(f, 1930)
    bandierine(f, 495.6, 476, 769.6, 476, 22, 20); bandierine(f, 1853, 474, 2068, 474, 14, 16); e = f.g[e:]; D.lanterna(f, 1662.7, 535.3); u = "".join; return u(f.g), u(f.l[:j]), u(f.c + f.g[i:]), u(f.l[j:]), u(e)


def fila(luce, L, LL, FE):
    t = np.zeros((672 * 3, round(LARGO * 3), 4), np.float32); n = np.zeros_like(t); q = accendi(L, LL, luce, 0); m = FE[..., 3:] * .50 * M.FORZA[luce]; q[..., :3] = q[..., :3] * (1 - m) + L[..., :3] * np.array([1., .90, .80]) * m; z = D.aloni(q, LL, luce)[:, :t.shape[1]]; t[:, :z.shape[1]] = z
    def davanti(p, x, y):
        X, Y = round(x * S), round(y * S); x0, y0 = max(X, 0), max(Y, 0); g = n[y0:Y + p.shape[0], x0:X + p.shape[1]]; g *= 1 - np.clip(p[y0 - Y:y0 - Y + g.shape[0], x0 - X:x0 - X + g.shape[1], 3:], 0, 1); C.posa(t, p, x, y)
    for j, (x, k) in enumerate(LAMPIONI): D.lampione(davanti, n, luce, x, k, j)
    if luce != "giorno": n = C.tinge(n, luce)
    return np.clip(n + t * (1 - n[..., 3:]), 0, 1)


if __name__ == "__main__":
    os.makedirs(T + "venezia", exist_ok=True); g, l, c, l2, e = disegno(); L, LL, co, L2, FE = [rendi(x, "ven-davanti%d" % i, LARGO) for i, x in enumerate((g, l, c, l2, e))]; LL = LL * (1 - co[..., 3:]); LL = L2 + LL * (1 - L2[..., 3:])      # la luce delle finestre sta dietro telai, balconi, pali e gondole
    for q in sys.argv[1:] or ["giorno"]: scrivi(fila(q, L, LL, FE), "case-" + q, T + "venezia/"); print(q, flush=True)
