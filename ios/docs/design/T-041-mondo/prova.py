"""La prova animata M2: 1080 x 2340 a 60 fps. Slo cammina di giorno, si ferma alla tappa e parla; riparte, viene sera, poi notte, e parla di nuovo.
Uso: python prova.py fermi t1 t2 ... | python prova.py video out.mp4 [processi]"""
import os, subprocess, sys
sys.dont_write_bytecode = True
import numpy as np
import cv2
from PIL import Image
from figura import Figura
import camminata as CA
import comandi as ui
from piani import D, K, A_U
CA.A, CA.S, CA.H = 50.0, .58, 36.0; CA.G = 2 * CA.A / CA.S
W, H, FPS, DUR = 1080, 2340, 60, 15.0
P = W / 393                                    # pixel per punto
U = 720 / 393                                  # pixel della striscia per punto
SCALA = .1375                                  # punti per pixel dell'immagine di William
CICLO = CA.G * SCALA * U                       # strada di un ciclo, pixel della striscia
SX, SY = 112.0, 601.0                          # Slo sullo schermo, punti
FERMA = 760.0                                  # posizione della strada alla tappa: qui tutti i piani combaciano col disegno
PIANI = [("cielo", .10), ("monte", .20), ("citta", .45), ("case", .80), ("strada", 1.0)]
VEL = 2.4 * CICLO                              # 2,4 cicli al secondo
F32 = lambda a: a.astype(np.float32)
liscia = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1))
N = int(DUR * FPS); TT = np.arange(N) / FPS
T_FERMA, T_VIA = 3.6, 6.1
CICLI2 = 15.5                                  # la seconda camminata finisce, come la prima, col piede a terra sotto il corpo
T_FINE = T_VIA + CICLI2 * CICLO / VEL + .45


def strada():
    """Posizione della strada e quanto Slo sta camminando (0..1), per ogni fotogramma."""
    v = VEL * liscia((T_FERMA - TT) / .45) + VEL * liscia((TT - T_VIA) / .45) * liscia((T_FINE - TT) / .45)
    x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 / FPS)])
    nf = int(T_FERMA * FPS) + 5; x = x - x[nf]
    corre = x > 0; x[corre] *= CICLI2 * CICLO / x[-1]          # chiude esattamente sul mezzo ciclo
    cam = 1 - liscia((TT - T_FERMA + .10) / .38) + liscia((TT - T_VIA) / .30) * (1 - liscia((TT - T_FINE + .10) / .38))
    return FERMA + x, np.clip(cam, 0, 1)


CAM, CAMMINA = strada()
PASSO = CA.passo((CAM - FERMA) / CICLO + .29 + 100)
SERA = liscia((TT - 6.6) / 2.0); NOTTE = liscia((TT - 9.7) / 2.1)
TAPPE = [0, 945, 1890]; LUME = 5228 * A_U            # tappe e lanterna, u
FUM = [(3.95, 6.0, "Metà strada!<br>Ora il <b>ponte</b>.", False), (T_FINE + .12, 99, "Si è accesa<br>la <b>lanterna</b>.", True)]
LARGO, FONDO = 172, 411                                # il fumetto e' stretto: accanto si vedono il ponte e la lanterna


def parola(t, a, dura):
    """Quale bocca mentre Slo parla: cambia ogni 7-9 fotogrammi, chiusa fra una parola e l'altra."""
    if not a <= t <= a + dura:
        return 0
    return [2, 1, 2, 0, 1, 3, 1, 2, 0, 2, 1, 1, 3, 0][int((t - a) / .125) % 14]


def canali(i):
    t = TT[i]; w = CAMMINA[i]
    c = {k: float(np.atleast_1d(v)[i] if np.ndim(v) else v) for k, v in PASSO.items()}
    uno = lambda k: 1.0 if k[1] in ("sx", "sy") else 0.0
    c = {k: uno(k) + (v - uno(k)) * w for k, v in c.items()}
    r = np.sin(2 * np.pi * t / 2.9); f = 1 - w                 # respiro da ferma
    c["busto", "sy"] = c.get(("busto", "sy"), 1) + .008 * r * f
    c["testa", "y"] = -3.0 * r * f; c["coda", "rot"] = c.get(("coda", "rot"), 0) + 3 * r * f
    c["braccio_v", "rot"] = c.get(("braccio_v", "rot"), 0) + 1.2 * r * f
    sg = np.array([0.0, 0.0]); incl = 0.0
    def verso(a, b, x, y, rot):
        nonlocal sg, incl
        q = liscia((t - a) / .16) * (1 - liscia((t - b) / .18)); sg = sg * (1 - q) + np.array([x, y]) * q
        q2 = liscia((t - a - .03) / .35) * (1 - liscia((t - b) / .35)); incl = incl * (1 - q2) + rot * q2
    verso(1.5, 2.6, 12, -9, -3.5)                               # guarda le case passando
    verso(T_FERMA + .12, 4.95, -9, 7, 3.0)                      # guarda chi guarda
    verso(4.95, 6.0, 14, -4, -2.5)                              # poi il ponte
    verso(7.7, 9.2, 8, -13, -4.5)                               # il cielo che cambia
    verso(T_FINE + .05, T_FINE + .95, 13, -8, -3.5)             # la lanterna
    verso(T_FINE + .95, 99, -9, 7, 2.5)
    for o in ("occhio_s", "occhio_d"):
        c[o, "x"], c[o, "y"] = sg
    c["testa", "rot"] = c.get(("testa", "rot"), 0) + incl
    ap = 1.0
    for b in (.9, 2.65, 3.72, 4.93, 7.6, 9.25, 11.2, T_FINE + .93):
        d = t - b
        if 0 <= d < .24:
            ap = min(ap, 1 - np.interp(d, [0, .07, .12, .24], [0, 1, 1, 0]))
    c["occhi", "ap"] = ap
    b = 0
    for a, z, _, _ in FUM:
        b = max(b, parola(t, a + .05, 1.35))
    c["bocca", "forma"] = float(b)
    for a, z, _, _ in FUM:                                      # un gesto col braccio lontano mentre parla
        q = liscia((t - a) / .3) * (1 - liscia((t - a - 1.2) / .4))
        c["braccio_l", "rot"] = c.get(("braccio_l", "rot"), 0) - (16 + 4 * np.sin(2 * np.pi * (t - a) * 1.6)) * q
    return c


class Regia:
    def __init__(self):
        carica = lambda n, l: np.load(D + "piani/%s_%s.npy" % (n, l), mmap_mode="r")
        self.p = {(n, l): carica(n, l) for n in [q for q, _ in PIANI] + ["ramo", "edera", "edera2"] for l in ("giorno", "sera", "notte")}
        self.slo = {l: Figura(D + "slo/oggi", SCALA * P, l, ss=2) for l in ("giorno", "sera", "notte")}
        self.u = {n: self.png("ui_%s" % n) for n in ("0", "1", "ore", "cifre", "minuti", "fum0", "fum1")}
        y = np.arange(H)[:, None, None] / P
        self.su = (np.clip(1 - y / 130, 0, 1) ** 1.3 * .55).astype(np.float32); g = np.clip((y - 628) / 92, 0, 1); self.giu = (g * g * (3 - 2 * g)).astype(np.float32)
        r = np.random.default_rng(7)
        self.petali = [(r.random(), r.random(), r.uniform(.6, 1.5), r.uniform(0, 6.28), r.uniform(7, 13)) for _ in range(26)]
        self.lucciole = [(r.uniform(.1, .95), r.uniform(.42, .66), r.uniform(0, 6.28), r.uniform(.3, .8)) for _ in range(16)]

    def png(self, n):
        a = np.asarray(Image.open(D + "giro/" + n + ".png").convert("RGBA")).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]
        return a[:, :W] if n in ("ui_cifre", "ui_minuti", "ui_ore") else a[:H, :W]

    def mista(self, n, i):
        """Le immagini di un piano nella luce del momento, col loro peso."""
        s, k = SERA[i], NOTTE[i]
        return [(l, q) for l, q in (("giorno", 1 - s), ("sera", s * (1 - k)), ("notte", s * k)) if q > .002]

    def piano(self, n, i, x, t):
        """Finestra larga W che comincia al pixel (gia' ingrandito) x del piano; lo spostamento e' continuo."""
        x0 = int(np.floor(x)) - 2; tot = None
        for l, q in self.mista(n, i):
            a = np.asarray(self.p[n, l][:H, max(x0, 0):x0 + W + 6]).astype(np.float32) / 255 * q
            tot = a if tot is None else tot + a
        if x0 < 0:
            tot = np.pad(tot, ((0, 0), (-x0, 0), (0, 0)), mode="edge")
        if n == "case":
            self.acqua(tot, x0, t)
        return cv2.warpAffine(tot, np.float32([[1, 0, x0 - x], [0, 1, 0]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    def acqua(self, a, x0, t):
        """Il ruscello si muove: la cascata scorre in giu', lo specchio ondeggia. Solo dove il disegno e' azzurro o bianco."""
        def zona(X, Y0, X2, Y2):
            q = max(0, int(X * A_U * K) - x0), int(Y0 * A_U * K), min(a.shape[1], int(X2 * A_U * K) - x0), int(Y2 * A_U * K)
            return q if q[2] - q[0] > 20 else None
        for X, Y0, X2, Y2, cade in ((2750, 2800, 3440, 2992, 1), (3770, 2860, 4090, 3010, 1), (2690, 2985, 4140, 3054, 0), (2880, 2630, 3700, 2795, 0)):
            z = zona(X, Y0, X2, Y2)
            if not z:
                continue
            x1, y1, x2, y2 = z; q = a[y1:y2, x1:x2].copy(); h, w = q.shape[:2]
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); xs = xx + x1 + x0
            c = q[..., :3]; m = np.clip((c[..., 2] - c[..., 0] * .92 - .01) * 9, 0, 1) * np.clip((c[..., 2] - .10) * 8, 0, 1)
            bordo = np.minimum(np.minimum(yy, h - 1 - yy) / 9, np.minimum(xx, w - 1 - xx) / 14); m = cv2.GaussianBlur((m * np.clip(bordo, 0, 1)).astype(np.float32), (0, 0), 1.5)
            if cade:                                             # righe chiare che scendono lungo la cascata
                s = np.sin(yy / 13 - t * 9 + 2.2 * np.sin(xs / 11)) * np.sin(xs / 5.5 + 1.7 * np.sin(yy / 40)); g = np.clip(s - .25, 0, 1) * 1.1
                q2 = cv2.remap(q, F32(xx + 1.2 * np.sin(yy / 8 - t * 8)), F32(yy + 2.4 * np.sin(yy / 15 - t * 10 + xs / 9)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                q2[..., :3] += g[..., None] * (c.max() * np.array([.42, .46, .5], np.float32))
            else:
                q2 = cv2.remap(q, F32(xx + 4.0 * np.sin(yy / 5 + t * 3.2 + xs / 60)), F32(yy + 1.4 * np.sin(xs / 17 - t * 2.6)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            a[y1:y2, x1:x2] = q * (1 - m[..., None]) + np.minimum(q2, 1) * m[..., None]

    def bandierina(self, b, x, t, presa, luce):
        """Asta e stoffa della tappa, disegnate a vista: la stoffa si muove e si accende di rosso quando la tappa e' presa."""
        if not -80 < x < W + 80:
            return
        x0 = int(x) - 20; y0, y1 = int(545 * P), int(606 * P); w = 130
        Z = np.zeros(((y1 - y0) * 2, w * 2, 4), np.float32); q = lambda pts: [np.round((np.array(pts, float) - (x0, y0)) * 2 * 16).astype(np.int32)]
        base = 602 * P; alto = 553 * P
        cv2.ellipse(Z, (int((x - x0) * 2), int((base - y0) * 2)), (26, 7), 0, 0, 360, (0, 0, 0, .35), -1, cv2.LINE_AA)
        s = np.linspace(0, 1, 14); on = np.sin(s * 4.6 - t * 6.5) * s * 6.0; L = 62
        su = np.stack([x + 3 + s * L, alto + 8 + s * 5 + on], 1); giu = np.stack([x + 3 + s[::-1] * L, alto + 40 - s[::-1] * 5 + on[::-1]], 1)
        col = np.array([.99, .94, .82]) * (1 - presa) + np.array([.90, .16, .19]) * presa
        poly = q(np.concatenate([su, giu]))
        cv2.fillPoly(Z, poly, (*(col * luce), 1.0), cv2.LINE_AA, 4); cv2.polylines(Z, poly, True, (.05, .05, .06, 1), 7, cv2.LINE_AA, 4)
        for sp, c in ((15, (.05, .05, .06)), (7, tuple(np.array([.95, .82, .60]) * luce))):
            cv2.polylines(Z, q([(x, alto), (x, base)]), False, (*map(float, c), 1.0), sp, cv2.LINE_AA, 4)
        Z = cv2.resize(Z, (w, y1 - y0), interpolation=cv2.INTER_AREA)
        a, c = max(0, x0), min(W, x0 + w)
        if c > a:
            z = Z[:, a - x0:c - x0]; b[y0:y1, a:c] = z[..., :3] + b[y0:y1, a:c] * (1 - z[..., 3:])

    def incolla(self, b, a, x, y):
        """Un'immagine a posizione frazionaria."""
        h, w = a.shape[:2]; xi, yi = int(np.floor(x)), int(np.floor(y))
        a = cv2.warpAffine(a, np.float32([[1, 0, x - xi], [0, 1, y - yi]]), (w + 1, h + 1))
        x0, y0, x1, y1 = max(0, xi), max(0, yi), min(W, xi + w + 1), min(H, yi + h + 1)
        if x1 > x0 and y1 > y0:
            q = a[y0 - yi:y1 - yi, x0 - xi:x1 - xi]; b[y0:y1, x0:x1] = q[..., :3] + b[y0:y1, x0:x1] * (1 - q[..., 3:4])

    def fronda(self, b, n, i, x, y, t, amp, perno_alto):
        tot = sum(np.asarray(self.p[n, l]).astype(np.float32) / 255 * q for l, q in self.mista(n, i))
        h, w = tot.shape[:2]
        if x > W or x + w < 0:
            return
        k = amp * np.sin(t * 1.5 + len(n))
        M = np.float32([[1, k, 0 if perno_alto else -k * h], [0, 1, 0]])
        self.incolla(b, cv2.warpAffine(tot, M, (w, h)), x, y)

    def fotogramma(self, i):
        t, cam = TT[i], CAM[i]; s, k = SERA[i], NOTTE[i]; d = cam - FERMA
        b = None
        for n, f in PIANI:
            x = (FERMA + f * d + (1.6 * (t - 5.5) if n == "cielo" else 0)) * K
            a = self.piano(n, i, x, t)
            b = a[..., :3].copy() if b is None else a[..., :3] + b * (1 - a[..., 3:4])
        luce = (1 - s) + s * (1 - k) * np.array([1, .84, .74]) + s * k * np.array([.50, .56, .80])
        for bx in TAPPE[1:]:
            slo = cam + SX * U; self.bandierina(b, (bx + 135 - cam) * K, t + bx, float(liscia((slo - bx) / 14)), luce)
        c = canali(i); fig = None
        for l, q in self.mista("slo", i):
            r = self.slo[l].rendi(c, W, H, SX * P, SY * P) * q; fig = r if fig is None else fig + r
        lan = np.clip(1 - abs((LUME - (FERMA + .8 * d)) - SX * U - 30) / 520, 0, 1) * s * (.3 + .7 * k)      # la lanterna scalda il lato vicino
        gx = np.clip((np.arange(W) / P - SX + 30) / 70, 0, 1)[None, :, None]
        fig[..., :3] += fig[..., :3] * gx * lan * np.array([.55, .30, .02])
        for px, py, v, fa, r in self.petali:                    # petali di giorno, lucciole di notte
            x = ((px * 1.3 - .035 * v * t - d * 1.2 / 720) % 1.3 - .15) * W + 22 * np.sin(t * 1.4 + fa); y = ((py + .055 * v * t) % 1.0) * 600 * P
            gi = t * 1.8 * v + fa; al = .92 * (1 - .75 * k); col = np.array([1, .70, .80]) * luce
            z = np.zeros((40, 40, 4), np.float32); cv2.ellipse(z, (20, 20), (int(r), max(2, int(r * abs(np.cos(gi)) * .7 + 2))), float(np.degrees(gi)), 0, 360, (*map(float, col * al), float(al)), -1, cv2.LINE_AA)
            self.incolla(b, z, x, y)
        if k > .02:
            for px, py, fa, v in self.lucciole:
                x = ((px - d * .9 / 720) % 1.0) * W + 26 * np.sin(t * v * 2 + fa); y = py * 852 * P + 20 * np.cos(t * v * 1.7 + fa); l = k * max(0, np.sin(t * 1.7 + fa)) ** 2
                xi, yi = int(x), int(y); r = 26
                if r < xi < W - r and yi < H - r:
                    g = np.hypot(*np.mgrid[-r:r, -r:r]) ; b[yi - r:yi + r, xi - r:xi + r] += (np.exp(-(g / 8) ** 2) * .5 + np.exp(-(g / 3) ** 2))[..., None] * l * np.array([.85, .95, .35], np.float32)
        b = fig[..., :3] + b * (1 - fig[..., 3:4]); b = b.astype(np.float32)
        # davanti a tutto: ramo di ciliegio in alto, edera in basso, piu' veloci della strada
        for x in (-150, 1130):
            self.fronda(b, "ramo", i, (x - FERMA - 1.45 * d) * K + 560, 86 * P, t + x, .03, True)
        for n, x in (("edera", 60), ("edera2", 700), ("edera", 1330), ("edera2", 1900)):
            self.fronda(b, n, i, (x - FERMA - 1.6 * d) * K + 250, 630 * P, t + x, .03, False)
        for px, py, v, fa, r in self.petali:                    # petali di giorno, lucciole di notte
            x = ((px * 1.3 - .035 * v * t - d * 1.2 / 720) % 1.3 - .15) * W + 22 * np.sin(t * 1.4 + fa); y = ((py + .055 * v * t) % 1.0) * 600 * P
            gi = t * 1.8 * v + fa; al = .92 * (1 - .75 * k); col = np.array([1, .70, .80]) * luce
            z = np.zeros((40, 40, 4), np.float32); cv2.ellipse(z, (20, 20), (int(r), max(2, int(r * abs(np.cos(gi)) * .7 + 2))), float(np.degrees(gi)), 0, 360, (*map(float, col * al), float(al)), -1, cv2.LINE_AA)
            self.incolla(b, z, x, y)
        if k > .02:
            for px, py, fa, v in self.lucciole:
                x = ((px - d * .9 / 720) % 1.0) * W + 26 * np.sin(t * v * 2 + fa); y = py * 852 * P + 20 * np.cos(t * v * 1.7 + fa); l = k * max(0, np.sin(t * 1.7 + fa)) ** 2
                xi, yi = int(x), int(y); r = 26
                if r < xi < W - r and yi < H - r:
                    g = np.hypot(*np.mgrid[-r:r, -r:r]) ; b[yi - r:yi + r, xi - r:xi + r] += (np.exp(-(g / 8) ** 2) * .5 + np.exp(-(g / 3) ** 2))[..., None] * l * np.array([.85, .95, .35], np.float32)
        b = fig[..., :3] + b * (1 - fig[..., 3:4]); b = b.astype(np.float32)
        # davanti a tutto: ramo di ciliegio in alto, edera in basso, piu' veloci della strada
        self.fronda(b, "ramo", i, (1330 - FERMA - 1.45 * d) * K + 640, 88 * P, t, .03, True)
        self.fronda(b, "ramo", i, (2330 - FERMA - 1.45 * d) * K + 560, 84 * P, t + 1, .03, True)
        for n, x in (("edera", 1250), ("edera2", 1900), ("edera", 2560), ("edera2", 3010)):
            self.fronda(b, n, i, (x - FERMA - 1.6 * d) * K + 250, 622 * P, t + x, .035, False)
        b = np.clip(b, 0, 1)
        b = b * (1 - self.su) + np.array([.024, .094, .243], np.float32) * (1 - .6 * k) * self.su
        b = b * (1 - self.giu) + np.array([12, 19, 32], np.float32) / 255 * self.giu
        self.comandi(b, i, cam)
        for j, (a, z, _, _) in enumerate(FUM):
            if a <= t <= z + .2:
                q = t - a; m = 1 - np.exp(-13 * q) * np.cos(17 * q) if t < z else 1; op = np.clip(q / .08, 0, 1) * (1 - liscia((t - z) / .16))
                m = .55 + .45 * m if t < z else 1 - .1 * liscia((t - z) / .16)
                cx, cy = 98 * P, (FONDO + 18) * P                          # cresce dalla punta della coda
                a_ = cv2.warpAffine(self.u["fum%d" % j], np.float32([[m, 0, cx * (1 - m)], [0, m, cy * (1 - m)]]), (W, H), flags=cv2.INTER_AREA if m < 1 else cv2.INTER_LINEAR) * op
                b = a_[..., :3] + b * (1 - a_[..., 3:4])
        return (np.clip(b, 0, 1) * 255 + .5).astype(np.uint8)

    def comandi(self, b, i, cam):
        slo = cam + SX * U; fr = float(np.interp(slo, [TAPPE[0] - 945] + TAPPE + [2850], [0, .25, .5, .75, 1])); passi = int(fr * 10000)
        def su(a, y0=0, x0=0):
            h, w = a.shape[:2]; b[y0:y0 + h, x0:x0 + w] = a[..., :3] + b[y0:y0 + h, x0:x0 + w] * (1 - a[..., 3:4])
        xl = 30 + 326 * fr                                      # la tappa presa si riempie tutta
        for g in (0, .25, .5, .75):
            if 0 <= fr - g < .025:
                xl = 30 + 326 * g + 8
        taglio = int(xl * P); lin0, lin1 = int(712 * P), int(745 * P)
        base = self.u["0"].copy(); base[lin0:lin1, :taglio] = self.u["1"][lin0:lin1, :taglio]
        su(base)
        o = self.u["ore"]; hh = int(30 * P)
        for q, r in ((float(SERA[i] < .5), 0), (float(SERA[i] >= .5 > NOTTE[i]), 1), (float(NOTTE[i] >= .5), 2)):
            if q > .01:
                su(o[round(r * 30 * P):round(r * 30 * P) + hh] * q, int(12 * P))
        x = 20.0; s = "{:,}".format(passi).replace(",", "."); C = self.u["cifre"]; ch, cw = int(90 * P), int(60 * P)      # cifre a larghezza fissa
        for g in s:
            r = 10 if g == "." else int(g); q = C[round(r * 90 * P):round(r * 90 * P) + ch, :cw]; self.incolla(b, q, x * P, 634 * P); x += 20.5 if g == "." else 43.8
        self.incolla(b, C[round(990 * P):round(990 * P) + ch, :int(110 * P)], (x + 10) * P, 634 * P)
        m = int(round((1 - fr) * 116)); mh = int(24 * P); su(self.u["minuti"][round((m - 30) * 24 * P):round((m - 30) * 24 * P) + mh], int(744 * P))


def comandi_png():
    ui.png(ui.html(passi="", ora="", manca="", avanti=0).replace('passi</span>', '</span>'), D + "giro/ui_0.png", P)
    ui.png(ui.html(passi="", ora="", manca="", avanti=1).replace('passi</span>', '</span>'), D + "giro/ui_1.png", P)
    ui.png("".join('<div class="p" style="left:50px;top:%dpx;font:600 17px T;color:#fff">%s</div>' % (r * 30 + 5, o) for r, o in enumerate(("12:40", "19:35", "22:10"))), D + "giro/ui_ore.png", P)
    st = 'line-height:76px;font-family:C;font-weight:1000;font-size:72px;font-variant-numeric:tabular-nums;paint-order:stroke fill;-webkit-text-stroke:7px %s' % ui.NOTTE
    ui.png("".join('<div class="p" style="left:6px;top:%dpx;%s">%s</div>' % (r * 90 + 6, st, g) for r, g in enumerate("0123456789.")) +
           '<div class="p" style="left:0;top:%dpx;%s"><span style="font-size:25px;font-weight:800;-webkit-text-stroke:5px %s">&nbsp;passi</span><span style="visibility:hidden">0</span></div>' % (11 * 90 + 6, st, ui.NOTTE), D + "giro/ui_cifre.png", P, 393, 1100)
    ui.png("".join('<div class="p" style="right:26px;top:%dpx;font:700 16px C">%d min alla bandierina</div>' % ((m - 30) * 24 + 3, m) for m in range(30, 90)), D + "giro/ui_minuti.png", P, 393, 1460)
    for j, (_, _, f, n) in enumerate(FUM):
        ui.png(ui.fumetto(f, notte=n, largo=LARGO, fondo=FONDO), D + "giro/ui_fum%d.png" % j, P)


def codifica(out):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "20",
                             "-maxrate", "12M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)


R = None


def _via():
    global R
    cv2.setNumThreads(1); R = Regia()


def _uno(i):
    return R.fotogramma(i).tobytes()


if __name__ == "__main__":
    if sys.argv[1] == "fermi":
        comandi_png(); R = Regia()
        for t in map(float, sys.argv[2:]):
            Image.fromarray(R.fotogramma(min(N - 1, int(t * FPS)))).save(D + "giro/f_%05.2f.png" % t)
        print("fine", T_FINE, "strada", CAM[0], CAM[-1], "ciclo", CICLO, "vel", VEL)
    else:
        from multiprocessing import Pool
        e = codifica(sys.argv[2])
        with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 6, _via) as p:
            for q in p.imap(_uno, range(N), chunksize=4):
                e.stdin.write(q)
        e.stdin.close(); e.wait(); print("fatto", e.returncode)
