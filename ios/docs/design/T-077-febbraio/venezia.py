"""Venezia inventata per il Carnevale (T-077): i due piani lontani della strada, disegnati a mano come forme. Nessun edificio vero, nessuna croce,
nessuna scritta. Misure: punti del mondo, come `mondo.json` (y 0 in alto, piedi di Slo a 621). `citta()` e `laguna()` danno l'SVG di giorno e quello
delle sole finestre accese; le luci di sera e notte le mette `piani_festa.py` con le stesse funzioni della citta' di oggi."""
import numpy as np

INK, SOTTILE, FINE = "#15233f", .62, .38
ACQUA_Y = 424.0
MURI = dict(mattone=("#d67a63", "#b85c4a"), ocra=("#f0c67c", "#d9a45a"), rosa=("#efb6aa", "#d9948a"), crema=("#f7e6c6", "#e0c89f"), cotto=("#e7946c", "#cc7450"), salmone=("#f2ab8c", "#d98a6c"), vinaccia=("#c86a68", "#a84f52"))
PIETRA, PIETRA_S, VETRO, VETRO_C, TEGOLA, TEGOLA_S = "#fdf8ec", "#cfd3da", "#27466f", "#5b86b4", "#d8663f", "#a8452b"
NEVE, NEVE_S = "#ffffff", "#c6dcf4"


class Foglio:
    def __init__(self, seme):
        self.g, self.l, self.r = [], [], np.random.default_rng(seme)

    def p(self, s, fill="none", w=0, col=INK, **k):
        self.g.append('<path d="%s" fill="%s"%s %s/>' % (s, fill, ' stroke="%s" stroke-width="%.2f" stroke-linejoin="round" stroke-linecap="round"' % (col, w) if w else "", " ".join('%s="%s"' % (a.replace("_", "-"), b) for a, b in k.items())))

    def rett(self, x, y, w, h, fill, s=SOTTILE, **k):
        self.p("M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x, y, w, h, -w), fill, s, **k)

    def luce(self, s):
        self.l.append('<path d="%s"/>' % s)


def arco(x, y, w, h, punta=True):
    """Finestra ad arco: (x, y) e' il mezzo in basso. A punta con la doppia curva, oppure tonda."""
    a = w / 2
    if not punta:
        return "M%.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fZ" % (x - a, y, y - h + a, a, a, x + a, y - h + a, y)
    t = y - h; s = t + w * .95; return "M%.2f %.2fV%.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fV%.2fZ" % (x - a, y, s, x - a, s - w * .55, x - a * .22, s - w * .45, x, t, x + a * .22, s - w * .45, x + a, s - w * .55, x + a, s, y)


def finestra(f, x, y, w, h, punta=True, accesa=None, scuri=None):
    if scuri:
        for v in (-1, 1):
            f.rett(x + v * (w / 2 + 1.0) - (w * .5 if v < 0 else 0), y - h * .82, w * .5, h * .82, scuri, FINE)
    f.p(arco(x, y + .7, w + 2.0, h + 1.9, punta), PIETRA, SOTTILE); g = arco(x, y, w - .4, h - .3, punta); f.p(g, VETRO, FINE); f.p("M%.2f %.2fL%.2f %.2f" % (x - w * .28, y - h * .16, x - w * .28, y - h * .58), w=.7, col=VETRO_C); f.p("M%.2f %.2fV%.2f" % (x, y, y - h * .92), w=.32, col=INK)
    f.rett(x - w / 2 - 1.5, y + .5, w + 3.0, 1.25, PIETRA, FINE)
    if accesa if accesa is not None else f.r.random() < .52:
        f.luce(g)


def balcone(f, x0, x1, y):
    f.rett(x0, y - 5.0, x1 - x0, 1.2, PIETRA, FINE); n = max(3, int((x1 - x0) / 2.3)); f.rett(x0 + .5, y - 3.8, x1 - x0 - 1, 3.6, PIETRA_S, 0)
    for i in range(n):
        q = x0 + (i + .5) * (x1 - x0) / n; f.p("M%.2f %.2fv3.6" % (q, y - 3.8), w=1.1, col=PIETRA); f.p("M%.2f %.2fv3.6" % (q + .72, y - 3.8), w=.3)
    f.rett(x0 - .4, y - .2, x1 - x0 + .8, 1.5, PIETRA, SOTTILE)
    for q in (x0 + 2, x1 - 2):
        f.p("M%.2f %.2fl-1.1 0l.3 2.4l1.6 0l.3 -2.4Z" % (q, y + 1.3), PIETRA_S, FINE)
    neve(f, x0 - .6, x1 + .6, y - 4.9, 1.5)


def neve(f, x0, x1, y, alto, giu=.7, passo=5.0):
    """Un cuscino di neve su un bordo orizzontale."""
    n = max(3, int((x1 - x0) / passo)); t = np.linspace(0, 1, n * 6 + 1); x = x0 + (x1 - x0) * t; c = np.clip(np.minimum(t, 1 - t) * (x1 - x0) / alto, 0, 1) ** .5; k = f.r.uniform(.6, 1.0, n + 3); b = f.r.uniform(0, 1, n + 3); q = np.linspace(0, n + 2, len(t))
    su = y - alto * c * np.interp(q, range(n + 3), k); gi = y + giu * alto * c * np.interp(q, range(n + 3), b) ** 1.5; s = "M" + "L".join("%.2f %.2f" % z for z in zip(x, su)) + "L" + "L".join("%.2f %.2f" % z for z in zip(x[::-1], gi[::-1])) + "Z"
    f.p(s, NEVE, SOTTILE * .9); m = (su + gi) / 2 + alto * .22; f.p("M" + "L".join("%.2f %.2f" % z for z in zip(x[3:-3], m[3:-3])), w=alto * .22, col=NEVE_S)


def tetto(f, x0, x1, y, h, sporge=2.4, taglio=.16):
    """Falda bassa di coppi, coperta di neve a lembi: sotto spunta il rosso."""
    w = x1 - x0; a, b = x0 - sporge, x1 + sporge; c, d = x0 + w * taglio, x1 - w * taglio; f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (a, y, c, y - h, d, y - h, b, y), TEGOLA, SOTTILE)
    n = int(w / 2.5)
    for i in range(1, n):
        u = i / n; f.p("M%.2f %.2fL%.2f %.2f" % (a + (b - a) * u, y - .2, c + (d - c) * u, y - h), w=.42, col=TEGOLA_S)
    n = max(4, int(w / 7)); t = np.linspace(0, 1, n * 6 + 1); k = .42 + .42 * np.interp(np.linspace(0, n, len(t)), range(n + 1), f.r.random(n + 1)); xs = (c + (d - c) * t) * (1 - k) + (a + (b - a) * t) * k; ys = y - h + h * k
    s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fL" % (c - .6, y - h + .8, c + 1, y - h - 2.6, d - 1, y - h - 2.6, d + .6, y - h + .8) + "L".join("%.2f %.2f" % z for z in zip(xs[::-1], ys[::-1])) + "Z"; f.p(s, NEVE, SOTTILE); f.p("M" + "L".join("%.2f %.2f" % z for z in zip(xs[2:-2], ys[2:-2] - .9)), w=1.0, col=NEVE_S)
    f.rett(a + .6, y - .3, b - a - 1.2, 1.9, PIETRA, SOTTILE); f.p("M%.2f %.2fH%.2f" % (a + 1.4, y + 2.6, b - 1.4), w=1.6, col=INK, opacity=.16)


def camino(f, x, y, h):
    """Il camino a imbuto rovescio."""
    f.rett(x - 1.7, y - h, 3.4, h + 1, "#e7a184", FINE + .1); f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 1.7, y - h, x - 3.9, y - h - 5.4, x + 3.9, x + 1.7, y - h), "#d98a6c", SOTTILE); f.rett(x - 4.2, y - h - 6.6, 8.4, 1.4, PIETRA, FINE); neve(f, x - 4.4, x + 4.4, y - h - 6.4, 2.0, .3, 3)


def palazzo(f, x, w, piani, muro, fronte="polifora", hp=24.0, terra=26.0, scuri=None, altana=False, camini=(.22,), punta=True, mattoni=False):
    c, cs = MURI[muro]; h = terra + piani * hp + 7; y = ACQUA_Y; t = y - h; f.rett(x, t, w, h, c, SOTTILE); f.rett(x + w * .90, t, w * .10, h, cs, 0, opacity=.55); f.rett(x, y - terra * .55, w, terra * .55, cs, 0, opacity=.40)
    for _ in range(3 if not mattoni else 9):               # intonaco caduto: si vedono i mattoni
        q, z, a = x + f.r.uniform(.1, .8) * w, y - f.r.uniform(.12, .9) * h, f.r.uniform(3, 6)
        for i in range(3):
            f.p("M%.2f %.2fh%.2f" % (q + (i % 2) * 1.2, z + i * 1.5, a - i), w=.75, col=cs)
    for i in range(piani + 1):                             # fasce di pietra
        f.rett(x, y - terra - i * hp, w, 1.1, PIETRA, FINE)
    for v in (x, x + w - 2.0):                             # cantonali
        for k in range(int(h / 5)):
            f.rett(v, t + 2 + k * 5, 2.0, 2.4, PIETRA, 0, opacity=.9)
    mx = x + w / 2
    if fronte == "portico":                                # archi sull'acqua
        n = max(3, int(w / 13)); p = (w - 6) / n
        f.rett(x + 2.5, y - terra + 2, w - 5, terra - 2, PIETRA, FINE)
        for i in range(n):
            f.p(arco(x + 3 + p * (i + .5), y, p - 3.0, terra - 5, False), "#33415f", SOTTILE)
    else:
        f.p(arco(mx, y, 10.5, terra - 4.5, punta), PIETRA, SOTTILE); f.p(arco(mx, y, 7.4, terra - 7.0, punta), "#3c3550", FINE); f.p("M%.2f %.2fV%.2f" % (mx, y, y - terra + 11), w=.4)
        for q in [v for v in (.17, .33, .67, .83) if abs(v - .5) * w > 9]:
            u = x + q * w; f.rett(u - 2.6, y - terra * .66, 5.2, 6.4, PIETRA, FINE + .1); s = "M%.2f %.2fh3.6v4.6h-3.6Z" % (u - 1.8, y - terra * .66 + .9); f.p(s, VETRO, FINE); f.luce(s) if f.r.random() < .3 else 0
    for i in range(piani):
        b = y - terra - i * hp - 3.2; H = hp - 8.0; nobile = i == 0 if fronte != "loggia" else i < 2; alta = H if nobile else H * .86; lw = 5.0
        if nobile and w > 40:
            n = max(3, int(w * .42 / 6.6)); p = 6.6; x0 = mx - n * p / 2
            for k in range(n):
                finestra(f, x0 + p * (k + .5), b, 4.6, alta, punta, accesa=None if k else True)
            balcone(f, x0 - 2.5, x0 + n * p + 2.5, b + 1.0); lati = [x + (x0 - x) * .46, x + w - (x0 - x) * .46]
            for q in lati:
                if (x0 - x) > 11:
                    finestra(f, q, b, lw, alta, punta, scuri=scuri if (x0 - x) > 15 else None)
        else:
            n = max(2, int(w / (15 if scuri else 13))); p = w / n
            for k in range(n):
                ult = i == piani - 1 and piani > 2; finestra(f, x + p * (k + .5), b, lw, alta * (.72 if ult else 1), punta and not ult, scuri=scuri)
    for q in camini:
        camino(f, x + q * w, t - 5, f.r.uniform(6, 10))
    tetto(f, x, x + w, t, 9.5)
    if altana:                                             # la terrazza di legno sul tetto
        a, b, z = x + w * .40, x + w * .84, t - 9
        for q in np.linspace(a + 1, b - 1, 4):
            f.p("M%.2f %.2fV%.2f" % (q, t - 3, z - 9), w=1.5, col=INK); f.p("M%.2f %.2fV%.2f" % (q, t - 3, z - 9), w=.8, col="#a8683c")
        f.rett(a - 1, z - 1.5, b - a + 2, 1.7, "#b9774a", FINE); f.rett(a - .5, z - 9.5, b - a + 1, 1.2, "#b9774a", FINE); f.rett(a - .5, z - 5.5, b - a + 1, .8, "#b9774a", FINE); neve(f, a - 1, b + 1, z - 9.3, 1.6, .5)


def campanile(f, x, w, alto, tipo):
    """Due torri inventate: una d'intonaco con la cella ad archi tondi e il cappello di coppi, una di mattoni con la merlatura bassa. In cima una palla."""
    y = ACQUA_Y - 20; t = y - alto; c, cs = MURI["ocra" if tipo == 1 else "cotto"]; f.rett(x - w / 2, t, w, alto, c, SOTTILE); f.rett(x + w * .22, t, w * .28, alto, cs, 0, opacity=.6)
    for v in ((-.30, .0, .30) if tipo == 1 else (-.24, .24)):
        f.p("M%.2f %.2fV%.2f" % (x + v * w, y, t + 7), w=.8, col=cs)
    for i in range(1, int(alto / 26)):
        s = "M%.2f %.2fh1.8v5h-1.8Z" % (x - .9, y - i * 26); f.p(s, VETRO, FINE)
    f.rett(x - w / 2 - 1.2, t - 1.6, w + 2.4, 2.2, PIETRA, SOTTILE); q = t - 1.6; hc = w * .95; f.rett(x - w / 2 + .6, q - hc, w - 1.2, hc, PIETRA if tipo == 1 else c, SOTTILE)
    n = 2 if tipo == 1 else 3; p = (w - 4) / n
    for i in range(n):
        g = arco(x - w / 2 + 2 + p * (i + .5), q - 1.6, p - 1.5, hc - 3.6, tipo != 1); f.p(g, "#2c3a5c", FINE + .1); f.luce(g) if i == 0 else 0
    q -= hc; f.rett(x - w / 2 - 1.0, q - 1.8, w + 2.0, 2.2, PIETRA, SOTTILE); q -= 1.8
    if tipo == 1:
        H = w * 1.05; f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x - w / 2 - .6, q, x, q - H, x + w / 2 + .6, q), TEGOLA, SOTTILE); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x - w * .40, q - H * .24, x, q - H - 1.0, x + w * .30, q - H * .42, x + w * .10, q - H * .30, x - w * .12, q - H * .46), NEVE, SOTTILE)
    else:
        for i in range(4):
            f.rett(x - w / 2 + i * (w - 2.6) / 3, q - 3.4, 2.6, 3.4, PIETRA, FINE + .1)
        H = w * .62; f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x - w * .36, q, x, q - H, x + w * .36, q), "#7fa79a", SOTTILE); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x - w * .25, q - H * .30, x, q - H - .8, x + w * .16, q - H * .55, x - w * .03, q - H * .42), NEVE, SOTTILE)
    f.p("M%.2f %.2fv-3" % (x, q - H), w=.9); f.g.append('<circle cx="%.2f" cy="%.2f" r="1.5" fill="#ffc62b" stroke="%s" stroke-width=".5"/>' % (x, q - H - 4.2, INK))


def ponte(f, x0, x1):
    """Un ponticello di mattoni e pietra su un canale di lato: sotto l'arco si vede la laguna."""
    y = ACQUA_Y; m = (x0 + x1) / 2; w = x1 - x0; r = w * .36; a, b = x0 - 6, x1 + 6; q = lambda k: "M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (a, y - 14 - k, m, y - 38 - k, b, y - 14 - k)
    f.p(q(0) + "V%.2fH%.2fA%.2f %.2f 0 0 0 %.2f %.2fH%.2fZ" % (y + 1, m + r, r, r * .86, m - r, y + 1, a), "#e08f72", SOTTILE); f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 1, r, r * .86, m + r, y + 1), w=3.4); f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 1, r, r * .86, m + r, y + 1), w=2.3, col=PIETRA)
    f.p(q(3.6), w=2.6); f.p(q(3.6), w=1.5, col=PIETRA); n = int(w / 3.4)
    for i in range(n + 1):                                 # la balaustra
        u = i / n; X = a + (b - a) * u; Y = (1 - u) ** 2 * (y - 14) + 2 * u * (1 - u) * (y - 38) + u * u * (y - 14); f.p("M%.2f %.2fv-3.2" % (X, Y - .2), w=1.5); f.p("M%.2f %.2fv-3.2" % (X, Y - .2), w=.8, col=PIETRA)
    f.p(q(0), w=1.9); f.p(q(0), w=1.0, col=PIETRA); f.p(q(5.6), w=3.4); f.p(q(5.6), w=2.2, col=NEVE)


def palo(f, x, y, h, col="#d8392c"):
    """Palo d'ormeggio a strisce, col cappello di neve."""
    i = len(f.g); f.rett(x - 1.3, y - h, 2.6, h, PIETRA, 0); f.g.append('<clipPath id="p%d"><path d="M%.2f %.2fh2.6v%.2fh-2.6Z"/></clipPath><g clip-path="url(#p%d)">' % (i, x - 1.3, y - h, h, i))
    for k in range(int(h / 4.4) + 2):
        f.p("M%.2f %.2fl4 -2.4" % (x - 2, y - h + k * 4.4 + 1), w=2.0, col=col)
    f.g.append("</g>"); f.rett(x - 1.3, y - h, 2.6, h, "none", SOTTILE); neve(f, x - 2.0, x + 2.0, y - h + .4, 2.0, .3, 2); f.p("M%.2f %.2fh5" % (x - 2.5, y + .3), w=.8, col="#e9fbff")


def gondola(f, x, y, L=52, verso=1):
    """Vuota e legata: scafo nero a mezzaluna, pettine d'argento a prua, cuscino rosso. Verso 1 = prua a destra."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%d 1)">' % (x, y, verso)); a = L / 2
    f.p("M%.2f 1.2C%.2f 4.2 %.2f 4.2 %.2f 1.0" % (-a * .8, -a * .4, a * .4, a * .8), w=2.6, col="#0c4a63", opacity=.55)
    f.p("M%.2f -9.5C%.2f -4 %.2f .8 %.2f 1.6L%.2f 1.6C%.2f 1 %.2f -4.6 %.2f -12.5L%.2f -12.3C%.2f -6.5 %.2f -3.6 %.2f -3.2L%.2f -3.2C%.2f -3.6 %.2f -5.6 %.2f -9.2Z" % (-a, -a * .92, -a * .72, -a * .5, a * .5, a * .80, a * .93, a * .98, a * .93, a * .84, a * .7, a * .5, -a * .5, -a * .74, -a * .88, -a * .96), "#20242f", SOTTILE)
    f.p("M%.2f -1.2C%.2f .2 %.2f .2 %.2f -1.4" % (-a * .66, -a * .3, a * .3, a * .68), w=.6, col="#c9a24a"); f.p("M%.2f -3.2v-3.4q3.6 -1.6 7.2 0v3.4Z" % (-3.6 - a * .12), "#d8392c", FINE + .1); f.p("M%.2f -3.2v-1.8h6v1.8Z" % (a * .12), "#d8392c", FINE)
    f.p("M%.2f -12.4c1.9 .2 2.7 1.6 2.0 3.4l-1.5 3.6" % (a * .955), w=1.5); f.p("M%.2f -12.4c1.9 .2 2.7 1.6 2.0 3.4l-1.5 3.6" % (a * .955), w=.8, col="#e8eef5")
    for k in range(4):
        f.p("M%.2f %.2fh2.2" % (a * 1.025 - k * .25, -9.6 + k * 1.25), w=.6, col="#e8eef5")
    f.g.append("</g>")


def acqua(f, x0, x1, y1, tinte=("#3fb0c4", "#1f86a6", "#15607f"), riflessi=()):
    f.g.append('<defs><linearGradient id="aq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".35" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % tinte); f.p("M%.1f %.1fH%.1fV%.1fH%.1fZ" % (x0, ACQUA_Y, x1, y1, x0), "url(#aq)")
    for a, w, c in riflessi:                               # i muri che tremano nell'acqua
        for k in range(9):
            y = ACQUA_Y + 1.2 + k * 2.9; z = w * (.96 - .075 * k) * f.r.uniform(.8, 1.0); m = a + w / 2 + f.r.uniform(-2, 2); f.p("M%.2f %.2fq%.2f %.2f %.2f 0t%.2f 0" % (m - z / 2, y, z / 4, f.r.choice([-1.4, 1.4]), z / 2, z / 2), w=1.7 - .1 * k, col=c, opacity=.62 - .055 * k)
    for _ in range(int((x1 - x0) * .62)):
        y = ACQUA_Y + 2 + (y1 - ACQUA_Y - 3) * f.r.random() ** 1.25; u = (y - ACQUA_Y) / (y1 - ACQUA_Y); x = f.r.uniform(x0, x1); w = f.r.uniform(5, 12) * (1 + 1.6 * u); f.p("M%.2f %.2fq%.2f %.2f %.2f 0t%.2f 0" % (x, y, w / 4, -.9 - u, w / 2, w / 2), w=.7 + .7 * u, col="#d8f6fb" if f.r.random() < .55 else "#0f5674", opacity=round(.75 - .3 * u, 2))
    f.p("M%.1f %.1fH%.1f" % (x0, ACQUA_Y + .3, x1), w=1.1, col="#0f5674", opacity=.8)


def bandierine(f, x0, y0, x1, y1, giu, colori=("#e23b3b", "#ffc62b", "#8a4fe0", "#19b3a5")):
    """Un filo di triangoli di carta fra due case."""
    P = lambda u: ((1 - u) ** 2 * x0 + 2 * u * (1 - u) * (x0 + x1) / 2 + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * ((y0 + y1) / 2 + giu * 2) + u * u * y1); n = max(4, int(abs(x1 - x0) / 5.4))
    f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (x0, y0, (x0 + x1) / 2, (y0 + y1) / 2 + giu * 2, x1, y1), w=.7)
    for i in range(n):
        (a, b), (c, d) = P((i + .12) / n), P((i + .88) / n); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (a, b, c, d, (a + c) / 2, (b + d) / 2 + 5.4), colori[i % len(colori)], .42)


def drappo(f, x, y, w, h, col="#c8262f", oro="#ffc62b"):
    """Il drappo della festa steso sul balcone: bordo d'oro, punta in basso, una losanga."""
    s = "M%.2f %.2fh%.2fv%.2fl%.2f 3.6l%.2f -3.6Z" % (x - w / 2, y, w, h, -w / 2, -w / 2); f.p(s, col, SOTTILE); f.p("M%.2f %.2fv%.2fl%.2f 2.7l%.2f -2.7v%.2f" % (x - w / 2 + 1.1, y + .3, h - 1.0, w / 2 - 1.1, w / 2 - 1.1, -h + 1.0), w=.7, col=oro); f.p("M%.2f %.2fl1.7 2.3l-1.7 2.3l-1.7 -2.3Z" % (x, y + h * .30), oro, .3)


def gatto(f, x, y, k=1.0, col="#23262f"):
    """Un gatto seduto di profilo, la coda che scende."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f %.2f)">' % (x, y, k, abs(k))); f.p("M3.6 -.6C6.4 .2 6.6 3.4 4.6 5.4", w=1.7, col=col); f.p("M-3.2 0C-3.6 -4.2 -2.4 -6.4 -2.0 -7.4L-3.4 -9.0L-3.5 -11.9L-1.8 -10.8L-.1 -10.9L1.5 -12.0L1.6 -9.0C1.5 -7.9 1.0 -7.4 .6 -7.0C3.4 -5.6 4.4 -2.6 4.0 0Z", col, .5, col="#0f1220")
    f.g.append('<circle cx="-2.2" cy="-9.2" r=".55" fill="#ffd84d"/><circle cx="-.1" cy="-9.2" r=".55" fill="#ffd84d"/>'); f.p("M-3.0 -7.3L.9 -7.1", w=.9, col="#e23b3b"); f.g.append("</g>")


def gabbiano(f, x, y, k=1.0):
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f %.2f)">' % (x, y, k, abs(k))); f.p("M-.6 0v-2.4M1 0v-2.4", w=.7, col="#e8962e"); f.p("M5.6 -3.4L1.8 -2.0C-1.6 -1.6 -3.4 -3.2 -3.2 -5.6C-3.1 -7.4 -4.6 -7.2 -4.5 -8.8C-4.4 -10.6 -1.6 -10.8 -1.2 -8.6C-.9 -6.8 1.4 -6.6 5.6 -3.4Z", "#ffffff", .5); f.p("M5.8 -3.6C3.2 -3.0 .8 -3.4 -.4 -5.8C1.6 -6.6 3.6 -5.4 5.8 -3.6Z", "#9fb1c6", .4); f.p("M-4.4 -8.9L-6.3 -8.2L-4.3 -7.9Z", "#ffb52e", .3); f.g.append('<circle cx="-3.2" cy="-9.0" r=".42" fill="%s"/></g>' % INK)


FILA = [("p", 60, dict(piani=3, muro="mattone", scuri="#4f8d6a", camini=(.24,))), ("p", 72, dict(piani=4, muro="ocra", hp=23, camini=(.2, .8))), ("p", 47, dict(piani=3, muro="rosa", camini=(.7,), scuri="#5f7f9c")), ("ponte", 50, {}),
        ("p", 82, dict(piani=4, muro="vinaccia", fronte="loggia", hp=25, camini=(.16, .86))), ("p", 50, dict(piani=2, muro="crema", altana=True, camini=(.2,))), ("p", 64, dict(piani=3, muro="cotto", camini=(.75,), scuri="#4f8d6a")), ("canale", 34, {}),
        ("p", 58, dict(piani=4, muro="salmone", hp=22, camini=(.3,))), ("p", 92, dict(piani=3, muro="crema", fronte="portico", hp=25, camini=(.12, .88))), ("p", 52, dict(piani=3, muro="mattone", altana=True, mattoni=True, camini=(.2,))), ("canale", 74, {}),
        ("p", 56, dict(piani=2, muro="ocra", camini=(.7,), scuri="#5f7f9c")), ("p", 78, dict(piani=4, muro="rosa", fronte="loggia", hp=24, camini=(.2, .8))), ("p", 48, dict(piani=3, muro="vinaccia", camini=(.3,))), ("ponte", 52, {}), ("p", 66, dict(piani=3, muro="crema", camini=(.8,), scuri="#4f8d6a")),
        ("p", 86, dict(piani=3, muro="cotto", fronte="portico", hp=25, camini=(.14, .84))), ("p", 50, dict(piani=2, muro="salmone", altana=True, camini=(.2,))), ("canale", 56, {}), ("p", 70, dict(piani=4, muro="ocra", hp=23, camini=(.26,))), ("p", 74, dict(piani=3, muro="mattone", fronte="loggia", camini=(.8,))), ("p", 60, dict(piani=3, muro="rosa", camini=(.2,), scuri="#5f7f9c"))]
GONDOLE = [(92, 470, 66, 1), (268, 455, 56, 1), (858, 438, 60, 1), (1118, 443, 56, -1)]
TORRI = [(300, 21, 131, 1), (612, 17, 138, 2), (866, 20, 146, 2), (1238, 19, 135, 1)]   # cime da 222 in giu': su iPhone SE niente finisce sotto i pulsanti


def citta(larga=1413, basso=603, seme=7):
    f = Foglio(seme); x = -14.0; muri, vuoti = [], []
    for t in TORRI:
        campanile(f, *t)
    for tipo, w, k in FILA:
        if tipo == "p":
            muri.append((x, w, k))
        else:
            vuoti.append((x, w, tipo))
        x += w
    assert x >= larga, x
    for x, w, tipo in vuoti:
        if tipo == "ponte":
            ponte(f, x, x + w)
    for x, w, k in muri:
        palazzo(f, x, w, **k)
    acqua(f, 0, larga, basso, riflessi=[(x, w, MURI[k["muro"]][0]) for x, w, k in muri])
    for x, w, k in muri:                                   # gradini e alghe a pelo d'acqua
        f.p("M%.2f %.2fh%.2f" % (x, ACQUA_Y - .8, w), w=2.0, col="#5e8a6c", opacity=.75); f.rett(x + w / 2 - 7, ACQUA_Y - 1.6, 14, 1.8, PIETRA, FINE) if k.get("fronte") != "portico" else 0
    for x, w, tipo in vuoti:
        c = ("#d8392c", "#2a62c4")[int(x) % 2]
        for q in (-7, w + 6):
            palo(f, x + q, ACQUA_Y + 9, 27, c)
        if tipo == "canale" and w > 60:                    # un pontile basso con una barca coperta
            palo(f, x + w * .36, ACQUA_Y + 6, 19, c); palo(f, x + w * .66, ACQUA_Y + 6, 19, c)
    # da scoprire: bandierine all'inizio, drappi e un gabbiano a meta', un gatto nero verso la fine
    bandierine(f, 352, 336, 448, 344, 9); bandierine(f, 300, 352, 352, 336, 6, ("#ffc62b", "#19b3a5", "#e23b3b", "#8a4fe0"))
    for x, y in ((801, 389.6), (831, 389.6), (1047, 389.6), (1081, 389.6)):
        drappo(f, x, y, 8.6, 11)
    drappo(f, 816, 365.8, 10, 12, "#6a37b8"); gabbiano(f, 899, ACQUA_Y - 18.6, -1); gatto(f, 1138, 335.4, -.95)
    for x, y, L, v in GONDOLE:                             # nei varchi delle case di davanti: accanto a casa, sul ponte, verso il parco
        gondola(f, x, y, L, v); palo(f, x + v * L * .36, y + 2, 25 + (y - ACQUA_Y) * .25, "#2a62c4"); palo(f, x - v * L * .62, y + 1, 23 + (y - ACQUA_Y) * .25, "#d8392c")
    return "".join(f.g), "".join(f.l)


def laguna(larga=846.333, basso=500, seme=3, riva=404.0):
    """Il fondo: isole basse con case e torri sottili, nella foschia; sotto la laguna. Le montagne dietro sono quelle di oggi, piu' lontane."""
    f = Foglio(seme); r = f.r; f.g.append('<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0ea"/><stop offset="1" stop-color="#4aa3cf"/></linearGradient></defs>'); f.p("M0 %.1fH%.1fV%.1fH0Z" % (riva, larga, basso), "url(#lg)"); x = -6.0; m = ("#f3dccb", "#e9c3b0", "#f5e8d2", "#dfb0a2")
    while x < larga + 6:
        if r.random() < .16:                               # alberi bassi
            for k in range(3):
                f.g.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#5a94a6" stroke="#33537f" stroke-width=".35"/>' % (x + k * 4.6, riva - 3.4, r.uniform(3, 4.6)))
            x += 14; continue
        w, h = r.uniform(8, 18), r.uniform(9, 19); f.rett(x, riva - h, w, h, m[int(r.integers(4))], .4, col="#33537f"); f.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x - .8, riva - h, x + 2, riva - h - 3.2, x + w - 2, x + w + .8, riva - h), "#ffffff", .4, col="#33537f"); f.p("M%.1f %.1fH%.1f" % (x - .4, riva - h + .3, x + w + .4), w=.9, col="#d98a70")
        for k in range(int(w / 3.6)):
            for j in range(int((h - 3) / 5)):
                s = "M%.1f %.1fh1.3v2.1h-1.3Z" % (x + 1.7 + k * 3.6, riva - h + 2.6 + j * 5); f.p(s, "#4f709c"); f.luce(s) if r.random() < .3 else 0
        x += w + (r.uniform(8, 26) if r.random() < .16 else 0)
    for x, h in ((92, 46), (236, 38), (402, 52), (560, 40), (706, 48)):
        f.rett(x, riva - h, 5.4, h, "#ecc4ae", .4, col="#33537f"); f.rett(x - .7, riva - h - 5.5, 6.8, 5.8, "#fbf1e2", .4, col="#33537f"); f.p("M%.1f %.1fl3.8 -8l3.8 8Z" % (x - 1.1, riva - h - 5.5), "#ffffff" if h % 4 else "#d98a70", .4, col="#33537f"); f.p("M%.1f %.1fv3" % (x + 2.7, riva - h - 3.8), w=1.4, col="#4f709c")
    f.p("M0 %.1fH%.1f" % (riva + .2, larga), w=.9, col="#33537f", opacity=.7)
    for _ in range(240):
        y = riva + 2 + (basso - riva) * r.random() ** 1.3; q = r.uniform(4, 12); f.p("M%.1f %.1fh%.1f" % (r.uniform(-5, larga), y, q), w=.6, col="#e6f7ff" if r.random() < .6 else "#3a86b4", opacity=.6)
    return "".join(f.g), "".join(f.l)


def grande(cx=430.0, riva=404.0, seme=11):
    """Il campanile che si vede tutto il giorno, sul piano delle montagne: mezzo a quota 430. I tetti davanti arrivano a 266, i pulsanti di iPhone SE scendono a 222:
    la cima sta a 222 e la loggia comincia a 266. Inventato: canna rosa con lesene, loggia ad archi con le cornici bianche, balaustra, cupoletta di piombo sotto la neve, palla d'oro. Accanto una cupola bassa, una torre sottile e case sull'acqua."""
    f = Foglio(seme); I, S = "#1f3557", .52; r = lambda x, y, w, h, c, s=S, **k: f.rett(x, y, w, h, c, s, **({"col": I} | k) if s else k); PIOMBO, PIOMBO_S = "#8fb3c9", "#5f86a3"

    def calotta(x, y, a, h, gonfia=0.0, spicchi=3):         # cupola: neve sopra, piombo a spicchi sotto
        g = a * gonfia; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x - a, y, x - a - g, y - h * .62, x - a * .42, y - h * .92, x, y - h, x + a * .42, y - h * .92, x + a + g, y - h * .62, x + a, y); f.p(s, PIOMBO, S, col=I); i = len(f.g); f.g.append('<clipPath id="k%d"><path d="%s"/></clipPath><g clip-path="url(#k%d)">' % (i, s, i)); f.p("M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x + a * .35, y - h, a, h, -a), PIOMBO_S, 0, opacity=.6)
        for q in range(-spicchi, spicchi + 1):
            f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (x + a * q / spicchi, y, x + a * 1.02 * q / spicchi, y - h * .7, x, y - h), w=.4, col=I, opacity=.7)
        n = 7; b = [y - h * v for v in (.30, .46, .34, .50, .33, .47, .36)]; t = "M%.2f %.2fL%.2f %.2f" % (x - a * 1.3, y - h * 1.2, x - a * 1.3, b[0])
        for q in range(n):
            u = x - a * 1.3 + a * 2.6 * (q + .5) / n; t += "Q%.2f %.2f %.2f %.2f" % (u, b[q] + (1.8 if q % 2 else -.6), u + a * 1.3 / n, b[(q + 1) % n])
        f.p(t + "L%.2f %.2fZ" % (x + a * 1.3, y - h * 1.2), NEVE, S, col=I); f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (x + a * .30, y - h * .86, x + a * .72, y - h * .74, x + a * .80, y - h * .50), w=1.5, col=NEVE_S); f.g.append("</g>"); f.p(s, "none", S, col=I)

    def palla(x, y, q=1.5):
        f.p("M%.2f %.2fv%.2f" % (x, y, -2.4), w=1.0, col=I); f.g.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#ffc62b" stroke="%s" stroke-width=".45"/>' % (x, y - 2.2 - q, q, I))

    # una torre sottile piu' in la': a meta' giornata, sopra i tetti, si legge un profilo di torri e non una sola
    def giu(i, j, q):
        T = '<g transform="translate(0 %.1f)">' % q; f.g[i:] = [T + "".join(f.g[i:]) + "</g>"]; f.l[j:] = [T + "".join(f.l[j:]) + "</g>"]

    vera, riva = riva, riva - 15; i, j = len(f.g), len(f.l); e = cx - 92; r(e - 6, 262, 12, riva - 262, "#f0cf98"); r(e + 2.6, 262, 3.2, riva - 262, "#d9ae6c", 0, opacity=.75); r(e - 7, 260, 14, 2.4, PIETRA, .42); r(e - 5.6, 245, 11.2, 15, PIETRA)
    for q in (-2.6, 2.6):
        g = arco(e + q, 258, 3.1, 10.6, False); f.p(g, "#2c4570", .36, col=I); f.luce(g)
    r(e - 6.8, 243, 13.6, 2.2, PIETRA, .42); f.p("M%.2f 243L%.2f 226L%.2f 243Z" % (e - 6.2, e, e + 6.2), TEGOLA, S, col=I); f.p("M%.2f 238.6L%.2f 225.4L%.2f 236L%.2f 238.2L%.2f 235.6Z" % (e - 4.6, e, e + 4, e + 1.6, e - 1), NEVE, S, col=I); palla(e, 226, 1.1); r(e - 6.4, 300, 12.8, 1.4, PIETRA, .3); giu(i, j, 15)
    # la cupola bassa accanto
    riva = vera - 19; i, j = len(f.g), len(f.l); d = cx + 47; r(d - 25, 286, 50, riva - 286, "#f3e3cc"); r(d - 27, 283.5, 54, 3.2, PIETRA); neve(f, d - 27, d + 27, 283.8, 2.6); r(d - 18.5, 262, 37, 22, PIETRA); r(d + 9.5, 262.4, 8.8, 21, PIETRA_S, 0, opacity=.7)
    for v in (-25, -11.5, 8.5, 22):
        r(d + v, 286.6, 3, riva - 287, PIETRA, .3)
    r(d + 11.5, 286.6, 10.5, riva - 287, "#dcc4ae", 0, opacity=.6); r(d - 27, 318, 54, 2.4, PIETRA); g = "M%.2f 314A8 8 0 0 1 %.2f 314Z" % (d - 8, d + 8); f.p(g, VETRO, .4, col=I); f.luce(g); f.p("M%.2f 314V307M%.2f 314V307" % (d - 3, d + 3), w=1.1, col=PIETRA)
    for q in (-18, 0, 15.5):
        f.p(arco(d + q, 352, 5.4, 21, False), VETRO, .4, col=I)
    for q in range(5):
        g = arco(d - 14 + q * 7, 280.5, 3.8, 13.5, False); f.p(g, VETRO, .4, col=I); f.luce(g) if q in (1, 2, 4) else 0
    r(d - 20, 259.6, 40, 2.8, PIETRA); calotta(d, 259.8, 18.6, 27, .06, 4); r(d - 4, 223, 8, 10.5, PIETRA)
    for q in (-1.9, 1.9):
        g = arco(d + q, 232.4, 2.0, 7.4, False); f.p(g, VETRO, .3, col=I); f.luce(g)
    r(d - 5, 221.6, 10, 1.7, PIETRA); calotta(d, 221.8, 4.4, 6.4, .05, 1); palla(d, 215.6, 1.2); giu(i, j, 19); riva = vera
    # il campanile
    a = 14.0; t = 267.0; r(cx - a, t, 2 * a, riva - t, "#ec9f86"); r(cx + a * .50, t, a * .50, riva - t, "#c97763", 0, opacity=.75)
    for v in (-a, -a * .36, a * .28, a - 1.7):
        r(cx + v, t, 1.9, riva - t, "#fbe3d2", 0, opacity=.95 if v < a * .5 else .7)
    for v in range(3):
        for q in (-.58, .10):
            f.p("M%.2f %.2fh2.2" % (cx + q * a - 1, t + 14 + v * 31 + (6 if q > 0 else 0)), w=.8, col="#c97763")
    for y in (t + 26, t + 66, t + 106):
        r(cx - a - .6, y, 2 * a + 1.2, 1.6, PIETRA, .38); g = arco(cx - .2, y - 7, 2.6, 8.5, False); f.p(g, VETRO, .36, col=I)
    r(cx - a - 2.0, t - 2.2, 2 * a + 4.0, 3.0, PIETRA); neve(f, cx - a - 2.2, cx + a + 2.2, t - 2.0, 1.7, .5)
    b = t - 2.2; h = 21.0; r(cx - a + .4, b - h, 2 * a - .8, h, "#e8896c"); r(cx + a * .60, b - h + .3, a * .37, h - .5, "#bf6450", 0, opacity=.8)
    for q in (-1, 0, 1):                                   # la loggia delle campane
        f.p(arco(cx + q * 8.2, b - 1.2, 7.6, h - 4.0, False), PIETRA, .36, col=I); g = arco(cx + q * 8.2, b - 2.0, 5.4, h - 5.8, False); f.p(g, "#2c4570", .42, col=I); f.luce(g); r(cx + q * 8.2 - 2.7, b - 4.0, 5.4, 2.0, PIETRA, .32)
    c = b - h; r(cx - a - 1.6, c - 2.4, 2 * a + 3.2, 2.8, PIETRA)
    for k in range(9):                                     # la balaustra
        r(cx - a + .2 + k * (2 * a - 1.4) / 8, c - 4.8, 1.0, 2.6, PIETRA, .28)
    r(cx - a - .8, c - 5.8, 2 * a + 1.6, 1.3, PIETRA, .38); m = c - 5.6; calotta(cx, m + .4, a * .74, 12.6, .10, 3); neve(f, cx - a - 1, cx + a + 1, m, 1.4, .5); palla(cx, m - 12.0, 1.5)
    # le case sull'acqua ai piedi, meta' di quelle vicine
    for x, w, k in ((cx - 86, 58, dict(piani=2, muro="ocra")), (cx - 58, 46, dict(piani=3, muro="rosa")), (cx - 36, 44, dict(piani=2, muro="crema"))) + ((cx + 13, 50, dict(piani=2, muro="salmone")), (cx + 37, 62, dict(piani=3, muro="mattone")), (cx + 67, 48, dict(piani=2, muro="ocra"))):
        i, j = len(f.g), len(f.l); palazzo(f, 0, w, **k); T = '<g transform="translate(%.2f %.2f) scale(.5)">' % (x, riva + 1 - ACQUA_Y * .5); f.g[i:] = [T + "".join(f.g[i:]) + "</g>"]; f.l[j:] = [T + "".join(f.l[j:]) + "</g>"]
    f.p("M%.2f %.2fH%.2f" % (cx - 90, riva + 1.4, cx + 96), w=1.8, col="#33537f"); return "".join(f.g), "".join(f.l)
