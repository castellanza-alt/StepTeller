"""Il ponte di pietra (T-046): python ponte.py. Torrente, rocce e cespugli sono quelli di oggi (4c-ponte-intero.png); il ponte rosso e la sua staccionata
spariscono sotto un ponte disegnato qui: parapetto, arco a conci, muretti. Scrive pezzi/ponte.png. Unita': pixel dell'immagine grande (6,74 per punto)."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI]
import cv2, numpy as np
T = "/Volumes/SSD/Temp/NEAT/t046/"; M3 = "/Volumes/SSD/Temp/NEAT/t041/m3/"
C = 1.3015; XC = 822 * C; INK = np.array([.07, .07, .08], np.float32); FUGA = np.array([.30, .26, .23], np.float32)
PIETRA = [np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255 for h in ("D8CCB4", "CFC2AA", "DDD2BC", "C9BDA6", "D3C6AC")]


def campo(o, p, col, orlo=None, w=4):
    q = np.round(np.asarray(p, float) * 16).astype(np.int32); m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); k = (m / 255.).astype(np.float32)[..., None]
    o[..., :3] = o[..., :3] * (1 - k) + np.asarray(col, np.float32) * k; o[..., 3:] = np.maximum(o[..., 3:], k)
    if orlo is not None:
        filo(o, p, w, orlo, True)


def filo(o, p, w, col=INK, chiusa=False):
    q = np.round(np.asarray(p, float) * 16).astype(np.int32); m = np.zeros(o.shape[:2], np.uint8); cv2.polylines(m, [q], chiusa, 255, w, cv2.LINE_AA, 4); k = (m / 255.).astype(np.float32)[..., None]
    o[..., :3] = o[..., :3] * (1 - k) + col * k; o[..., 3:] = np.maximum(o[..., 3:], k)


def concio(o, p, g, luce=1.0, w=4):
    """Una pietra: colore un po' diverso, filo chiaro in alto, ombra in basso. p: angoli in alto da sinistra, poi in basso da destra."""
    p = np.asarray(p, float); n = len(p) // 2; c = PIETRA[int(g.integers(len(PIETRA)))] * luce * g.uniform(.965, 1.03); campo(o, p, np.clip(c, 0, 1)); su, giu = p[:n], p[n:][::-1]; f = lambda t: su * (1 - t) + giu * t
    campo(o, np.concatenate([f(.80), f(1.0)[::-1]]), np.clip(c * .88, 0, 1)); campo(o, np.concatenate([f(0), f(.12)[::-1]]), np.clip(c * 1.08, 0, 1))
    if g.random() < .13:                                 # una crepa o due scheggiature, come nelle rocce accanto
        a = f(g.uniform(.25, .6))[n // 2] + g.uniform(-14, 14, 2); filo(o, [a, a + (g.uniform(-14, 14), g.uniform(8, 14)), a + (g.uniform(-14, 14), g.uniform(20, 32))], 3, FUGA)
    filo(o, p, w, FUGA, True)


def corsi(o, su, righe, x0, x1, g, luce=1.0, passo=(84, 140)):
    """Corsi di pietre che seguono la curva `su(x)`: righe = scostamenti verso il basso."""
    for r in range(len(righe) - 1):
        a, b = righe[r], righe[r + 1]; x = x0 - g.uniform(0, passo[0])
        while x < x1:
            y = min(x + g.uniform(*passo), x1); y = x1 if x1 - y < passo[0] * .5 else y; l = max(x, x0); xs = np.linspace(l, y, 4)
            if y - l > 6:
                concio(o, np.concatenate([np.stack([xs, su(xs) + a], 1), np.stack([xs, su(xs) + b], 1)[::-1]]), g, luce)
            x = y


def fascia(o, su, a, b, x0, x1, luce, w=7):
    """Copertina o marcapiano: una lastra lunga con pochi tagli."""
    xs = np.linspace(x0, x1, 60); p = np.concatenate([np.stack([xs, su(xs) + a], 1), np.stack([xs, su(xs) + b], 1)[::-1]]); c = PIETRA[2] * luce; campo(o, p, np.clip(c, 0, 1)); m = a + (b - a) * .62
    campo(o, np.concatenate([np.stack([xs, su(xs) + m], 1), np.stack([xs, su(xs) + b], 1)[::-1]]), np.clip(c * .86, 0, 1))
    for x in np.arange(x0 + 130, x1 - 60, 176):
        filo(o, [(x, su(x) + a), (x, su(x) + b)], 4, FUGA)
    filo(o, p, w, INK, True)


def pilastro(o, x0, x1, y0, y1, g):
    su = lambda x: np.zeros_like(np.asarray(x, float)) + y0 + 34; corsi(o, su, np.arange(0, y1 - y0 - 34 + 1, 62), x0, x1, g, 1.0, (70, 90)); filo(o, [(x0, y0 + 34), (x1, y0 + 34), (x1, y1), (x0, y1)], 7, INK, True)
    campo(o, [(x0 - 14, y0), (x1 + 14, y0), (x1 + 14, y0 + 36), (x0 - 14, y0 + 36)], PIETRA[2]); campo(o, [(x0 - 14, y0 + 22), (x1 + 14, y0 + 22), (x1 + 14, y0 + 36), (x0 - 14, y0 + 36)], PIETRA[2] * .86); filo(o, [(x0 - 14, y0), (x1 + 14, y0), (x1 + 14, y0 + 36), (x0 - 14, y0 + 36)], 7, INK, True)
    xm = (x0 + x1) / 2; campo(o, [(x0 + 2, y0), (xm, y0 - 34), (x1 - 2, y0)], PIETRA[0], INK, 7); campo(o, [(xm, y0 - 30), (x1 - 8, y0 - 3), (xm, y0 - 3)], PIETRA[0] * .84); filo(o, [(x0 + 2, y0), (xm, y0 - 34), (x1 - 2, y0)], 7, INK, True)


SU = lambda x: C * (1306 + 128 * ((np.asarray(x, float) / C - 822) / 630) ** 2)      # la schiena del parapetto
ell = lambda a, b, cy, t: np.stack([XC + a * C * np.cos(t), cy * C - b * C * np.sin(t)], 1)
E3, E2, E1 = (470, 230, 1812), (486, 236, 1778), (536, 286, 1778)     # arco: bordo lontano, bordo vicino, fuori dei conci


def ponte(h, w):
    g = np.random.default_rng(7); o = np.zeros((h, w, 4), np.float32); x0, x1 = 160 * C, 1484 * C; t = np.linspace(0, np.pi, 90)
    corsi(o, SU, [150 + 62 * i for i in range(11)], x0, x1, g, .93)                     # timpani
    xs = np.linspace(x0, x1, 60); campo(o, np.concatenate([np.stack([xs, SU(xs) + 172], 1), np.stack([xs, SU(xs) + 196], 1)[::-1]]), PIETRA[1] * .72)      # ombra sotto il marcapiano
    k = 35; a = np.linspace(0, np.pi, k + 1)                                            # conci
    fuori, dentro = ell(*E1, a), ell(*E2, a)
    for i in range(k):
        concio(o, np.array([fuori[i + 1], fuori[i], dentro[i], dentro[i + 1]]), g, 1.03, 5)
    filo(o, ell(*E1, t), 7); m = k // 2; c = np.array([fuori[m + 1] + (-5, -16), fuori[m] + (5, -16), dentro[m] + (2, 7), dentro[m + 1] + (-2, 7)]); concio(o, c, g, 1.07, 6); filo(o, c, 7, INK, True)
    # sotto l'arco: buio, coi giunti che seguono la volta; poi il vuoto
    v = np.concatenate([ell(*E2, t), [(XC - 486 * C, 1900 * C), (XC + 486 * C, 1900 * C)]]); campo(o, v, np.array([.30, .27, .27])); q, r = ell(*E2, a[::2]), ell(*E3, a[::2])
    for p1, p2 in zip(q, r):
        filo(o, [p1, p2], 4, INK * 1.6)
    filo(o, ell(478, 233, 1795, t), 4, INK * 1.6); m_ = np.zeros((h, w), np.uint8); cv2.fillPoly(m_, [np.round(np.concatenate([ell(*E3, t), [(XC - 470 * C, h), (XC + 470 * C, h)]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); vuoto = m_.astype(np.float32) / 255
    filo(o, ell(*E3, t), 7); filo(o, ell(*E2, t), 7); z = cv2.erode(vuoto, np.ones((5, 5), np.uint8)); o[..., 3] *= 1 - z
    for a_, b_, s in ((0, 124 * C, 0), (1522 * C, w, 1)):                                # muretti delle rive
        su = lambda x: np.zeros_like(np.asarray(x, float)) + 1462 * C; corsi(o, su, [30, 92, 154, 216, 278, 340], a_, b_, g, .97, (78, 120)); fascia(o, su, 0, 32, a_ - 20, b_ + 20, 1.03)
    corsi(o, SU, [26, 88, 150], x0, x1, g, 1.0); fascia(o, SU, 146, 174, x0, x1, 1.0); fascia(o, SU, 0, 30, x0, x1, 1.05)
    pilastro(o, 118 * C, 200 * C, 1392 * C, 1720 * C, g); pilastro(o, 1444 * C, 1526 * C, 1392 * C, 1720 * C, g); return o


if __name__ == "__main__":
    a = cv2.imread(M3 + "4c-ponte-intero.png", -1).astype(np.float32) / 255; a = np.dstack([a[..., 2::-1], a[..., 3]])[4:2783, 2493:].copy(); h, w = a.shape[:2]
    v = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV); rosso = (((v[..., 0] < 46) | (v[..., 0] > 325)) & (v[..., 1] > .45) & (v[..., 2] > .12) & (a[..., 3] > .3)).astype(np.uint8)
    # davanti al ponte: cio' che sta sotto questa linea e non e' ponte
    L = np.array([(0, 1622), (60, 1628), (105, 1640), (190, 1640), (215, 1606), (290, 1605), (320, 1640), (385, 1690), (470, 1730), (640, 1760), (900, 1770), (905, 1700), (1235, 1690), (1300, 1720), (1350, 1665), (1440, 1640), (1452, 1640), (1568, 1650)], float) * C
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.concatenate([L, [(w, h), (0, h)]]).astype(np.int32)], 1); e = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    r = cv2.morphologyEx(rosso, cv2.MORPH_OPEN, e(5)); zona = np.zeros((h, w), np.uint8); zona[int(1440 * C):int(1790 * C)] = 1; n, lab, st, _ = cv2.connectedComponentsWithStats(r * zona); r = ((lab > 0) & (st[lab, 4] > 260)).astype(np.uint8); r = cv2.dilate(r, e(13))
    m = m * (1 - r) * (a[..., 3] > .5); s = v[..., 2] * (v[..., 1] * 0 + 1); vivo = ((s > .2) & (m > 0)).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, e(9)), cv2.MORPH_CLOSE, e(9)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = ((lab > 0) & (st[lab, 4] > 5000)).astype(np.uint8)
    f = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6); f = np.clip((f - .35) / .3, 0, 1); orlo = np.clip((cv2.GaussianBlur(cv2.dilate(m, e(13)).astype(np.float32), (0, 0), 1.6) - .35) / .3, 0, 1); riga = np.zeros((h, w), np.float32); riga[:int(1800 * C)] = 1
    P = ponte(h, w); d = a.copy(); y, x = np.mgrid[0:h, 0:w]; d[(x > 1150 * C) & (y < 1600 * C)] = 0; d[(r > 0) & (y < 1800 * C)] = 0      # l'albero di destra e' tagliato: lo sostituisce quello intero, dietro
    al = P[..., 3:]; o = np.dstack([d[..., :3] * (1 - al) + P[..., :3] * al, d[..., 3:] * (1 - al) + al]); k = (orlo * riga * al[..., 0])[..., None]; o[..., :3] = o[..., :3] * (1 - k) + INK * k; k = (f * a[..., 3])[..., None]; o[..., :3] = o[..., :3] * (1 - k) + a[..., :3] * k; o[..., 3:] = np.maximum(o[..., 3:], k)
    cv2.imwrite(T + "pezzi/ponte.png", (np.clip(np.dstack([o[..., 2::-1], o[..., 3]]), 0, 1) * 255 + .5).astype(np.uint8)); print("ponte", w, "x", h)
    k = o[..., 3:]; z = o[..., :3] * k + np.array([.62, .69, .75]) * (1 - k); cv2.imwrite(T + "giro/ponte2.jpg", (cv2.resize(z[1150:], None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA)[..., ::-1] * 255).astype(np.uint8))
