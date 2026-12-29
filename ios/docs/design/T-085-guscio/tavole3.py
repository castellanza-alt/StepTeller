"""Le tavole del terzo giro di T-085, tutte sulla Home vera di notte (home-notte.png, home.sh).
python tavole3.py pulita    T-085-A-e-B.jpg: A e B affiancate, pixel veri di un iPhone da 1179, senza misure
python tavole3.py misure    T-085-misure.jpg: in piedi, A e B con la misura del guscio, e le tre pose del passaggio; ingrandite e a grandezza di Home
python tavole3.py striscia  T-085-passaggio-grezzo.jpg: le pose e quello che c'e' in mezzo, senza tempi ne' rimbalzi: solo per vedere se qualcosa scatta"""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
import guscio_solido as S, pose as P, sdraiata as D, video_guscio as V

T = V.T; F = lambda q: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", q); BLU = (22, 28, 52); GIALLO = (255, 214, 92)
BOX = (-420, -120, 1300, 1400)


def slo(c, k, luce="notte"):
    t = P.Tela(k, *BOX, luce, T + "pezzi", 2); D.figura(t, **c); return cv2.resize(t.o, (t.W // 2, t.H // 2), interpolation=cv2.INTER_AREA)


img = lambda o: Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype(np.uint8))


def home(c):
    """La Home intera, 1179 x 2556, con Slo al suo posto e alla sua misura."""
    o = V.fondo(1.0); V.posa(o, slo(c, V.K), round(V.PX + (BOX[0] - 480) * V.K), round(V.PY + (BOX[1] - 1280) * V.K)); return img(o)


def grande(c, k, w, h, x0, y0):
    """Ingrandita, con dietro la stessa Home: (x0, y0) in px di Slo e' l'angolo in alto a sinistra."""
    s = k / .511; x, y = 376.3 + (x0 - 480) * .511, 2126.2 + (y0 - 1280) * .511; o = cv2.warpAffine(V.leggi("home-notte.png"), np.array([[s, 0, -x * s], [0, s, -y * s]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); o = np.clip(o, 0, 1)
    V.posa(o, slo(c, k), round((BOX[0] - x0) * k), round((BOX[1] - y0) * k)); return img(o)


def tratteggio(d, p, w, col, passo=22):
    p = np.asarray(p, float); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    for a in np.arange(0, s[-1], passo):
        q = [(np.interp(z, s, p[:, 0]), np.interp(z, s, p[:, 1])) for z in np.linspace(a, min(a + passo * .55, s[-1]), 6)]; d.line(q, fill=col, width=w, joint="curve")


def misura(im, k, x0, y0, c):
    """Il righello: 600 px di Slo, e tratteggiato tutto il guscio, anche dove la testa lo copre."""
    d = ImageDraw.Draw(im); z = lambda x, y: ((x - x0) * k, (y - y0) * k); pi = c.get("piega", 0.); g = c.get("gc", D.C0); sag = max(S.contorni(S.campo(S.assi(pi), pi)[0] > 0), key=len) / S.K - S.L; tratteggio(d, [z(g[0] + x, g[1] + y) for x, y in np.vstack([sag, sag[:1]])], 4, GIALLO); f = F(38)
    if pi < 45:
        x = 20; a, b = z(x, g[1] - 300), z(x, g[1] + 300); d.line([a, b], fill=GIALLO, width=5); [d.line([(p[0] - 14, p[1]), (p[0] + 14, p[1])], fill=GIALLO, width=5) for p in (a, b)]; d.text((a[0] - 86, (a[1] + b[1]) / 2 - 20), "600", font=f, fill=GIALLO, stroke_width=4, stroke_fill=BLU)
    else:
        y = 1346; a, b = z(g[0] - 300, y), z(g[0] + 300, y); d.line([a, b], fill=GIALLO, width=5); [d.line([(p[0], p[1] - 14), (p[0], p[1] + 14)], fill=GIALLO, width=5) for p in (a, b)]; d.text((b[0] + 18, b[1] - 22), "600", font=f, fill=GIALLO, stroke_width=4, stroke_fill=BLU)
    return im


def scritta(im, s, q=40, x=22, y=16):
    d = ImageDraw.Draw(im); d.text((x, y), s, font=F(q), fill="white", stroke_width=4, stroke_fill=BLU); return im


if __name__ == "__main__":
    V.prepara(); q = sys.argv[1]
    if q == "pulita":
        w, y0, y1 = 588, 1150, 1930; o = Image.new("RGB", (1179, y1 - y0), "white")
        for i, n in enumerate("ab"):
            o.paste(scritta(home(D.POSE["dorme_" + n]).crop((24, y0, 24 + w, y1)), n.upper(), 64, 26, 14), (i * (w + 3), 0))
        o.save(T + "T-085-A-e-B.jpg", quality=95); print(o.size)
    elif q == "misure":
        w, h, k, x0, y0 = 880, 900, .62, -200, -20; hh = 620; righe = [[("in_piedi", "In piedi, com'è oggi"), ("dorme_a", "A · bordo dietro la testa"), ("dorme_b", "B · bordo sopra la nuca")], [("gambe_piegate", "1 · gambe piegate"), ("corpo_inclinato", "2 · corpo inclinato"), ("mento_a_terra", "3 · mento a terra")]]
        o = Image.new("RGB", (3 * w, 2 * (90 + h + hh)), BLU); d = ImageDraw.Draw(o); y = 0
        for r, tit in zip(righe, ("Il guscio ha una misura sola: 600 in piedi, 600 a terra (nel video di prima diventava 1146)", "Il passaggio: tre pose dello stesso movimento, stesso guscio e stessa testa")):
            d.text((22, y + 20), tit, font=F(44), fill="white"); y += 90
            for i, (n, s) in enumerate(r):
                c = D.POSE[n]; im = grande(c, k, w - 4, h - 4, x0, y0); im = misura(im, k, x0, y0, c) if r is righe[0] else im; o.paste(scritta(im, s), (i * w + 2, y + 2)); o.paste(scritta(home(c).crop((0, 1330, w - 4, 1330 + hh - 4)), "a grandezza di Home", 28), (i * w + 2, y + h + 2))
            y += h + hh
        o.save(T + "T-085-misure.jpg", quality=92); print(o.size)
    else:
        def mezzo(a, b, u):
            a, b = {**D.FERMA, **a}, {**D.FERMA, **b}; return {n: tuple(x + (y - x) * u for x, y in zip(a[n], b[n])) if isinstance(a[n], tuple) else a[n] + (b[n] - a[n]) * u if isinstance(a[n], float) else (b[n] if u >= .5 else a[n]) for n in a}
        po = [D.POSE[n] for n in ("in_piedi", "gambe_piegate", "corpo_inclinato", "mento_a_terra", "dorme_a")]; fr = [(0, 0), (0, .5), (1, 0), (1, .35), (1, .7), (2, 0), (2, .25), (2, .48), (2, .75), (3, 0), (3, .4), (4, 0)]; w = 560; o = Image.new("RGB", (4 * w, 3 * w), BLU)
        for i, (a, u) in enumerate(fr):
            o.paste(scritta(grande(mezzo(po[a], po[min(a + 1, 4)], u), .40, w - 4, w - 4, -220, -60), str(i + 1), 34), (i % 4 * w + 2, i // 4 * w + 2))
        o.save(T + "T-085-passaggio-grezzo.jpg", quality=92); print(o.size)
