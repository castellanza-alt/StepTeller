"""Slo ferma su fondo trasparente (widget, avvio, storico): due scatti di slo.riv, su bianco e su nero, danno l'alfa vera.
Uso: python slo_ferme.py <scena fondo FFFFFF> <scena fondo 000000> <uscita>   ->  slo_<posa>_<luce>.png, 560 x 560, piedi a (280, 512)"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from riprendi_b import scatta, argomenti
W, B, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
POSE = {"ferma": ([], [], 40), "cammina": (["cammina=true"], [], 84), "saluta": ([], [(10, "saluta=1")], 68), "esulta": ([], [(10, "esulta=1")], 40),
        "felice": ([], [(10, "tocco=1")], 26), "dorme": (["dorme=true"], [], 160)}


def uno(q):
    posa, l = q
    p, ev, F = POSE[posa]
    im = []
    for k, sc in enumerate((W, B)):
        f = os.path.join(OUT, ".%s%d%d.png" % (posa, l, k))
        scatta(sc, f, argomenti(p + ["luce=%d" % l], ev, F))
        im.append(np.asarray(Image.open(f).convert("RGB")).astype(float))
        os.remove(f)
    a = np.clip(1 - (im[0] - im[1]).mean(-1) / 255, 0, 1)
    c = np.where(a[..., None] > 0.004, im[1] / np.maximum(a[..., None], 0.004), 0)
    o = np.dstack([np.clip(c, 0, 255), a * 255]).round().astype(np.uint8)
    Image.fromarray(o).save(os.path.join(OUT, "slo_%s_%s.png" % (posa, ("giorno", "sera", "notte")[l])), optimize=True)


list(ThreadPoolExecutor(8).map(uno, [(p, l) for p in POSE for l in range(3)]))
