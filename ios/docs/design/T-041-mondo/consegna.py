"""Consegna dei piani al Developer: python consegna.py [giorno sera notte] | prova
Scrive /Volumes/SSD/Temp/NEAT/t041/m3/consegna/: 3 pixel per punto, colore esteso sotto il trasparente. Quote in T-041-consegna.md."""
import os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
import strada as M
from figura import Figura
import piani as MO
S, OUT = 3, M.M + "consegna/"
ALTO = 740                             # da y -20 a 720: 621 sopra i piedi di Slo, 119 sotto
ACQUA = (925, 505, 1215, 582)          # la cascata, sul piano delle case
TRENO = 440
FOTO = 12


def salva(n, p):
    """Da premoltiplicato a PNG: gli aloni sommati diventano trasparenza, il colore del bordo continua sotto il trasparente."""
    p = np.clip(p, 0, 1).astype(np.float32); p[..., 3] = np.maximum(p[..., 3], p[..., :3].max(2)); a = p[..., 3:]
    livelli = [p]
    while min(livelli[-1].shape[:2]) > 2:
        livelli.append(cv2.resize(livelli[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    c = livelli[-1][..., :3] / np.maximum(livelli[-1][..., 3:], 1e-6)
    for q in livelli[-2::-1]:
        c = cv2.resize(c, (q.shape[1], q.shape[0]), interpolation=cv2.INTER_LINEAR); w = np.clip(q[..., 3:] * 8, 0, 1)
        c = c * (1 - w) + q[..., :3] / np.maximum(q[..., 3:], 1e-6) * w
    o = np.dstack([np.clip(c, 0, 1)[..., ::-1], a]); cv2.imwrite(OUT + n + ".png", (o * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]); print(n, o.shape[1], "x", o.shape[0], flush=True)


def acqua(q, giorno, k):
    """Un fotogramma: solo l'acqua che si muove. Dodici fanno un giro intero, senza salto."""
    h, w = q.shape[:2]; f = 2 * np.pi * k / FOTO; y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = giorno[..., :3]
    m = ((d[..., 2] > .55) & (d[..., 2] >= d[..., 0] - .02) & (d[..., 2] >= d[..., 1] - .02) & (giorno[..., 3] > .99)).astype(np.uint8)
    m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (m > 0) & (st[lab, 4] > 250)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2) * np.clip(np.minimum(np.minimum(y, h - 1 - y), np.minimum(x, w - 1 - x)) / 8, 0, 1)
    cade = np.clip(np.minimum((y - 108) / 8, (188 - y) / 14), 0, 1) * np.clip(np.minimum(x - 255, 560 - x) / 8, 0, 1)
    cade = np.maximum(cade, np.clip(np.minimum((y - 150) / 8, (205 - y) / 12), 0, 1) * np.clip((x - 712) / 8, 0, 1))
    dx = (1 - cade) * 3.2 * np.sin(y / 5 + f + x / 60) + cade * 1.0 * np.sin(y / 8 - f); dy = (1 - cade) * 1.3 * np.sin(x / 17 - f) + cade * 2.4 * np.sin(y / 9 - f + x / 9)
    r = cv2.remap(q, (x + dx).astype(np.float32), (y + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., :3]
    s = np.clip(np.sin(y / 9 - f + 2.2 * np.sin(x / 11)) * np.sin(x / 5.5 + 1.7 * np.sin(y / 40)) - .25, 0, 1) * cade
    r = np.clip(r + s[..., None] * q[..., :3].max() * np.array([.34, .38, .42]), 0, 1)
    return np.dstack([r * m[..., None], m]).astype(np.float32)


def luci():
    """Centro e mezza misura di ogni luce calda, in punti sul piano delle case."""
    for n, largo, x, basso in M.SCENE:
        if n in M.LUCI:
            a = cv2.imread(M.M + n + ".png", -1); h = largo * a.shape[0] / a.shape[1]; y = M.TERRA + 1 - basso * h
            for x0, y0, x1, y1 in M.LUCI[n]:
                yield n, x + (x0 + x1) / 2 * largo, y + (y0 + y1) / 2 * h, (x1 - x0) / 2 * largo


def pezzi(luce, P, giorno):
    t = M.pezzo("7-treno", TRENO, luce=luce); salva("treno-" + luce, t); print("  treno: y in alto %.1f, alto %.1f" % (M.BINARI - .605 * t.shape[0] / S, t.shape[0] / S))
    x0, y0, x1, y1 = [round(v * S) for v in (ACQUA[0] + 80, ACQUA[1] + 20, ACQUA[2] + 80, ACQUA[3] + 20)]
    for k in range(FOTO):
        salva("acqua-%s-%02d" % (luce, k), acqua(P["case"][y0:y1, x0:x1], giorno[y0:y1, x0:x1], k))
    y, x = np.mgrid[-24:24:192j, -24:24:192j]; c = MO.hexa({"giorno": "FFC3D6", "sera": "FFB0A8", "notte": "6E7DB8"}[luce])      # un petalo 8 x 8 punti
    v = y / 20; larg = 13 * np.sqrt(np.clip(1 - v * v, 0, 1)) * (1 - .28 * v); m = (np.abs(x) < larg) & ~((y < -13) & (np.abs(x) < (-13 - y) * .7)); m = cv2.resize(m.astype(np.float32), (24, 24), interpolation=cv2.INTER_AREA)
    salva("petalo-" + luce, np.dstack([c[None, None] * m[..., None] * np.linspace(.9, 1.05, 24)[:, None, None], m]))


def comuni():
    y, x = np.mgrid[-1:1:360j, -1:1:360j]; d = np.hypot(x, y); g = np.clip(np.exp(-(d / .42) ** 2) - np.exp(-1 / .42 ** 2), 0, 1) * .8
    salva("bagliore", np.dstack([M.CALDO * g[..., None], g]))
    y, x = np.mgrid[-1:1:72j, -1:1:72j]; d = np.hypot(x, y); g = np.clip(np.exp(-(d / .35) ** 2) * .5 + np.exp(-(d / .12) ** 2), 0, 1) * np.clip((1 - d) * 5, 0, 1)
    salva("lucciola", np.dstack([np.array([.85, .95, .35]) * g[..., None], g]))
    y, x = np.mgrid[-270:270, -270:270].astype(np.float32); d = np.hypot(x, y); m = np.clip(54 - d, 0, 1); al = np.exp(-(d / 180) ** 1.3) * .8 * np.clip((270 - d) / 90, 0, 1)
    pieno = MO.hexa("FFF6DC") - np.clip((np.hypot(x - 17, y + 12) - 38) / 60, 0, 1)[..., None] * np.array([.10, .10, .06])
    salva("luna", np.dstack([pieno * m[..., None] + (np.array([.35, .42, .55]) * al[..., None]) * (1 - m[..., None]), np.maximum(m, al * .55)]))


def leggi(n):
    a = cv2.imread(OUT + n + ".png", -1).astype(np.float32) / 255; return np.dstack([a[..., 2::-1] * a[..., 3:], a[..., 3]])


def schermo(luce, P, cam, k=0, piedi=631, u=1.0, W=393, H=852, treno=300):
    """Rimonta lo schermo dai soli PNG, come fara' l'app."""
    o = np.zeros((ALTO * S, 393 * S, 4), np.float32)
    def su(p, x, y):
        x, y = round(x * S), round(y * S); x0, x1, y0, y1 = max(x, 0), min(x + p.shape[1], o.shape[1]), max(y, 0), min(y + p.shape[0], o.shape[0])
        if x1 > x0 and y1 > y0:
            q = p[y0 - y:y1 - y, x0 - x:x1 - x]; o[y0:y1, x0:x1] = q + o[y0:y1, x0:x1] * (1 - q[..., 3:])
    for n, v in M.VEL.items():
        if n == "case":
            t = P["treno"][:, :max(1, round((M.TAGLIO - treno) * S))]; su(t, treno - cam * v, 20 + M.BINARI - .605 * P["treno"].shape[0] / S)
        su(P[n], -(cam + 100) * v, 0)
        if n == "cielo" and luce == "notte" and piedi > 600 * u:
            su(P["luna"], M.LUNA[0] - 90, M.LUNA[1] + 20 - 90)
        if n == "case":
            su(P["acqua"][k], ACQUA[0] - cam * v, ACQUA[1] + 20)
    z = 1.06 * u; m = np.float32([[z, 0, (112 * u - 112 * z) * S], [0, z, (piedi - 621 * z) * S]])
    return np.clip(cv2.warpAffine(o[..., :3], m, (round(W * S), round(H * S)), flags=cv2.INTER_LINEAR), 0, 1)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ["prova"]:
        righe, fascia = [], []
        for l in ("giorno", "sera", "notte"):
            P = {n: leggi(n + "-" + l) for n in tuple(M.VEL) + ("treno",)}; P["luna"] = leggi("luna"); P["acqua"] = [leggi("acqua-%s-%02d" % (l, k)) for k in range(FOTO)]
            F = Figura(M.M + "../slo/oggi", .1375 * 1.06 * S, l, ss=2).rendi({}, 393 * S, 852 * S, 112 * S, 631 * S)[:2160]
            r = [F[..., :3] + schermo(l, P, c)[:2160] * (1 - F[..., 3:]) for c in (-100, 0, M.CAM(.25), M.CAM(.5), M.CAM(.75), M.CAM(1), M.CAM(1) + 60)]
            righe.append(cv2.resize(np.hstack(r), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA))
            for n, (w, h, giu, piedi) in {"SE": (375, 667, 5, 637), "SE-AX1": (375, 667, 5, 532), "ProMax": (440, 956, -6, 637), "AX1": (393, 852, -6, 532)}.items():
                u = w / 393; q = schermo(l, P, M.CAM(.75), piedi=piedi * u + h - 852 * u + giu * u, u=u, W=w, H=h); bordo = round((piedi + (38 if piedi > 600 else 16)) * u * S + (h - 852 * u + giu * u) * S)
                vuoti = int((q[:bordo].max(2) == 0).all(1).sum()); print(l, n, "righe vuote sopra il pannello:", vuoti)
        cv2.imwrite(M.M + "consegna-prova.png", (np.vstack(righe)[..., ::-1] * 255 + .5).astype(np.uint8))
        P = {n: leggi(n + "-giorno") for n in M.VEL}
        for n, p in P.items():
            a = cv2.imread(OUT + n + "-giorno.png", -1).astype(np.float32) / 255; mag = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
            print(n, "rosa acceso (fondo di Canva), pixel:", int((mag > .6).sum()), "| trasparenti", "%.0f%%" % (100 * (a[..., 3] == 0).mean()), "| righe piene da y %d a %d" % tuple(np.where((a[..., 3] > 0).any(1))[0][[0, -1]] / 3 - 20))
    else:
        giorno = M.piani("giorno")["case"]
        for l in sys.argv[1:] or ("giorno", "sera", "notte"):
            P = M.piani(l)
            for n in M.VEL:
                salva(n + "-" + l, P[n][:ALTO * S, :-3])
            pezzi(l, P, giorno)
        comuni()
        for q in luci():
            print("luce %s x %.0f y %.0f raggio %.0f" % q)
