"""Prove di posa: ritagli ingranditi delle giunture con i pezzi mossi.

Uso: python prova_pose.py [rifai] [scuro]   (senza `rifai` usa i pezzi salvati nello studio)
"""
import sys
import numpy as np
from posa import componi, ritaglio, foglio
from base import *
import taglia


def pezzi_salvati(rifai=False):
    p = f"{TMP}/studio/pezzi.npz"
    if rifai or not os.path.exists(p):
        a, B, pz = taglia.costruisci()
        np.savez_compressed(p, **{k + "_rgb": v[0].astype(np.uint8) for k, v in pz.items()},
                            **{k + "_a": (v[1] * 255).astype(np.uint8) for k, v in pz.items()})
    z = np.load(p)
    return {k[:-4]: (z[k].astype(np.float32), z[k[:-4] + "_a"].astype(np.float32) / 255) for k in z.files if k.endswith("_rgb")}


if __name__ == "__main__":
    pz = pezzi_salvati("rifai" in sys.argv)
    scuro = "scuro" in sys.argv
    fondo = (14, 20, 48) if scuro else (255, 255, 255)
    suff = "-scuro" if scuro else ""
    P = taglia.PERNI
    ims = []
    for rot in (-12, 12):
        c = componi(pz, {"braccio_v": dict(rot=rot)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (330, 1270, 650, 1700), k=2))
    for dx, dy, rot in ((-22, 0, 0), (20, -16, -6)):
        c = componi(pz, {"gamba_v": dict(dx=dx, dy=dy, rot=rot)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (310, 1590, 630, 1960), k=2))
    print(foglio(ims, f"pose1{suff}.png", colonne=4))
    ims = []
    for rot in (-4, 4):
        c = componi(pz, {"testa": dict(rot=rot)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (290, 1170, 890, 1420), k=2))
    print(foglio(ims, f"pose2{suff}.png", colonne=1))
