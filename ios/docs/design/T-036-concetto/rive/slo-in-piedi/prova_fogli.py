"""Fogli di controllo: ritagli ingranditi di pose date. Uso da altri script: foglio_pose(nome, casi, scuro).
casi = [(pose, box, k)], pose = dict pezzo -> dict(rot, dx, dy)."""
import sys
import numpy as np
from posa import componi, ritaglio, foglio
from base import *
import taglia
from prova_pose import pezzi_salvati


def foglio_pose(nome, casi, scuro=False, colonne=3, pz=None):
    pz = pz or pezzi_salvati()
    fondo = (14, 20, 48) if scuro else (255, 255, 255)
    ims = []
    for pose, box, k in casi:
        c = componi(pz, pose, fondo=fondo, perni=taglia.PERNI)
        ims.append(ritaglio(c, box, k=k))
    return foglio(ims, nome, colonne=colonne)


if __name__ == "__main__":
    pz = pezzi_salvati()
    quale = sys.argv[1]
    if quale == "spalla":
        casi = [({"braccio_l": dict(rot=r)}, (770, 1300, 890, 1430), 4) for r in (8, 0, -10, -20, -45, -70)]
        for s in (False, True):
            print(foglio_pose(f"f-spalla{'-scuro' if s else ''}.png", casi, s, 3, pz))
    if quale == "mano":
        casi = [({"braccio_l": dict(rot=-70)}, (950, 1280, 1090, 1440), 4), ({"braccio_l": dict(rot=-70)}, (800, 1290, 960, 1450), 4),
                ({"braccio_l": dict(rot=-45)}, (880, 1440, 1020, 1580), 4)]
        for s in (False, True):
            print(foglio_pose(f"f-mano{'-scuro' if s else ''}.png", casi, s, 3, pz))
    if quale == "gamba":
        casi = [({"gamba_l": dict(dx=-22)}, (610, 1730, 730, 1850), 4), ({"gamba_l": dict(dx=-22)}, (760, 1640, 880, 1760), 4),
                ({"gamba_l": dict(dx=22)}, (610, 1730, 730, 1850), 4), ({"gamba_l": dict(dx=22)}, (780, 1620, 900, 1740), 4),
                ({"gamba_l": dict(dy=12)}, (610, 1730, 730, 1850), 4), ({"gamba_l": dict(dy=12)}, (760, 1640, 880, 1760), 4)]
        for s in (False, True):
            print(foglio_pose(f"f-gamba{'-scuro' if s else ''}.png", casi, s, 2, pz))
    if quale == "coda":
        casi = [({"coda": dict(rot=r)}, (230, 1670, 400, 1810), 4) for r in (-6, 0, 6)]
        for s in (False, True):
            print(foglio_pose(f"f-coda{'-scuro' if s else ''}.png", casi, s, 3, pz))
