"""Nodi tra i contorni dei pezzi davanti e le righe del corpo, ingranditi: originale | pezzo da solo | corpo da solo.

Uso: prova_nodi.py [rifai] testa|braccio|gamba ...
"""
import sys
import numpy as np
from PIL import Image
from base import *
from posa import componi, MARG

NODI = {
    "testa": ("testa", [(335, 1215, 395, 1265), (395, 1255, 455, 1305), (455, 1280, 535, 1340), (735, 1295, 835, 1345)]),
    "braccio": ("braccio_v", [(415, 1320, 495, 1380), (380, 1530, 450, 1620), (515, 1385, 575, 1475)]),
    "gamba": ("gamba_v", [(350, 1680, 410, 1740), (350, 1740, 400, 1800), (410, 1650, 480, 1690), (550, 1760, 600, 1815)]),
}
BL = (90, 150, 255)

if __name__ == "__main__":
    if "rifai" in sys.argv:
        import taglia
        a, B, pz = taglia.costruisci()
        np.savez_compressed(f"{TMP}/studio/pezzi.npz", **{k + "_rgb": v[0].astype(np.uint8) for k, v in pz.items()},
                            **{k + "_a": (v[1] * 255).astype(np.uint8) for k, v in pz.items()})
    a = carica()
    z = np.load(f"{TMP}/studio/pezzi.npz")
    pz = {k[:-4]: (z[k].astype(np.float32), z[k[:-4] + "_a"].astype(np.float32) / 255) for k in z.files if k.endswith("_rgb")}
    solo = lambda n: componi({n: pz[n]}, {}, fondo=BL)[MARG:MARG + ALT, MARG:MARG + LARG]
    corpo = solo("corpo")
    for nome in [n for n in sys.argv[1:] if n in NODI]:
        pezzo, viste = NODI[nome]
        p = solo(pezzo)
        righe = []
        for box in viste:
            k = 6 if (box[2] - box[0]) <= 60 else 5
            tre = [ingrandisci(x, box, k=k, passo=10) for x in (a, p, corpo)]
            r = Image.new("RGB", (sum(t.width for t in tre) + 16, tre[0].height), (60, 60, 60))
            x = 0
            for t in tre:
                r.paste(t, (x, 0)); x += t.width + 8
            righe.append(r)
        f = Image.new("RGB", (max(r.width for r in righe), sum(r.height for r in righe) + 8 * len(righe)), (60, 60, 60))
        y = 0
        for r in righe:
            f.paste(r, (0, y)); y += r.height + 8
        f.save(f"{TMP}/studio/nodi-{nome}.png"); print(nome, f.size)
