"""Ogni pezzo da solo su fondo azzurro, ingrandito: per controllare contorni, nodi e sfumature."""
import sys
import numpy as np
from base import *
from posa import componi, ritaglio, foglio, MARG
z = np.load(f"{TMP}/studio/pezzi.npz")
pz = {k[:-4]: (z[k].astype(np.float32), z[k[:-4] + "_a"].astype(np.float32) / 255) for k in z.files if k.endswith("_rgb")}
bl = (90, 150, 255)
def solo(nome, box, k):
    c = componi({nome: pz[nome]}, {}, fondo=bl)[MARG:MARG + ALT, MARG:MARG + LARG]
    return ingrandisci(c, box, k=k, passo=20)
viste = {
    "braccio": [("braccio_v", (430, 1320, 580, 1470), 4), ("braccio_v", (380, 1530, 500, 1650), 4), ("braccio_v", (500, 1380, 620, 1500), 4)],
    "gamba": [("gamba_v", (350, 1650, 500, 1800), 4), ("gamba_v", (520, 1700, 600, 1850), 4)],
    "testa": [("testa", (300, 1180, 560, 1350), 3), ("testa", (640, 1250, 900, 1350), 3)],
    "corpo": [("corpo", (340, 1270, 600, 1470), 3), ("corpo", (340, 1540, 620, 1810), 3)],
}
import taglia
if "rifai" in sys.argv:
    a, B, pz = taglia.costruisci()
    np.savez_compressed(f"{TMP}/studio/pezzi.npz", **{k + "_rgb": v[0].astype(np.uint8) for k, v in pz.items()},
                        **{k + "_a": (v[1] * 255).astype(np.uint8) for k, v in pz.items()})
for nome in [n for n in sys.argv[1:] if n != "rifai"]:
    print(nome, foglio([solo(*v) for v in viste[nome]], f"solo-{nome}.png", colonne=3))
