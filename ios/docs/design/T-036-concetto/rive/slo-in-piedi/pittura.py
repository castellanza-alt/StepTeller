"""Strumenti per ridipingere le zone nascoste: riempimento armonico (continua colore e sfumatura), tratti a china, righe."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy import sparse
from scipy.sparse.linalg import spsolve
from base import *

CHINA = np.array([9.0, 7.0, 5.0], np.float32)      # nero dei contorni (mediana dei pixel piu' scuri: 7,5,3)


def armonico(img, dominio, fonte):
    """Riempie img[dominio] con la superficie piu' liscia che continua i valori di img[fonte] (equazione di Laplace).

    I pixel che non sono ne' dominio ne' fonte fanno da parete: non passano colore. Modifica img sul posto.
    """
    H, W = dominio.shape
    dominio = dominio & ~fonte
    ys, xs = np.where(dominio)
    n = len(ys)
    if n == 0:
        return img
    idx = -np.ones((H, W), np.int64)
    idx[ys, xs] = np.arange(n)
    diag = np.zeros(n)
    b = np.zeros((n, img.shape[2]))
    R, C = [], []
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yy, xx = ys + dy, xs + dx
        ok = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W)
        yc, xc = np.clip(yy, 0, H - 1), np.clip(xx, 0, W - 1)
        j = np.where(ok, idx[yc, xc], -1)
        dentro = j >= 0
        f = ok & fonte[yc, xc]
        diag += dentro + f
        R.append(np.arange(n)[dentro]); C.append(j[dentro])
        b[f] += img[yc[f], xc[f]]
    R = np.concatenate(R); C = np.concatenate(C)
    # componenti senza nessuna fonte: le fissa dopo col colore piu' vicino (un filo sulla diagonale tiene il
    # sistema risolvibile anche per loro)
    lab, nl = ndi.label(dominio)
    haf = np.zeros(nl + 1, bool)
    conta = np.zeros(n, bool)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yc, xc = np.clip(ys + dy, 0, H - 1), np.clip(xs + dx, 0, W - 1)
        conta |= fonte[yc, xc]
    haf[np.unique(lab[ys, xs][conta])] = True
    orfani = ~haf[lab[ys, xs]]
    A = sparse.csr_matrix((-np.ones(len(R)), (R, C)), shape=(n, n)) + sparse.diags(np.where(diag > 0, diag, 1.0) + 1e-6 * orfani)
    sol = np.column_stack([spsolve(A.tocsc(), b[:, c]) for c in range(img.shape[2])])
    img[ys, xs] = sol
    if orfani.any():
        _, (iy, ix) = ndi.distance_transform_edt(~fonte, return_indices=True)
        img[ys[orfani], xs[orfani]] = img[iy[ys[orfani], xs[orfani]], ix[ys[orfani], xs[orfani]]]
    return img


def maschera_tratto(punti, spess, k=4, morbido=1.25):
    """Maschera 0..1 di un tratto lungo `punti` (coordinate immagine, fitti) con spessore `spess` (numero o serie).

    Le coordinate sono quelle dei centri dei pixel (come nelle misure fatte sull'immagine): nella tela ingrandita
    k volte il centro del pixel x sta a (x + 0,5) k. Senza quel mezzo pixel ogni riga ridisegnata finiva spostata
    di 0,5 px in alto a sinistra, e all'attacco con la riga vera restava uno scalino di 0,7 px sulle diagonali.
    Il tratto esce largo `spess` + 0,2."""
    P = np.asarray(punti, np.float64)
    S = np.broadcast_to(np.asarray(spess, np.float64), (len(P),))
    x0 = int(max(0, P[:, 0].min() - OX - S.max() - 4)); x1 = int(min(LARG, P[:, 0].max() - OX + S.max() + 4))
    y0 = int(max(0, P[:, 1].min() - OY - S.max() - 4)); y1 = int(min(ALT, P[:, 1].max() - OY + S.max() + 4))
    im = Image.new("L", ((x1 - x0) * k, (y1 - y0) * k), 0)
    d = ImageDraw.Draw(im)
    for (x, y), s in zip(P, S):
        if s <= 0:
            continue
        r = s * k / 2.0
        cx, cy = (x - OX - x0 + MEZZO) * k, (y - OY - y0 + MEZZO) * k
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    m = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX)).astype(np.float32) / 255.0
    m = ndi.gaussian_filter(m, morbido)
    out = np.zeros((ALT, LARG), np.float32)
    out[y0:y1, x0:x1] = m
    return out


def stendi(img, maschera, colore):
    """Stende `colore` su img dove la maschera (0..1) e' piena."""
    img[:] = img * (1 - maschera[..., None]) + np.asarray(colore, np.float32) * maschera[..., None]
    return img


def affina(punti, n0=0, n1=0):
    """Serie di spessori che si assottiglia: n0 punti all'inizio, n1 alla fine (0 = nessuna punta)."""
    n = len(punti)
    s = np.ones(n)
    if n0:
        s[:n0] = np.linspace(0.15, 1, n0)
    if n1:
        s[-n1:] = np.linspace(1, 0.15, n1)
    return s


def aggancia(punti, ink, raggio=7, liscia=9):
    """Porta una spezzata fatta a mano sull'asse della riga nera piu' vicina e ne misura lo spessore.

    Restituisce (punti, spessori) fitti. Dove non c'e' inchiostro entro `raggio` il punto resta com'e'.
    """
    d = ndi.distance_transform_edt(ink)
    P = catmull(punti, 1.0)
    out, sp = [], []
    for x, y in P:
        xi, yi = int(round(x)) - OX, int(round(y)) - OY
        x0, x1 = max(0, xi - raggio), min(LARG, xi + raggio + 1)
        y0, y1 = max(0, yi - raggio), min(ALT, yi + raggio + 1)
        w = d[y0:y1, x0:x1]
        if w.max() < 1.5:
            out.append((x, y)); sp.append(np.nan); continue
        yy, xx = np.mgrid[y0:y1, x0:x1]
        peso = (w >= w.max() - 0.6) & (np.hypot(xx - xi, yy - yi) <= raggio)
        if not peso.any():
            out.append((x, y)); sp.append(np.nan); continue
        out.append((xx[peso].mean() + OX, yy[peso].mean() + OY)); sp.append(2 * w.max() - 0.5)
    out = np.array(out); sp = np.array(sp)
    ok = np.isfinite(sp)
    if ok.any():
        sp = np.interp(np.arange(len(sp)), np.where(ok)[0], sp[ok])
    else:
        sp[:] = 9.0
    if liscia > 1:
        ker = np.ones(liscia) / liscia
        pad = liscia // 2
        for c in range(2):
            v = np.concatenate([np.full(pad, out[0, c]), out[:, c], np.full(pad, out[-1, c])])
            out[:, c] = np.convolve(v, ker, "valid")
        v = np.concatenate([np.full(pad, sp[0]), sp, np.full(pad, sp[-1])])
        sp = np.convolve(v, ker, "valid")
    return out, sp
