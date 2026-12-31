"""I cuori di San Valentino a Parigi (T-089): ghirlande, vetrine, porte, balconi, palloncini, e il cuore grande che scende (cade/cuore-4).
python cuori.py -> t089/giro/cade/cuore-4_<luce>.webp"""
import os, sys
sys.dont_write_bytecode = True
import numpy as np
ROSSO, ROSA, PANNA = ("#e8283c", "#ff7d8b", "#a8142a"), ("#ff8fa9", "#ffd0da", "#d95a7c"), ("#fff3ec", "#ffffff", "#e3bfb8"); TRE = (ROSSO, ROSA, PANNA)
FORMA = "M0 9.6C-13 .8 -14.2 -8.4 -7.7 -11C-3.6 -12.4 -.9 -9.8 0 -6.9C.9 -9.8 3.6 -12.4 7.7 -11C14.2 -8.4 13 .8 0 9.6Z"          # alto 21, largo 22, centrato


def cuore(f, x, y, r, tinte=ROSSO, gira=0.0, filo=1.2, luce=True):
    """`r`: meta' larghezza in punti."""
    k = r / 11.0; b, c, s = tinte; f.g.append('<g transform="translate(%.2f %.2f) rotate(%.1f) scale(%.3f)">' % (x, y, gira, k)); f.p(FORMA, b, filo / k)
    if luce: f.p("M10.6 -4.6C10.4 .6 5.4 5.4 0 9.2C3.6 5 7.6 1 8.4 -4.6Z", s, 0, opacity=.55); f.p("M-8.6 -5.4C-8.6 -7.8 -7.2 -9.2 -5.2 -9.2", w=2.0, col=c)
    f.g.append("</g>"); f.c.append('<path d="%s" transform="translate(%.2f %.2f) rotate(%.1f) scale(%.3f)"/>' % (FORMA, x, y, gira, k))      # dove brilla di sera e di notte


def ghirlanda(f, x0, y0, x1, y1, cala, n, r, salta=0):
    """Un filo fra due lampioni coi cuori appesi: rosso, rosa, panna."""
    t = np.linspace(0, 1, 41); y = lambda q: y0 + (y1 - y0) * q + 4 * cala * q * (1 - q); f.p("M" + "L".join("%.2f %.2f" % (x0 + (x1 - x0) * q, y(q)) for q in t), w=1.3, col="#3a2a2c")
    for i in range(n): q = (i + .5) / n; p = r * (1.18 if i % 3 == 0 else .92); cuore(f, x0 + (x1 - x0) * q, y(q) + p * .86, p, TRE[(i + salta) % 3], 7 * (1 - 2 * q) + (4 if i % 2 else -4), 1.1)


def fili(f, x0, x1, y, lunghi, r):
    """In vetrina: cuori di carta appesi a fili di lunghezza diversa."""
    for i, l in enumerate(lunghi): x = x0 + (x1 - x0) * (i + .5) / len(lunghi); f.p("M%.2f %.2fv%.2f" % (x, y, l), w=.7, col="#5b4648"); cuore(f, x, y + l + r * .5, r, TRE[i % 2] if i % 3 != 2 else PANNA, (-8, 6, -4)[i % 3], .9)


def insegna(f, x, y, r=5.2):
    """Al posto del nome, sull'insegna: un cuore grande fra due piccoli."""
    cuore(f, x, y, r, ROSSO, 0, 1.0); cuore(f, x - r * 2.5, y + .4, r * .62, PANNA, -8, .9); cuore(f, x + r * 2.5, y + .4, r * .62, PANNA, 8, .9)


def palloncini(f, x, y, quali):
    """Palloncini a cuore legati in un punto. `quali`: spostamento x, altezza, raggio, tinta, inclinazione."""
    for u, v, r, t, g in quali: f.p("M%.2f %.2fC%.2f %.2f %.2f %.2f %.2f %.2f" % (x, y, x + u * .1, y - v * .45, x + u * .9, y - v * .55, x + u, y - v + r * .8), w=.9, col="#2a2426")
    for u, v, r, t, g in quali:
        f.p("M%.2f %.2fl-2.2 3.4h4.4Z" % (x + u, y - v + r * .80), t[0], .9); cuore(f, x + u, y - v, r, t, g, 1.4); f.g.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="#fff" opacity=".75" transform="rotate(-35 %.2f %.2f)"/>' % (x + u - r * .46, y - v - r * .50, r * .20, r * .11, x + u - r * .46, y - v - r * .50))
    f.p("M%.2f %.2fl-4 3M%.2f %.2fl4 3" % (x, y, x, y), w=1.4, col="#e8283c")


def addobba(f, case):
    """Sulle botteghe, dopo il resto. Le misure sono in punti dal bordo sinistro di ogni casa."""
    for c, x in case:
        if c in ("bistrot", "caffe", "blu"):
            a, b = {"bistrot": ((20, 51), (110, 142)), "caffe": ((14, 46), (106, 138)), "blu": ((18, 50), (110, 141))}[c]
            for x0, x1 in (a, b): fili(f, x + x0, x + x1, 528.5, (7, 15, 5), 4.4)
        elif c in ("libri", "bordo", "senape"):
            m = {"libri": 78, "bordo": 73, "senape": 74}[c]; insegna(f, x + m, {"libri": 499.5, "bordo": 502.5, "senape": 502}[c]); cuore(f, x + m, {"libri": 533, "bordo": 537, "senape": 537}[c], 8.5, ROSSO, 0, 1.2); cuore(f, x + m, {"libri": 532.6, "bordo": 536.6, "senape": 536.6}[c], 4.0, PANNA, 0, .8, False)
        else:
            x0, x1, i = {"fiori": (48, 140, 76), "rosa": (18, 112, 76)}[c]; fili(f, x + x0, x + x1, {"fiori": 520, "rosa": 521}[c], (6, 14, 8, 17, 7), 5.0); insegna(f, x + i, {"fiori": 508, "rosa": 508}[c])


def grande(luci=("giorno", "sera", "notte")):
    """Il quarto cuore che scende: grande, lucido, col bordo d'inchiostro degli altri tre. 141 px, cioe' 47 punti a misura piena; attorno resta sempre un orlo vuoto, senno' girando il bordo si seghetta."""
    from PIL import Image
    from fogli import rendi, accendi, T
    from davanti import Foglio
    f = Foglio(3); cuore(f, 24.5, 24.9, 19.4, ROSSO, -6, 2.0); f.g.append('<ellipse cx="15" cy="16" rx="3.6" ry="2" fill="#fff" opacity=".8" transform="rotate(-35 15 16)"/>'); a = rendi("".join(f.g), "cuore4", 47)[:141, :141]; o = T + "giro/cade/"; os.makedirs(o, exist_ok=True)
    for l in luci: q = accendi(a, a * 0, l, .15); m = dict(giorno=0, sera=.25, notte=.55)[l]; q[..., :3] = q[..., :3] * (1 - m) + a[..., :3] * np.array([1., .86, .84]) * m; im = np.dstack([q[..., :3] / np.maximum(q[..., 3:], 1e-3), q[..., 3]]); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(o + "cuore-4_%s.webp" % l, quality=82, alpha_quality=95, method=6); print(l, os.path.getsize(o + "cuore-4_%s.webp" % l))


if __name__ == "__main__": grande()
