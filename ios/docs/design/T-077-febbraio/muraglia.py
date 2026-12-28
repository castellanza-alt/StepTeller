"""La Grande Muraglia per l'anno della Capra (T-077): i due piani lontani, disegnati a mano come forme. Di vero c'e' solo la Muraglia (D-087), sulla cresta di `monte`; davanti un villaggio inventato
su un lago. Nessuna lanterna, nessun drago, nessun tempio, nessuna scritta, nessuna persona. Misure e regole come `venezia.py`."""
import numpy as np
from venezia import Foglio, INK, SOTTILE, FINE, NEVE, NEVE_S, arco, neve, acqua
import venezia as V
from parigi import davanti, copri

RIVA, C = V.ACQUA_Y, "#2f4a74"
PIETRA_M, PIETRA_O, PIETRA_L = "#d2b88c", "#a98d64", "#ecdcb8"
LEGNO, LEGNO_S, TEGOLE, TEGOLE_S, TEGOLE_C = "#b5402f", "#85291f", "#6d7f99", "#4c5d79", "#93a5bd"
MURI = dict(calce=("#f6f1e6", "#d9d2c4"), mattone=("#c3c6cc", "#a2a7b2"), terra=("#ecd6b0", "#cfb285"))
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


def pino(f, x, y, h, k=1.0, col=INK):
    """Pino a cuscini, con la neve sopra ogni ramo."""
    f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x, y, x - 2 * k, y - h * .35, x + 2.6 * k, y - h * .6, x, y - h), w=3.0 * k, col=col); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x, y, x - 2 * k, y - h * .35, x + 2.6 * k, y - h * .6, x, y - h), w=1.7 * k, col="#8a5a3f")
    for u, v, w in ((-.34, .42, .40), (.36, .54, .38), (-.24, .72, .34), (.18, .84, .32), (0, 1.02, .26)):
        X, Y, W = x + u * h * .7, y - v * h, w * h * .62; f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (X - W, Y, X - W * 1.05, Y - W * .62, X + W * 1.05, Y - W * .62, X + W, Y, X + W * .5, Y + W * .26, X - W * .5, Y + W * .26, X - W, Y), "#47806a", SOTTILE * k ** .5, col=col); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fQ%.2f %.2f %.2f %.2fT%.2f %.2fZ" % (X - W * .84, Y - W * .20, X - W * .8, Y - W * .62, X + W * .8, Y - W * .62, X + W * .84, Y - W * .20, X + W * .42, Y - W * .02, X, Y - W * .22, X - W * .84, Y - W * .20), NEVE, .4 * k ** .5, col=col)


def susino(f, x, y, h, seme=1, verso=1):
    """Il susino che fiorisce d'inverno."""
    r = np.random.default_rng(seme); T = lambda u, v: (x + verso * u * h, y - v * h); rami = [((0, 0), (-.05, .28), (.10, .46), (.06, .62)), ((.06, .40), (.24, .50), (.34, .66), (.46, .72)), ((.03, .30), (-.18, .46), (-.24, .60), (-.40, .70)), ((.06, .60), (.02, .80), (.14, .92), (.20, 1.0)), ((.06, .60), (-.10, .74), (-.12, .86), (-.20, .96))]; W = (3.4, 2.2, 2.3, 1.7, 1.7); fiori = []
    for c, e in ((INK, 1.2), ("#6b4336", 0)):
        for p, w in zip(rami, W):
            q = [T(*z) for z in p]; f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (*q[0], *q[1], *q[2], *q[3]), w=(w + e) * h / 52, col=c)
    for p in rami[1:]:
        p = np.array(p)
        for t in np.linspace(.35, 1, 6):
            b = (1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * p[2] + t ** 3 * p[3]
            for _ in range(4):
                fiori.append(T(b[0] + r.normal(0, .055), b[1] + r.normal(0, .05)))
    for c, e in ((INK, .5), (None, 0)):
        for i, (u, v) in enumerate(fiori):
            f.g.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (u, v, h * .041 + e, c or ("#ff7f9c", "#ffb3c4", "#f0527a")[i % 3]))
    for u, v in fiori[::3]:
        f.g.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#ffe27a"/>' % (u, v, h * .013))


def tetto(f, x0, x1, y, h, sporge=6.5):
    """Tetto di tegole grigie: le falde s'incurvano e le punte salgono. Sopra la neve."""
    a, b, z = x0 - sporge, x1 + sporge, y - h; c, d = x0 + (x1 - x0) * .13, x1 - (x1 - x0) * .13; m = (x0 + x1) / 2; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fL%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (a, y - 4.6, a + sporge * 1.2, y - 2.4, c - 1, z + h * .42, c, z, d, z, d + 1, z + h * .42, b - sporge * 1.2, y - 2.4, b, y - 4.6, b - sporge * 1.3, y + 1.6, a + sporge * 1.3, y + 1.6, a, y - 4.6); f.p(s, TEGOLE, SOTTILE); i = len(f.g); f.g.append('<clipPath id="t%d"><path d="%s"/></clipPath><g clip-path="url(#t%d)">' % (i, s, i)); n = max(4, int((x1 - x0) / 3.2))
    for k in range(n + 1):
        u = k / n; X0 = a + (b - a) * u; X1 = c + (d - c) * u; f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (X0, y + 1, X1 + (X0 - X1) * .30, y - h * .42, X1, z), w=.5, col=TEGOLE_S)
    k = max(4, int((b - a) / 9)); t = np.linspace(0, 1, k * 6 + 1); g = y - h * np.interp(np.linspace(0, k, len(t)), range(k + 1), f.r.uniform(.30, .62, k + 1)); f.p("M%.2f %.2fL" % (a, z - 8) + "L".join("%.2f %.2f" % q for q in zip(a + (b - a) * t, g)) + "L%.2f %.2fZ" % (b, z - 8), NEVE, SOTTILE); f.p("M" + "L".join("%.2f %.2f" % q for q in zip(a + (b - a) * t, g - 1.0)), w=1.1, col=NEVE_S); f.g.append("</g>"); f.p(s, "none", SOTTILE); q = "M%.2f %.2fQ%.2f %.2f %.2f %.2fH%.2fQ%.2f %.2f %.2f %.2f" % (c - 3.6, z - 3.4, c - 1.0, z - .2, c + 3, z - .6, d - 3, d + 1.0, z - .2, d + 3.6, z - 3.4); f.p(q, w=3.4); f.p(q, w=2.1, col=TEGOLE_C); f.p("M%.2f %.2fH%.2f" % (c + 2, z - 2.2, d - 2), w=1.7, col=NEVE); f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (a + 3, y + .3, m, y + 2.8, b - 3, y + .3), w=1.5, col=INK, opacity=.2)


def grata(f, x, y, w, h, accesa=None):
    """Finestra di legno a graticcio."""
    f.rett(x - w / 2 - .8, y - h - .8, w + 1.6, h + 1.6, LEGNO, FINE); s = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x - w / 2, y - h, w, h, -w); f.p(s, "#e9dcc0", .3); g = "M%.2f %.2fv%.2fM%.2f %.2fv%.2fM%.2f %.2fh%.2fM%.2f %.2fh%.2f" % (x - w / 6, y - h, h, x + w / 6, y - h, h, x - w / 2, y - h * .66, w, x - w / 2, y - h * .33, w); f.p(g, w=.5, col=LEGNO_S)
    if accesa if accesa is not None else f.r.random() < .6:
        f.luce(s); davanti(f, g, .5)


def casa(f, x, w, muro, y=RIVA - 12, h=27.0, tet=17.0, porta=.5, sopra=False):
    """Casa di villaggio: basamento, pali rossi, finestre a graticcio, tetto ricurvo. `sopra`: un piano piu' stretto con la balconata."""
    if sopra:
        a, l = x + w * .15, w * .70; t = y - h - tet + 4; f.rett(a, t - 17, l, 19, MURI[muro][0], SOTTILE)
        for k in range(4):
            f.rett(a + (l - 2) * k / 3, t - 17, 2, 19, LEGNO, FINE)
        for k in range(3):
            grata(f, a + 1 + l * (k + .5) / 3, t - 3.6, l / 3 - 6, 10)
        tetto(f, a, a + l, t - 17, tet * .82, 6)
    c, s = MURI[muro]; f.rett(x, y - h, w, h, c, SOTTILE); f.rett(x + w * .92, y - h, w * .08, h, s, 0, opacity=.7); n = max(2, int(w / 17)); p = w / n
    if muro == "mattone":
        for k in range(1, 6):
            f.p("M%.2f %.2fh%.2f" % (x + .5, y - h + k * 4.4, w - 1), w=.32, col=s)
    j = min(n - 1, int(porta * n))
    for k in range(n):
        q = x + p * (k + .5)
        if k == j:
            f.rett(q - 4.6, y - 17.4, 9.2, 17.4, LEGNO, SOTTILE); f.p("M%.2f %.2fv16" % (q, y - 16.6), w=.5, col=LEGNO_S); f.g.append('<circle cx="%.2f" cy="%.2f" r=".7" fill="#ffc62b"/><circle cx="%.2f" cy="%.2f" r=".7" fill="#ffc62b"/>' % (q - 1.4, y - 8.4, q + 1.4, y - 8.4))
        else:
            grata(f, q, y - 7.2, min(9.4, p - 6), 10.4)
    for k in range(n + 1):
        f.rett(x + (w - 2.2) * k / n, y - h, 2.2, h, LEGNO, FINE)
    f.rett(x - 2, y - 2.0, w + 4, 4.2, "#cfd3da", SOTTILE); neve(f, x - 2.4, x + w + 2.4, y - 1.6, 1.8, .6, 7); tetto(f, x, x + w, y - h + 1.2, tet)


def padiglione(f, x, y, w=38.0):
    """Il chiosco sull'acqua: quattro pali rossi e un tetto a punta."""
    for q in (-.42, -.14, .14, .42):
        f.p("M%.2f %.2fv11" % (x + q * w, y - 1), w=2.4); f.p("M%.2f %.2fv11" % (x + q * w, y - 1), w=1.3, col="#9aa3b2")
    f.rett(x - w / 2 - 2, y - 4, w + 4, 4, "#cfd3da", SOTTILE)
    for q in (-.44, -.17, .17, .44):
        f.rett(x + q * w - 1.1, y - 29, 2.2, 25, LEGNO, FINE)
    f.p("M%.2f %.2fh%.2fM%.2f %.2fh%.2f" % (x - w * .44, y - 11, w * .27, x + w * .17, y - 11, w * .27), w=1.0, col=LEGNO_S); f.p("".join("M%.2f %.2fv7" % (x + v * w * (.17 + .27 * k / 5), y - 11) for v in (-1, 1) for k in range(6)), w=.6, col=LEGNO_S); f.rett(x - w * .46, y - 30, w * .92, 3, LEGNO_S, FINE); z = y - 29; a = w / 2 + 6
    s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fQ%.2f %.2f %.2f %.2fZ" % (x - a, z - 5, x - a * .5, z - 4, x - a * .16, z - 13, x, z - 23, x + a * .16, z - 13, x + a * .5, z - 4, x + a, z - 5, x, z + 6, x - a, z - 5); f.p(s, TEGOLE, SOTTILE); i = len(f.g); f.g.append('<clipPath id="q%d"><path d="%s"/></clipPath><g clip-path="url(#q%d)">' % (i, s, i))
    for k in range(-5, 6):
        f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (x + a * k / 5, z + 3, x + a * k / 5 * .4, z - 6, x, z - 23), w=.5, col=TEGOLE_S)
    f.p("M%.2f %.2fL%.2f %.2fQ%.2f %.2f %.2f %.2fT%.2f %.2fT%.2f %.2fL%.2f %.2fZ" % (x - a, z - 30, x - a, z - 4, x - a * .7, z - 1, x - a * .4, z - 6, x, z - 5, x + a * .5, z - 5, x + a, z - 30), NEVE, SOTTILE); f.g.append("</g>"); f.p(s, "none", SOTTILE); f.g.append('<circle cx="%.2f" cy="%.2f" r="2" fill="#ffc62b" stroke="%s" stroke-width=".5"/>' % (x, z - 24.6, INK))


def ponte(f, x0, x1, su=30.0):
    """Il ponte di pietra ad arco tondo: nell'acqua si specchia e fa un cerchio."""
    m = (x0 + x1) / 2; a, b, y = x0, x1, RIVA; r = (x1 - x0) * .24; q = lambda k: "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fS%.2f %.2f %.2f %.2f" % (a, y - 9 - k, a + (m - a) * .45, y - 11 - k, m - (m - a) * .42, y - su - 9 - k, m, y - su - 9 - k, b - (m - a) * .45, y - 11 - k, b, y - 9 - k)
    f.p(q(0) + "V%.2fH%.2fA%.2f %.2f 0 0 0 %.2f %.2fH%.2fZ" % (y + 1, m + r, r, r * 1.28, m - r, y + 1, a), "#d9d5cc", SOTTILE); s = "M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" % (m - r, y + 1, r, r * 1.28, m + r, y + 1); f.p(s, w=3.8); f.p(s, w=2.7, col="#f4f0e6")
    for k in range(5):
        f.p("M%.2f %.2fh%.2f" % (a + 4 + k * 3, y - 6 + (k % 2) * 3, 7), w=.5, col="#aaa69c"); f.p("M%.2f %.2fh%.2f" % (b - 12 - k * 3, y - 6 + (k % 2) * 3, 7), w=.5, col="#aaa69c")
    f.p(q(6.4), w=2.2); f.p(q(6.4), w=1.1, col="#f4f0e6"); p = np.linspace(0, 1, 13)
    for u in p:                                            # i pilastrini
        t = u * 2 if u <= .5 else (1 - u) * 2; P = [(a, y - 9), (a + (m - a) * .45, y - 11), (m - (m - a) * .42, y - su - 9), (m, y - su - 9)]; X, Y = [(1 - t) ** 3 * P[0][i] + 3 * t * (1 - t) ** 2 * P[1][i] + 3 * t * t * (1 - t) * P[2][i] + t ** 3 * P[3][i] for i in (0, 1)]; X = X if u <= .5 else a + b - X; f.rett(X - 1, Y - 7.6, 2, 7.6, "#f4f0e6", FINE)
    f.p(q(7.6), w=1.9, col=NEVE); f.p(q(.4), w=1.5, col=NEVE)


def barca(f, x, y, L=50, verso=1):
    """Barca di legno con la tenda di stuoia, vuota."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%d 1)">' % (x, y, verso)); a = L / 2; f.p("M%.1f 2.2Q0 5.4 %.1f 2.2" % (-a * .9, a * .9), w=2.6, col="#17506b", opacity=.5); s = "M%.1f -3V-7.5A%.1f 8.4 0 0 1 %.1f -7.5V-3Z" % (-a * .34, a * .34, a * .34); f.p(s, "#d9b06a", SOTTILE)
    for k in (-.2, 0, .2):
        f.p("M%.1f -3v-11.4" % (a * k), w=.6, col="#a97c3e")
    neve(f, -a * .28, a * .28, -14.4, 2.4, .5); f.p("M%.1f -7.6C%.1f -3.4 %.1f -2.8 %.1f -2.8H%.1f C%.1f -2.8 %.1f -4 %.1f -8.6C%.1f -1 %.1f 2.2 %.1f 2.4H%.1fC%.1f 2.2 %.1f -1 %.1f -7.6Z" % (-a, -a * .84, -a * .66, -a * .5, a * .5, a * .7, a * .86, a, a * .96, a * .8, a * .62, -a * .62, -a * .8, -a * .94, -a), "#9a6238", SOTTILE); f.p("M%.1f -.4H%.1f" % (-a * .74, a * .76), w=.6, col="#d9a36a"); f.g.append("</g>")


def gru(f, x, y, k=1.0):
    """Una gru dalla corona rossa, ferma nell'acqua bassa."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f %.2f)">' % (x, y, k, abs(k))); f.p("M-1 0v-11M1.6 0v-11", w=.9, col="#3a3f4d"); f.p("M-8 -10C-7 -16 -1 -18.6 4 -16.4C6 -15.4 6.4 -13 4.6 -11.4C1 -8.6 -5 -8.6 -8 -10Z", "#ffffff", .55); f.p("M-10.6 -7.6C-9.6 -12 -6 -14.6 -2.6 -14C-4.6 -11.4 -7.4 -9 -10.6 -7.6Z", "#27324d", .4); s = "M4 -15.4C8.4 -18 3.4 -23.4 7.4 -27"; f.p(s, w=2.7); f.p(s, w=1.7, col="#ffffff"); f.p("M5.2 -19.4C6 -21.6 5 -24.4 6.8 -26.4", w=1.5, col="#27324d"); f.g.append('<circle cx="7.8" cy="-27.4" r="1.9" fill="#fff" stroke="%s" stroke-width=".5"/>' % INK); f.p("M6.4 -28.4A1.9 1.9 0 0 1 9 -28.8Z", "#e23b3b", 0); f.p("M9.4 -27.8L14 -26.6L9.4 -26.6Z", "#d9b45a", .4); f.g.append("</g>")


def bambu(f, x, y, h, n=6, seme=2):
    r = np.random.default_rng(seme)
    for i in range(n):
        u = x + (i - n / 2) * 3.4 + r.uniform(-1, 1); k = h * r.uniform(.74, 1.05); p = r.uniform(-5, 5); s = "M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (u, y, u, y - k * .6, u + p, y - k); f.p(s, w=2.3); f.p(s, w=1.3, col="#7fae5c")
        for j in range(5):
            t = .42 + .13 * j; X, Y = u + p * t * t, y - k * t; v = 1 if j % 2 else -1; f.p("M%.2f %.2fq%.2f -3 %.2f 1.4q%.2f 1.6 %.2f -1.4Z" % (X, Y, v * 5, v * 9, -v * 5, -v * 9), "#5f9a55", .4)
        f.p("M%.2f %.2fq2 -2.4 5 -.4" % (u + p - 2, y - k), w=1.5, col=NEVE)


def riva(f, x0, x1, seme=5):
    """La sponda: un cordone di neve irregolare con qualche sasso."""
    r = np.random.default_rng(seme); x = np.arange(x0, x1 + 12, 12.0); g = RIVA + r.uniform(-2.0, 3.2, len(x)); s = "M%.1f %.1f" % (x[0], RIVA - 15) + "H%.1f" % x[-1] + "V%.1f" % g[-1] + "".join("Q%.1f %.1f %.1f %.1f" % (x[i] + 6, g[i] + 3.4, x[i - 1], g[i - 1]) for i in range(len(x) - 1, 0, -1)) + "Z"; f.p(s, "#f3f8fd", SOTTILE); f.p("M%.1f %.1f" % (x[-1], g[-1] - 2.4) + "".join("Q%.1f %.1f %.1f %.1f" % (x[i] + 6, g[i] + .6, x[i - 1], g[i - 1] - 2.4) for i in range(len(x) - 1, 0, -1)), w=2.2, col=NEVE_S)
    for _ in range(int((x1 - x0) / 46)):
        u = r.uniform(x0, x1); w = r.uniform(5, 10); y = RIVA + 2.6; f.p("M%.1f %.1fl%.1f %.1fl%.1f %.1fl%.1f %.1fZ" % (u, y, w * .2, -w * .5, w * .5, -w * .12, w * .3, w * .62), "#8d9bb2", SOTTILE); f.p("M%.1f %.1fl%.1f %.1f" % (u + w * .22, y - w * .5, w * .44, -w * .1), w=1.9, col=NEVE)


CASE = [(-12, 66, dict(muro="mattone", porta=.7)), (150, 74, dict(muro="calce", sopra=True)), (238, 54, dict(muro="terra", porta=.2)), (474, 60, dict(muro="mattone", porta=.4)), (548, 92, dict(muro="calce", sopra=True)), (652, 56, dict(muro="terra", porta=.8)),
        (880, 66, dict(muro="calce", porta=.3)), (958, 84, dict(muro="mattone", sopra=True, porta=.5)), (1196, 62, dict(muro="terra", porta=.6)), (1272, 80, dict(muro="calce", sopra=True)), (1366, 60, dict(muro="mattone", porta=.3))]
PONTI = [(66, 140), (1086, 1180)]


def citta(larga=1413, basso=603, seme=31):
    f = Foglio(seme); y = RIVA - 13
    for x, h, s in ((144, 46, 1), (300, 50, 1.1), (456, 44, 1), (722, 52, 1.1), (868, 44, 1), (1058, 54, 1.1), (1188, 40, .9), (1354, 48, 1)):   # dietro le case
        pino(f, x, y + 2, h, s)
    bambu(f, 648, y + 2, 44, 6, 3); bambu(f, 1262, y + 2, 40, 5, 4)
    for x, w, k in CASE:
        casa(f, x, w, **k)
    acqua(f, 0, larga, basso, ("#86c9dc", "#4597b8", "#22607f"), [(x, w, MURI[k["muro"]][0]) for x, w, k in CASE]); r = np.random.default_rng(8); tr = [(-4, 74), (132, 1094), (1172, larga + 4)]
    for a, b in tr:
        riva(f, a, b, int(a) + 9)
    for a, b in PONTI:                                     # sotto il ponte l'acqua rientra
        f.p("M%.1f %.1fH%.1fV%.1fH%.1fZ" % (a + 10, RIVA - 14, b - 10, RIVA + 1, a + 10), "#86c9dc"); f.p("M%.1f %.1fh%.1f" % (a + 10, RIVA - 14, b - a - 20), w=1.2, col=NEVE); m, q = (a + b) / 2, (b - a) * .24; f.p("M%.1f %.1fA%.1f %.1f 0 0 0 %.1f %.1fZ" % (m - q, RIVA + 1, q, q * 1.1, m + q, RIVA + 1), "#a9dbe8", 0, opacity=.55); ponte(f, a, b)
    # da scoprire all'inizio: una capra e il suo capretto su un sasso; le gru sulla riva; i susini in fiore
    f.p("M340 %.1fC344 %.1f 352 %.1f 362 %.1fC370 %.1f 384 %.1f 392 %.1fC402 %.1f 410 %.1f 414 %.1fZ" % (y + 4, y - 12, y - 22, y - 21, y - 27, y - 26, y - 16, y - 13, y - 5, y + 4), "#9aa9bf", SOTTILE); f.p("M392 %.1fC402 %.1f 410 %.1f 414 %.1fH386Z" % (y - 16, y - 13, y - 5, y + 4), "#76879f", 0); neve(f, 350, 392, y - 20.4, 4.0, .7, 8); capra(f, 368, y - 21, 1.25); capra(f, 400, y - 11.5, .78, -1, True)
    susino(f, 322, y + 3, 58, 1); susino(f, 438, y + 3, 50, 2, -1); susino(f, 760, y + 3, 62, 3); susino(f, 1040, y + 3, 50, 4, -1); susino(f, 1174, y + 3, 56, 6); padiglione(f, 824, RIVA + 1, 42); pino(f, 706, y + 4, 34, .9)
    for x, k in ((786, 1.0), (776, -.86)):
        gru(f, x, RIVA + 3, k)
    copri(f)
    for x, z, L, v in ((104, 466, 54, 1), (276, 452, 50, -1), (892, 442, 52, 1), (1130, 448, 50, -1)):
        barca(f, x, z, L, v)
    return "".join(f.g), "".join(f.l)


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
