"""Nessun tocco si perde (T-037, terzo giro): manda «avanti» in ogni fotogramma attorno alla fine di una schermata, anche
due di fila, e legge dai trattini rossi in alto a che schermata e' arrivata la scena.

Uso: python prova_tocchi.py <scena> <cartella> [inizio del nome delle prove da fare]
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
import regia_b as R
from riprendi_b import scatta, argomenti, TAGLI


def accesi(p):
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)[132:146, 40:400]
    r = ((a[..., 0] > 170) & (a[..., 1] < 110)).any(0)
    return int((np.diff(np.concatenate([[0], r.astype(int)])) == 1).sum())


def casi():
    d4 = TAGLI[4] - TAGLI[3]
    d3 = TAGLI[3] - TAGLI[2]
    z = R.s(R.Z["fine"])
    for k in range(-4, 24):
        yield "4 poi avanti a fine%+d" % k, ["schermata=4"], [d4 + k], 5
    for k in (1, 2, 60, 150):
        yield "4 avanti a %d" % k, ["schermata=4"], [k], 5
    for a, b in ((30, 31), (30, 33), (d3 - 1, d3), (d3, d3 + 1), (d3 + 5, d3 + 6), (d3 + 10, d3 + 14), (d3 + 30, d3 + 31)):
        yield "3 due tocchi a %d e %d" % (a, b), ["schermata=3"], [a, b], 5
    yield "1 sei tocchi, uno per fotogramma", ["schermata=1"], [40, 41, 42, 43, 44, 45], 7
    g = ["gia_utente=true", "schermata=0"]
    for k in (5, z - 1, z, z + 3, z + 9, z + 17, z + 40):
        yield "0 avanti a %d" % k, g, [k], 2
    for k in (40, d3, d3 + 9):
        yield "3 corta avanti a %d" % k, ["gia_utente=true", "schermata=3"], [k], 5
    yield "0 quattro tocchi, uno per fotogramma", g, [30, 31, 32, 33], 5


if __name__ == "__main__":
    scena, cart = sys.argv[1:3]
    os.makedirs(cart, exist_ok=True)
    L = [c for c in casi() if len(sys.argv) < 4 or c[0].startswith(sys.argv[3])]
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        F = list(ex.map(lambda q: scatta(scena, os.path.join(cart, "t%03d.png" % q[0]),
                                         argomenti(q[1][1], [(k, "avanti=1") for k in q[1][2]], q[1][2][-1] + 25)), enumerate(L)))
    persi = 0
    for (nome, _, _, atteso), f in zip(L, F):
        n = accesi(f)
        if n != atteso:
            persi += 1
            print("PERSO", nome, "- trattini accesi", n, "attesi", atteso)
    print(len(L), "prove,", persi, "tocchi persi")
