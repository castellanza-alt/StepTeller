"""Pezzo 6 della specifica M4: i fermi dei widget. python m4_widget_fermi.py   Scrive .../t041/m4/consegna/7-widget-*.png, 3 pixel per punto."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
import m4 as A, m4_pagine as G, m4_feste as E, m4_pezzi as Z, comandi as ui, fumetto as F
from figura import Figura
from fermo import D
P = 3


def incolla(b, a, x, y, r=23, alfa=1.0):
    h, w = a.shape[:2]; m = np.zeros((h, w), np.uint8); q = round(r * P)
    cv2.rectangle(m, (q, 0), (w - q - 1, h), 255, -1); cv2.rectangle(m, (0, q), (w, h - q - 1), 255, -1)
    for cx, cy in ((q, q), (w - q - 1, q), (q, h - q - 1), (w - q - 1, h - q - 1)):
        cv2.circle(m, (cx, cy), q, 255, -1, cv2.LINE_AA)
    m = (m / 255.0 * alfa)[..., None].astype(np.float32); z = b[round(y * P):round(y * P) + h, round(x * P):round(x * P) + w]; z[:] = np.clip(a, 0, 1) * m + z * (1 - m)


def fondo(h, a, z):
    y = np.linspace(0, 1, h * P)[:, None, None]; return np.broadcast_to(np.array(a) * (1 - y) + np.array(z) * y, (h * P, 393 * P, 3)).astype(np.float32).copy()


def tinta(b, x, y, px, col, luce="giorno", pose=None, colori=False):
    """Slo nei widget semplici: grigia (`.desaturated`) o tinta, coi contorni; a colori in StandBy."""
    f = Figura(D + "slo/oggi", .1375 * 1.06 * px * P, luce, ss=2).rendi(pose or A.PARLA, b.shape[1], b.shape[0], round(x * P), round(y * P)); a = f[..., 3:4]; rgb = f[..., :3]
    if not colori:
        g = (rgb * [.2126, .7152, .0722]).sum(2, keepdims=True); rgb = g * np.array(col)
    b[:] = rgb + b * (1 - a)


def semplice(n, ob, av, sotto, medio, col, colori=False, sf=None):
    """Senza mondo e senza bordi: quando iOS toglie il fondale e riduce tutto a una tinta."""
    w, h = (338 if medio else 158), 158; b = sf.copy(); hx = lambda c: "#%02X%02X%02X" % tuple(round(255 * v) for v in c); c = hx(col); fatto = av >= 1
    x0, x1, y = 16, (w - 34 if not medio else w - 40), 139; x = x0 + (x1 - x0) * av
    if n:
        tinta(b, (w - 38) if not medio else 284, 127, .44 if not medio else .52, col if colori else (1, 1, 1), pose=A.ESULTA if fatto else None, colori=colori)
        s = '<text x="15" y="%g" font-size="%g" fill="%s" style="font-family:AN">%s</text>' % (48, 36 if not medio else 42, c, n)
        if medio:
            s += '<text x="%g" y="48" font-size="19" fill="#fff" style="font-family:AN">PASSI</text>' % (15 + F.largo(n, 42) + 8)
        s += '<text x="16" y="70" font-size="15" fill="#fff" style="font-family:R;font-weight:750">%s</text>' % (ob if not fatto or medio else "Bandierina")
        s += '<text x="16" y="%d" font-size="15" fill="#fff" style="font-family:R;font-weight:750">%s</text>' % (90 if medio else 88, sotto if medio else "presa!" if fatto else "")
        s += '<path d="M%g,%g H%g" stroke="#fff" stroke-opacity=".32" stroke-width="9" stroke-linecap="round"/><path d="M%g,%g H%g" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % (x0, y, x1, x0, y, max(x, x0 + 1), c)
        s += '<path d="M%g,%g V%g" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/><path d="M%g,%g l14,4.5 l-14,5 z" fill="%s" stroke="%s" stroke-width="1.6" stroke-linejoin="round"/>' % (x1 + 9, y + 5, y - 17, x1 + 10, y - 17, c if fatto else "none", c)
    else:
        tinta(b, w / 2, 144, .52, (1, 1, 1), colori=colori); s = '<text x="%g" y="34" text-anchor="middle" font-size="24" fill="#fff" style="font-family:AN">APRI NEAT</text>' % (w / 2)
    Z.png(b, A.svg("giorno", s, w, h), w, h); return b


def normali():
    """Le tre luci e gli stati, coi fondali veri."""
    b = fondo(1040, (.62, .70, .80), (.34, .38, .50)); S = "su 10.000"; y = 18
    for luce, n, av, t in (("giorno", "3.800", .38, .25), ("sera", "7.510", .751, .75), ("notte", "10.240", 1, 1)):
        f = av >= 1; m = {"3.800": "73 min alla bandierina", "7.510": "30 min alla bandierina"}.get(n, "Bandierina presa!")
        incolla(b, G.medio(luce, n, S, av, m, t), 27, y); y += 170
    for i, (luce, n, ob, av, t) in enumerate((("giorno", "3.800", S, .38, .25), ("giorno", "10.240", "Bandierina presa!", 1, 1), ("sera", "7.510", S, .751, .75), ("notte", "5.120", S, .512, .5), ("notte", "0", S, .0, 0), ("sera", "", "", 0, 0))):
        incolla(b, G.piccolo(luce, n, ob, av, "", t), 27 + 180 * (i % 2), y + 170 * (i // 2))
    Z.salva(b, "7-widget-luci")


def colorati():
    b = fondo(1040, (.18, .30, .46), (.40, .22, .34)); y, x = np.mgrid[0:b.shape[0], 0:b.shape[1]] / P
    for cx, cy, r, c in ((80, 160, 190, (.86, .55, .32)), (330, 420, 210, (.20, .55, .60)), (60, 700, 200, (.55, .25, .45)), (330, 900, 180, (.85, .60, .35))):
        k = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / r ** 2)[..., None]; b[:] = b * (1 - k * .7) + np.array(c) * k * .7
    A3 = ("3.800", "su 10.000", .38, "73 min alla bandierina"); B3 = ("10.240", "su 10.000", 1, "Bandierina presa!"); V = ("", "", 0, "")
    def riga(y0, quali, vetro, col, colori=False):
        x = 27
        for d, medio in quali:
            w = 338 if medio else 158; sf = b[round(y0 * P):round(y0 * P) + 474, x * P:(x + w) * P].copy(); sf = vetro(sf).astype(np.float32); incolla(b, semplice(*d, medio, col, colori, sf), x, y0); x += 180
    chiaro = lambda s: s * .52 + .02; scuro = lambda s: s * .10 + np.array([.09, .09, .10])
    riga(18, [(A3, True)], chiaro, (1, 1, 1)); riga(188, [(A3, False), (B3, False)], chiaro, (1, 1, 1))
    ar = (1.0, .62, .30); riga(358, [(A3, True)], scuro, ar); riga(528, [(B3, False), (V, False)], scuro, ar); riga(698, [(B3, True)], scuro, ar)
    nero = lambda s: s * 0; riga(868, [(A3, False), (B3, False)], nero, (1, 1, 1), True); Z.salva(b, "7-widget-colorati")


def blocco():
    """La schermata di blocco: una tinta sola, disegni che reggono senza colore. A sinistra in corso, a destra presa."""
    b = fondo(330, (.16, .24, .40), (.44, .36, .46)); s = ""
    def tondo(x, y, t, p):
        c = 2 * np.pi * 32.5; q = '<circle cx="36" cy="36" r="36" fill="#fff" fill-opacity=".14"/><circle cx="36" cy="36" r="32.5" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7"/><circle cx="36" cy="36" r="32.5" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-dasharray="%g 999" stroke-opacity="%d" transform="rotate(-90 36 36)"/>' % (c * p, p > 0)
        f = min(20, 20 * 44 / F.largo(t, 20)); q += '<text x="36" y="47" text-anchor="middle" font-size="%g" fill="#fff" style="font-family:AN">%s</text>' % (f, t)
        q += '<path d="M33,22 V11 M33,11 l8,2.8 l-8,2.8" fill="%s" stroke="#fff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>' % ("#fff" if p >= 1 else "none")
        return '<g transform="translate(%g,%g)">%s</g>' % (x, y, q)
    def rett(x, y, n, sotto, p):
        q = '<text x="0" y="25" font-size="27" fill="#fff" style="font-family:AN">%s</text><text x="%g" y="25" font-size="14" fill="#fff" style="font-family:AN">PASSI</text><text x="0" y="45" font-size="15" fill="#fff" style="font-family:R;font-weight:700">%s</text>' % (n, F.largo(n, 27) + 6, sotto)
        q += '<path d="M4.5,60 H137" stroke="#fff" stroke-opacity=".32" stroke-width="9" stroke-linecap="round"/><path d="M4.5,60 H%g" stroke="#fff" stroke-width="9" stroke-linecap="round"/>' % (4.5 + 132.5 * p)
        q += "".join('<circle cx="%g" cy="60" r="2" fill="%s"/>' % (4.5 + 132.5 * t, "#445" if p > t else "#fff") for t in (.25, .5, .75))
        q += '<path d="M147,67 V51" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><path d="M148,51 l10,3.4 l-10,3.4 z" fill="%s" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>' % ("#fff" if p >= 1 else "none")
        return '<g transform="translate(%g,%g)">%s</g>' % (x, y, q)
    s += '<text x="196" y="42" text-anchor="middle" font-size="16" fill="#fff" style="font-family:R;font-weight:650">⚑ 3.800 passi</text>'
    s += tondo(24, 70, "3.800", .38) + tondo(108, 70, "10,2K", 1) + tondo(192, 70, "—", 0) + tondo(276, 70, "104K", 1)
    s += rett(24, 172, "3.800", "73 min alla bandierina", .38) + rett(210, 172, "10.240", "Bandierina presa!", 1)
    s += '<text x="24" y="292" font-size="20" fill="#fff" style="font-family:R;font-weight:850">Apri NEAT</text>'
    Z.png(b, A.svg("giorno", s, 393, 330), 393, 330); Z.salva(b, "7-widget-blocco")


if __name__ == "__main__":
    ui.LAVORO = A.OUT + "giro/pagina"; [f() for f in (normali, colorati, blocco) if len(sys.argv) < 2 or f.__name__ in sys.argv]
