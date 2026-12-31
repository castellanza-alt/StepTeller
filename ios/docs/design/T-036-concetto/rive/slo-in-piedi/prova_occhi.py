"""Fogli di controllo degli occhi: fermi e schiacciati (battito), su bianco e su scuro."""
import sys
import numpy as np
from base import *
from posa import componi, ritaglio, foglio
import taglia
from prova_pose import pezzi_salvati
from occhi import PERNI_OCCHI


def pezzi_con_occhi():
    pz = dict(pezzi_salvati())
    z = np.load(f"{TMP}/studio/occhi.npz")
    f = np.float32
    pz["testa"] = (z["rt"].astype(f), z["at"].astype(f) / 255)
    for k in ("occhio_s", "occhio_d"):
        pz[k] = (z[k + "_rgb"].astype(f), z[k + "_a"].astype(f) / 255)
    return pz


ORDINE = ["ombra"] + taglia.ORDINE + ["occhio_s", "occhio_d"]

if __name__ == "__main__":
    pz = pezzi_con_occhi()
    P = dict(taglia.PERNI); P.update(PERNI_OCCHI)
    for scuro in (False, True):
        fondo = (14, 20, 48) if scuro else (255, 255, 255)
        suff = "-scuro" if scuro else ""
        dx, sx = [], []
        for sy in (1.0, 0.6, 0.3, 0.1):
            c = componi(pz, {"occhio_s": dict(sy=sy), "occhio_d": dict(sy=sy)}, fondo=fondo, ordine=ORDINE, perni=P)
            dx.append(ritaglio(c, (900, 900, 1020, 1150), k=4))
            sx.append(ritaglio(c, (420, 900, 700, 1180), k=2))
        print(foglio(dx, f"occhio-dx{suff}.png", colonne=4), foglio(sx, f"occhio-sx{suff}.png", colonne=2))
