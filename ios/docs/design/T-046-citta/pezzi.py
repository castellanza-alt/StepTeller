"""Ritaglia i pezzi di citta' dalle immagini di Canva (T-046): python pezzi.py
Legge /Volumes/SSD/Temp/NEAT/t046/grezzi, scrive t046/pezzi/*.png, a grandezza piena, trasparenti."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../T-041-mondo"))
import cv2, numpy as np
from ritaglia import ritaglia
T = "/Volumes/SSD/Temp/NEAT/t046/"


def dal_grigio(im, x0, y0, x1, y1, buchi=60, toll=16):
    """Pezzo disegnato su un fondo grigio chiaro: il fondo che tocca il bordo e i buchi chiusi dello stesso grigio diventano trasparenti.
    Il contorno e' d'inchiostro: sul bordo la trasparenza e' quanto il pixel e' piu' chiaro dell'inchiostro."""
    q = im[y0:y1, x0:x1].astype(np.float32); F = np.median(im[20:120, 20:-20].reshape(-1, 3), 0)
    vic = (np.abs(q - F).max(2) < toll).astype(np.uint8)
    vic[[0], :] = 1; n, lab, st, _ = cv2.connectedComponentsWithStats(vic, connectivity=4); h, w = vic.shape
    bordo = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    ok = np.zeros(n, bool); ok[list(bordo)] = True; ok[1:] |= (st[1:, 4] >= buchi) & bool(buchi)
    fuori = ok[lab]; d = cv2.distanceTransform((~fuori).astype(np.uint8), cv2.DIST_L2, 5)
    L, LF = q.mean(2), F.mean(); a = np.ones((h, w), np.float32); m = d <= 3.2
    a[m] = np.clip((LF - L[m]) / (LF - 45), 0, 1); a[fuori] = 0
    c = np.clip((q - F * (1 - a[..., None])) / np.maximum(a[..., None], .1), 0, 255)
    return np.dstack([c, a * 255])


def salva(n, o):
    a = o[..., 3] > 128; y, x = np.where(a.any(1))[0], np.where(a.any(0))[0]; o = o[max(0, y[0] - 2):y[-1] + 1, max(0, x[0] - 2):x[-1] + 3]
    cv2.imwrite(T + "pezzi/%s.png" % n, (np.clip(o, 0, 255) + .5).astype(np.uint8)); print(n, o.shape[1], "x", o.shape[0])


if __name__ == "__main__":
    im = cv2.imread(T + "grezzi/casa.png")
    salva("casa", dal_grigio(im, 80, 150, 1052, 1346, 0))
    salva("panetteria", dal_grigio(im, 1046, 20, 1780, 1346, 0))
    salva("lampione", dal_grigio(im, 1800, 440, 1980, 1362, 40))
    salva("albero", dal_grigio(im, 1990, 320, 2860, 1362, 60))
    m = cv2.imread(T + "grezzi/monti-4x.jpg"); m = cv2.resize(m, (3600, round(m.shape[0] * 3600 / m.shape[1])), interpolation=cv2.INTER_AREA)      # ingrandita da Canva: qui a 4,2 px per punto
    o, M = ritaglia(m); print("fondo", M * 255)
    cv2.imwrite(T + "pezzi/monti.png", (np.dstack([o[..., 2::-1], o[..., 3]]) * 255 + .5).astype(np.uint8))
