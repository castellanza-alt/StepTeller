"""Nessun tocco si perde (T-037, terzo giro): manda «avanti» in ogni fotogramma attorno alla fine di una schermata, anche
due di fila, e legge dai trattini rossi in alto a che schermata e' arrivata la scena.

Uso: python prova_tocchi.py <scena> <cartella> [inizio del nome delle prove da fare]
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from scipy import ndimage
import regia_b as R
import os as _o
sys.path.append(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "../../T-040-primo-piano"))
import entrata as EN
from riprendi_b import scatta, argomenti, TAGLI


def accesi(p):
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)[132:146, 40:400]
    r = ((a[..., 0] > 170) & (a[..., 1] < 110)).any(0)
    return int((np.diff(np.concatenate([[0], r.astype(int)])) == 1).sum())


def slo_c_e(p):
    """Si vedono gli occhi neri di Slo: una macchia nera piena di almeno 7 punti (contorni e porte non bastano)."""
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)[960:1260].max(-1) < 34
    return bool(ndimage.binary_erosion(a, np.ones((14, 14))).any())


def corse():
    """(nome, partenza, tocchi): dopo l'ultimo tocco Slo deve correre via, da qualunque punto della 7 arrivi."""
    n = TAGLI[7] - TAGLI[6]
    for k in list(range(-4, 24)) + [60, 200]:
        yield "7 avanti a fine%+d" % k, ["schermata=7"], [n + k]
    for k in (1, 40, 95, 110, 125, 140, 170):
        yield "7 avanti a %d" % k, ["schermata=7"], [k]
        yield "7 corta avanti a %d" % k, ["gia_utente=true", "schermata=7"], [k]
    for k in (n - 1, n, n + 5, n + 18, n + 60):
        yield "7 corta avanti a %d" % k, ["gia_utente=true", "schermata=7"], [k]
    yield "6 due tocchi di fila", ["schermata=6"], [50, 51]
    yield "7 tre tocchi", ["schermata=7"], [n + 30, n + 40, n + 60]


def casi():
    d4 = TAGLI[4] - TAGLI[3]
    d3 = TAGLI[3] - TAGLI[2]
    z = R.s(EN.Z["fine"])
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
    e = ["entrata=true", "schermata=1"]                       # T-040: il primo tocco porta alla fine dell'entrata, poi si va avanti
    for k in (1, 5, 100, EN.FERMA, EN.FINE - 2, EN.FINE - 1):
        yield "entrata, tocco a %d" % k, e, [k], 1
        yield "entrata di chi aggiorna, due tocchi a %d" % k, ["gia_utente=true", "entrata=true", "schermata=0"], [k, k + 3], 2
    yield "entrata, poi avanti dalla 1", e, [EN.FINE + 5], 2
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
    if len(sys.argv) > 3:
        sys.exit()
    V = R.via(R.regia())["N"]
    n = TAGLI[7] - TAGLI[6]
    C = list(corse())
    fuori = lambda nome, part, tocchi, F: scatta(scena, os.path.join(cart, nome + ".png"), argomenti(part, [(k, "avanti=1") for k in tocchi], F))
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        G = list(ex.map(lambda q: fuori("v%03d" % q[0], q[1][1], q[1][2], q[1][2][-1] + V + 2), enumerate(C)))
        fermi = list(ex.map(lambda F: fuori("w%04d" % F, ["schermata=7"], [], F), (n, n + 100, n + 1200)))
    male = [c[0] for c, g in zip(C, G) if slo_c_e(g)]
    print(len(C), "corse,", len(male), "non partite", male)
    print("senza tocco resta:", [slo_c_e(g) for g in fermi])
