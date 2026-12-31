"""Pose di prova scattate in Rive: fogli con le giunture ingrandite, su bianco e su scuro.

Uso: python prova_rive.py scatta        (dopo `python monta.py pose`)
     python prova_rive.py foglio <nome> <x0,y0,x1,y1> <zoom> <colonne> <posa> [<posa> ...]
Le coordinate dei riquadri sono quelle della tavola Rive.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from base import *
import anima
import riprendi

FONDI = ("bianco", "scuro")


def scatta():
    n = len(anima.POSE)
    for fondo in FONDI:
        # il fotogramma f dell'animazione si vede dopo f+1 avanzamenti (il primo fa entrare nello stato);
        # la posa k occupa i fotogrammi 2k e 2k+1: si scatta il secondo
        riprendi.serie(f"{TMP}/scena-{fondo}", f"{TMP}/prove/pose-{fondo}", [("avanza", 100000)], range(2, 2 * n + 2, 2))
    print(n, "pose scattate su", len(FONDI), "fondi")


def posa(k, fondo):
    return Image.open(f"{TMP}/prove/pose-{fondo}/f{2 * k + 2:04d}.png").convert("RGB")


def foglio(nome, box, zoom, colonne, pose, fondi=FONDI, cartella=None):
    tess = []
    for k in pose:
        for fondo in fondi:
            im = posa(k, fondo).crop(box)
            if zoom != 1:
                im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.LANCZOS if zoom < 1 else Image.BICUBIC)
            ImageDraw.Draw(im).text((6, 4), str(k), fill=(230, 40, 160))
            tess.append(im)
    w, h = tess[0].size
    righe = -(-len(tess) // colonne)
    out = Image.new("RGB", (colonne * (w + 6) + 6, righe * (h + 6) + 6), (90, 90, 90))
    for i, im in enumerate(tess):
        out.paste(im, (6 + (i % colonne) * (w + 6), 6 + (i // colonne) * (h + 6)))
    f = f"{cartella or TMP + '/prove'}/{nome}.png"
    out.save(f)
    print(f, out.size)


if __name__ == "__main__":
    if sys.argv[1] == "scatta":
        scatta()
    else:
        nome, box, zoom, colonne = sys.argv[2], tuple(int(v) for v in sys.argv[3].split(",")), float(sys.argv[4]), int(sys.argv[5])
        foglio(nome, box, zoom, colonne, [int(v) for v in sys.argv[6:]])
