"""Toglie il magenta da un'immagine di Canva: python ritaglia.py entrata.jpg uscita.png
Per ogni pixel misura quanto magenta c'e' (R e B alti, G basso), ne ricava la trasparenza e toglie la tinta dai bordi."""
import sys
import cv2, numpy as np


def ritaglia(im):
    p = im[..., ::-1].astype(np.float32) / 255
    m = np.minimum(p[..., 0], p[..., 2]) - p[..., 1]
    M = np.median(p[m > .8], 0); fondo = min(M[0], M[2]) - M[1]
    a = 1 - np.clip((m - .06) / (fondo * .94 - .06), 0, 1)
    a = np.clip((a - .30) / .66, 0, 1)                 # sotto 0,3 e' il velo della compressione
    # il magenta che resta nei bordi: si toglie dal colore, poi si limita la tinta vicino al ritaglio
    F = np.clip((p - (1 - a[..., None]) * M) / np.maximum(a[..., None], .08), 0, 1)
    vicino = cv2.dilate((a < .5).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    tinta = np.clip(np.minimum(F[..., 0], F[..., 2]) - F[..., 1], 0, 1) * vicino
    F[..., 0] -= tinta; F[..., 2] -= tinta
    return np.dstack([F, a]), M


if __name__ == "__main__":
    o, M = ritaglia(cv2.imread(sys.argv[1]))
    print("fondo", (M * 255).round(), o.shape, "pieno %.3f mezzo %.4f" % ((o[..., 3] > .99).mean(), ((o[..., 3] > .01) & (o[..., 3] < .99)).mean()))
    cv2.imwrite(sys.argv[2], (np.dstack([o[..., 2::-1], o[..., 3]]) * 255 + .5).astype(np.uint8))
