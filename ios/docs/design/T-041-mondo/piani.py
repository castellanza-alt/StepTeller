"""Il paesaggio del ponte (gen/canva-1-4x.jpg, 7104 x 3584) diviso in piani: cielo, monte, citta', case e alberi, strada, fronde davanti.
Ogni piano esce in tre luci (giorno, sera, notte), premoltiplicato, alla grandezza del video. Dove dietro manca il disegno si riflette
quello vicino. Le luci accese stanno nel piano stesso: l'alone e' colore senza copertura, quindi si somma a cio' che c'e' dietro.
Unita': i tracciati sono in pixel dell'immagine; il resto in "u" (720 u = larghezza dello schermo), K pixel per u.
Uso: python piani.py  (legge e scrive in /Volumes/SSD/Temp/NEAT/t041)"""
import os, sys
sys.dont_write_bytecode = True
import numpy as np
import cv2
from PIL import Image
from fermo import striscia, D
Image.MAX_IMAGE_PIXELS = None
FATT = float(os.environ.get("MONDO_FATTORE", 1))   # 1 = il video; per i fermi a grandezza iPhone si passa altro
K = 1.5 * FATT
PT = 3161 / 601                                # pixel dell'immagine per punto: i piedi di Slo a 0,882 dell'altezza
Q = FATT * 1080 / 393 / PT                            # pixel del video per pixel dell'immagine
A_U = Q / K                                    # u per pixel dell'immagine
LARGA, H = round(7104 * Q), round(2340 * FATT)
TERRA = round(3056 * Q)                        # qui finiscono i piani dietro e comincia la strada
LUNA = tuple(map(float, os.environ.get("MONDO_LUNA", "1387,236").split(",")))      # u
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
CASE = [(-9, 1320), (100, 1370), (250, 1440), (310, 1490), (325, 1720), (560, 1820), (650, 1830), (720, 1790), (830, 1810), (900, 1850), (900, 1920), (1040, 1960), (1060, 2010), (1105, 1945), (1200, 1910),
        (1460, 1720), (1490, 1690), (1530, 1690), (1560, 1730), (1880, 1820), (1910, 1800), (1940, 1840), (2130, 1925), (2200, 1800), (2300, 1760), (2400, 1690), (2520, 1690), (2570, 1760), (2700, 1760),
        (2770, 1830), (2800, 1900), (2900, 1930), (2990, 2000), (3055, 2060), (3062, 2140), (3168, 2110), (3368, 2095), (3568, 2095), (3768, 2115), (3968, 2165), (4010, 2110), (4040, 2060), (4080, 2000),
        (4100, 1930), (4130, 1860), (4200, 1800), (4270, 1720), (4340, 1680), (4350, 1600), (4440, 1580), (4560, 1590), (4600, 1540), (4720, 1520), (4800, 1560), (4880, 1550), (4960, 1520), (5000, 1440),
        (5090, 1400), (5110, 1330), (5200, 1280), (5260, 1250), (5340, 1290), (5400, 1270), (5340, 1200), (5390, 1060), (5500, 1000), (5600, 1000), (5610, 920), (5720, 880), (5760, 810), (5900, 775),
        (6040, 810), (6080, 880), (6200, 880), (6340, 980), (6230, 1040), (6350, 1010), (6360, 930), (6500, 930), (6500, 800), (6230, 770), (6160, 690), (6180, 640), (6340, 640), (6560, 520), (6740, 400),
        (6790, 80), (6850, 390), (7120, 520)]
CITTA = [(-9, 1650), (300, 1640), (500, 1560), (660, 1530), (800, 1470), (1000, 1400), (1120, 1385), (1210, 1358), (1300, 1385), (1480, 1390), (1484, 1325), (1590, 1285), (1696, 1345), (1700, 1420),
         (1745, 1385), (1870, 1380), (1935, 1410), (1940, 1480), (2000, 1480), (2040, 1530), (2110, 1510), (2180, 1530), (2190, 1560), (2340, 1600), (2368, 1620), (2430, 1575), (2520, 1620), (2700, 1540),
         (2880, 1490), (3160, 1400), (3400, 1360), (3560, 1290), (3760, 1220), (4000, 1195), (4120, 1200), (4250, 1185), (4500, 1215), (4600, 1200), (4736, 1200), (4840, 1215), (4846, 1010), (4890, 920),
         (4935, 1000), (4940, 1290), (5050, 1300), (5110, 1360), (5200, 1300), (7120, 1400)]
MONTE = [(-9, 1480), (400, 1450), (700, 1390), (960, 1365), (1200, 1350), (1400, 1310), (1800, 1260), (2368, 1110), (2800, 960), (3280, 715), (3330, 730), (3440, 703), (3520, 718), (3900, 870), (4360, 1050),
         (4740, 1150), (4900, 1165), (5080, 1150), (5340, 1210), (7120, 1300)]
# finestre, in pixel dell'immagine; 1 = vetro scuro
FINESTRE = [(1085, 2315, 1258, 2510, 0), (1625, 2355, 1712, 2500, 0), (1718, 2365, 1768, 2495, 0), (1342, 2005, 1415, 2062, 1), (1598, 1998, 1720, 2106, 1), (1898, 2022, 1982, 2126, 0), (2115, 2078, 2178, 2158, 0), (2112, 2322, 2162, 2460, 1)]
LANTERNA = (5105, 2125, 5350, 2300)


def poligono(p):
    m = np.zeros((H, LARGA), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(p, float) * Q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return m


def sotto(linea):
    return poligono(linea + [(7120, 3056), (-9, 3056)])


def affina(im, m, r=20):
    """Porta il bordo tracciato a mano sul contorno vero del disegno (grabCut in una fascia di `r` pixel)."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); b = (m > 127).astype(np.uint8)
    d, e = cv2.dilate(b, k), cv2.erode(b, k)
    g = np.where(e > 0, cv2.GC_FGD, np.where(d == 0, cv2.GC_BGD, np.where(b > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD))).astype(np.uint8)
    out = np.zeros_like(b)
    for x in range(0, im.shape[1], 220):                # a tratti: i colori cambiano lungo il paesaggio
        a, z = max(0, x - 80), min(im.shape[1], x + 300)
        ys = np.where((d - e)[:TERRA - 30, a:z].any(1))[0]; y0, y1 = max(0, ys[0] - 60), min(H, ys[-1] + 60)
        gg = g[y0:y1, a:z].copy()
        cv2.grabCut((im[y0:y1, a:z] * 255).astype(np.uint8), gg, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
        r_ = e.copy(); r_[y0:y1, a:z] = ((gg == 1) | (gg == 3)); r_[TERRA - 60:TERRA] = 1
        out[:, x:x + 220] = r_[:, x:x + 220]
    out = cv2.medianBlur(out * 255, 5)
    n, lab, st, _ = cv2.connectedComponentsWithStats((out > 0).astype(np.uint8)); out[st[lab, 4] < 4000] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats((out == 0).astype(np.uint8)); out[(st[lab, 4] < 2500) & (out == 0)] = 255
    out[TERRA:] = 0
    return cv2.GaussianBlur(out, (0, 0), .8)


def rifletti(im, visibile):
    """Riempie cio' che un piano davanti copriva: ogni punto prende il disegno a specchio rispetto al bordo visibile piu' vicino."""
    v = (cv2.erode((visibile > .97).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0)
    v[TERRA:] = False
    h, w = v.shape
    _, lab = cv2.distanceTransformWithLabels((~v).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.where(v); pos = np.zeros((lab.max() + 1, 2), np.int32); pos[lab[ys, xs]] = np.stack([ys, xs], 1)
    q = pos[lab]; Y, X = np.mgrid[0:h, 0:w]
    r = np.stack([2 * q[..., 0] - Y, 2 * q[..., 1] - X], -1)
    dentro = (r[..., 0] >= 0) & (r[..., 0] < h) & (r[..., 1] >= 0) & (r[..., 1] < w)
    r = np.where(dentro[..., None], r, q)
    r = np.where(v[r[..., 0], r[..., 1]][..., None], r, q)
    out = np.where(v[..., None], im, im[r[..., 0], r[..., 1]])
    m = v[..., None].astype(np.float32)
    s = cv2.GaussianBlur(out, (0, 0), 2.2)
    return (out * m + s * (1 - m)).astype(np.float32)


def giu_notte(c, luce):
    """Tinta di un piano opaco: le ombre vanno verso il colore dell'aria, il nero resta nero."""
    L = c.max(2, keepdims=True); g = c.mean(2, keepdims=True)
    if luce == "sera":
        return np.clip((g + (c - g) * .92) * (np.array([.92, .66, .60]) * (1 - L) + np.array([1.0, .80, .66]) * L), 0, 1)
    d = g + (c - g) * .62
    return np.clip(d * (np.array([.20, .27, .50]) * (1 - L) + np.array([.36, .45, .72]) * L), 0, 1)


def cielo(c, luce):
    y = np.arange(H)[:, None, None] / (520.0 * K); y = np.clip(y, 0, 1)
    w = np.clip((c.min(2, keepdims=True) - .12) / .75, 0, 1)
    w = np.clip(w + np.clip(c[..., :1] - .35, 0, 1) * .4, 0, 1)
    if luce == "sera":
        st = [(0, "32479C"), (.38, "8E6BB5"), (.68, "F08C86"), (1, "FFC67E")]; n0, n1 = hexa("C9789A"), hexa("FFE0B4"); f = .92
    else:
        st = [(0, "070D2B"), (.45, "14245A"), (1, "35588F")]; n0, n1 = hexa("24376F"), hexa("7F97CB"); f = .80
    base = np.dstack([np.interp(y[..., 0], [a for a, _ in st], [hexa(h)[i] for _, h in st]) for i in range(3)])
    return base * (1 - w * f) + (n0 * (1 - w) + n1 * w) * w * f


def stelle(c, w):
    r = np.random.default_rng(4)
    for _ in range(420):
        x, y = r.integers(6, c.shape[1] - 7), int(r.random() ** 1.3 * 560) + 7
        if w[y, x] < .2:
            v = np.zeros((11, 11), np.float32); v[5, 5] = 1; v = cv2.GaussianBlur(v, (0, 0), r.uniform(.8, 1.7)); v *= r.uniform(.5, 1) / v.max()
            c[y - 5:y + 6, x - 5:x + 6] += v[..., None] * np.array([.95, .97, 1])
    lx, ly, ra = LUNA[0] * K, LUNA[1] * K, 54
    yy, xx = np.mgrid[0:H, 0:c.shape[1]]
    d = np.hypot(xx - lx, yy - ly)
    c += np.exp(-(d / 180) ** 1.3)[..., None] * np.array([.35, .42, .55]) * .8
    m = np.clip(ra - d, 0, 1)[..., None]
    pieno = hexa("FFF6DC") - np.clip((np.hypot(xx - lx - 17, yy - ly + 12) - 38) / 60, 0, 1)[..., None] * np.array([.10, .10, .06])
    c[:] = c * (1 - m) + pieno * m
    return np.clip(c, 0, 1)


def alone(e, forza=1.0):
    return sum(cv2.GaussianBlur(e, (0, 0), s) * k for s, k in ((10, .55), (36, .75), (90, .7))) * forza


def fai():
    dest = os.environ.get("MONDO_PIANI", D + "piani/"); os.makedirs(dest, exist_ok=True)
    im = np.asarray(Image.open(D + "gen/canva-1-4x.jpg").convert("RGB").resize((LARGA, round(3584 * Q)), Image.LANCZOS)).astype(np.float32) / 255
    S = np.concatenate([im, im[::-1][:H - len(im)]])      # sotto il muro c'e' il pannello scuro: basta lo specchio
    f = lambda q: q.astype(np.float32) / 255
    A_case, A_citta, A_monte = f(affina(S, sotto(CASE))), f(affina(S, sotto(CITTA))), f(affina(S, sotto(MONTE), 14))
    C_cielo = rifletti(S, 1 - np.maximum(np.maximum(A_monte, A_citta), A_case))
    C_monte = rifletti(S, A_monte * (1 - np.maximum(A_citta, A_case)))
    v = cv2.erode((A_monte * (1 - np.maximum(A_citta, A_case)) > .97).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    neve = cv2.GaussianBlur(cv2.dilate(((~v) & (C_monte[..., 0] > .22) & (np.arange(H)[:, None] > 1090 * Q)).astype(np.float32), np.ones((9, 9))), (0, 0), 3)[..., None] * ~v[..., None]
    C_monte = (C_monte * (1 - neve) + hexa("0A6FBF") * neve).astype(np.float32)      # niente neve riflessa nelle pendici basse
    cima = (np.arange(H)[:, None] < np.argmax(A_monte > .5, 0)[None] + 26)[..., None] & (np.maximum(A_citta, A_case) < .02)[..., None]
    C_monte = np.where(cima, S, C_monte).astype(np.float32)                        # il filo del monte resta quello disegnato
    # dietro le case la collina continua col suo bosco (un pezzo di quello vero, a specchio): le case bianche riflesse sembrerebbero macchie
    x0, x1, y0, y1 = [round(v * Q) for v in (3130, 3560, 1420, 1590)]
    b = S[y0:y1, x0:x1]; b = np.concatenate([b, b[:, ::-1]], 1); b = np.concatenate([b, b[::-1]], 0)
    bosco = np.tile(b, (H // b.shape[0] + 1, LARGA // b.shape[1] + 1, 1))[:H, :LARGA]
    v = cv2.erode((A_citta * (1 - A_case) > .97).astype(np.uint8), np.ones((13, 13), np.uint8)).astype(np.float32); v = cv2.GaussianBlur(v, (0, 0), 1.2)[..., None]
    C_citta = S * v + bosco * (1 - v)
    orlo = (np.arange(H)[:, None] < np.argmax(A_citta > .5, 0)[None] + 26)[..., None] & (A_case < .02)[..., None]      # il profilo contro il cielo resta quello disegnato
    C_citta = np.where(orlo, S, C_citta).astype(np.float32)
    y = np.arange(H)[:, None] / Q
    A_monte = np.maximum(A_monte, ((y > 1560) & (y < 3056)).astype(np.float32)); A_citta = np.maximum(A_citta, ((y > 1800) & (y < 3056)).astype(np.float32))
    E = np.zeros_like(S); cald = hexa("FFC765"); q_ = lambda *v: [round(a * Q) for a in v]
    for *r, buio in FINESTRE:
        x0, y0, x1, y1 = q_(*r); q = S[y0:y1, x0:x1]; L = q.max(2, keepdims=True)
        vetro = np.clip((L - .16) / .2, 0, 1) if buio else np.clip((q.min(2, keepdims=True) - .42) / .25, 0, 1)
        if buio:
            vetro *= np.clip((q[..., 2:] - q[..., :1] - .05) / .12, 0, 1)
        E[y0:y1, x0:x1] = cald * vetro * .95
    x0, y0, x1, y1 = q_(*LANTERNA); q = S[y0:y1, x0:x1]
    E[y0:y1, x0:x1] = np.clip(q * 1.1, 0, 1) * np.clip((q[..., :1] - .72) / .2, 0, 1) * np.clip((q[..., 1:2] - .42) / .2, 0, 1) * np.array([1.0, .84, .48], np.float32)
    bianco = ((S.min(2) > .62) & (S[..., 0] > .64)).astype(np.uint8)
    chiuso = cv2.morphologyEx(bianco, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8))
    fin = ((chiuso > 0) & (S[..., 0] < .52) & (A_citta > .5) & (A_case < .5) & (y > 1240)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(fin, connectivity=4); r = np.random.default_rng(2)
    ok = np.array([0] + [int(8 <= a[4] <= 260 and a[2] < 26 and a[3] < 26 and a[4] > .35 * a[2] * a[3] and r.random() < .72) for a in st[1:]])
    Ec = np.repeat(ok[lab][..., None], 3, 2).astype(np.float32) * hexa("FFD27A"); Ec = cv2.GaussianBlur(Ec, (0, 0), .8) * 1.15
    print("finestre in citta'", ok.sum())
    A_strada = np.zeros((H, LARGA), np.float32); A_strada[TERRA:] = 1
    vecchia = striscia()                                  # il ramo di ciliegio, sfocato, viene ancora dalla striscia: nel paesaggio nuovo non c'e'
    for luce in ("giorno", "sera", "notte"):
        tin = (lambda c: c) if luce == "giorno" else (lambda c: giu_notte(c, luce).astype(np.float32))
        k = dict(giorno=0, sera=.75, notte=1)[luce]
        cc = C_cielo if luce == "giorno" else cielo(C_cielo, luce).astype(np.float32)
        if luce == "notte":
            cc = stelle(cc, np.clip((C_cielo.min(2) - .12) / .75, 0, 1)).astype(np.float32)
        aria = {"giorno": (None, 0), "sera": (hexa("F2A08C"), .30), "notte": (hexa("2C4378"), .30)}[luce]
        def velo(c, q):
            return c if aria[0] is None else c * (1 - aria[1] * q) + aria[0] * aria[1] * q
        def pm(c, a, e=None):
            z = c * a[..., None]
            if e is not None and k:
                z = z * (1 - np.clip(e.max(2, keepdims=True), 0, 1) * k) + e * k + alone(e, .55 * k * k)
            return np.dstack([z, a]).astype(np.float32)
        P = {"cielo": pm(cc, np.ones((H, LARGA), np.float32)), "monte": pm(velo(tin(C_monte), 1), A_monte), "citta": pm(velo(tin(C_citta), .55), A_citta, Ec), "strada": pm(tin(S), A_strada)}
        c = pm(tin(S), A_case, E * A_case[..., None])
        la = E.copy(); la[:, :round(4800 * Q)] = 0; c[..., :3] += alone(la, .75 * k * k) * (.35 + .65 * (1 - c[..., 3:]) + .5 * S); c[TERRA:] = 0
        P["case"] = c
        if k:                                          # la luce della lanterna arriva sulla strada
            lu = np.zeros_like(S); cv2.ellipse(lu, (round(5228 * Q), round(3120 * Q)), (150, 24), 0, 0, 360, [float(v) for v in cald * .55], -1)
            P["strada"][..., :3] += cv2.GaussianBlur(lu, (0, 0), 42) * k * A_strada[..., None] * (.3 + S.max(2, keepdims=True))
        for n, a in P.items():
            np.save(dest + n + "_" + luce + ".npy", (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
        # fronde davanti, sfocate: il ramo in alto e l'edera del muro in basso
        for n, q, ing, sfoc in (("ramo", vecchia[169:285, 1470:1745], K * 1.5, 1.6), ("edera", im[q_(3225)[0]:, q_(1130)[0]:q_(1610)[0]], 1.7, 2.6), ("edera2", im[q_(3225)[0]:, q_(4180)[0]:q_(4600)[0]], 1.7, 2.6)):
            if n == "ramo":
                mk = ((q[..., 0] > q[..., 1] + .10) & (q[..., 0] > .5)) | (q.max(2) < .36)
            else:
                mk = q[..., 1] > q[..., 2] + .06
            mk = cv2.morphologyEx((mk * 255).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
            g, lab, st, _ = cv2.connectedComponentsWithStats((mk > 0).astype(np.uint8)); mk[st[lab, 4] < 400] = 0
            a = np.pad(f(cv2.GaussianBlur(mk, (0, 0), .8)), 14); qq = np.pad(tin(q), ((14, 14), (14, 14), (0, 0)), mode="edge")
            z = np.dstack([qq * a[..., None], a]).astype(np.float32)
            z = cv2.resize(z, None, fx=ing, fy=ing, interpolation=cv2.INTER_CUBIC); z = cv2.GaussianBlur(z, (0, 0), sfoc)
            np.save(dest + n + "_" + luce + ".npy", (np.clip(z, 0, 1) * 255 + .5).astype(np.uint8))


if __name__ == "__main__":
    fai()
