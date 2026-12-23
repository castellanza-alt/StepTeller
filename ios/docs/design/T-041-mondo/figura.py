"""Slo dai pezzi di una cartella sola (testa.py), in una delle tre luci: la figura di slo.py, con i pezzi fitti."""
import json, os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(QUI, "../T-037-primo-avvio/animato"), os.path.join(QUI, "../T-036-concetto/rive/slo-in-piedi")]
import numpy as np
import cv2
from PIL import Image
import slo as SL


class Figura(SL.Slo):
    def __init__(self, cart, scala, luce="giorno", ss=2):
        self.k, self.ss, self.img = scala * ss, ss, {}
        pz = json.load(open(os.path.join(cart, "pezzi.json")))
        vecchi = json.load(open(os.path.join(SL.SCENA, "pezzi.json")))["pezzi"]
        self.perno = {n: tuple(p["perno"]) for n, p in vecchi.items()}
        suf = "" if luce == "giorno" else "_" + luce
        elenco = [(n, os.path.join(cart, n + suf + ".webp"), p, p["scala"]) for n, p in pz.items()]
        elenco += [(n, os.path.join(SL.SCENA, vecchi[n]["file"]), vecchi[n], vecchi[n].get("scala", 1)) for n in ("buio_s", "buio_d", "ombra")]
        for n, f, p, s in elenco:
            a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255
            a[..., :3] *= a[..., 3:4]
            h, w = a.shape[:2]; q = self.k * s
            r = cv2.resize(a, (max(1, round(w * q)), max(1, round(h * q))), interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_CUBIC)
            self.img[n] = (r, p["cx"], p["cy"], w * s, h * s)
