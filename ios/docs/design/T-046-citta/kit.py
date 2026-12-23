"""Palazzi e botteghe composti coi pezzi della stessa immagine (T-046): python kit.py
Un piano, una bottega, un tetto: si impilano, si cambiano intonaco, persiane, tenda, legno e vetrina. Unita': pixel dell'immagine di Canva.
Scrive t046/pezzi/<nome>.png e <nome>.json: luci (rettangoli di vetro) e appoggi (dove si posa la neve)."""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
T = "/Volumes/SSD/Temp/NEAT/t046/pezzi/"
INK = (.08, .08, .08); PASSO_T = 47
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
rampa = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)


def leggi(n):
    a = cv2.imread(T + n + ".png", -1).astype(np.float32) / 255; return np.dstack([a[..., 2::-1], a[..., 3]])


def hsv(c):
    h = cv2.cvtColor(np.clip(c[..., :3], 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV); return h[..., 0], h[..., 1], h[..., 2]


def cambia(c, m, da, a):
    """Il colore `da` diventa `a`, con le sue ombre: il rapporto resta quello del disegno."""
    n = np.clip(c[..., :3] / da * a, 0, 1); o = c.copy(); o[..., :3] = c[..., :3] * (1 - m[..., None]) + n * m[..., None]; return o


GIALLO, CREMA, PERSIANA, TENDA, LEGNO = hexa("F8D984"), hexa("F2E4CA"), hexa("6E9660"), hexa("E2523D"), hexa("5A3423")


def muro_giallo(c, col):
    h, s, v = hsv(c); return cambia(c, rampa(h, 33, 37) * (1 - rampa(h, 56, 60)) * rampa(s, .28, .36) * rampa(v, .1, .25), GIALLO, col)


def muro_crema(c, col):
    h, s, v = hsv(c); return cambia(c, rampa(h, 20, 26) * (1 - rampa(h, 56, 62)) * rampa(s, .08, .12) * (1 - rampa(s, .34, .42)) * rampa(v, .35, .5), CREMA, col)


def persiane(c, col):
    h, s, v = hsv(c); return cambia(c, rampa(h, 80, 90) * (1 - rampa(h, 150, 165)) * (1 - rampa(s, .5, .58)) * rampa(s, .12, .2), PERSIANA, col)


def legno(c, col):
    h, s, v = hsv(c); m = ((h < 32) | (h > 345)) * rampa(s, .25, .4) * (1 - rampa(v, .55, .65)); return cambia(c, m.astype(np.float32), LEGNO, col)


def incolla(o, p, x, y):
    h, w = p.shape[:2]; x, y = int(x), int(y); q = o[y:y + h, x:x + w]; a = p[:q.shape[0], :q.shape[1], 3:]; q[..., :3] = q[..., :3] * (1 - a) + p[:q.shape[0], :q.shape[1], :3] * a; q[..., 3:] = q[..., 3:] * (1 - a) + a


def riga(o, x0, y0, x1, y1, w=4, col=INK):
    m = np.zeros(o.shape[:2], np.uint8); cv2.line(m, (int(x0), int(y0)), (int(x1), int(y1)), 255, w, cv2.LINE_AA); k = (m / 255.).astype(np.float32)[..., None]
    o[..., :3] = o[..., :3] * (1 - k) + np.array(col, np.float32) * k; o[..., 3:] = np.maximum(o[..., 3:], k)


def forma(o, p, col, w=3):
    q = np.round(np.array(p, float) * 16).astype(np.int32); m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); k = (m / 255.).astype(np.float32)[..., None]
    o[..., :3] = o[..., :3] * (1 - k) + np.array(col, np.float32) * k; o[..., 3:] = np.maximum(o[..., 3:], k)
    if w:
        m[:] = 0; cv2.polylines(m, [q], True, 255, w, cv2.LINE_AA, 4); k = (m / 255.).astype(np.float32)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + np.array(INK, np.float32) * k; o[..., 3:] = np.maximum(o[..., 3:], k)


def tondo(o, x, y, r, col, w=3, ry=None):
    a = np.linspace(0, 2 * np.pi, 28, endpoint=False); forma(o, np.stack([x + r * np.cos(a), y + (ry or r) * np.sin(a)], 1), col, w)


# --- la panetteria smontata -----------------------------------------------------------------------------------------
P = leggi("panetteria"); C = leggi("casa")
P[262:735, :20] = 0; P[:262, :3] = 0; P[905:, :20] = 0; P[755:905, :4] = 0; P[1285:, 699:] = 0
_h, _s, _v = hsv(P); P[:262, :24][((_h < 30) & (_s > .4) & (P[..., 3] > 0))[:262, :24]] = 0      # via il bordo della casa accanto
VETRI = [(110, 918, 242, 1149), (257, 918, 461, 1149), (477, 918, 606, 1149)]


def vetrina(o, che, seme=1):
    """Svuota i vetri e li riempie: stessa linea, forme semplici (nell'app una vetrina e' larga trenta punti)."""
    g = np.random.default_rng(seme); a, b = np.array([.27, .35, .41]), np.array([.19, .25, .30])
    for j, (x0, y0, x1, y1) in enumerate(VETRI):
        t = np.linspace(0, 1, y1 - y0)[:, None, None]; o[y0:y1, x0:x1, :3] = a * (1 - t) + b * t
        q = np.zeros((y1 - y0, x1 - x0, 4), np.float32); L = x1 - x0; H = y1 - y0
        if che == "libri":
            for r, base in enumerate((104, 226)):
                x = 6
                while x < L - 16:
                    w, h = int(g.integers(12, 24)), int(g.integers(62, 88)); col = hexa(str(g.choice(["C8402E", "2F6DA8", "E8B23A", "4E8B57", "F0E2C4", "7A4B8C"]))); w = min(w, L - 6 - x)
                    forma(q, [(x, base - h), (x + w, base - h), (x + w, base), (x, base)], col, 3); x += w
                forma(q, [(0, base), (L, base), (L, base + 9), (0, base + 9)], (.55, .36, .22), 3)
        elif che == "fiori":
            for x in np.arange(20, L, 44):
                x = x + g.uniform(-4, 4); y = H - 62 - g.uniform(0, 44)
                for _ in range(5):
                    tondo(q, x + g.uniform(-22, 22), y + g.uniform(-8, 26), 17, hexa("4E8F3A"), 2)
                col = hexa(str(g.choice(["E8455A", "F6C443", "FFFFFF", "E97BB0", "8E6CD0"])))
                for _ in range(7):
                    tondo(q, x + g.uniform(-24, 24), y + g.uniform(-24, 14), 9, col, 2)
                forma(q, [(x - 20, H - 52), (x + 20, H - 52), (x + 14, H - 1), (x - 14, H - 1)], hexa(str(g.choice(["C9713F", "7FA3B8", "D9C08E"]))), 3)
        elif che == "frutta":
            for r, base in enumerate((H - 62, H - 1)):
                for x in np.arange(0, L - 20, 66):
                    col = hexa(str(g.choice(["E23B2E", "F39A2B", "8DBB3C", "F3D04A"])))
                    for i in range(4):
                        tondo(q, x + 12 + i * 14, base - 32 - (i % 2) * 5, 10, col, 2)
                    forma(q, [(x + 2, base - 28), (x + 62, base - 28), (x + 58, base), (x + 6, base)], (.72, .5, .3), 3); riga(q, x + 4, base - 14, x + 60, base - 14, 2)
        elif che == "caffe":
            x = L * .5
            riga(q, x, 0, x, 34, 3); forma(q, [(x - 26, 58), (x - 10, 34), (x + 10, 34), (x + 26, 58)], hexa("E8B23A"), 3); tondo(q, x, 60, 9, hexa("FFF3C4"), 2)
            pie = np.arange(0, L + 1, 13); forma(q, np.concatenate([[(0, 128), (L, 128)], np.stack([pie[::-1], H - 14 + 5 * (np.arange(len(pie)) % 2)], 1)]), hexa("F7F1E3"), 3)
            for k in pie[1:-1]:
                riga(q, k, 130, k, H - 14, 2, (.78, .73, .65))
            riga(q, 0, 126, L, 126, 5, hexa("C79A3E"))
        incolla(o[y0:y1, x0:x1], q, 0, 0)
        if j:                                             # due riflessi, come nel disegno
            y, x = np.mgrid[0:H, 0:L]; k = (((x + y) % 210) < 34) * (y < H * .75) * .16; o[y0:y1, x0:x1, :3] = o[y0:y1, x0:x1, :3] * (1 - k[..., None]) + k[..., None]
    return o


def bottega(tenda=None, righe=None, leg=None, che=None, seme=1):
    """La bottega con la tenda: alta 578, larga 716. `tenda`: colore al posto del rosso; `righe`: al posto del bianco."""
    o = P.copy()
    if che:
        o = vetrina(o, che, seme)
    q = o[735:].copy(); t = q[20:172]; h, s, v = hsv(t); m = (((h < 20) | (h > 340)) * rampa(s, .4, .55) * rampa(v, .45, .6)).astype(np.float32); z = t.copy()
    if tenda is not None:
        z = cambia(z, m, TENDA, tenda)
    if righe is not None:
        z = cambia(z, (1 - rampa(s, .16, .24)) * rampa(v, .55, .7), hexa("FCF6E9"), righe)
    q[20:172] = z
    if leg is not None:
        l = legno(q, leg); fuori = np.ones(q.shape[:2], bool); fuori[20:172] = False
        for x0, y0, x1, y1 in VETRI:
            fuori[y0 - 735:y1 - 735, x0:x1] = False
        q[fuori] = l[fuori]
    return q


def ardesia(comignolo=True):
    o = P[:262].copy()
    if not comignolo:
        o[:176, 560:660] = 0; o[100:176, 560:660] = o[100:176, 345:445]
    return o[:262]


def tegole(w):
    """Il tetto rosso, largo quanto serve: le tegole a destra sono dritte, li' si ripetono; il fianco destro e' un taglio obliquo col suo contorno."""
    s = C[:234, 26:886]
    while s.shape[1] < w:
        s = np.concatenate([s, s[:, -PASSO_T:]], 1)
    s = s[:, :w].copy(); y, x = np.mgrid[0:234, 0:w].astype(np.float32); orlo = w - 4 - np.clip((204 - y) / 196, 0, 1) * 100; s *= np.clip(orlo - x, 0, 1)[..., None]
    riga(s, w - 104, 8, w - 5, 204, 5); riga(s, w - 5, 204, w - 5, 230, 5); s[:, :, 3] = np.minimum(s[..., 3], np.clip(orlo + 2.5 - x, 0, 1)); s[..., :3] = np.clip(s[..., :3], 0, 1); return s


# --- le facciate ------------------------------------------------------------------------------------------------------
class Casa:
    def __init__(self, w):
        self.w, self.r, self.luci, self.neve = w, [], [], []
        self.o = np.zeros((2400, w + 120, 4), np.float32); self.y = 2400; self.x = 60       # si costruisce dal basso; 60 di margine per le gronde

    def metti(self, p, dx=0, dy=0, sotto=0, luci=(), neve=()):
        """p sopra quello che c'e' gia': dy lo fa scendere, luci e neve in pixel di p."""
        y = self.y - p.shape[0] + dy; incolla(self.o, p, self.x + dx, y)
        self.luci += [(self.x + dx + a, y + b, self.x + dx + c, y + d) for a, b, c, d in luci]; self.neve += [(k, self.x + dx + a, self.x + dx + b, y + c) + tuple(z) for k, a, b, c, *z in neve]
        self.y = y; return self

    def muro(self, h, col):
        p = np.zeros((h, self.w, 4), np.float32); p[..., :3] = col; p[..., 3] = 1; y = self.y - h; incolla(self.o, p, self.x, y); return y

    def finisci(self, n):
        o = self.o; a = o[..., 3] > .5; y0 = np.where(a.any(1))[0][0] - 2; xs = np.where(a.any(0))[0]; x0, x1 = xs[0] - 2, xs[-1] + 3; o = o[y0:, x0:x1]
        cv2.imwrite(T + n + ".png", (np.dstack([o[..., 2::-1], o[..., 3]]) * 255 + .5).astype(np.uint8))
        q = lambda r: [int(r[0] - x0), int(r[1] - y0), int(r[2] - x0), int(r[3] - y0)]
        json.dump(dict(luci=[q(r) for r in self.luci], neve=[[r[0], int(r[1] - x0), int(r[2] - x0), int(r[3] - y0)] + list(r[4:]) for r in self.neve], w=o.shape[1], h=o.shape[0]), open(T + n + ".json", "w")); print(n, o.shape[1], "x", o.shape[0])


LV = [(a, b - 735, c, d - 735) for a, b, c, d in VETRI]
NB = [("tenda", 34, 684, 20, 120), ("bordo", 14, 706, 0, 8)]
FIN = [(155, 357, 272, 602), (447, 357, 564, 602)]


def piano_b(c, col, scuri=None):
    """Un piano con due finestre: alto 363."""
    q = muro_crema(P[292:655, 20:698], col); q = legno(q, scuri) if scuri is not None else q
    c.metti(q, 0, 0, luci=[(a - 20, b - 292, d - 20, e - 292) for a, b, d, e in FIN], neve=[("davanzale", 104, 280, 322, 16), ("davanzale", 400, 574, 322, 16)])
    p = np.zeros((16, c.w + 12, 4), np.float32); p[..., :3] = hexa("E9DCC4"); p[..., 3] = 1; riga(p, 0, 1, c.w + 12, 1, 4); riga(p, 0, 14, c.w + 12, 14, 4); incolla(c.o, p, c.x - 6, c.y - 8)


def fianchi(c, y0, y1):
    riga(c.o, c.x + 1, y0, c.x + 1, y1, 5); riga(c.o, c.x + c.w - 2, y0, c.x + c.w - 2, y1, 5)


def ombra_gronda(c, h=26):
    c.o[c.y:c.y + h, c.x:c.x + c.w, :3] *= .80


def palazzo_b(n, col, tetto, scuri, **k):
    c = Casa(678); c.metti(bottega(**k), -20, 0, luci=LV, neve=NB); y = c.y
    piano_b(c, col, scuri); piano_b(c, col, scuri); c.muro(30, col); c.y -= 30; ombra_gronda(c); fianchi(c, c.y, y)
    if tetto == "ardesia":
        c.metti(ardesia()[4:], -20, 6, neve=[("tetto", 18, 690, 106, 118), ("comignolo", 570, 656, 24, 16), ("bordo", 4, 722, 232, 9)])
    else:
        w = c.w + 52; c.metti(tegole(w), -26, 6, neve=[("tegole", 106, w - 106, 8, 170, 100), ("bordo", 4, w - 4, 204, 9)])
    c.finisci(n)


def palazzo_a(n, col, pers, **k):
    """Il palazzo largo: portone e bottega sotto, balcone al primo piano, tre finestre sotto il tetto."""
    c = Casa(930); q = bottega(**k)[:, 14:704]; q = cv2.resize(q, (640, 578), interpolation=cv2.INTER_AREA); f = 640 / 690; y = c.muro(578, col)
    porta = muro_giallo(C[728:1170, 110:372], col); porta[:26, 158:, :3] = col; incolla(c.o, porta, c.x + 14, 2400 - 442)
    c.metti(q, 286, 0, luci=[((a - 14) * f, b, (d - 14) * f, e) for a, b, d, e in LV], neve=[("tenda", 20 * f, 670 * f, 20, 120 * f), ("bordo", 0, 640, 0, 8)])
    riga(c.o, c.x + 288, c.y, c.x + 288, 2400, 4); q = muro_giallo(persiane(C[256:752, 52:966], pers), col); q[472:, 100:320] = q[472:, 480:481]; q[472:, 100:320, :3] = col; q = np.concatenate([q, q[:, 4:20]], 1)
    c.metti(q, 0, 0, luci=[(355, 70, 562, 230)], neve=[("ringhiera", 190, 718, 254, 7), ("bordo", 188, 722, 404, 14)])
    c.muro(270, col); fin = muro_giallo(persiane(C[788:1034, 408:650], pers), col)
    c.y -= 270; y2 = c.y
    for x in (52, 344, 636):
        incolla(c.o, fin, c.x + x, y2 + 26); c.luci.append((c.x + x + 78, y2 + 26 + 28, c.x + x + 172, y2 + 26 + 198)); c.neve.append(("davanzale", c.x + x + 44, c.x + x + 198, y2 + 26 + 210, 14))
    p = np.zeros((16, c.w + 12, 4), np.float32); p[..., :3] = hexa("E9DCC4"); p[..., 3] = 1; riga(p, 0, 1, c.w + 12, 1, 4); riga(p, 0, 14, c.w + 12, 14, 4); incolla(c.o, p, c.x - 6, y2 + 270 - 8)
    ombra_gronda(c); fianchi(c, c.y, 2400); w = c.w + 52; c.metti(tegole(w), -26, 6, neve=[("tegole", 106, w - 106, 8, 170, 100), ("bordo", 4, w - 4, 204, 9)]); c.finisci(n)


def casa_gialla(n):
    c = Casa(1); c.w = 914; c.o = np.zeros((2400, 1100, 4), np.float32); q = C[232:1170, 52:966].copy(); q[:, -4:, :3] = INK
    c.metti(q, 0, 0, luci=[(355, 94, 562, 254), (440, 588, 524, 756), (706, 588, 790, 756)], neve=[("ringhiera", 190, 718, 278, 7), ("bordo", 188, 722, 428, 14), ("davanzale", 402, 552, 770, 14), ("davanzale", 668, 818, 770, 14), ("arco", 66, 312, 500, 14)])
    w = c.w + 52; c.metti(tegole(w), -26, 4, neve=[("tegole", 106, w - 106, 8, 170, 100), ("bordo", 4, w - 4, 204, 9)]); c.finisci(n)


def bassa(n, tetto, **k):
    """Una bottega a un piano solo, per sotto il viadotto."""
    c = Casa(678); c.metti(bottega(**k), -20, 0, luci=LV, neve=NB)
    if tetto == "ardesia":
        c.metti(ardesia(False)[98:], -20, 6, neve=[("tetto", 18, 690, 12, 118), ("bordo", 4, 722, 138, 9)])
    else:
        w = c.w + 52; c.metti(tegole(w), -26, 6, neve=[("tegole", 106, w - 106, 8, 170, 100), ("bordo", 4, w - 4, 204, 9)])
    c.finisci(n)


if __name__ == "__main__":
    casa_gialla("casa-gialla")
    palazzo_b("palazzo-cotto", hexa("E08A5B"), "ardesia", hexa("4A3A32"), tenda=hexa("2F7A55"), leg=hexa("3E4A38"), che="caffe")
    palazzo_a("palazzo-salvia", hexa("A9C29A"), hexa("3F6E8C"), tenda=hexa("F0B429"), leg=hexa("35506B"), che="fiori", seme=4)
    palazzo_b("palazzo-rosa", hexa("EDB3A6"), "tegole", hexa("5A3423"), tenda=hexa("2F6DA8"), leg=hexa("6B2F2A"), che="libri", seme=7)
    palazzo_b("palazzo-crema", hexa("F3DFB4"), "ardesia", hexa("5A3423"))
    bassa("bottega-frutta", "tegole", tenda=hexa("3C8C4A"), leg=hexa("7A4A24"), che="frutta", seme=3)
    bassa("bottega-fiori", "ardesia", tenda=hexa("E0701F"), leg=hexa("2F5560"), che="fiori", seme=9)
