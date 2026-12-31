"""Dove l'inchiostro dato a un pezzo davanti supera lo spessore del suo contorno (speroni, raccordi dei nodi)."""
import sys
import numpy as np, cv2
from scipy import ndimage as ndi
from base import *
from regioni import pezzi, pezzi_rifiniti, PEZZI, SPESS_MAX

def robusto(R, ink, nonink, finestra=121, perc=30):
    d, (iy, ix) = ndi.distance_transform_edt(~R, return_indices=True)
    d_altri = ndi.distance_transform_edt(~(nonink & ~R))
    tau = d + d_altri
    vicino = ink & (d <= 1.5)
    tb = np.full(R.shape, np.inf, np.float32)
    np.minimum.at(tb, (iy[vicino], ix[vicino]), tau[vicino].astype(np.float32))
    tl = np.full(R.shape, SPESS_MAX, np.float32)
    cont, _ = cv2.findContours(R.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    for c in cont:
        c = c[:, 0, :]
        v = tb[c[:, 1], c[:, 0]]
        ok = np.isfinite(v)
        if ok.sum() < 5:
            continue
        v = np.where(ok, v, np.interp(np.arange(len(v)), np.where(ok)[0], v[ok], period=len(v)))
        v = np.minimum(v, SPESS_MAX)
        n = min(finestra, (len(v) // 2) * 2 - 1)
        tl[c[:, 1], c[:, 0]] = ndi.percentile_filter(v, perc, size=n, mode="wrap") if n >= 3 else v
    return d, tl[iy, ix]

if __name__ == "__main__":
    a = carica()
    ink, et, dist, spess = (pezzi if "grezzo" in sys.argv else pezzi_rifiniti)(a)
    nonink = ~ink
    for nome in ("testa", "braccio_v", "gamba_v"):
        k = PEZZI.index(nome)
        R = (et == k) & ~ink
        solido = ndi.binary_fill_holes(R)
        d, t = robusto(solido, ink, nonink)
        ecc = ink & (et == k) & ~solido & (d > t + 1.0)
        lab, n = ndi.label(ecc, structure=np.ones((3, 3)))
        print(nome, "pixel in eccesso", int(ecc.sum()), "gruppi", n)
        for i, sl in enumerate(ndi.find_objects(lab), 1):
            m = lab[sl] == i
            if m.sum() < 6:
                continue
            ys, xs = sl
            dd = d[sl][m]; tt = t[sl][m]
            print(f"   x {xs.start + OX}-{xs.stop + OX - 1}  y {ys.start + OY}-{ys.stop + OY - 1}  px {int(m.sum()):4d}  spess {np.median(tt):.1f}  dist max {dd.max():.1f}")
