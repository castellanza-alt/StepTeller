"""La Grande Muraglia per l'anno della Capra (T-077): i due piani lontani, disegnati a mano come forme. Di vero c'e' solo la Muraglia (D-087), sulla cresta di `monte`; davanti
solo natura: colline innevate, pini a punta, rocce, un lago e un ponte di pietra. Niente case, tetti curvi, padiglioni o alberi in fiore: da lontano sembrerebbero giapponesi. Misure e regole come `venezia.py`."""
import numpy as np
from venezia_t077 import Foglio, INK, SOTTILE, FINE, NEVE, NEVE_S, arco, neve, acqua
import venezia_t077 as V

RIVA, C = V.ACQUA_Y, "#2f4a74"
PIETRA_M, PIETRA_O, PIETRA_L = "#d2b88c", "#a98d64", "#ecdcb8"
ROCCIA, ROCCIA_S, ROCCIA_L = "#9aa9bf", "#76879f", "#bcc7d8"
PT = lambda p: "M" + "L".join("%.2f %.2f" % tuple(q) for q in p) + "Z"


def liscia(p, n):
    """Da pochi punti (x, y, scala) a una linea morbida."""
    p = np.array(p, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]; t = np.linspace(0, d[-1], n); m = np.gradient(p, d, axis=0); i = np.clip(np.searchsorted(d, t, "right") - 1, 0, len(p) - 2); h = (d[i + 1] - d[i])[:, None]; u = ((t - d[i])[:, None]) / h
    return (2 * u ** 3 - 3 * u ** 2 + 1) * p[i] + (u ** 3 - 2 * u ** 2 + u) * h * m[i] + (-2 * u ** 3 + 3 * u ** 2) * p[i + 1] + (u ** 3 - u ** 2) * h * m[i + 1]


def muro(f, punti, largo=7.0, alto=10.0, passo=3.3):
    """Il cammino fra due file di merli: si disegna a tratti, dal piu' lontano al piu' vicino. `punti`: mezzo del camminamento (x, y, scala)."""
    L = np.hypot(*np.diff(np.array(punti)[:, :2], axis=0).T).sum(); s0 = float(np.mean([p[2] for p in punti])); n = int(L / (passo * s0)) + 2; q = liscia(punti, n); d = np.gradient(q[:, :2], axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; o = np.stack([-d[:, 1] * .95, d[:, 0] * .62], 1) * (largo / 2 * q[:, 2])[:, None]; A, B = q[:, :2] + o, q[:, :2] - o; tratti = []
    for i in range(n - 1):
        s = q[i, 2]; g = []; giu = np.array([0, alto * s]); su = np.array([0, -2.7 * s]); T = lambda c, w=0, col=C, **k: g.append((c, w, col, k)); lati = sorted(((A, 1), (B, -1)), key=lambda e: e[0][i][1] + e[0][i + 1][1])
        for j, (E, v) in enumerate(lati):                  # prima il lato lontano, poi il camminamento, poi il lato vicino con la sua parete
            a, b = E[i], E[i + 1]; m = a + (b - a) * .56
            if j == 1:
                f_ = [a, b, b + giu, a + giu]; ombra = (b - a)[0] * v < 0 or abs((b - a)[1]) > abs((b - a)[0]) * 1.2; g.append((PT(f_), PIETRA_O if ombra else PIETRA_M, 0, {})); g.append(("M%.2f %.2fL%.2f %.2f" % (*(a + giu * .36), *(b + giu * .36)), "none", .34 * s, {"col": PIETRA_O if not ombra else "#8a7150"})); g.append(("M%.2f %.2fL%.2f %.2f" % (*(a + giu * .7), *(b + giu * .7)), "none", .34 * s, {"col": PIETRA_O if not ombra else "#8a7150"})); g.append(("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (*(a + giu), *(b + giu), *a, *b), "none", .5, {"col": C}))
            g.append((PT([a, m, m + su, a + su]), PIETRA_L if j else PIETRA_M, .42, {"col": C})); g.append(("M%.2f %.2fL%.2f %.2f" % (*(a + su), *(m + su)), "none", .95 * s ** .5, {"col": NEVE}))
            if j == 0:
                g.append((PT([A[i], A[i + 1], B[i + 1], B[i]]), "#f7f4ea", 0, {})); g.append(("M%.2f %.2fL%.2f %.2f" % (*a, *b), "none", .5, {"col": C}))
        tratti.append((max(A[i][1], B[i][1]), g))
    for _, g in sorted(tratti, key=lambda e: e[0]):
        for s, c, w, k in g:
            f.p(s, c, w, **k)


def torre(f, x, y, s=1.0, w=25.0, h=25.0, archi=3, capra_su=False):
    """Torre quadrata: (x, y) e' il mezzo della base. Un lato in luce, uno in ombra, i merli, gli archi delle finestre."""
    w, h = w * s, h * s; q = w * .30; a, b = x - w / 2, x + w / 2; t = y - h; f.p(PT([(b, y), (b + q, y - q * .55), (b + q, t - q * .55), (b, t)]), PIETRA_O, SOTTILE, col=C); f.rett(a, t, w, h, PIETRA_M, SOTTILE, col=C); f.p(PT([(a, t), (b, t), (b + q, t - q * .55), (a + q, t - q * .55)]), "#f7f4ea", .45, col=C)
    for k in range(1, 6):
        f.p("M%.2f %.2fh%.2f" % (a + .6, t + h * k / 6, w - 1.2), w=.34, col=PIETRA_O)
    for k in range(9):
        z = t + h * (int(f.r.integers(0, 6)) + .0) / 6; u = a + w * f.r.uniform(.08, .92); f.p("M%.2f %.2fv%.2f" % (u, z, h / 6), w=.34, col=PIETRA_O)
    for k in range(archi):
        u = a + w * (k + .5) / archi; g = arco(u, t + h * .58, w * .15, h * .33, False); f.p(arco(u, t + h * .58 + .6, w * .15 + 1.4 * s, h * .33 + 1.3 * s, False), PIETRA_L, .34, col=C); f.p(g, "#33456b", .36, col=C); f.luce(g) if k != 1 else 0
    f.p(PT([(b + q * .30, t + h * .52), (b + q * .72, t + h * .52 - q * .23), (b + q * .72, t + h * .28 - q * .23), (b + q * .30, t + h * .28)]), "#33456b", .34, col=C)
    m = 5; p = w / (m * 2 - 1); H = 3.6 * s
    for k in range(3):                                     # i merli del lato in ombra e di dietro
        u = b + q * (k + .1) / 3; f.p(PT([(u, t - (u - b) * .55), (u + q * .2, t - (u + q * .2 - b) * .55), (u + q * .2, t - (u + q * .2 - b) * .55 - H), (u, t - (u - b) * .55 - H)]), PIETRA_O, .4, col=C)
    for k in range(m):
        u = a + q + k * 2 * p; f.rett(u, t - q * .55 - H, p, H, PIETRA_O, .36, col=C); f.p("M%.2f %.2fh%.2f" % (u, t - q * .55 - H, p), w=1.0, col=NEVE)
    if capra_su:
        testa_capra(f, x - w * .01, t - .5, .98 * s)
    f.rett(a - .8 * s, t - .6 * s, w + 1.6 * s, 1.9 * s, PIETRA_L, .45, col=C)
    for k in range(m):
        u = a + k * 2 * p; f.rett(u, t - H - .4 * s, p, H, PIETRA_L, .45, col=C); f.p("M%.2f %.2fh%.2f" % (u - .2, t - H - .5 * s, p + .4), w=1.4 * s, col=NEVE)
    neve(f, a - 1.2, b + 1.2, y - .4, 1.8 * s, .4, 6)


def testa_capra(f, x, y, k=1.0):
    """Da scoprire verso la fine: una capra che si affaccia fra i merli."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f)">' % (x, y, k)); f.p("M-6.4 4C-7.4 -5 -4.6 -9 0 -9S7.4 -5 6.4 4Z", "#fffdf6", .8, col=C)
    for v in (-1, 1):
        s = "M%.1f -15.4C%.1f -21.6 %.1f -22.4 %.1f -18.4C%.1f -15.4 %.1f -14.8 %.1f -17.2" % (v * 2.4, v * 3.6, v * 9.8, v * 10.6, v * 11, v * 7.6, v * 7.8); f.p(s, w=3.6, col=C); f.p(s, w=2.2, col="#d3a765"); f.p("M%.1f -12.4C%.1f -13.8 %.1f -12 %.1f -9.4C%.1f -8.4 %.1f -8.8 %.1f -10Z" % (v * 5.0, v * 8.2, v * 11, v * 11.2, v * 8.8, v * 6.2, v * 5), "#ffd2c2", .7, col=C)
    f.p("M-6 -12.6C-6 -18 6 -18 6 -12.6C6 -7.6 4.6 -2.4 0 -2.4S-6 -7.6 -6 -12.6Z", "#fffdf6", .8, col=C); f.p("M-2.4 -16.6C-1.6 -18.6 1.6 -18.6 2.4 -16.6C1.4 -15.2 -1.4 -15.2 -2.4 -16.6Z", "#f0e6d2", .4, col=C); f.p("M-1.5 -2.6C-1.2 -.4 -.2 1 .2 1.8C.9 .8 1.6 -.8 1.5 -2.6Z", "#e9e2d2", .5, col=C)
    for v in (-1, 1):
        f.g.append('<circle cx="%.1f" cy="-10.8" r="1.55" fill="#1b2338"/><circle cx="%.1f" cy="-11.4" r=".6" fill="#fff"/><circle cx="%.1f" cy="-7.8" r="1.1" fill="#ff9d8c" opacity=".7"/>' % (v * 2.9, v * 2.9 + .4, v * 3.9))
    f.p("M-1.1 -7.4h2.2l-1.1 1.3Z", "#c9615c", .3, col=C); f.p("M-1.8 -5.0Q-.9 -4.0 0 -5.0Q.9 -4.0 1.8 -5.0", w=.5, col=C); f.g.append("</g>")


def capra(f, x, y, k=1.0, verso=1, piccola=False):
    """Una capra bianca di profilo, corna arricciate e barbetta."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f %.2f)">' % (x, y, k * verso, k))
    for q in (-6.4, -3.8, 3.6, 6.0):
        f.p("M%.1f -7v6.4" % q, w=2.3); f.p("M%.1f -7v5.8" % q, w=1.2, col="#efe6d6"); f.p("M%.1f -.9v.8" % q, w=2.0, col="#4a3a34")
    f.p("M-9.2 -11.6C-10.8 -13 -11.4 -15 -10.4 -16.2C-9.4 -15.6 -8.4 -14.6 -7.6 -13.6C-4 -15 2.4 -14.6 5 -14.2L8.4 -19C9 -20.6 11.4 -21.2 13 -20C14.8 -18.8 16.2 -17 16 -15.8C15.6 -14.8 13.4 -14.8 12.4 -15C11.6 -12.4 10.4 -9.6 8.6 -7.4C6 -5.2 -5 -4.8 -7.8 -6.4C-9.6 -7.6 -9.8 -10 -9.2 -11.6Z", "#fffdf6", SOTTILE); f.p("M-6.6 -7.4C-3 -5.8 4 -5.8 7.6 -7.8", w=1.3, col="#dfd5c4")
    if piccola:
        f.p("M11 -20.6l.2 -2.6", w=1.8); f.p("M11 -20.6l.2 -2.4", w=.9, col="#c9a06a")
    else:
        s = "M10.4 -20.6C9.6 -25.4 5 -26 4 -22.6C3.6 -20.4 5.8 -19.4 6.8 -20.8"; f.p(s, w=2.7); f.p(s, w=1.6, col="#c9a06a"); f.p("M13 -15L12.6 -11.6L14.4 -14.8Z", "#e9e2d2", FINE)
    f.p("M9.4 -18.6C7.4 -18.8 6 -17.6 5.8 -16.4C7.2 -16 9 -16.6 9.8 -17.4Z", "#f0c9b4", FINE); f.g.append('<circle cx="12.4" cy="-18" r=".75" fill="%s"/></g>' % INK)


def aquilone(f, x, y, k=1.0):
    """Da scoprire a meta' strada: un aquilone a rombo con la coda di fiocchi, sfuggito a qualcuno."""
    f.g.append('<g transform="translate(%.2f %.2f) rotate(16) scale(%.2f)">' % (x, y, k)); c = "M0 17C7 25 -7 32 0 40S8 54 1 63"; f.p(c, w=1.0, col=C)
    for u, v, a, col in ((2.2, 24, 24, "#ffc62b"), (-2.6, 33, -20, "#2f9fb8"), (1.4, 43, 22, "#e23b3b"), (5.0, 53, -12, "#ffc62b"), (1, 63, 10, "#2f9fb8")):
        f.g.append('<g transform="translate(%.1f %.1f) rotate(%d)">' % (u, v, a)); f.p("M0 0L-4.6 -2.6V2.6ZM0 0L4.6 -2.6V2.6Z", col, .5, col=C); f.g.append("</g>")
    for q, col in (("M0 -15L-11 0H0Z", "#e23b3b"), ("M0 -15L11 0H0Z", "#ffc62b"), ("M0 17L-11 0H0Z", "#ffc62b"), ("M0 17L11 0H0Z", "#e23b3b")):
        f.p(q, col, .45, col=C)
    f.p("M0 -15L11 0L0 17L-11 0Z", "none", .8, col=C); f.p("M0 -15V17M-11 0H11", w=.6, col=C); f.g.append("</g>")


def pino(f, x, y, h):
    """Pino a punta, lo stesso di `monte` visto da vicino: un triangolo coi bordi a denti, la neve in cima e qualche ciuffo bianco."""
    w = h * .30; L = [(0, -1), (-.34, -.62), (-.24, -.64), (-.68, -.30), (-.54, -.33), (-1, 0)]; q = [(x + a * w, y + b * h) for a, b in L]; d = [(2 * x - a, b) for a, b in q[::-1]]; f.p("M%.2f %.2fv%.2f" % (x, y - 1, h * .10), w=h * .075); f.p("M%.2f %.2fv%.2f" % (x, y - 1, h * .09), w=h * .04, col="#7a5442"); f.p(PT(q + d[:-1]), "#4d8474", SOTTILE); f.p(PT([(x + w * .10, y - h * .9)] + d[1:-1] + [(x + w * .30, y)] + [(x + w * .16, y - h * .36)]), "#38685d", 0, opacity=.8); f.p(PT(q + d[:-1]), "none", SOTTILE)
    f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x, y - h, x - w * .30, y - h * .66, x - w * .08, y - h * .72, x + w * .05, y - h * .62, x + w * .16, y - h * .71, x + w * .30, y - h * .66), NEVE, FINE)
    for a, b, l in ((-.62, -.30, .34), (.26, -.32, .36), (-.90, -.015, .42), (.40, -.02, .44)):
        f.p("M%.2f %.2fq%.2f %.2f %.2f 0" % (x + a * w, y + b * h, l * w / 2, -h * .075, l * w), NEVE, FINE)


def roccia(f, x, y, w, h, base="#eef5fc"):
    """Un masso a spigoli, con la neve in testa e al piede."""
    p = [(-.5, 0), (-.42, -.52), (-.16, -.94), (.18, -1), (.40, -.58), (.5, 0)]; q = [(x + a * w, y + b * h) for a, b in p]; f.p(PT(q), ROCCIA, SOTTILE); f.p(PT([q[3], q[4], q[5], (x + w * .14, y), (x + w * .06, y - h * .5)]), ROCCIA_S, 0); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2f" % (*q[2], x - w * .20, y - h * .42, x - w * .32, y), w=.5, col=ROCCIA_S); f.p(PT(q), "none", SOTTILE); neve(f, x - w * .36, x + w * .34, y - h * .84, h * .22 + 1.2, .7, 6)
    f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2fT%.2f %.2fT%.2f %.2fV%.2fH%.2fZ" % (x - w * .62, y + .4, x - w * .46, y - h * .26, x - w * .24, y - h * .10, x + w * .20, y - h * .08, x + w * .62, y + .4, y + 1.4, x - w * .62), base)


def colline(f, punti, nome, cima, piede, ombra, basso):
    """Una fila di colline di neve: la riga, il fianco in ombra a destra di ogni cima, qualche piega. Rende la quota della riga."""
    q = liscia([(a, b, 1) for a, b in punti], 420)[:, :2]; Y = lambda x: float(np.interp(x, q[:, 0], q[:, 1])); s = "M%.1f %.1fL" % (q[0, 0], basso) + "L".join("%.1f %.1f" % tuple(e) for e in q) + "L%.1f %.1fZ" % (q[-1, 0], basso); a = min(b for _, b in punti)
    f.g.append('<defs><linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="0" y1="%.0f" x2="0" y2="%.0f"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient><clipPath id="c%s"><path d="%s"/></clipPath></defs>' % (nome, a, basso, cima, piede, nome, s)); f.p(s, "url(#%s)" % nome); f.g.append('<g clip-path="url(#c%s)">' % nome)
    for (x0, y0), (x1, y1) in zip(punti[:-1], punti[1:]):
        if y1 > y0 + 6:                                    # dalla cima alla valle: il fianco in ombra
            t = np.linspace(x0, x1, 18); d = y1 - y0; f.p("M" + "L".join("%.1f %.1f" % (u, Y(u) - 1) for u in t) + "C%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ" % (x1 - (x1 - x0) * .16, y1 + 9, x0 + (x1 - x0) * .62, y0 + d * .95 + 10, x0 + (x1 - x0) * .44, y0 + d * .7 + 8, x0 + (x1 - x0) * .24, y0 + d * .42 + 8, x0 + (x1 - x0) * .16, y0 + 9, x0, y0 - 1), ombra)
        else:                                              # sul lato in luce una piega della neve
            f.p("M%.1f %.1fq%.1f %.1f %.1f %.1f" % (x0 + (x1 - x0) * .30, Y(x0 + (x1 - x0) * .30) + 15, (x1 - x0) * .18, -3, (x1 - x0) * .36, (y1 - y0) * .22 - 4), w=1.1, col=NEVE_S)
    f.g.append("</g>"); f.p("M" + "L".join("%.1f %.1f" % tuple(e) for e in q), w=SOTTILE); return Y


def ponte(f, x0, x1, su=13.0):
    """Un ponte di pietra semplice: un arco basso, blocchi squadrati, il parapetto liscio con la neve."""
    m, y, r = (x0 + x1) / 2, RIVA, (x1 - x0) * .27; t = np.linspace(0, 1, 25); X = x0 + (x1 - x0) * t; D = y - 13 - su * np.sin(np.pi * t) ** 1.15; arco_ = "A%.2f %.2f 0 0 0 %.2f %.2f" % (r, r * .60, m - r, y + 2)
    s = "M%.2f %.2fL" % (x0, y + 2) + "L".join("%.2f %.2f" % e for e in zip(X, D)) + "L%.2f %.2fH%.2f" % (x1, y + 2, m + r) + arco_ + "Z"; i = len(f.g); f.p(s, "#b7bfcb", SOTTILE); f.g.append('<clipPath id="po"><path d="%s"/></clipPath><g clip-path="url(#po)">' % s)
    for k in range(8):                                     # filari sfalsati
        z = y + 1 - k * 5.2; f.p("M%.1f %.1fH%.1f" % (x0, z, x1), w=.5, col="#8791a3"); f.p("".join("M%.1f %.1fv-5.2" % (u, z) for u in np.arange(x0 + (k % 2) * 5.5, x1, 11.0)), w=.5, col="#8791a3")
    f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 2, r, r * .60, m + r, y + 2), w=9.4, col=INK); f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 2, r, r * .60, m + r, y + 2), w=8.2, col="#cfd5de"); R = lambda a, k: (m - (r + k) * np.cos(a), y + 2 - (r * .60 + k) * np.sin(a))
    f.p("".join("M%.2f %.2fL%.2f %.2f" % (*R(a, 0), *R(a, 4.2)) for a in np.linspace(.12, np.pi - .12, 12)), w=.55, col="#8791a3"); f.g.append("</g>"); f.p("M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 2, r, r * .60, m + r, y + 2), w=SOTTILE); g = lambda k: "M" + "L".join("%.2f %.2f" % e for e in zip(X, D - k))
    f.p(g(0), w=5.6); f.p(g(0), w=4.3, col="#cfd5de"); f.p(g(2.9), w=3.5); f.p(g(3.1), w=2.5, col=NEVE)


def riva(f, x0, x1, seme=5):
    """La sponda: la neve finisce nell'acqua con un orlo morbido e qualche sasso."""
    r = np.random.default_rng(seme); x = np.arange(x0, x1 + 24, 24.0); x[-1] = x1; q = liscia([(a, RIVA + b, 1) for a, b in zip(x, r.uniform(-1.6, 3.4, len(x)))], len(x) * 8)[:, :2]; o = "L".join("%.1f %.1f" % tuple(e) for e in q); f.p("M%.1f %.1fL" % (q[0, 0], RIVA - 2) + o + "L%.1f %.1fZ" % (q[-1, 0], RIVA - 2), PIEDE); f.p("M" + "L".join("%.1f %.1f" % (a, b - 1.7) for a, b in q), w=2.0, col=NEVE_S); f.p("M" + o, w=SOTTILE)
    for _ in range(int((x1 - x0) / 52)):
        u = r.uniform(x0 + 8, x1 - 8); w = r.uniform(7, 14); roccia(f, u, RIVA + 3.4, w, w * .55, "#a9dbe8")


PIEDE = "#e3edf8"
LONTANE = [(-20, 372), (58, 350), (142, 380), (226, 360), (300, 388), (392, 366), (470, 346), (566, 380), (652, 352), (742, 384), (806, 362), (880, 392), (968, 354), (1052, 382), (1136, 346), (1226, 382), (1304, 352), (1384, 380), (1440, 366)]
VICINE = [(-20, 398), (30, 388), (108, 408), (184, 384), (270, 409), (350, 396), (440, 408), (530, 384), (618, 408), (700, 386), (790, 402), (838, 409), (960, 409), (1012, 388), (1096, 408), (1180, 386), (1262, 408), (1340, 386), (1440, 402)]
PONTE = (838, 960)


def citta(larga=1413, basso=603, seme=31):
    """Le colline davanti alla Muraglia e il lago. Niente finestre: di notte qui non si accende nulla."""
    f = Foglio(seme); r = f.r; y = RIVA - 13; Y = colline(f, LONTANE, "lo", "#f4f9fe", "#bcd5ee", "#a9c6e4", RIVA + 2)
    for x, n in ((22, 3), (88, 2), (196, 3), (262, 2), (428, 3), (500, 4), (616, 3), (690, 2), (780, 3), (838, 2), (936, 3), (1004, 3), (1104, 3), (1172, 4), (1276, 3), (1336, 2), (1396, 3)):   # boschetti sulle colline lontane
        for u in sorted(range(n), key=lambda k: -abs(k - n / 2)):
            z = x + (u - (n - 1) / 2) * 11 + r.uniform(-2, 2); pino(f, z, Y(z) + r.uniform(3, 9), r.uniform(19, 29))
    for x, w in ((132, 26), (318, 20), (580, 24), (742, 18), (1064, 26), (1238, 20)):
        roccia(f, x, Y(x) + 9, w, w * .62)
    acqua(f, 0, larga, basso, ("#86c9dc", "#4597b8", "#22607f"), [(x, w, c) for x, w, c in ((10, 60, NEVE), (150, 70, NEVE), (336, 82, ROCCIA), (500, 70, NEVE), (670, 66, NEVE), (846, 34, "#b7bfcb"), (920, 34, "#b7bfcb"), (980, 70, NEVE), (1150, 66, NEVE), (1310, 66, NEVE))]); Z = colline(f, VICINE, "vi", "#ffffff", PIEDE, "#c6daef", RIVA + 1)
    a, b = PONTE; f.p("M%.1f %.1fH%.1fV%.1fH%.1fZ" % (a + 6, RIVA - 9, b - 6, RIVA + 2, a + 6), "#86c9dc"); f.p("M%.1f %.1fh%.1f" % (a + 6, RIVA - 9, b - a - 12), w=1.4, col=NEVE)
    riva(f, -4, a + 14, 9); riva(f, b - 14, larga + 4, 12)
    for x, h in ((-2, 40), (14, 52), (66, 36), (148, 38), (168, 60), (190, 48), (208, 34), (300, 42), (458, 38), (508, 54), (530, 62), (556, 40), (664, 36), (684, 50), (708, 60), (768, 38), (812, 52), (828, 38), (988, 58), (1010, 44), (1026, 34), (1078, 38), (1146, 40), (1166, 50), (1188, 63), (1240, 36), (1318, 58), (1340, 46), (1400, 50)):
        pino(f, x, min(Z(x) + 5, RIVA - 3), h)
    for x, w in ((100, 30), (274, 24), (628, 32), (744, 24), (1098, 34), (1212, 22), (1286, 28)):
        roccia(f, x, RIVA - 3, w, w * .66)
    # da scoprire all'inizio: una capra e il suo capretto su un sasso; a meta' una capra che passa il ponte
    f.p("M340 %.1fC344 %.1f 352 %.1f 362 %.1fC370 %.1f 384 %.1f 392 %.1fC402 %.1f 410 %.1f 414 %.1fZ" % (y + 9, y - 12, y - 22, y - 21, y - 27, y - 26, y - 16, y - 13, y - 5, y + 9), ROCCIA, SOTTILE); f.p("M392 %.1fC402 %.1f 410 %.1f 414 %.1fH386Z" % (y - 16, y - 13, y - 5, y + 9), ROCCIA_S, 0); f.p("M332 %.1fQ344 %.1f 356 %.1fT386 %.1fT420 %.1fV%.1fH332Z" % (y + 9.4, y + 3, y + 6, y + 6, y + 9.4, y + 10.6), "#e9f1fa"); neve(f, 350, 392, y - 20.4, 4.0, .7, 8); capra(f, 368, y - 21, 1.25); capra(f, 400, y - 11.5, .78, -1, True)
    capra(f, 906, RIVA - 29.0, 1.2, -1); ponte(f, a, b); return "".join(f.g), "".join(f.l)


CRESTA = [(-14, 322, .8), (30, 304, .82), (84, 288, .85), (128, 300, .85), (176, 288, .88), (222, 262, .9), (262, 250, .92), (300, 244, .95), (344, 256, .95), (388, 264, .95), (437, 247, 1), (480, 254, .95), (524, 268, .95), (566, 264, .95), (606, 256, .95), (646, 251, .95), (696, 265, .92), (748, 284, .9), (800, 272, .88), (862, 254, .85)]
SERPE_1 = [(300, 250, .95), (322, 272, 1.05), (306, 292, 1.18), (262, 304, 1.3), (232, 322, 1.45), (252, 346, 1.65), (306, 362, 1.85), (340, 386, 2.05), (330, 420, 2.3)]
SERPE_2 = [(437, 252, 1), (462, 276, 1.05), (510, 290, 1.18), (548, 304, 1.3), (540, 326, 1.48), (490, 340, 1.65), (462, 362, 1.85), (486, 388, 2.05), (540, 420, 2.3)]


COSTONI = [(40, 50, 130, 26), (110, 60, 130, 34), (176, 54, 130, 30), (232, 50, 150, 30), (330, 74, 170, 36), (392, 60, 160, 26), (470, 56, 150, 34), (590, 70, 160, 30), (672, 74, 160, 34), (748, 60, 130, 30), (816, 64, 150, 34)]


def cresta(larga=846.333, basso=500, seme=17):
    """La montagna su cui corre la Muraglia: neve, costoni in ombra, pini, e le torri. Le cime delle torri stanno a 222: su iPhone SE niente finisce sotto i pulsanti."""
    f = Foglio(seme); r = f.r; q = liscia(CRESTA, 220); q[:, 1] += 6; s = "M%.1f %.1fL" % (q[0, 0], basso) + "L".join("%.1f %.1f" % (a, b) for a, b in q[:, :2]) + "L%.1f %.1fZ" % (q[-1, 0], basso); f.p(s, "#e9f3fc", SOTTILE, col=C); i = len(f.g); f.g.append('<clipPath id="cr"><path d="%s"/></clipPath><g clip-path="url(#cr)">' % s); Y = lambda x: float(np.interp(x, q[:, 0], q[:, 1]))
    f.g.append('<defs><linearGradient id="nv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#e3effb"/><stop offset="1" stop-color="#b9d4ef"/></linearGradient></defs>'); f.p("M0 230H%.1fV430H0Z" % larga, "url(#nv)")
    for x, w, h, p in COSTONI:                             # ogni costone ha un filo in luce e un fianco in ombra che scende a denti
        y = Y(x) + 6; n = 9; t = np.linspace(0, 1, n); filo = [(x + p * u + (4.2 if k % 2 else -2.4) * (u > 0), y + h * u) for k, u in enumerate(t)]; fianco = [(x + p * u + w * u ** .8 * (.72 + .28 * (k % 2)) + 2, y + h * min(1, u * 1.02 + (.05 if k % 2 else 0))) for k, u in enumerate(t)]
        f.p(PT(filo + fianco[::-1]), "#9dbfe2", 0); f.p(PT([filo[k] for k in range(2, n)] + [((a + c) / 2 - 2, (b + d) / 2) for (a, b), (c, d) in zip(filo[2:], fianco[2:])][::-1]), "#7fa5d1", 0, opacity=.85); f.p("M" + "L".join("%.1f %.1f" % e for e in filo), w=.75, col="#54779f")
    for _ in range(24):                                    # rocce che spuntano dalla neve
        x = r.uniform(0, larga); y = Y(x) + r.uniform(16, 150); w = r.uniform(5, 13); f.p("M%.1f %.1fl%.1f -3.2l%.1f 1.4l%.1f 3.4l%.1f 1.6Z" % (x, y, w * .35, w * .35, w * .3, -w * .6), "#7088ad", .35, col=C)
    f.g.append("</g>")
    for _ in range(64):                                    # pini piccoli sui fianchi
        x = r.uniform(2, larga); y = Y(x) + r.uniform(22, 140); k = .40 + .30 * (y - 270) / 150
        if min(np.hypot(*(liscia(z, 60)[:, :2] - (x, y - 6)).T).min() for z in (SERPE_1, SERPE_2)) > 17:
            f.p("M%.1f %.1fl%.1f %.1fl%.1f %.1fZ" % (x - 7 * k, y, 7 * k, -20 * k, 7 * k, 20 * k), "#4d8474", .42, col=C); f.p("M%.1f %.1fl%.1f %.1fl%.1f %.1fl%.1f %.1fl%.1f %.1fZ" % (x - 3.4 * k, y - 10.5 * k, 3.4 * k, -9.8 * k, 3.4 * k, 9.8 * k, -2.0 * k, -2.0 * k, -2.0 * k, 2.6 * k), NEVE, .3, col=C)
    muro(f, CRESTA)
    for x, k, c in ((84, .86, False), (176, .7, False), (524, .72, False), (748, .8, False)):
        torre(f, x, Y(x) + 5, k, 24, 24, 2)
    for z in (SERPE_1, SERPE_2):
        muro(f, z)
    torre(f, 300, 254, .98); torre(f, 437, 256, 1.04); torre(f, 646, 260, .98, capra_su=True); torre(f, 236, 334, 1.45, 24, 25); torre(f, 545, 326, 1.45, 24, 25); aquilone(f, 506, 237, .74); return "".join(f.g), "".join(f.l)
