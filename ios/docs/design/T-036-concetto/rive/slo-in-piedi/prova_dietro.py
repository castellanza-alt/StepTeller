"""Prove di posa dei pezzi dietro: coda, gamba lontana, braccio lontano. Uso: python prova_dietro.py [rifai] [scuro]"""
import sys
import numpy as np
from posa import componi, ritaglio, foglio
from base import *
import taglia
from prova_pose import pezzi_salvati

if __name__ == "__main__":
    pz = pezzi_salvati("rifai" in sys.argv)
    scuro = "scuro" in sys.argv
    fondo = (14, 20, 48) if scuro else (255, 255, 255)
    suff = "-scuro" if scuro else ""
    P = taglia.PERNI
    ims = []
    for dx, dy in ((-22, 0), (22, 0), (0, 12), (14, -18)):
        c = componi(pz, {"gamba_l": dict(dx=dx, dy=dy)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (600, 1620, 900, 1930), k=2))
    print(foglio(ims, f"dietro-gamba{suff}.png", colonne=4))
    ims = []
    for rot in (-6, 6):
        c = componi(pz, {"coda": dict(rot=rot)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (170, 1640, 430, 1840), k=3))
    print(foglio(ims, f"dietro-coda{suff}.png", colonne=2))
    ims = []
    for rot in (8, -20, -45, -70, -85, -100):
        c = componi(pz, {"braccio_l": dict(rot=rot)}, fondo=fondo, perni=P)
        ims.append(ritaglio(c, (700, 1150, 1120, 1700), k=1))
    print(foglio(ims, f"dietro-braccio{suff}.png", colonne=6))
