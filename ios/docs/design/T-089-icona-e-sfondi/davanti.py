"""La fila davanti di Parigi (T-089), piano `case`: botteghe basse (botteghe.py), lungosenna coi banchi dei libri, ponte di pietra, edicola, colonna, giardino.
python davanti.py [giorno sera notte] -> t089/parigi/case-<luce>.png, 3 px per punto, largo 2206,667 come quello di oggi.
Le x sono punti dell'immagine (mondo + 80). Tetti a quota 344: sopra e fra le case si vede la torre."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); S46 = "/Volumes/SSD/Temp/NEAT/t077/sorgenti/ios/docs/design/T-046-citta"; sys.path[:0] = [QUI, S46]
import cv2, numpy as np
import citta as C, strada as M, piani as MO, neve as N
from fogli import rendi, scrivi, accendi, sopra
T = "/Volumes/SSD/Temp/NEAT/t089/"; C.per_app(); C.T = T; C.Y0, C.Y1, C.X0 = 0, 672, 0; M.S = 3.0; S = 3.0; LARGO = 2206.667; TERRA = 602.0
LARGA = 155.0
CASE = [("bistrot", 12), ("libri", 167), ("fiori", 322), ("caffe", 770), ("rosa", 925), ("bordo", 1507.7), ("blu", 1662.7), ("senape", 2070)]
LEGNO = dict(bistrot=(8, 34, .45), libri=(120, 172, .30), fiori=(200, 226, .40), caffe=(350, 20, .60), rosa=(330, 356, .25), bordo=(338, 6, .45), senape=(34, 48, .62), blu=(196, 230, .40))      # la tinta del legno di ogni bottega: di notte telai e porte restano scuri
ALBERI = [(690, .140, 1), (1816, .160, 5), (1950, .145, 7)]
SIEPI = [(-60, 1.0, 1), (1838, .92, 2), (1905, .80, 3), (1968, .95, 4), (2030, .85, 5)]
LAMPIONI = [(478, .19), (752, .19), (1078, .19), (1484, .19), (1834, .19), (2050, .19)]
CUORI = True                                                                          # San Valentino: ghirlande, vetrine e palloncini (cuori.py)
INK, NEVE, NEVE_S = "#141416", "#fcfeff", "#bcd6f0"


class Foglio:
    """Forme in punti; `g` il disegno, `l` i vetri accesi."""
    def __init__(self, seme): self.g, self.l, self.c, self.r = [], [], [], np.random.default_rng(seme)
    def p(self, d, fill="none", w=0, col=INK, **k): self.g.append('<path d="%s" fill="%s"%s %s/>' % (d, fill, ' stroke="%s" stroke-width="%.2f" stroke-linejoin="round" stroke-linecap="round"' % (col, w) if w else "", " ".join('%s="%s"' % (a.replace("_", "-"), b) for a, b in k.items())))
    def r_(self, x, y, w, h, fill, s=1.2, **k): self.p("M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x, y, w, h, -w), fill, s, **k)
    def tondo(self, x, y, r, fill, s=1.0, col=INK, ry=None): self.g.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" stroke="%s" stroke-width="%.2f"/>' % (x, y, r, ry or r, fill, col, s))
    def luce(self, d): self.l.append('<path d="%s"/>' % d)
    def neve(self, x0, x1, y, alto, giu=.6, passo=9.0):
        n = max(3, int((x1 - x0) / passo)); t = np.linspace(0, 1, n * 7 + 1); x = x0 + (x1 - x0) * t; c = np.clip(np.minimum(t, 1 - t) * (x1 - x0) / alto, 0, 1) ** .5; q = np.linspace(0, n + 2, len(t)); f = lambda k: np.interp(q, range(n + 3), k); lis = lambda v: np.convolve(np.pad(v, 3, "edge"), np.ones(7) / 7, "valid")
        su = y - alto * c * lis(f(self.r.uniform(.62, 1, n + 3))); gi = y + giu * alto * c * lis(f(self.r.uniform(0, 1, n + 3)) ** 1.5); z = lambda a, b: "L".join("%.2f %.2f" % e for e in zip(a, b)); self.p("M" + z(x, su) + "L" + z(x[::-1], gi[::-1]) + "Z", NEVE, .9); m = gi - alto * .28 * c; self.p("M" + z(x[4:-4], m[4:-4]), w=alto * .24, col=NEVE_S)


def parapetto(f, x0, x1, y=562.0):
    """Il muretto di pietra del lungosenna: conci, cordolo, neve."""
    f.r_(x0, y, x1 - x0, TERRA - y + 2, "#e9d9b8"); f.r_(x0, TERRA - 12, x1 - x0, 14, "#c9b48a", 0, opacity=.55); n = 3; h = (TERRA - y - 2) / n
    for k in range(n):
        q = y + 3 + k * h; f.p("M%.2f %.2fH%.2f" % (x0 + 1, q + h, x1 - 1), w=.7, col="#a08a5f") if k < n - 1 else None
        for x in np.arange(x0 + 12 + (k % 2) * 15, x1 - 4, 30.0): f.p("M%.2f %.2fv%.2f" % (x, q + 1, h - 1), w=.7, col="#a08a5f")
    f.r_(x0 - 1.5, y - 5, x1 - x0 + 3, 7.5, "#f7ecd3"); f.p("M%.2f %.2fH%.2f" % (x0 + 1, y + 4.4, x1 - 1), w=2.2, col="#8f7a50", opacity=.35); f.neve(x0 - 2, x1 + 2, y - 4.6, 4.2, .55, 13)


def stampa(f, n, x, y, w, h, c, d="#26406e"):
    """Un disegnino da manifesto, mai una persona ne' una parola: 0 sole sul mare, 1 barca a vela, 2 fiore nel vaso, 3 monti."""
    X, Y = lambda u: x + w * u, lambda v: y + h * v; z = lambda q: "M" + "L".join("%.2f %.2f" % (X(u), Y(v)) for u, v in q) + "Z"
    if n == 0: f.tondo(X(.5), Y(.46), w * .27, c, 0); f.p(z(((.0, .56), (1, .56), (1, 1), (.0, 1))), d, 0); f.p("M%.2f %.2fH%.2f" % (X(.32), Y(.70), X(.68)), w=h * .05, col=c)
    elif n == 1: f.p(z(((.54, .14), (.54, .66), (.90, .66))), c, 0); f.p(z(((.46, .24), (.46, .66), (.14, .66))), d, 0); f.p(z(((.10, .72), (.90, .72), (.74, .86), (.26, .86))), c, 0)
    elif n == 2: f.p("M%.2f %.2fV%.2f" % (X(.5), Y(.40), Y(.66)), w=w * .07, col="#3f8a4d"); [f.tondo(X(.5 + .17 * np.cos(k * 1.257 - 1.57)), Y(.34) + w * .17 * np.sin(k * 1.257 - 1.57), w * .11, c, 0) for k in range(5)]; f.tondo(X(.5), Y(.34), w * .09, "#fff3d8", 0); f.p(z(((.30, .64), (.70, .64), (.62, .90), (.38, .90))), d, 0)
    else: f.p(z(((.06, .88), (.38, .34), (.60, .88))), d, 0); f.p(z(((.40, .88), (.68, .48), (.94, .88))), c, 0); f.tondo(X(.76), Y(.24), w * .10, c, 0)


def banco(f, x, w=66.0, y=557.0, verde=("#2f7a58", "#1f5a40", "#4b9a76")):
    """Il banco dei libri usati sul parapetto: cassa verde aperta, coperchio alzato, libri e stampe senza una parola."""
    a, b, c = verde; f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x + 1, y - 17, x - 3, y - 45, x + w + 3, x + w - 1, y - 17), b, 1.3); f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x + 4, y - 18, x + 1, y - 42, x + w - 1, x + w - 4, y - 18), "#17452f", .7); f.neve(x - 4, x + w + 4, y - 44.6, 4.2, .5, 11)
    for i, q in enumerate(np.arange(x + 5, x + w - 13, 14.4)):                      # le stampe appese dentro il coperchio
        s, t = [("#ffe9b0", "#e2523d"), ("#dcebf7", "#3b74b8"), ("#f7d9d0", "#5a9a62"), ("#fff6e2", "#d79a2e")][(i + int(x)) % 4]; f.r_(q, y - 40, 10.5, 14.5, s, .7); stampa(f, (i + int(x) // 80) % 4, q, y - 40, 10.5, 14.5, t)
    z = x + 3.5
    while z < x + w - 6:                                                              # i libri, di taglio
        l, h = f.r.uniform(2.4, 4.4), f.r.uniform(9, 14.5); f.r_(z, y - 16 - h * .62, l, h, ("#c9362c", "#2f66b2", "#e0a42c", "#f4ead2", "#3f8f6b", "#7a4a8c", "#d9743b", "#1f3f73")[int(f.r.integers(8))], .7); f.p("M%.2f %.2fh%.2f" % (z + .5, y - 13 - h * .62, l - 1), w=.7, col="#fff3cf", opacity=.7); z += l
    f.r_(x, y - 17, w, 17, a, 1.3); f.r_(x + 1, y - 16.4, w - 2, 3.4, c, 0); f.p("M%.2f %.2fv15M%.2f %.2fv15" % (x + w / 3, y - 16, x + 2 * w / 3, y - 16), w=.8, col=b); f.r_(x + 1, y - 4, w - 2, 3.4, b, 0, opacity=.55)
    for q in (x + 6, x + w - 6): f.p("M%.2f %.2fv5" % (q, y), w=2.4)


def edicola(f, x, y=TERRA, k=1.0):
    """Il chiosco dei giornali: verde, tetto a cupola con le scaglie, riviste a colori senza scritte."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f)">' % (x, y, k)); i = len(f.l); f.r_(-32, -84, 64, 84, "#2f7a58", 1.4); f.r_(20, -84, 12, 84, "#1f5a40", 0, opacity=.6); s = "M-27 -76h54v44h-54Z"; f.p(s, "#e9c98e", 1.1); f.luce(s)
    for r, y0 in enumerate((-74, -60, -46)):
        for j in range(6):
            q = -25.4 + j * 8.6; c = ("#d8372d", "#2f66b2", "#f2c14a", "#f7efe0", "#59a37a", "#e98fa6", "#7a4a8c", "#f0873a")[(j * 3 + r * 5) % 8]; f.r_(q, y0, 7.4, 11.4, c, .7); f.tondo(q + 3.7, y0 + 6.4, 2.0, "#fff3d8" if (j + r) % 3 else "#26324e", 0); f.p("M%.2f %.2fh4.8" % (q + 1.3, y0 + 2.4), w=1.1, col="#fff" if c != "#f7efe0" else "#d8372d", opacity=.85)
    f.r_(-34, -33, 68, 6, "#f4e6c6", 1.1); f.r_(-28, -23, 24, 18, "#3b8c67", .9); f.r_(4, -23, 24, 18, "#3b8c67", .9); f.r_(-35, -4, 70, 5, "#1f5a40", 1.1)
    for j, c in enumerate(("#d8372d", "#f7efe0", "#2f66b2", "#f2c14a")): f.r_(-30 + j * 15.4, -37, 12, 5, c, .7)
    f.p("M-44 -82L-36 -94H36L44 -82Z", "#3b8c67", 1.4); f.p("".join("M%.1f -82q3.7 6 7.33 0" % (-44 + n * 7.33) for n in range(12)), "#f4e6c6", 1.0); f.p("M-34 -94C-32 -118 -14 -128 0 -129C14 -128 32 -118 34 -94Z", "#2f7a58", 1.4)
    for a, h in ((30, -100), (27, -108), (21, -116)): n = int(a / 4); f.p("".join("M%.1f %dq%.1f 4.4 %.1f 0" % (-a + 2 * a * m / n, h, a / n, 2 * a / n) for m in range(n)), w=.8, col="#184a33")
    f.g.append('<g transform="translate(0 -110)">'); f.p("M-24 -1.5C-20 -12 -9 -18.4 0 -19.4C9 -18.4 20 -12 24 -1.5C18 2 14 -3 8 0.5C2 4 -3 -2 -10 1C-15 3 -19 1.5 -24 -1.5Z", NEVE, 1.0); f.p("M-19 -3C-13 -1 -10 -4 -3 -2.5C3 -1 8 -4 18 -3", w=1.8, col=NEVE_S); f.g.append("</g>"); f.p("M0 -129v-8", w=3.4); f.p("M0 -129v-8", w=1.4, col="#4b9a76"); f.tondo(0, -139, 3.2, "#f2c14a", 1.0); f.neve(-45, -30, -86, 3.4, .5, 5); f.neve(30, 45, -86, 3.4, .5, 5); f.g.append("</g>")
    f.l[i:] = ['<g transform="translate(%.2f %.2f) scale(%.2f)">%s</g>' % (x, y, k, "".join(f.l[i:]))]


def colonna(f, x, y=TERRA, k=1.0):
    """La colonna dei manifesti: solo figure a colori, nessuna scritta."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f)">' % (x, y, k)); f.r_(-21, -9, 42, 10, "#1f5a40", 1.3); f.r_(-18, -112, 36, 103, "#f3e4c3", 1.4)
    for n, (x0, y0, w, h, c, q) in zip((0, 2, 1, 3, 1, 2), ((-17, -110, 21, 34, "#e2523d", "#ffd98a"), (4, -110, 13, 34, "#2f66b2", "#f7efe0"), (-17, -76, 14, 32, "#f2c14a", "#26324e"), (-3, -76, 20, 32, "#59a37a", "#fff3d8"), (-17, -44, 22, 34, "#26324e", "#e98fa6"), (5, -44, 12, 34, "#e98fa6", "#c9362c"))): f.r_(x0, y0, w, h, c, .8); stampa(f, n, x0, y0, w, h, q, "#fff3d8" if c in ("#e2523d", "#2f66b2", "#26324e", "#59a37a") else "#26324e")
    f.r_(9, -112, 9, 103, "#141a2a", 0, opacity=.18); f.r_(-17, -112, 4, 103, "#fff", 0, opacity=.22); f.r_(-22, -120, 44, 9, "#2f7a58", 1.3); f.p("".join("M%.1f -111q3 4.6 6 0" % (-21 + n * 6) for n in range(7)), "#4b9a76", .9); f.p("M-19 -120C-19 -136 -8 -140 0 -150C8 -140 19 -136 19 -120Z", "#2f7a58", 1.4); f.p("M8 -121C10 -134 5 -139 1 -146C8 -139 17 -135 17.6 -121Z", "#1f5a40", 0)
    f.p("M-17 -127C-15 -136 -7 -140 0 -149C7 -140 15 -136 17 -127C12 -124 9 -129 4 -126C-1 -123 -5 -129 -10 -126C-13 -124 -15 -125 -17 -127Z", NEVE, 1.0); f.p("M-12 -129C-7 -131 -3 -128 2 -129.6C7 -131 10 -129 13 -129.6", w=1.7, col=NEVE_S); f.p("M0 -149v-7", w=2.6); f.tondo(0, -157, 2.6, "#f2c14a", 1.0); f.neve(-23, 23, -119.4, 2.6, .3, 7); f.g.append("</g>")


def globi(f, x, y, h=62.0, luce=True):
    """Il lampione del ponte: tre globi di vetro su un fusto di ferro."""
    f.p("M%.2f %.2fV%.2f" % (x, y, y - h), w=5.0); f.p("M%.2f %.2fV%.2f" % (x, y, y - h), w=2.5, col="#3d4c63"); f.r_(x - 5.5, y - 9, 11, 9, "#33425a", 1.1); f.r_(x - 4, y - 14, 8, 5, "#4b5c78", 1.0); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fM%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x, y - h + 6, x - 5, y - h + 14, x - 15, y - h + 12, x - 15, y - h + 2, x, y - h + 6, x + 5, y - h + 14, x + 15, y - h + 12, x + 15, y - h + 2), w=3.2)
    for u, v in ((-15, -4), (15, -4), (0, -12)):
        r = 6.4 if u else 7.4; f.r_(x + u - 3, y - h + v + 5, 6, 3, "#33425a", .9); f.tondo(x + u, y - h + v, r, "#fdf6df", 1.2); f.tondo(x + u - 2, y - h + v - 2, r * .32, "#ffffff", 0); f.neve(x + u - r * .8, x + u + r * .8, y - h + v - r * .66, 3.2, .3, 4); f.luce("M%.2f %.2fa%.2f %.2f 0 1 0 %.2f 0a%.2f %.2f 0 1 0 %.2f 0Z" % (x + u - r + .7, y - h + v, r - .7, r - .7, 2 * r - 1.4, r - .7, r - .7, -2 * r + 1.4)) if luce else None


def ponte(f, x0, x1):
    """Il ponte di pietra sulla Senna: tre archi larghi, conci a raggiera, parapetto con la neve. Sotto gli archi si vede l'acqua del piano dietro."""
    n, sp = 3, 26.0; L = (x1 - x0 - sp * (n + 1)) / n; mz = (x0 + x1) / 2; su = lambda x: 534 - 13 * (1 - ((x - mz) / ((x1 - x0) / 2)) ** 2); arco = lambda i: (x0 + sp + i * (L + sp), x0 + sp + i * (L + sp) + L); xs = np.linspace(x0, x1, 41)
    corpo = "M%.2f %.2fL" % (x0, TERRA + 3) + "L".join("%.2f %.2f" % (x, su(x)) for x in xs) + "L%.2f %.2f" % (x1, TERRA + 3); H = lambda a: 40 + 8 * (1 - abs(a - mz) / ((x1 - x0) / 2))
    for i in range(n - 1, -1, -1): a, b = arco(i); h = H((a + b) / 2); corpo += "H%.2fV%.2fC%.2f %.2f %.2f %.2f %.2f %.2fV%.2f" % (b, TERRA - 8, b - 4, TERRA - 8 - h * 1.28, a + 4, TERRA - 8 - h * 1.28, a, TERRA - 8, TERRA + 3)
    f.p(corpo + "Z", "#e6d7b6", 1.5); f.g.append('<clipPath id="pt"><path d="%s"/></clipPath><g clip-path="url(#pt)">' % (corpo + "Z"))
    for k in range(9):
        y = 541 + k * 8; f.p("M%.2f %.2fH%.2f" % (x0, y, x1), w=.6, col="#a99468")
        for x in np.arange(x0 + (k % 2) * 9, x1, 18.0): f.p("M%.2f %.2fv8" % (x, y), w=.6, col="#a99468")
    f.r_(x0, TERRA - 16, x1 - x0, 20, "#8e8a68", 0, opacity=.40)
    for i in range(n):                                                                # la ghiera e la sua ombra
        a, b = arco(i); h = H((a + b) / 2); m = (a + b) / 2; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (a, TERRA - 8, a + 4, TERRA - 8 - h * 1.28, b - 4, TERRA - 8 - h * 1.28, b, TERRA - 8); f.p(s, w=17, col=INK); f.p(s, w=14.6, col="#f6ebd2"); t = np.linspace(.02, .98, 17); z = lambda q, p: (1 - q) ** 3 * p[0] + 3 * q * (1 - q) ** 2 * p[1] + 3 * q * q * (1 - q) * p[2] + q ** 3 * p[3]; X, Y = z(t, (a, a + 4, b - 4, b)), z(t, (TERRA - 8, TERRA - 8 - h * 1.28, TERRA - 8 - h * 1.28, TERRA - 8)); dx, dy = np.gradient(X), np.gradient(Y); q = np.hypot(dx, dy)
        for j in range(17): f.p("M%.2f %.2fl%.2f %.2f" % (X[j], Y[j], dy[j] / q[j] * 7.4, -dx[j] / q[j] * 7.4), w=.8, col="#8f7a50")
    f.g.append("</g>")
    for i in range(n): a, b = arco(i); h = H((a + b) / 2); s = "M%.2f %.2fV%.2fC%.2f %.2f %.2f %.2f %.2f %.2fV%.2f" % (a, TERRA + 3, TERRA - 8, a + 4, TERRA - 8 - h * 1.28, b - 4, TERRA - 8 - h * 1.28, b, TERRA - 8, TERRA + 3); f.p(s, w=1.6); f.p("M%.2f %.2fV%.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (a + .8, TERRA + 3, TERRA - 8, a + 4.6, TERRA - 8 - h * 1.27, b - 4.6, TERRA - 8 - h * 1.27, b - .8, TERRA - 8, b - 8, TERRA - 8 - h * 1.05, a + 14, TERRA - 8 - h * 1.05, a + 7, TERRA + 3), "#5d5236", 0, opacity=.55)
    for i in range(n + 1):                                                            # i piloni, col loro tagliacque
        a = x0 + i * (L + sp); m = a + sp / 2; f.p("M%.2f %.2fV%.2fL%.2f %.2fL%.2f %.2fV%.2fZ" % (a + 3, TERRA + 3, 572, m, 562, a + sp - 3, 572, TERRA + 3), "#f1e4c6", 1.2); f.p("M%.2f %.2fL%.2f %.2fV%.2fH%.2fZ" % (m, 563, a + sp - 3.6, 572.4, TERRA + 3, m), "#cdb88c", 0); f.neve(a + 3, a + sp - 3, 568, 4, .5, 6)
    y0 = lambda x, d: su(x) + d; lin = lambda d: "L".join("%.2f %.2f" % (x, y0(x, d)) for x in xs); f.p("M" + lin(-13) + "L" + "L".join("%.2f %.2f" % (x, y0(x, 3)) for x in xs[::-1]) + "Z", "#efe1c1", 1.4); f.p("M" + lin(1.4), w=2.0, col="#a99468")
    for x in np.arange(x0 + 14, x1 - 6, 20.0): f.p("M%.2f %.2fv12" % (x, su(x) - 12), w=.7, col="#a99468")
    f.p("M" + "L".join("%.2f %.2f" % (x, y0(x, -17)) for x in np.r_[x0 - 2, xs[1:-1], x1 + 2]) + "L" + "L".join("%.2f %.2f" % (x, y0(x, -12)) for x in np.r_[x0 - 2, xs[1:-1], x1 + 2][::-1]) + "Z", "#f9efd8", 1.3); g = xs[::1]; b = f.r.uniform(.4, 1, len(g)); f.p("M" + "L".join("%.2f %.2f" % (x, su(x) - 17.4 - 3.4 * q) for x, q in zip(g, b)) + "L" + "L".join("%.2f %.2f" % (x, su(x) - 16 + 2.6 * q * q) for x, q in zip(g[::-1], b[::-1])) + "Z", NEVE, .9); f.p("M" + "L".join("%.2f %.2f" % (x, su(x) - 16.6) for x in g[1:-1]), w=1.0, col=NEVE_S)
    for i in (0, 1, 2, 3): m = x0 + sp / 2 + i * (L + sp); globi(f, m, su(m) - 17, 56)


def testata(f, x, w, y=512.0):
    """Il pilastro a un capo del ponte: chiude parapetto e muro."""
    f.r_(x, y, w, TERRA - y + 2, "#efe1c1", 1.4); f.r_(x + w * .62, y, w * .38, TERRA - y + 2, "#cdb88c", 0, opacity=.7)
    for k in range(1, 6): f.p("M%.2f %.2fh%.2f" % (x + 1, y + k * 15, w - 2), w=.7, col="#a08a5f")
    f.r_(x - 3, y - 6, w + 6, 7.5, "#f9efd8", 1.3); f.neve(x - 4, x + w + 4, y - 5.4, 5.0, .5, 9)


def bici(f, x, y=TERRA, k=1.0):
    """La bicicletta rossa col cestino di fiori, appoggiata al muretto."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f)">' % (x, y, k))
    for q in (-24, 24):
        f.tondo(q, -16, 15, "none", 3.0); f.tondo(q, -16, 15, "none", .9, "#9fb0c8")
        for a in range(0, 180, 30): f.p("M%.2f %.2fL%.2f %.2f" % (q - 13.6 * np.cos(np.radians(a)), -16 - 13.6 * np.sin(np.radians(a)), q + 13.6 * np.cos(np.radians(a)), -16 + 13.6 * np.sin(np.radians(a))), w=.45, col="#4a5468")
        f.tondo(q, -16, 2, "#cfd6e2", .8)
    s = "M-24 -16L-10 -38H16L-1 -16H-24M-1 -16L-12 -44M24 -16L14 -47"; f.p(s, w=5.0); f.p(s, w=2.8, col="#dc3a2e"); f.p("M-18 -45h12", w=5.4); f.p("M-17 -46h9", w=2, col="#8a5a3a"); f.p("M14 -47l-7 -3", w=3.6); f.tondo(-1, -16, 4, "#cfd6e2", 1.0); f.p("M17 -46h22l-3.4 16h-15Z", "#c98a4e", 1.2); f.p("M19 -41h18M20 -36h16", w=.7, col="#7a4a22")
    for u, v, c in ((18, -50, "#ff5c7a"), (25, -53, "#ffd23f"), (33, -52, "#ffffff"), (39, -49, "#e23b3b"), (22, -57, "#ffffff"), (30, -59, "#ff8aa0"), (36, -57, "#c77dff")): f.tondo(u, v + 3, 3.4, "#3f8a4d", .8); f.tondo(u, v, 3.3, c, .8); f.tondo(u, v, 1.1, "#ffcf4a" if c != "#ffd23f" else "#b9701e", 0)
    f.neve(-19, -5, -47.6, 2.4, .3, 4); f.g.append("</g>")


def lanterna(f, x, y):
    """La lanterna a muro fra due botteghe: il suo vetro sta dove l'app mette il bagliore (1662,7 · 535,3)."""
    f.p("M%.2f %.2fv-9q0 -6 6 -6" % (x - 6, y - 15), w=0); f.r_(x - 3, y - 25, 6, 8, "#33425a", 1.0); f.p("M%.2f %.2fV%.2f" % (x, y - 19, y - 12), w=2.6); f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 8.4, y - 8, x - 4, y - 14, x + 4, x + 8.4, y - 8), "#33425a", 1.2); s = "M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x - 6.8, y - 8, x - 4.4, y + 9, x + 4.4, x + 6.8, y - 8); f.p(s, "#fdf3d2", 1.2); f.p("M%.2f %.2fV%.2f" % (x, y - 8, y + 9), w=.8); f.r_(x - 5, y + 9, 10, 3, "#33425a", 1.0); f.neve(x - 7, x + 7, y - 11, 3.0, .3, 5); f.luce(s)


def disegno():
    """Tutto cio' che e' disegnato a forme: dietro le case e davanti alle case."""
    f = Foglio(11); parapetto(f, 470, 778); parapetto(f, 1066, 1132)
    for x in (504, 584, 664): banco(f, x)
    bici(f, 614, TERRA + 1, .92); ponte(f, 1126, 1462); parapetto(f, 1466, 1512); testata(f, 1120, 26); testata(f, 1448, 26); colonna(f, 1880, TERRA, .98); edicola(f, 1098, TERRA, .92); lanterna(f, 1662.7, 535.3)
    if CUORI:
        import cuori as Q
        Q.ghirlanda(f, 495.6, 477, 769.6, 477, 24, 17, 6.4); [Q.ghirlanda(f, x, 476 - e, y, 476 - g, 17, 7, 5.6, i) for i, (x, y, e, g) in enumerate(((1139.4, 1242.7, 0, 9), (1242.7, 1346, 9, 9), (1346, 1449.4, 9, 0)))]; Q.ghirlanda(f, 1853, 478, 2068, 478, 22, 13, 6.4, 1); Q.addobba(f, CASE)
        Q.palloncini(f, 712, 552, ((-16, 66, 11, Q.ROSA, -10), (17, 70, 11, Q.PANNA, 10), (1, 86, 13.5, Q.ROSSO, 0))); Q.palloncini(f, 1988, 572, ((-18, 98, 12, Q.PANNA, -10), (17, 100, 12, Q.ROSA, 10), (0, 118, 14.5, Q.ROSSO, 0)))
    return "".join(f.g), "".join(f.l), "".join(f.c)


def chioma(n, rgba, x, y, seme, quanto, fin):
    """La neve sulle chiome di T-046, ripulita: niente puntini, orlo morbido e un filo d'inchiostro come sulle case."""
    h, w = rgba.shape[:2]; b = 12; z = np.zeros((h + 2 * b, w + 2 * b, 4), np.float32); N.chioma(z, rgba, b, b, S, seme, quanto, fin); e = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    m = (z[..., 3] > .5).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(cv2.medianBlur(m, 9), cv2.MORPH_CLOSE, e(11)), cv2.MORPH_OPEN, e(9)); k, lab, st, _ = cv2.connectedComponentsWithStats(m); m = ((st[lab, 4] > 260) & (m > 0)).astype(np.float32)
    v = cv2.GaussianBlur(m, (0, 0), 2.6); d = lambda s: np.clip((v - s) / .22 + .5, 0, 1); su = d(.50); g = cv2.GaussianBlur((su > .5).astype(np.float32), (0, 0), .7); fuori = np.clip(cv2.GaussianBlur(cv2.dilate((su > .5).astype(np.uint8), e(7)).astype(np.float32), (0, 0), .8), 0, 1)
    o = np.vstack([g[5:], np.zeros((5, w + 2 * b), np.float32)]); c = N.BIANCO * o[..., None] + N.OMBRA * (1 - o[..., None]); r = np.dstack([c * g[..., None] + N.INK * (fuori - g).clip(0, 1)[..., None], np.maximum(g, fuori)]); C.posa(n, r.astype(np.float32), x - b / S, y - b / S)


def pianta(luce, t, n, nome, x, k, seme):
    a = C.leggi(nome)[:1008]; p = C.misura(a, round(a.shape[1] * k * S)); y = TERRA + 1 - p.shape[0] / S; C.posa(t, C.tinge(p, luce), x, y); chioma(n, np.dstack([p[..., :3] / np.maximum(p[..., 3:], 1e-3), p[..., 3]]), x, y, seme, .30, .62)


def telai(p, m, nome, k, luce):
    """Di sera e di notte il legno della bottega non si accende col vetro: resta in ombra, un poco scaldato."""
    if not M.FORZA[luce]: return p
    a = C.leggi("pa-" + nome); q = C.misura(a, round(a.shape[1] * k * S)); z = C.tinge(q, luce); v = cv2.cvtColor(np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV); h0, h1, s0 = LEGNO[nome]; h = v[..., 0]
    e = ((h > h0) & (h < h1)) if h0 < h1 else ((h > h0) | (h < h1)); e = e * np.clip((v[..., 1] - s0) / .08, 0, 1) * np.clip((.80 - v[..., 2]) / .08, 0, 1); e[:round(q.shape[0] * .60)] = 0; e = cv2.GaussianBlur(e.astype(np.float32), (0, 0), .7)[..., None] * .78; b = round(m * S); r = p.copy(); w = r[b:b + q.shape[0], b:b + q.shape[1]]; w[..., :3] = w[..., :3] * (1 - e) + z[..., :3] * e; return r


def aloni(z, LL, luce):
    """L'aria intorno ai vetri accesi del disegno (globi del ponte, lanterna, edicola): un velo caldo anche fuori dalle forme."""
    f = M.FORZA[luce]
    if not f: return z
    E = M.CALDO * LL[..., 3:]; g = (cv2.GaussianBlur(E, (0, 0), 4 * S) * .55 + cv2.GaussianBlur(E, (0, 0), 11 * S) * .75) * f * (1 - z[..., 3:]); return np.dstack([np.clip(z[..., :3] + g, 0, 1), np.clip(np.maximum(z[..., 3], g.max(2)), 0, 1)]).astype(np.float32)


def fila(luce, L, LL, LC=None):
    """Il piano intero: RGB premoltiplicato + alfa."""
    t = np.zeros((672 * 3, round(LARGO * 3), 4), np.float32); n = np.zeros_like(t)
    def davanti(p, x, y):                                                             # copre anche la neve di cio' che sta dietro
        X, Y = round(x * S), round(y * S); x0, y0 = max(X, 0), max(Y, 0); g = n[y0:Y + p.shape[0], x0:X + p.shape[1]]; g *= 1 - np.clip(p[y0 - Y:y0 - Y + g.shape[0], x0 - X:x0 - X + g.shape[1], 3:], 0, 1); C.posa(t, p, x, y)
    for x, k, s in ALBERI: pianta(luce, t, n, "albero", x, k, 200 + s)
    q0 = C.cespuglio()
    for x, k, j in SIEPI:
        d = (round(q0.shape[1] * k), round(q0.shape[0] * k)); q = cv2.resize(q0, d, interpolation=cv2.INTER_AREA); y = TERRA + 1 - q.shape[0] / S; davanti(C.tinge(q, luce), x, y); chioma(n, np.dstack([np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1), q[..., 3]]), x, y, 60 + j, .30, .70)
    for i, x in enumerate((1838, 1994)):                                              # la ringhiera del giardino, di oggi
        p, m, l, w, h = C.edificio("ringhiera", .1, luce); davanti(p, x - m, TERRA - 21 - h - m); C.posa_neve(n, l, x, TERRA - 21 - h, 110 + i)
    p, m, l, w, h = C.edificio("muretto", .1, luce); davanti(p, 1838 - m, TERRA - h - m); C.posa_neve(n, l, 1838, TERRA - h, 113)
    for x in (CASE[i][1] for i in range(1, len(CASE)) if CASE[i][1] - CASE[i - 1][1] < LARGA + 1):      # fra due case attaccate si vede il muro in ombra, non il fiume
        p = np.ones((round((TERRA - 418) * S), round(22 * S), 4), np.float32); p[..., :3] = np.array([.25, .20, .17], np.float32); davanti(C.tinge(p, luce), x - 11, 418)
    for i, (c, x) in enumerate(CASE):
        import json; k = LARGA / json.load(open(T + "pezzi/pa-%s.json" % c))["w"]; p, m, l, w, h = C.edificio("pa-" + c, k, luce, .75, 40 + i); p = telai(p, m, c, k, luce); davanti(p, x - m, TERRA + 1 - h - m)
    z = np.zeros_like(t); q = accendi(L, LL, luce, 0)
    if M.FORZA[luce]:                                                                 # dentro l'edicola si accende la carta, non un vetro: le riviste restano
        x0, x1, y0, y1 = [round(v * S) for v in (1098 - 27.2 * .92, 1098 + 27.2 * .92, TERRA - 76.2 * .92, TERRA - 31.8 * .92)]; f = M.FORZA[luce]; q[y0:y1, x0:x1, :3] = q[y0:y1, x0:x1, :3] * 0 + np.clip(L[y0:y1, x0:x1, :3] * np.array([1.06, .92, .62]) * (.45 + .55 * f) + C.tinge(L[y0:y1, x0:x1], luce)[..., :3] * (.55 - .55 * f), 0, 1)
        if LC is not None: m = LC[..., 3:] * .55 * f; q[..., :3] = q[..., :3] * (1 - m) + L[..., :3] * np.array([1., .86, .84]) * m          # i cuori non si spengono: restano rossi e rosa
    z[:, :L.shape[1]] = aloni(q, LL, luce)[:, :t.shape[1]]; n *= 1 - z[..., 3:]; t[:] = z + t * (1 - z[..., 3:]); p, m, l, w, h = C.edificio("panchina", .098, luce); davanti(p, 1912 - m, TERRA + 2 - h - m); C.posa_neve(n, l, 1912, TERRA + 2 - h, 121)
    for j, (x, k) in enumerate(LAMPIONI):
        lampione(davanti, n, luce, x, k, j)
    if luce != "giorno": n = C.tinge(n, luce)
    return np.clip(n + t * (1 - n[..., 3:]), 0, 1)


def lampione(davanti, n, luce, x, k, j):
    """Il lampione di oggi, con lo stesso alone (T-046)."""
    a = C.lampione(); p = C.misura(a, round(a.shape[1] * k * S)); z = C.tinge(p, luce); y = TERRA + 1 - p.shape[0] / S; x_, y_ = x, y
    if M.FORZA[luce]:
        f = M.FORZA[luce]; h_, w_ = p.shape[:2]; b = round(60 * S); g = np.zeros((h_ + 2 * b, w_ + 2 * b), np.float32); g[b:b + h_, b:b + w_] = C.forma((h_, w_), [C.VETRO], p.shape[0] / 884); z = np.pad(z, ((b, b), (b, b), (0, 0))); L = np.pad(p[..., :3].max(2), b); g *= np.clip((L - .38) / .3, 0, 1) * np.pad(p[..., 3], b); e = M.CALDO * g[..., None]; al = cv2.GaussianBlur(e, (0, 0), 5 * S) * 1.1 + cv2.GaussianBlur(e, (0, 0), 14 * S) * 1.6
        z = np.dstack([z[..., :3] * (1 - g[..., None] * f) + np.array([1., .90, .62]) * g[..., None] * f + al * f * (1 - g[..., None]), np.maximum(z[..., 3], g * f)]); x_, y_ = x - b / S, y - b / S
    davanti(z.astype(np.float32), x_, y_); w_, h_ = p.shape[1], p.shape[0]; N.falda(n, x * S + .36 * w_, x * S + .64 * w_, y * S + .030 * h_, .030 * h_, S, 70 + j, svasa=.17 * w_, copre=.75, passo=6, su=1.6, resti=False)


if __name__ == "__main__":
    g, l, c = disegno(); L, LL, LC = rendi(g, "davanti", LARGO), rendi(l, "davanti-l", LARGO), rendi(c, "davanti-c", LARGO) if c else None
    for q in sys.argv[1:] or ["giorno"]: scrivi(fila(q, L, LL, LC), "case-" + q); print(q, flush=True)
