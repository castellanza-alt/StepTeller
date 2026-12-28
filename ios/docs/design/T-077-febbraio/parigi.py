"""Parigi inventata per San Valentino (T-077): i due piani lontani, disegnati a mano come forme. Di vero c'e' solo la torre (D-087), sempre spenta: la sera e la notte non ha luci.
Niente chiese, niente scritte, nessuna persona. Misure e regole come `venezia.py`: punti del mondo, `citta()` `fondo()` `torre()` danno l'SVG di giorno e quello delle finestre accese."""
import numpy as np
from venezia import Foglio, INK, SOTTILE, FINE, PIETRA, PIETRA_S, VETRO, VETRO_C, NEVE, NEVE_S, arco, neve, acqua
import venezia as V

RIVA, TERRA = V.ACQUA_Y, 405.0                              # pelo dell'acqua, piano della strada sul lungofiume
MURI = dict(crema=("#f8ead0", "#e2cda6"), burro=("#f5dfb4", "#dcc08a"), avorio=("#fbf3e2", "#dfd2ba"), rosa=("#f3d6c4", "#dab29c"), grigio=("#e6e4e2", "#c5c4c8"), miele=("#eed2a2", "#d2ae76"))
ZINCO, ZINCO_S, ZINCO_C, FERRO, COTTO = "#8299bb", "#627a9f", "#aebfd8", "#26304a", "#d8714a"
BOTTEGHE = [("#b8322f", "#d8433b"), ("#22685a", "#2f8a75"), ("#2b4a86", "#3d66b0"), ("#8a3b62", "#ab4f7e"), ("#c98a1e", "#eaa92f")]


def davanti(f, d, w, riempi=False):
    """Una sagoma che sta davanti alle finestre accese: nella luce resta scura (ringhiere, pali, tende)."""
    f.__dict__.setdefault("occ", []).append('<path d="%s" fill="%s" stroke="#000" stroke-width="%.2f"/>' % (d, "#000" if riempi else "none", w))


def copri(f):
    """Le luci accese fin qui passano dietro alle sagome raccolte con `davanti`."""
    f.l = ['<mask id="occ" maskUnits="userSpaceOnUse" x="-50" y="0" width="1600" height="672"><rect x="-50" width="1600" height="672" fill="#fff"/>%s</mask><g mask="url(#occ)">%s</g>' % ("".join(f.occ), "".join(f.l))]


def trapezio(x0, x1, y, c0, c1, z):
    return "M%.2f %.2fL%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (x0, y, c0, z, c1, z, x1, y)


def finestra(f, x, y, w, h, scuri=False, accesa=None, ringhiera=False):
    """La portafinestra: (x, y) e' il mezzo in basso. Cornice di pietra, due ante, persiane chiare, a volte la ringhiera."""
    if scuri:
        for v in (-1, 1):
            q = x + v * (w / 2 + 1.9) - 1.2; f.rett(q, y - h, 2.4, h, "#eef1f3", FINE); f.p("M%.2f %.2fh1.5M%.2f %.2fh1.5M%.2f %.2fh1.5" % (q + .45, y - h * .75, q + .45, y - h * .5, q + .45, y - h * .25), w=.3, col="#9aa6b8")
    f.rett(x - w / 2 - .9, y - h - 1.0, w + 1.8, h + 1.2, PIETRA, FINE); f.rett(x - w / 2 - 1.5, y - h - 2.0, w + 3.0, 1.2, PIETRA, .32)
    s = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x - w / 2, y - h, w, h, -w); f.p(s, VETRO, FINE); f.p("M%.2f %.2fL%.2f %.2f" % (x - w * .26, y - h * .2, x - w * .26, y - h * .6), w=.7, col=VETRO_C); f.p("M%.2f %.2fv%.2fM%.2f %.2fh%.2f" % (x, y - h, h, x - w / 2, y - h * .72, w), w=.34, col="#f4f0e6")
    if accesa if accesa is not None else f.r.random() < .5:
        f.luce(s)
    if ringhiera:
        ferro(f, x - w / 2 - 1.2, x + w / 2 + 1.2, y + .3, 3.9)


def ferro(f, x0, x1, y, h, mensola=False):
    """Ringhiera di ferro battuto: sbarre fitte, un ricciolo ogni tanto, il corrimano con un filo di neve."""
    n = max(3, int((x1 - x0) / 1.5)); f.p("".join("M%.2f %.2fv%.2f" % (x0 + (x1 - x0) * i / n, y - h, h) for i in range(n + 1)), w=.42, col=FERRO); davanti(f, "".join("M%.2f %.2fv%.2f" % (x0 + (x1 - x0) * i / n, y - h, h) for i in range(n + 1)) + "M%.2f %.2fH%.2f" % (x0, y - h, x1), .7); f.p("M%.2f %.2fH%.2fM%.2f %.2fH%.2f" % (x0, y - .3, x1, x0, y - h * .5, x1), w=.5, col=FERRO); f.p("M%.2f %.2fH%.2f" % (x0 - .3, y - h, x1 + .3), w=1.0, col=FERRO); f.p("M%.2f %.2fH%.2f" % (x0 + .2, y - h - .55, x1 - .2), w=.9, col=NEVE)
    if mensola:
        f.rett(x0 - .5, y, x1 - x0 + 1, 1.5, PIETRA, FINE); f.p("M%.2f %.2fH%.2f" % (x0 + .5, y + 2.2, x1 - .5), w=1.2, col=INK, opacity=.16)


def abbaino(f, x, y, w=6.0, h=10.5, tondo=False, accesa=None):
    """La finestra nel tetto di zinco."""
    s = arco(x, y, w + 2.6, h + 1.6, False) if tondo else "M%.2f %.2fv%.2fl%.2f -2.6l%.2f 2.6v%.2fZ" % (x - w / 2 - 1.3, y, -h, w / 2 + 1.3, w / 2 + 1.3, h); f.p(s, PIETRA, SOTTILE); g = arco(x, y - .8, w - .8, h - 1.8, False) if tondo else "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x - w / 2 + .4, y - .8, w - .8, -h + 2.2, -w + .8); f.p(g, VETRO, FINE); f.p("M%.2f %.2fv%.2f" % (x, y - .8, -h + 2.4), w=.34, col="#f4f0e6"); neve(f, x - w / 2 - 1.6, x + w / 2 + 1.6, y - h - (2.2 if tondo else 1.3), 2.2, .5, 3)
    if accesa if accesa is not None else f.r.random() < .55:
        f.luce(g)


def comignoli(f, x, y, n, h=9.0):
    """Un muretto con la fila di vasi di cotto."""
    w = n * 3.1 + 1.6; f.rett(x - w / 2, y - h, w, h + 2, "#ecd9bb", SOTTILE); f.rett(x + w / 2 - 1.8, y - h, 1.8, h + 2, "#cfb48c", 0); f.rett(x - w / 2 - .7, y - h - 1.2, w + 1.4, 1.5, PIETRA, FINE)
    for i in range(n):
        q = x - w / 2 + 1.0 + i * 3.1; k = f.r.uniform(3.6, 5.4); f.p("M%.2f %.2fl.35 %.2fh1.7l.35 %.2fZ" % (q, y - h - 1.2, -k, k), COTTO, FINE); f.p("M%.2f %.2fh2.3" % (q + .05, y - h - 1.4 - k), w=.9, col=NEVE)


def mansarda(f, x0, x1, y, h, abbaini, tondi=False, pende=.8):
    """Il tetto di zinco: la falda ripida con gli abbaini e, sopra, quella quasi piana coperta di neve."""
    c, d = x0 + h * .22 * pende, x1 - h * .22 * pende; z = y - h; f.p(trapezio(x0 - .4, x1 + .4, y, c, d, z), ZINCO, SOTTILE); f.p(trapezio(x1 - (x1 - x0) * .12, x1 + .2, y, d - (x1 - x0) * .10, d, z), ZINCO_S, 0, opacity=.8); n = max(3, int((x1 - x0) / 5.6))
    for i in range(1, n):
        u = i / n; f.p("M%.2f %.2fL%.2f %.2f" % (x0 + (x1 - x0) * u, y, c + (d - c) * u, z), w=.42, col=ZINCO_S)
    f.p("M%.2f %.2fL%.2f %.2f" % (x0 + 1.6, y - .8, c + 1.3, z + 1), w=.9, col=ZINCO_C)
    k = max(4, int((d - c) / 7)); t = np.linspace(0, 1, k * 6 + 1); b = np.interp(np.linspace(0, k, len(t)), range(k + 1), f.r.uniform(1.0, 4.6, k + 1)); xs = c - .8 + (d - c + 1.6) * t; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fL" % (c - .8, z + .4, c + (d - c) * .16, z - 6.2, d - (d - c) * .16, z - 6.2, d + .8, z + .4) + "L".join("%.2f %.2f" % q for q in zip(xs[::-1], (z + b)[::-1])) + "Z"; f.p(s, NEVE, SOTTILE); f.p("M" + "L".join("%.2f %.2f" % q for q in zip(xs[3:-3], (z + b - .9)[3:-3])), w=1.0, col=NEVE_S)
    for q in abbaini:
        abbaino(f, x0 + (x1 - x0) * q, y - .6, tondo=tondi, h=min(10.5, h * .62))
    f.rett(x0 - 1.2, y - .8, x1 - x0 + 2.4, 1.9, PIETRA, SOTTILE); f.p("M%.2f %.2fH%.2f" % (x0 + 1, y + 1.9, x1 - 1), w=1.5, col=INK, opacity=.16)


def bottega(f, x0, x1, y, h, tinta, tenda=None):
    """Il piano terra: legno dipinto, vetrina accesa, tenda a strisce con un orlo di neve. Nessuna insegna scritta."""
    c, l = BOTTEGHE[tinta]; f.rett(x0, y - h, x1 - x0, h, c, SOTTILE); f.rett(x0 + .8, y - h + .8, x1 - x0 - 1.6, 3.0, l, .3); n = max(2, int((x1 - x0) / 12)); p = (x1 - x0 - 2) / n
    for i in range(n):
        s = "M%.2f %.2fh%.2fv%.2fh%.2fZ" % (x0 + 1.8 + i * p, y - h + 5.0, p - 1.6, h - 9.0, -p + 1.6); f.p(s, "#33507a", FINE); f.luce(s) if f.r.random() < .75 else 0; f.p("M%.2f %.2fl%.2f %.2f" % (x0 + 3.0 + i * p, y - 6, p * .35, -h * .30), w=.6, col=VETRO_C)
    if tenda:
        a, b, t, m = x0 + .4, x1 - .4, y - h + 3.8, max(4, int((x1 - x0) / 4)); u = (b - a) / m
        for i in range(m):
            f.p("M%.2f %.2fh%.2fl%.2f 5.4q%.2f 2.2 %.2f 0Z" % (a + i * u, t, u, .0, -u / 2, -u), tenda if i % 2 else "#fffaf0", FINE)
        davanti(f, "M%.2f %.2fH%.2fv6.6H%.2fZ" % (a, t, b, a), 0, True); neve(f, a - .6, b + .6, t + .2, 1.8, .6)


def casa(f, x, w, piani, muro, hp=19.5, terra=23.0, h=19.0, negozi=((0, 0),), scuri=False, abb=None, tondi=False, comi=((.2, 3), (.8, 4)), gatti=False):
    """Un palazzo parigino: botteghe in basso, bugnato, balcone lungo di ferro al secondo e all'ultimo piano, zinco e abbaini."""
    c, cs = MURI[muro]; y = TERRA; t = y - terra - piani * hp - 2.5; f.rett(x, t, w, y - t, c, SOTTILE); f.rett(x + w * .91, t, w * .09, y - t, cs, 0, opacity=.6)
    for k in range(int((hp + 2) / 3.2)):                   # bugnato fino al primo piano
        f.p("M%.2f %.2fh%.2f" % (x + .6, y - terra - k * 3.2, w - 1.2), w=.4, col=cs)
    m = len(negozi); q = (w - 4) / m
    for i, (tinta, tenda) in enumerate(negozi):
        bottega(f, x + 2 + i * q + .5, x + 2 + (i + 1) * q - .5, y, terra - 2.5, tinta, tenda)
    f.rett(x - .6, y - terra - .4, w + 1.2, 1.5, PIETRA, FINE); n = max(2, int(w / (14.5 if scuri else 12.5))); p = (w - 3) / n
    for i in range(piani):
        b = y - terra - i * hp - 2.8; H = hp - (6.6 if i else 7.6); lungo = i in (1, piani - 1)
        for k in range(n):
            finestra(f, x + 1.5 + p * (k + .5), b, 5.0, H * (.9 if i == piani - 1 else 1), scuri, ringhiera=not lungo)
        if lungo:
            ferro(f, x + 1.0, x + w - 1.0, b + .4, 4.4, True)
        elif i:
            f.p("M%.2f %.2fh%.2f" % (x, b + 2.2, w), w=.5, col=cs)
    for a, k in comi:
        comignoli(f, x + a * w, t - h - 2, k)
    mansarda(f, x, x + w, t, h, abb if abb is not None else [(k + .5) / n for k in range(n) if n < 5 or k % 2 == 0], tondi)
    if gatti:
        due_gatti(f, x + w * .50, t - h - 5.0)


def rotonda(f, x, w, piani, muro, hp=19.5, terra=23.0, tinta=0):
    """L'angolo tondo del palazzo, con la cupoletta di zinco e il pennacchio."""
    c, cs = MURI[muro]; y = TERRA; t = y - terra - piani * hp - 6.0; m = x + w / 2; f.rett(x, t, w, y - t, c, SOTTILE); f.rett(x + w * .78, t, w * .22, y - t, cs, 0, opacity=.55); f.rett(x, t, w * .10, y - t, "#ffffff", 0, opacity=.45); bottega(f, x + 1.6, x + w - 1.6, y, terra - 2.5, tinta, "#d8433b"); f.rett(x - .8, y - terra - .4, w + 1.6, 1.5, PIETRA, FINE)
    for i in range(piani):
        b = y - terra - i * hp - 2.8
        for q, l in ((-.31, 3.6), (0, 5.2), (.31, 3.6)):
            finestra(f, m + q * w, b, l, hp - 7.2)
        ferro(f, x + .4, x + w - .4, b + .4, 4.2, True)
    f.rett(x - 1.4, t - 1.0, w + 2.8, 2.2, PIETRA, SOTTILE); a, h = w / 2 + .2, w * .92; z = t - 1.0; s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fH%.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (m - a, z, m - a * 1.02, z - h * .62, m - a * .60, z - h * .90, m - a * .20, z - h, m + a * .20, m + a * .60, z - h * .90, m + a * 1.02, z - h * .62, m + a, z); i = len(f.g); f.p(s, ZINCO, SOTTILE); f.g.append('<clipPath id="r%d"><path d="%s"/></clipPath><g clip-path="url(#r%d)">' % (i, s, i)); f.rett(m + a * .45, z - h, a, h, ZINCO_S, 0, opacity=.8)
    for q in (-.62, -.22, .22, .62):
        f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (m + a * q, z, m + a * q * 1.05, z - h * .62, m + a * q * .3, z - h), w=.42, col=ZINCO_S)
    f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2fT%.2f %.2fT%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (m - a * 1.2, z - h * .60, m - a * .7, z - h * .42, m - a * .35, z - h * .62, m + a * .30, z - h * .56, m + a * 1.2, z - h * .60, m + a * 1.2, z - h * 1.2, m - a * 1.2, z - h * 1.2), NEVE, SOTTILE); f.g.append("</g>"); f.p(s, "none", SOTTILE); abbaino(f, m, z - .4, 5.6, h * .40, True, True)
    f.rett(m - a * .26, z - h - 2.0, a * .52, 2.4, PIETRA, FINE); f.p("M%.2f %.2fv-7" % (m, z - h - 2), w=1.0, col=FERRO); f.g.append('<circle cx="%.2f" cy="%.2f" r="1.3" fill="#ffc62b" stroke="%s" stroke-width=".45"/>' % (m, z - h - 5, INK))


def due_gatti(f, x, y):
    """Da scoprire a meta' strada: due gatti di spalle sul colmo, le code che si incontrano e fanno un cuore."""
    for v, c, s, k in ((-1, "#2b2f3b", "#0f1220", "#e23b3b"), (1, "#f08a3c", "#b95a1c", "#2f6fd0")):
        coda = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x + v * 9, y - 1.4, x + v * 5, y - .2, x + v * 2, y - .6, x + v * .7, y - 3.0, x + v * 3.4, y - 6.0, x + v * 8.2, y - 9.4, x + v * 6.6, y - 13.4, x + v * 5.2, y - 16.6, x + v * 1.2, y - 15.6, x + v * .7, y - 11.6); f.p(coda, w=2.7, col="#0f1220"); f.p(coda, w=1.7, col=c)
        f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f 1.12)">' % (x + v * 13.2, y, v * 1.12)); f.p("M-4.2 0C-4.8 -4.4 -3.2 -7.2 -2.4 -8.2L-3.0 -12.6L-1.0 -11.0H1.2L3.2 -12.6L2.6 -8.2C3.8 -7.0 5.2 -4.2 4.4 0Z", c, .55); f.p("M-2.0 -8.0H2.2", w=1.0, col=k); f.p("M.1 -6.6v5.4", w=.6, col=s, opacity=.7); f.g.append("</g>")


def albero(f, x, y, h, r):
    """Alberello potato a palla, con la neve sopra."""
    f.p("M%.2f %.2fV%.2f" % (x, y, y - h + r), w=2.4); f.p("M%.2f %.2fV%.2f" % (x, y, y - h + r), w=1.3, col="#8a5a3a"); m = y - h; b = [(-.62, .16, .60), (.60, .12, .62), (0, .40, .62), (-.26, -.40, .60), (.34, -.36, .58)]
    for c, s in ((INK, .62), ("#4f8f52", 0)):
        for u, v, q in b:
            f.g.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (x + u * r, m + v * r, q * r + s, c))
    f.g.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#79b866" opacity=".9"/>' % (x - .3 * r, m + .1 * r, r * .5)); neve(f, x - r * .95, x + r * .95, m - r * .34, r * .62, .5, r * .5)


def lampione(f, x, y, h=24):
    f.p("M%.2f %.2fV%.2fM%.2f %.2fh4" % (x, y, y - h, x - 2, y), w=1.7); f.p("M%.2f %.2fV%.2f" % (x, y, y - h), w=.7, col="#4b5a7c"); davanti(f, "M%.2f %.2fV%.2f" % (x, y, y - h - 6), 1.7); davanti(f, "M%.2f %.2fh8.4v-10h-8.4Z" % (x - 4.2, y - h + 1), 0, True); s = "M%.2f %.2fl-.9 -5.2h5.2l-.9 5.2Z" % (x - 1.7, y - h); f.p(s, "#fff3cf", .5); f.p("M%.2f %.2fl3.2 -2.6l3.2 2.6Z" % (x - 3.2, y - h - 5.2), NEVE, .5)


def edicola(f, x, y):
    """Il chiosco verde a cupoletta, senza scritte."""
    f.rett(x - 7, y - 17, 14, 17, "#22685a", SOTTILE); s = "M%.2f %.2fh10.4v7.5h-10.4Z" % (x - 5.2, y - 14.5); f.p(s, "#33507a", FINE); f.luce(s)
    for k, c in enumerate(("#e23b3b", "#ffc62b", "#5aa6e0", "#f3efe2", "#e87aa0")):
        f.rett(x - 4.8 + k * 2.0, y - 6.2, 1.7, 2.6, c, .25)
    f.p("M%.2f %.2fh18l-2.2 -2.6h-13.6Z" % (x - 9, y - 16.4), "#2f8a75", SOTTILE); f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (x - 6.4, y - 19, x - 5.6, y - 27, x + 5.6, y - 27, x + 6.4, y - 19), "#2f8a75", SOTTILE); neve(f, x - 5.6, x + 5.6, y - 22.4, 3.0, .4, 4); f.p("M%.2f %.2fv-3" % (x, y - 25), w=1.0)


def bici(f, x, y, k=1.0, col="#d8433b"):
    """Una bicicletta appoggiata, col cestino pieno di fiori."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%.2f)">' % (x, y, k))
    for q in (-6.4, 6.4):
        f.g.append('<circle cx="%.1f" cy="-4.4" r="4.2" fill="none" stroke="%s" stroke-width="1.1"/><path d="M%.1f -8.6v8.4M%.1f -4.4h8.4" stroke="%s" stroke-width=".3"/>' % (q, INK, q, q - 4.2, INK))
    s = "M-6.4 -4.4L-2.6 -10.4H4.2L-.4 -4.4H-6.4M-.4 -4.4L-3.2 -12M6.4 -4.4L3.9 -12.6"; f.p(s, w=2.0); f.p(s, w=1.1, col=col); f.p("M-5 -12.2h3.6", w=1.6); f.p("M3.9 -12.6l-1.8 -.9", w=1.1); f.p("M4.6 -12.4h6l-1 4.6h-4Z", "#c98a4e", .5)
    for u, v, c in ((5.2, -13.4, "#ff5c7a"), (7.4, -14.6, "#ffd23f"), (9.8, -13.4, "#ffffff"), (6.2, -15.4, "#ffffff"), (8.8, -15.8, "#e23b3b")):
        f.g.append('<circle cx="%.1f" cy="%.1f" r="1.5" fill="%s" stroke="%s" stroke-width=".35"/>' % (u, v, c, INK))
    f.g.append("</g>")


def passerella(f, x0, x1, festa=False):
    """Il ponticello di ferro verde sul canale di lato. Quello verso la fine della strada e' in festa: fiori alla ringhiera, un filo di lampadine a cuore, una bicicletta in cima."""
    m, a, b = (x0 + x1) / 2, x0 - 5, x1 + 5; q = lambda k, g=26: "M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (a, RIVA - 15 - k, m, RIVA - 15 - g - k, b, RIVA - 15 - k); Y = lambda u, k, g=26: RIVA - 15 - k - 2 * u * (1 - u) * g; n = int((b - a) / 4.4)
    f.p(q(0, 38) + "L%.2f %.2fQ%.2f %.2f %.2f %.2fZ" % (b, RIVA - 6, m, RIVA - 34, a, RIVA - 6), "#2f7d6c", SOTTILE); f.p("".join("M%.2f %.2fL%.2f %.2f" % (a + (b - a) * i / n, Y(i / n, 0, 38), a + (b - a) * (i + .5) / n, Y((i + .5) / n, -7 + 3 * abs(i / n - .5), 34)) for i in range(n)), w=.5, col="#17463d"); f.p("".join("M%.2f %.2fv-6.2" % (a + (b - a) * i / n, Y(i / n, 0, 38)) for i in range(n + 1)), w=.7, col="#17463d")
    f.p(q(6.2, 38), w=1.7); f.p(q(6.2, 38), w=.8, col="#4fa892"); f.p(q(7.4, 38), w=1.3, col=NEVE); f.p(q(.6, 38), w=1.6, col=NEVE)
    if festa:
        bici(f, m + 1, Y(.5, 0, 38) + .4, 1.12)
        for k in range(17):                                # i fiori lungo la ringhiera
            u = (k + .5) / 17; X = a + (b - a) * u; z = Y(u, 3.6, 38); f.g.append('<circle cx="%.2f" cy="%.2f" r="2.3" fill="#3f8a4d" stroke="%s" stroke-width=".4"/>' % (X, z, INK))
            for d, e in ((-1.0, -.7), (1.0, -.4), (0, 1.0)):
                f.g.append('<circle cx="%.2f" cy="%.2f" r="1.05" fill="%s" stroke="%s" stroke-width=".25"/>' % (X + d, z + e, ("#ff5c7a", "#ffffff", "#e23b3b")[(k + int(d + 1)) % 3], INK))
        A, B0, z = a + 1, b - 1, TERRA - 46; f.p("M%.2f %.2fV%.2fM%.2f %.2fV%.2f" % (A, TERRA - 12, z - 1, B0, TERRA - 12, z - 1), w=1.7); f.p("M%.2f %.2fQ%.2f %.2f %.2f %.2f" % (A, z, m, z + 17, B0, z), w=.55)
        for k in range(1, 10):
            u = k / 10; X = A + (B0 - A) * u; h = z + 34 * u * (1 - u) + .6; s = "M%.2f %.2fc-.7 -1.6 -3.0 -1.2 -2.7 .6c.2 1.3 1.6 2.1 2.7 3.1c1.1 -1.0 2.5 -1.8 2.7 -3.1c.3 -1.8 -2.0 -2.2 -2.7 -.6Z" % (X, h + 1.4); f.p(s, "#ff6b7d" if k % 2 else "#ffd98a", .36); f.luce(s)


def lungofiume(f, x0, x1, varchi):
    """Il muro di pietra sull'acqua: conci, anelli, cordolo con la neve, e le scale che scendono. Si apre dove passa un canale."""
    x, pezzi = x0, []
    for a, b in varchi:
        pezzi.append((x, a)); x = b
    for a, b in pezzi + [(x, x1)]:
        f.rett(a, TERRA, b - a, RIVA - TERRA + .5, "#dccaa8", SOTTILE); f.rett(a, RIVA - 6, b - a, 6, "#a8a37e", 0, opacity=.55)
        for k in range(3):
            y = TERRA + 4.6 + k * 4.6; f.p("M%.2f %.2fH%.2f" % (a, y, b), w=.36, col="#b39c72")
            for q in np.arange(a + 4 + (k % 2) * 5, b - 2, 10.0):
                f.p("M%.2f %.2fv4.4" % (q, y), w=.36, col="#b39c72")
        for q in np.arange(a + 22, b - 12, 58.0):          # l'anello di ferro
            f.g.append('<circle cx="%.2f" cy="%.2f" r="1.7" fill="none" stroke="%s" stroke-width=".7"/>' % (q, TERRA + 11.5, FERRO))
        f.rett(a - .6, TERRA - 4.2, b - a + 1.2, 4.8, "#efe0c2", SOTTILE); neve(f, a - .8, b + .8, TERRA - 4.0, 2.0, .7, 9)


def chiatta(f, x, y, L=64, verso=1, scafo="#7c2f38", tetto="#f7efe0", fiori=False):
    """Una chiatta da fiume ormeggiata: cabina bassa con gli oblo', panni di neve. Quella dei fiori ha le cassette piene e le lampadine."""
    f.g.append('<g transform="translate(%.2f %.2f) scale(%d 1)">' % (x, y, verso)); i = len(f.l); a = L / 2; f.p("M%.2f 2.6C%.2f 5.2 %.2f 5.2 %.2f 2.6" % (-a * .95, -a * .5, a * .5, a * .95), w=2.8, col="#12495e", opacity=.55); f.rett(-a * .72, -11.2, L * .62, 8.4, tetto, SOTTILE); f.rett(-a * .72, -4.6, L * .62, 1.8, "#2f6f8f", 0)
    for q in range(5):
        s = "M%.2f -9.4h4.2v3.6h-4.2Z" % (-a * .72 + 2.6 + q * (L * .62 - 6) / 4.6); f.p(s, VETRO, FINE); f.luce(s)
    neve(f, -a * .74, -a * .72 + L * .62 + .8, -11, 2.4, .6); f.p("M%.2f -6.4L%.2f -2.6H%.2fL%.2f -8.4C%.2f -2 %.2f 2.6 %.2f 3.0H%.2fC%.2f 1.6 %.2f -1.6 %.2f -6.4Z" % (-a, -a * .86, a * .74, a * 1.02, a * .98, a * .86, a * .72, -a * .80, -a * .92, -a * .98, -a), scafo, SOTTILE); f.p("M%.2f .8H%.2f" % (-a * .90, a * .82), w=.8, col="#f3dfb8")
    f.p("M%.2f -11v-4.6" % (-a * .50), w=2.2); f.p("M%.2f -11v-4.6" % (-a * .50), w=1.2, col="#d8433b")
    if fiori:
        r = np.random.default_rng(5)
        for k in range(15):                                # cassette sul ponte e sulla prua
            q = -a * .70 + k * (L * .84) / 15; g = q < -a * .72 + L * .62; z = -12.4 if g else -4.6
            f.g.append('<circle cx="%.2f" cy="%.2f" r="2.0" fill="#3f8a4d" stroke="%s" stroke-width=".4"/>' % (q + 1, z, INK))
            for _ in range(3):
                f.g.append('<circle cx="%.2f" cy="%.2f" r="1.05" fill="%s" stroke="%s" stroke-width=".25"/>' % (q + 1 + r.uniform(-1.7, 1.7), z - .4 + r.uniform(-1.6, .8), ("#ff5c7a", "#ffd23f", "#ffffff", "#e23b3b", "#c77dff")[int(r.integers(5))], INK))
        f.p("M%.2f -3V-25M%.2f -5V-25" % (-a * .84, a * .86), w=1.5); f.p("M%.2f -3V-25M%.2f -5V-25" % (-a * .84, a * .86), w=.7, col="#c08a55"); f.p("M%.2f -25Q0 -13 %.2f -25" % (-a * .84, a * .86), w=.5)
        for k in range(1, 10):
            u = k / 10; X = -a * .84 + a * 1.70 * u; Y = -25 + 24 * u * (1 - u) + 1.1; s = "M%.2f %.2fa1.15 1.15 0 1 0 2.3 0a1.15 1.15 0 1 0 -2.3 0" % (X - 1.15, Y); f.p(s, "#ffe08a", .32); f.luce(s)
    f.g.append("</g>"); f.l[i:] = ['<g transform="translate(%.2f %.2f) scale(%d 1)">%s</g>' % (x, y, verso, "".join(f.l[i:]))]


R, B, G = "#d8433b", "#2b4a86", "#22685a"
FILA = [("c", 66, dict(piani=3, muro="crema", negozi=((2, None), (0, R)))), ("c", 74, dict(piani=4, muro="avorio", hp=18.5, negozi=((1, G),), scuri=True)), ("r", 36, dict(piani=3, muro="burro", tinta=2)), ("canale", 54, {}),
        ("r", 36, dict(piani=3, muro="rosa", tinta=1)), ("c", 76, dict(piani=3, muro="rosa", negozi=((4, "#eaa92f"), (2, B)))), ("c", 60, dict(piani=2, muro="crema", scuri=True, negozi=((3, None),), comi=((.24, 3),))), ("viale", 46, {}),
        ("c", 70, dict(piani=2, muro="burro", negozi=((0, R),), tondi=True, comi=((.86, 3),))), ("c", 84, dict(piani=4, muro="avorio", hp=19, negozi=((1, G), (1, G)), comi=((.14, 4), (.86, 3)))), ("c", 62, dict(piani=3, muro="miele", negozi=((2, B),), scuri=True)), ("c", 50, dict(piani=2, muro="grigio", negozi=((3, None),), comi=((.3, 4),))), ("r", 38, dict(piani=2, muro="crema", tinta=0)), ("spianata", 110, {}),
        ("r", 38, dict(piani=2, muro="rosa", tinta=4)), ("c", 80, dict(piani=3, muro="crema", hp=18.5, negozi=((0, R), (2, None)), comi=((.10, 3), (.90, 3)), gatti=True)), ("c", 64, dict(piani=4, muro="burro", hp=18.5, negozi=((1, G),), scuri=True)), ("c", 72, dict(piani=3, muro="avorio", negozi=((4, "#eaa92f"),), tondi=True)), ("canale", 56, {}),
        ("r", 36, dict(piani=3, muro="avorio", tinta=3)), ("c", 78, dict(piani=3, muro="miele", negozi=((0, R), (1, None)))), ("c", 66, dict(piani=4, muro="crema", hp=18, negozi=((2, B),), scuri=True)), ("c", 84, dict(piani=3, muro="rosa", negozi=((3, None), (4, "#eaa92f"))))]
LAMPIONI = (52, 124, 246, 330, 384, 470, 556, 640, 704, 868, 930, 1010, 1080, 1196, 1290, 1372)
BARCHE = [(92, 468, 70, 1, "#2b4a86", "#f7efe0", False), (272, 452, 58, -1, "#7c2f38", "#f4e2c4", False), (866, 442, 72, 1, "#8a3340", "#fff4dc", True), (1132, 446, 66, -1, "#22685a", "#f7efe0", False)]


def citta(larga=1413, basso=603, seme=21):
    f = Foglio(seme); x = -14.0; pieni, vuoti = [], []
    for tipo, w, k in FILA:
        (pieni if tipo in "cr" else vuoti).append((x, w, tipo, k)); x += w
    assert x >= larga, x
    for x, w, tipo, k in pieni:
        (casa if tipo == "c" else rotonda)(f, x, w, **k)
    acqua(f, 0, larga, basso, ("#6fbcc4", "#378c9e", "#1d5f76"), [(x, w, MURI[k["muro"]][0]) for x, w, _, k in pieni]); lungofiume(f, -4, larga + 4, [(x, x + w) for x, w, t, _ in vuoti if t == "canale"])
    for x, w, tipo, _ in vuoti:
        if tipo == "canale":                               # l'acqua che rientra fra le case, col suo muro in fondo
            f.p("M%.2f %.2fL%.2f %.2fH%.2fL%.2f %.2fZ" % (x, RIVA + 1, x + w * .16, TERRA - 1, x + w * .84, x + w, RIVA + 1), "#69b7c1"); f.p("M%.2f %.2fL%.2f %.2fV%.2fH%.2fZM%.2f %.2fL%.2f %.2fV%.2fH%.2fZ" % (x, RIVA, x + w * .16, TERRA - 1, TERRA - 6, x, x + w, RIVA, x + w * .84, TERRA - 1, TERRA - 6, x + w), "#c3ae86", FINE); f.p("M%.2f %.2fH%.2f" % (x + w * .16, TERRA - 1, x + w * .84), w=.9, col="#2f7f92")
            for k in range(6):
                f.p("M%.2f %.2fh%.2f" % (x + w * f.r.uniform(.22, .6), TERRA + 2 + k * 3, f.r.uniform(5, 11)), w=.7, col="#d8f6fb", opacity=.8)
            passerella(f, x, x + w, x > 700)
        elif tipo == "viale":
            for q in (.24, .76):
                albero(f, x + w * q, TERRA - 3, 27, 7.4)
        else:                                              # la spianata davanti alla torre: aperta nel mezzo
            for q, h in ((.05, 26), (.92, 28)):
                albero(f, x + w * q, TERRA - 3, h, 7.6)
            edicola(f, x + w * .77, TERRA - 3)
    for q in LAMPIONI:
        lampione(f, q, TERRA - 3)
    copri(f)
    for q in LAMPIONI:
        f.luce("M%.2f %.2fl-.9 -5.2h5.2l-.9 5.2Z" % (q - 1.7, TERRA - 27))
    for b in BARCHE:
        chiatta(f, *b)
    return "".join(f.g), "".join(f.l)


def fondo(larga=846.333, basso=500, seme=9, riva=404.0):
    """Lontano: due file di tetti nella foschia, una collina col mulino, i prati sotto la torre e una mongolfiera."""
    f = Foglio(seme); r = f.r; C = "#3c5a86"; lumi = []
    def lume(x, y, w, h, s, dy=0):                         # una finestra accesa: resta solo se niente la copre dopo
        lumi.append((x, y + dy, w, h, '<g transform="translate(0 %d)"><path d="%s"/></g>' % (dy, s)))
    def copre(x0, y0, x1, y1):
        lumi[:] = [e for e in lumi if e[0] + e[2] < x0 or e[0] > x1 or e[1] + e[3] < y0 or e[1] > y1]
    def fila(y0, h0, h1, muri, tetti, passo, s):            # tetti di zinco e comignoli
        x = -8.0
        while x < larga + 8:
            w, h = r.uniform(*passo), r.uniform(h0, h1); copre(x - .3, y0 - h - 6, x + w + .3, y0 + 14); f.rett(x, y0 - h, w, h + 14, muri[int(r.integers(len(muri)))], s, col=C); f.p(trapezio(x - .3, x + w + .3, y0 - h, x + 1.6, x + w - 1.6, y0 - h - 5), tetti, s, col=C); f.p("M%.2f %.2fH%.2f" % (x + 1.8, y0 - h - 5, x + w - 1.8), w=1.5, col=NEVE); q = x + w * r.uniform(.2, .8); f.rett(q - 1.6, y0 - h - 8.4, 3.2, 3.6, "#e7cdb4", s, col=C)
            for k in range(int((w - 2) / 3.4)):
                for j in range(int((h - 2) / 5.2)):
                    g = "M%.1f %.1fh1.4v2.6h-1.4Z" % (x + 1.6 + k * 3.4, y0 - h + 2.0 + j * 5.2); f.p(g, "#5a7aa6"); lume(x + 1.6 + k * 3.4, y0 - h + 2.0 + j * 5.2, 1.4, 2.6, g) if r.random() < .28 else 0
            x += w
    fila(386, 12, 34, ("#cfdcec", "#c4d4e8", "#d6dfeb"), "#a5bad6", (12, 24), .3)
    # la collina: case a gradini e, in cima, il mulino di legno
    a = len(f.g); z = [np.array(q, float) for q in (((176, 404), (214, 392), (236, 352), (276, 334)), ((276, 334), (300, 324), (346, 322), (366, 332)), ((366, 332), (404, 350), (420, 392), (462, 404)))]; t = np.linspace(0, 1, 30)[:, None]; z = np.concatenate([(1 - t) ** 3 * q[0] + 3 * t * (1 - t) ** 2 * q[1] + 3 * t * t * (1 - t) * q[2] + t ** 3 * q[3] for q in z]); lumi[:] = [e for e in lumi if e[1] + e[3] < np.interp(e[0], z[:, 0], z[:, 1] - 20, 999, 999)]; k = "M176 404C214 392 236 352 276 334C300 324 346 322 366 332C404 350 420 392 462 404Z"; f.p(k, "#e8f1fa", .5, col=C); f.p("M206 398C232 386 250 356 282 340", w=2.4, col=NEVE_S)
    for x, y, w, h in ((222, 392, 15, 17), (239, 380, 14, 17), (255, 367, 14, 18), (271, 354, 13, 17), (356, 356, 14, 18), (372, 368, 14, 17), (388, 382, 15, 18), (404, 394, 15, 16), (246, 398, 16, 20), (264, 388, 15, 21), (281, 376, 15, 22), (298, 366, 14, 22), (315, 364, 14, 21), (332, 368, 14, 21), (349, 378, 15, 21), (366, 390, 15, 21), (384, 400, 15, 18), (280, 402, 15, 20), (298, 394, 15, 22), (316, 392, 15, 22), (334, 396, 15, 22), (352, 404, 15, 20)):
        copre(x - .8, y - h - 26, x + w + .8, y - 20); f.rett(x, y - h, w, h, ("#f8ead2", "#f3d9bd", "#fbf2e2", "#efcfb8")[int(r.integers(4))], .42, col=C); f.p(trapezio(x - .8, x + w + .8, y - h, x + 2.2, x + w - 2.2, y - h - 5), "#8fa6c6", .42, col=C); f.p("M%.1f %.1fH%.1f" % (x + 2, y - h - 5, x + w - 2), w=1.8, col=NEVE)
        for i in range(int((w - 2) / 4)):
            for j in range(2):
                g = "M%.1f %.1fh1.8v3.2h-1.8Z" % (x + 2 + i * 4.2, y - h + 2.6 + j * 6.2); f.p(g, "#4f709c"); lume(x + 2 + i * 4.2, y - h + 2.6 + j * 6.2, 1.8, 3.2, g, -20) if r.random() < .4 else 0
    for x, y in ((300, 338), (346, 336), (354, 340), (290, 344)):
        f.g.append('<circle cx="%.1f" cy="%.1f" r="4.4" fill="#5f9a78" stroke="%s" stroke-width=".45"/>' % (x, y - 3, C)); neve(f, x - 3.8, x + 3.8, y - 5.2, 2.6, .3, 3)
    x, y = 322.0, 336.0; f.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x - 10, y, x - 6.6, y - 34, x + 6.6, x + 10, y), "#e3c08c", .55, col=C); f.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x + 4, y, x + 3, y - 34, x + 6.6, x + 10, y), "#c49a63", 0, opacity=.85)
    for k in range(-3, 4):                                 # assi di legno chiaro, base di pietra: niente torre rossa, che e' il marchio di un locale vero
        f.p("M%.2f %.1fL%.2f %.1f" % (x + k * 2.7, y - 11, x + k * 1.9, y - 34), w=.36, col="#a97f4c")
    f.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x - 10.6, y, x - 9.4, y - 11, x + 9.4, x + 10.6, y), "#dcdfe4", .5, col=C); f.p("M%.1f %.1fH%.1fM%.1f %.1fH%.1fM%.1f %.1fv3.6M%.1f %.1fv3.6M%.1f %.1fv3.6M%.1f %.1fv3.6" % (x - 9.6, y - 7.4, x + 9.6, x - 10, y - 3.8, x + 10, x - 5, y - 11, x + 5.4, y - 11, x + 7, y - 7.4, x - 7.4, y - 7.4), w=.36, col="#9aa3b2")
    for u, v in ((-2.4, 25), (-2.6, 9.5)):
        g = arco(x + u + 1, y - v + 4, 3.4, 6.0, False); f.p(g, "#3d5b8a", .36, col=C); lume(x + u, y - v, 3, 6, g, -20)
    f.p("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ" % (x - 7.6, y - 34, x - 6, y - 45, x + 6, y - 45, x + 7.6, y - 34), "#8fa6c6", .55, col=C); neve(f, x - 6.4, x + 6.4, y - 38.0, 4.6, .3, 5); m = y - 35.0
    for g in (28, 118, 208, 298):                          # le pale
        f.g.append('<g transform="translate(%.1f %.1f) rotate(%d)">' % (x, m, g)); f.p("M0 0V-27", w=1.5, col=C); f.p("M.6 -7h5.4v-20H.6Z", "#fffaf0", .42, col=C); f.p("M.6 -12h5.4M.6 -17h5.4M.6 -22h5.4M3.3 -7v-20", w=.36, col=C); f.g.append("</g>")
    f.g.append('<circle cx="%.1f" cy="%.1f" r="2" fill="#ffc62b" stroke="%s" stroke-width=".5"/>' % (x, m, C)); T = '<g transform="translate(0 -20)">'; f.g[a:] = [T + "".join(f.g[a:]) + "</g>"]; fila(404, 10, 26, ("#f3e6d2", "#efdcc4", "#e9dfd6", "#f6ead6"), "#93a9c8", (13, 26), .4)
    f.p("M0 402H%.1fV%.1fH0Z" % (larga, basso), "#dfeefa"); f.p("M0 402H%.1f" % larga, w=1.6, col=NEVE)
    for x in list(np.arange(368, 402, 9.0)) + list(np.arange(492, 530, 9.0)):   # le siepi dei giardini ai lati della torre
        copre(x - 6, 388, x + 6, 403); f.g.append('<circle cx="%.1f" cy="396" r="6.4" fill="#5f9a78" stroke="%s" stroke-width=".45"/>' % (x, C)); neve(f, x - 5.4, x + 5.4, 392.6, 3.6, .3, 4)
    x, y, R0 = 524.0, 242.0, 14.5                          # la mongolfiera col cuore
    s = "M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ" % (x - 3.4, y + R0 * 1.18, x - R0 * 1.5, y + R0 * .35, x - R0 * 1.12, y - R0, x, y - R0, x + R0 * 1.12, y - R0, x + R0 * 1.5, y + R0 * .35, x + 3.4, y + R0 * 1.18); f.p(s, "#fff6e6", .6, col=C); f.g.append('<clipPath id="mg"><path d="%s"/></clipPath><g clip-path="url(#mg)">' % s)
    for q in (-1, 1):
        f.p("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fL%.1f %.1fL%.1f %.1fZ" % (x + q * 2.2, y + R0 * 1.2, x + q * R0 * .86, y + R0 * .4, x + q * R0 * .80, y - R0 * .6, x + q * 1.6, y - R0 * 1.05, x + q * 30, y - R0 * 1.1, x + q * 30, y + R0 * 1.2), "#ee4a44", .4, col=C)
    f.g.append("</g>"); f.p(s, "none", .6, col=C); f.p("M%.1f %.1fc-1.4 -3.4 -6.0 -2.6 -5.6 1.0c.3 2.6 3.4 4.4 5.6 6.4c2.2 -2.0 5.3 -3.8 5.6 -6.4c.4 -3.6 -4.2 -4.4 -5.6 -1.0Z" % (x, y - 3.6), "#ee4a44", .42, col=C); f.p("M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f" % (x - 3.2, y + R0 * 1.18, x - 2.4, y + R0 * 1.58, x + 3.2, y + R0 * 1.18, x + 2.4, y + R0 * 1.58), w=.5, col=C); f.rett(x - 3, y + R0 * 1.56, 6, 4.4, "#b9774a", .5, col=C); f.p("M%.1f %.1fh6.4" % (x - 3.2, y + R0 * 1.56), w=1.0, col="#e2b07c")
    return "".join(f.g), "".join(e[4] for e in lumi)


def torre(cx=437.0, base=404.0, punta=215.5, W=43.0):
    """La torre, un poco piu' paffuta di quella vera. La cabina comincia a 226: sopra c'e' solo l'antenna, sottile, che su iPhone SE passa accanto al pulsante dello Storico (25%) e sotto ai Jolly (60%).
    A quota 437 non si allinea col comignolo della casa di davanti, che al 25% la farebbe sembrare appoggiata li'.
    Non ha finestre accese: di sera e di notte resta spenta (D-087)."""
    f = Foglio(5); I, S = "#33241f", .62; T, TS, TC = "#b9835a", "#8d5d40", "#dcb088"; cima = 229.0; H = base - cima; X = [0, .10, .19, .29, .385, .50, .64, .80, 1.0]; Q = [1.0, .735, .55, .40, .295, .200, .138, .096, .074]; e = lambda u: W * float(np.interp(u, X, Q)); y = lambda u: base - H * u
    def lato(us, fn, v):
        return [(cx + v * fn(u), y(u)) for u in us]
    P = lambda p: "M" + "L".join("%.2f %.2f" % q for q in p) + "Z"
    def traliccio(a, b, n, fo, fi, v):                     # un montante: bordi, croci, ombra sul lato destro
        us = np.linspace(a, b, 13); p = lato(us, fo, v) + lato(us[::-1], fi, v); f.p(P(p), T, 0)
        if v > 0:
            f.p(P(lato(us, fo, v) + lato(us[::-1], lambda u: fo(u) * .55 + fi(u) * .45, v)), TS, 0, opacity=.55)
        g = np.linspace(a, b, n + 1)
        for i in range(n):
            u0, u1 = g[i], g[i + 1]; A, B, C, D = (cx + v * fo(u0), y(u0)), (cx + v * fi(u0), y(u0)), (cx + v * fo(u1), y(u1)), (cx + v * fi(u1), y(u1)); f.p("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (*A, *D, *B, *C), w=.72, col=TS); f.p("M%.2f %.2fL%.2f %.2f" % (*C, *D), w=.6, col=TS)
        f.p(P(p), "none", S, col=I); f.p("M" + "L".join("%.2f %.2f" % (q[0] - v * .75 if v < 0 else q[0] - .75, q[1]) for q in lato(us[1:-1], fo, v)), w=.6, col=TC, opacity=.9 if v < 0 else .5)
    def piano(u, k, h, archi):                             # una terrazza: mensole, ringhiera, neve
        a = e(u) + k; t = y(u); f.rett(cx - a, t - h, 2 * a, h, T, S, col=I); f.rett(cx + a * .4, t - h, a * .6, h, TS, 0, opacity=.5); f.rett(cx - a - 1.2, t - h - 1.6, 2 * a + 2.4, 1.9, TC, .5, col=I); n = archi
        for i in range(n):
            q = cx - a + 2 * a * (i + .5) / n; f.p("M%.2f %.2fv%.2fa%.2f %.2f 0 0 1 %.2f 0v%.2fZ" % (q - a / n * .62, t - .5, -h * .42, a / n * .62, a / n * .62, a / n * 1.24, h * .42), "#5b3c2b", 0)
        neve(f, cx - a - 1.4, cx + a + 1.4, t - h - 1.4, 1.9, .6, 6)
    for v in (-1, 1):                                      # i quattro piedi, visti di fronte
        f.rett(cx + v * W * .80 - W * .25, base - 3.4, W * .5, 5.0, "#e7d6b6", S, col=I); traliccio(.015, .222, 3, e, lambda u: W * float(np.interp(u, [0, .10, .22], [.60, .42, .26])), v)
    a, t = W * .50, y(.165)                                # l'arco grande fra i piedi
    s = "M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (cx - a, y(.05), cx - a * .86, t + 1, cx - a * .44, t - 1.6, cx, t - 1.6, cx + a * .44, t - 1.6, cx + a * .86, t + 1, cx + a, y(.05)); f.p(s, w=3.6, col=I); f.p(s, w=2.4, col=T); f.p(s, w=.7, col=TC)
    for v in (-1, 1):
        traliccio(.225, .42, 3, e, lambda u: W * float(np.interp(u, [.2, .42], [.215, .06])), v)
    piano(.215, 3.6, 7.4, 13); us = np.linspace(.405, .955, 25); f.p(P(lato(us, e, -1) + lato(us[::-1], e, 1)), T, 0); f.p(P(lato(us, lambda u: e(u) * .22, 1) + lato(us[::-1], e, 1)), TS, 0, opacity=.5)
    g = [.405]
    while g[-1] < .93:
        g.append(g[-1] + max(.034, e(g[-1]) * 1.55 / H))
    for u0, u1 in zip(g[:-1], [min(q, .955) for q in g[1:]]):
        f.p("M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" % (cx - e(u0), y(u0), cx + e(u1), y(u1), cx + e(u0), y(u0), cx - e(u1), y(u1)), w=.72, col=TS); f.p("M%.2f %.2fH%.2f" % (cx - e(u1), y(u1), cx + e(u1)), w=.6, col=TS)
    f.p(P(lato(us, e, -1) + lato(us[::-1], e, 1)), "none", S, col=I); f.p("M" + "L".join("%.2f %.2f" % (q[0] + .8, q[1]) for q in lato(us[1:-1], e, -1)), w=.65, col=TC); piano(.41, 2.8, 5.4, 9)
    z = y(.955); f.rett(cx - 6.6, z - 4.6, 13.2, 4.8, T, S, col=I); f.rett(cx + 2.2, z - 4.6, 4.4, 4.8, TS, 0, opacity=.5); f.p("M%.2f %.2fh10" % (cx - 5, z - 2.6), w=1.5, col="#5b3c2b"); f.rett(cx - 7.6, z - 6.0, 15.2, 1.8, TC, .5, col=I); neve(f, cx - 7.4, cx + 7.4, z - 5.8, 1.6, .5, 5)   # la cabina in alto
    f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2fZ" % (cx - 4.2, z - 6.6, cx - 4.0, z - 11.8, cx + 4.0, z - 11.8, cx + 4.2, z - 6.6), T, S, col=I); neve(f, cx - 3.4, cx + 3.4, z - 9.4, 2.0, .3, 3); f.p("M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (cx - 1.25, z - 10.6, cx, punta, cx + 1.25, z - 10.6), T, .55, col=I); return "".join(f.g), ""
