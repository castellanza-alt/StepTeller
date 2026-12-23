"""T-044, giro sobrio: rende i quattro fermi R1..R4, conta i colori sui pixel, misura i contrasti e compone la tavola 2 x 3 con lo 04 e la P2.
python sobrio_tavola.py [--misure]     Scrive in /Volumes/SSD/Temp/NEAT/t044/sobrio/"""
import os, sys
from collections import Counter
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
from nove import O, rendi, tavola
from tavola import con
VOCI = (("R1", "Cielo a colori"), ("R2", "Onde sobrie"), ("R3", "Ripulito"), ("R4", "Disegnato ricco"))
f = lambda n, t: "sobrio/%s-%s.png" % (n, t.lower().replace(" ", "-"))
SEI = dict(crema="FBEBCF", notte="0C1C2E", medio="2F6690", rosso="D4180E", arancio="F09A36", sabbia="E8C89A")
CIELO04 = dict(cremaCielo="FFF0D2", inchiostroCielo="1C0F3A", corallo="E8543F", arancioCielo="F7B45A", azzurro="5E8CC4", viola="8E6BB8", rosa="E98BA0")
STATO = dict(corsa=0, tv=0, entra=1, foglie=-250, cicli=9.02)
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], int)


def conta(p):
    """Quota di pixel pieni di ogni colore; 'altro' sono i bordi sfumati. L'isola nera e la barra di stato (sopra 50 punti) non contano: sono del telefono."""
    q = np.asarray(Image.open(p).convert("RGB")).astype(int)[150:].reshape(-1, 3); T = {**SEI, **CIELO04}; n = {}; preso = np.zeros(len(q), bool)
    for k, h in T.items(): m = (np.abs(q - rgb(h)).max(1) <= 3) & ~preso; n[k] = m.mean() * 100; preso |= m
    r = Counter(map(tuple, q[~preso][::7])); piu = [("%02X%02X%02X" % c, round(v * 700 / len(q), 2)) for c, v in r.most_common(3)]; return n, 100 * (~preso).mean(), piu


if __name__ == "__main__":
    os.makedirs(O + "sobrio", exist_ok=True)
    if "--misure" not in sys.argv:
        for n, t in VOCI: rendi("A:" + n, f(n, t), STATO)
    tavola("MENO COLORI, PIÙ DETTAGLI", [("stile-04-pop-psichedelico.png", "04", "Com'era"), ("pop/P2-disegnato.png", "P2", "Troppo estremo")] + [(f(n, t), n, t) for n, t in VOCI], 2, "sobrio/T-044-sobrio.jpg", W=1800)
    for n, t in VOCI:
        q, a, piu = conta(O + f(n, t)); print(n, " ".join("%s %.1f" % (k, v) for k, v in q.items() if v > .05), "| bordi %.1f, il piu' grosso %s" % (a, piu))
    c = SEI; print("numero e testi %.1f | cifre rosse nel fumetto %.1f | riga rossa %.1f | strada fatta %.1f | tratteggio %.1f" % (con(c["notte"], c["crema"]), con(c["rosso"], c["crema"]), con(c["crema"], c["rosso"]), con(c["rosso"], c["crema"]), con(c["medio"], c["crema"])))
