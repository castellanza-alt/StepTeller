"""Un nodo visto a strati: originale, ogni pezzo da solo su azzurro, ricomposto. Uso: python prova_strati.py nome x0 y0 x1 y1 k pezzo [pezzo...]"""
import sys
import numpy as np
from posa import componi, foglio, MARG
from base import *
from prova_pose import pezzi_salvati

if __name__ == "__main__":
    nome = sys.argv[1]; x0, y0, x1, y1, k = map(int, sys.argv[2:7]); nomi = sys.argv[7:]
    pz = pezzi_salvati()
    a = carica()
    blu = np.array([90, 150, 255], np.float32)
    passo = 5 if k >= 6 else 10
    ims = [ingrandisci(a, (x0, y0, x1, y1), k=k, passo=passo)]
    for n in nomi:
        rgb, al = pz[n]
        ims.append(ingrandisci(rgb * al[..., None] + blu * (1 - al[..., None]), (x0, y0, x1, y1), k=k, passo=passo))
    r = componi(pz)[MARG:MARG + ALT, MARG:MARG + LARG]
    ims.append(ingrandisci(r, (x0, y0, x1, y1), k=k, passo=passo))
    rs = componi(pz, fondo=(14, 20, 48))[MARG:MARG + ALT, MARG:MARG + LARG]
    ims.append(ingrandisci(rs, (x0, y0, x1, y1), k=k, passo=passo))
    larg = ims[0].size[0]
    print(foglio(ims, f"s-{nome}.png", colonne=max(1, min(len(ims), 1950 // larg))))
