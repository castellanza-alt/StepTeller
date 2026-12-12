"""Ritaglio ingrandito con griglia di una posa: riposo | posa | pezzo da solo nella posa.

Uso: prova_zoom.py nome pezzo rot dx dy x0 y0 x1 y1 [k] [rifai]
"""
import sys
import numpy as np
from PIL import Image
from base import *
from posa import componi, MARG
from prova_pose import pezzi_salvati
import taglia

def zoom(pz, pezzo, posa, box, k=5, nome="zoom.png", fondo=(255, 255, 255)):
    P = taglia.PERNI
    out = []
    for quale in ("riposo", "posa", "solo"):
        if quale == "solo":
            c = componi({pezzo: pz[pezzo]}, {pezzo: posa}, fondo=(90, 150, 255), perni=P)
        else:
            c = componi(pz, {} if quale == "riposo" else {pezzo: posa}, perni=P, fondo=fondo)
        out.append(ingrandisci(c[MARG:MARG + ALT, MARG:MARG + LARG], box, k=k, passo=10))
    f = Image.new("RGB", (sum(o.width for o in out) + 16, out[0].height), (60, 60, 60))
    x = 0
    for o in out:
        f.paste(o, (x, 0)); x += o.width + 8
    f.save(f"{TMP}/studio/{nome}")
    return f.size

if __name__ == "__main__":
    arg = [x for x in sys.argv[1:] if x != "rifai"]
    nome, pezzo = arg[0], arg[1]
    rot, dx, dy = map(float, arg[2:5])
    box = tuple(map(int, arg[5:9]))
    k = int(arg[9]) if len(arg) > 9 else 5
    pz = pezzi_salvati("rifai" in sys.argv)
    print(zoom(pz, pezzo, dict(rot=rot, dx=dx, dy=dy), box, k, nome + ".png"))
