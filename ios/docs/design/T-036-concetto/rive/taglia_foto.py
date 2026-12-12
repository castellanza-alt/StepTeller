#!/usr/bin/env python3
"""Prova «pezzi come immagini»: dal riferimento di William ritaglia la testa e prepara il corpo senza testa.

  python3 taglia_foto.py   (servono pillow, numpy, scipy)  ->  slo-foto/testa.webp, slo-foto/corpo.jpg, slo-foto/testa-pos.txt
"""
import os
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as ndi

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, "slo-foto") + "/"
im = Image.open(os.path.join(QUI, "..", "..", "riferimenti", "slo-tartaruga-william.jpg")).convert("RGB")
a = np.asarray(im).astype(int)
lum = a.mean(axis=2)
rosso = (a[:, :, 0] > 200) & (a[:, :, 1] < 140)                 # le guance
c = ndi.binary_erosion((lum > 180) | rosso, iterations=3)       # il chiaro della testa, staccato dal collo
lab, n = ndi.label(c)
m = lab == lab[450, 720]
m = ndi.binary_fill_holes(ndi.binary_dilation(m, iterations=3))
m = ndi.binary_fill_holes(ndi.binary_closing(m, structure=np.ones((3, 3)), iterations=55))   # l'occhio destro tocca il bordo
testa = ndi.binary_dilation(m, iterations=8)                    # dentro anche il contorno nero
buco = ndi.binary_dilation(m, iterations=16)
bb = np.argwhere(testa)
(y0, x0), (y1, x1) = bb.min(0) - 4, bb.max(0) + 5
alfa = Image.fromarray((testa * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
t = im.copy(); t.putalpha(alfa); t = t.crop((x0, y0, x1, y1))
t.save(OUT + "testa.webp", quality=88, method=6)
# corpo: sotto la testa si riempie con il colore piu' vicino, cosi' quando la testa si alza non resta il vecchio contorno
idx = ndi.distance_transform_edt(buco, return_distances=False, return_indices=True)
bi = Image.fromarray(np.asarray(im)[idx[0], idx[1]].astype("uint8"))
mk = Image.fromarray((buco * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2))
bi = Image.composite(bi.filter(ImageFilter.GaussianBlur(6)), bi, mk)
bi.save(OUT + "corpo.jpg", quality=86)
open(OUT + "testa-pos.txt", "w").write(f"{x0} {y0} {x1} {y1}\n")
print("testa", x0, y0, x1, y1, {f: os.path.getsize(OUT + f) for f in sorted(os.listdir(OUT))})
if os.environ.get("SLO_CONTROLLO"):
    chk = Image.new("RGB", (2400, 1200), (120, 160, 200)); chk.paste(bi, (0, 0)); chk.paste(t, (1200 + x0, y0), t)
    chk.resize((1200, 600)).save(os.environ["SLO_CONTROLLO"])
