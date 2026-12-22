"""Coriandoli delle feste: rettangolini 9 x 14 e tondi 10 punti, quattro colori, contorno nero e un filo di lucido. PNG a 3x.
Uso: python coriandoli.py <uscita>   ->  coriandolo_{rett,tondo}_{rosso,crema,verde,giallo}.png (tela 18 x 18 punti, centrato)"""
import os, sys
import numpy as np
from PIL import Image
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
Z, S = 3, 8                                            # px per punto, sovracampionamento
n = 18 * Z * S
Y, X = (np.mgrid[0:n, 0:n] + .5) / (Z * S) - 9
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255.0
for nome, c in dict(rosso="D8262B", crema="FFF8EA", verde="A8CC6C", giallo="F2B53C").items():
    for forma in ("rett", "tondo"):
        if forma == "rett":
            r = 2.4
            qx, qy = np.abs(X) - 4.5 + r, np.abs(Y) - 7 + r
            d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
        else:
            d = np.hypot(X, Y) - 5
        t = np.clip((X + Y + 8) / 16, 0, 1)[..., None]
        col = rgb(c) * (1.06 - .22 * t)
        luce = np.exp(-(((X + 1.6) / 1.5) ** 2 + ((Y + (3.4 if forma == "rett" else 1.9)) / 1.3) ** 2))[..., None] * .5
        col = np.clip(col + (1 - col) * luce, 0, 1)
        col = np.where((d > -1.8)[..., None], rgb("141414"), col)
        a = (d < 0).astype(float)[..., None]
        m = np.dstack([col * a, a]).reshape(18 * Z, S, 18 * Z, S, 4).mean((1, 3))
        m[..., :3] /= np.maximum(m[..., 3:], 1e-6)
        Image.fromarray((m * 255 + .5).clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "coriandolo_%s_%s.png" % (forma, nome)), optimize=True)
