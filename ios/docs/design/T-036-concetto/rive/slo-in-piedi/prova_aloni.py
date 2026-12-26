"""Cerca aloni: pixel di bordo semitrasparenti ma chiari (su fondo scuro farebbero un filo di luce attorno alla figura).
Tutti i bordi esterni di Slo sono contorni neri: un pixel mezzo trasparente deve avere il colore della china.
Uso: python prova_aloni.py   -> elenco dei gruppi di pixel sospetti a riposo e in alcune pose."""
import sys
import numpy as np
from scipy import ndimage as ndi
from posa import componi, MARG
from base import *
import taglia
from prova_pose import pezzi_salvati

LUMA = np.array([0.299, 0.587, 0.114], np.float32)


def aloni(pz, pose=None, soglia=70.0):
    n = componi(pz, pose, fondo=(0, 0, 0), perni=taglia.PERNI)
    b = componi(pz, pose, fondo=(255, 255, 255), perni=taglia.PERNI)
    alfa = 1 - (b - n).mean(2) / 255.0
    col = n / np.maximum(alfa, 1e-3)[..., None]
    lum = col @ LUMA
    sosp = (alfa > 0.10) & (alfa < 0.90) & (lum > soglia)
    peso = np.where(sosp, alfa * (1 - alfa) * lum, 0)          # quanta luce spuria porta su fondo scuro
    lab, nl = ndi.label(ndi.binary_dilation(sosp, iterations=2))
    out = []
    for i in range(1, nl + 1):
        m = (lab == i) & sosp
        ys, xs = np.where(m)
        out.append((float(peso[m].sum()), int(m.sum()), int(xs.mean()) - MARG + OX, int(ys.mean()) - MARG + OY))
    return sorted(out, reverse=True), sosp


if __name__ == "__main__":
    pz = pezzi_salvati()
    casi = {"riposo": None, "braccio_l -70": {"braccio_l": dict(rot=-70)}, "braccio_v +12": {"braccio_v": dict(rot=12)},
            "braccio_v -12": {"braccio_v": dict(rot=-12)}, "gamba_v +20,-16": {"gamba_v": dict(dx=20, dy=-16)},
            "gamba_l -22": {"gamba_l": dict(dx=-22)}, "testa +4": {"testa": dict(rot=4)}, "testa -4": {"testa": dict(rot=-4)},
            "coda +6": {"coda": dict(rot=6)}}
    for nome, pose in casi.items():
        r, sosp = aloni(pz, pose)
        print("%-18s gruppi %3d, pixel %4d, peggiori (peso, pixel, x, y): %s" % (
            nome, len(r), int(sosp.sum()), [(round(p), n, x, y) for p, n, x, y in r[:8]]))
