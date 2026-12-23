"""Pezzo 6 di M4: i 30 fondali dei widget, solo paesaggio (niente Slo, prato o scritte). Scrive .../t041/m4/consegna/widget/, PNG e WebP, 3 pixel per punto.
Misura piu' grande (Pro Max: 170 e 364 x 170); gli altri telefoni li rimpiccioliscono. Piedi di Slo a 0,804 (piccolo) e 0,671 (medio) dell'altezza."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import m4 as A
OUT = "/Volumes/SSD/Temp/NEAT/t041/m4/consegna/widget/"
TRATTI = {"0": 0, "25": .25, "50": .5, "75": .75, "100": 1}


def fondale(luce, t, medio):
    k = 170 / 158; w = 364 if medio else 170; z, piedi, buio = (.87, 106, 80) if medio else (.47, 127, 62)
    b = A.mondo(luce, t, w, 170, piedi * k, z * k, 0, velo=False, luna=False)
    y = np.arange(b.shape[0])[:, None, None] / A.P / k; q = np.clip(1 - y / buio, 0, 1) * .5       # scuro in alto, dietro il numero
    return b * (1 - q) + np.array([.02, .07, .2]) * q


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); tot = 0
    for luce in ("giorno", "sera", "notte"):
        for n, t in TRATTI.items():
            for m in (0, 1):
                i = Image.fromarray((np.clip(fondale(luce, t, m), 0, 1) * 255 + .5).astype(np.uint8)); f = OUT + "%s-%s-%s" % ("medio" if m else "piccolo", n, luce)
                i.save(f + ".png"); i.save(f + ".webp", quality=82, method=6); tot += os.path.getsize(f + ".webp")
    print("30 fondali, WebP in tutto KB", tot // 1024)
