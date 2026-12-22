"""Pose ferme di Slo per i fermi della 2.0 (T-039): PNG trasparenti 240 x 260 punti a 3x, piedi in (120, 236).
Uso: python slo_ferma.py <cartella pezzi>   (rig di T-036, pezzi nelle tre luci di T-037)"""
import json, os, sys
import numpy as np, cv2
from PIL import Image
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "../../T-037-primo-avvio/animato"))
import slo, anima, camminata
SL = "/Volumes/SSD/Temp/NEAT/t037-animato/slo"
PT, K = 177.0 / 1244.0, 3


class SloLuce(slo.Slo):
    def __init__(self, luce):
        self.ss, self.k = 2, PT * K * 2
        pz = json.load(open(SL + "/pezzi.json"))
        self.img, self.perno = {}, {n: tuple(p["perno"]) for n, p in pz.items() if "perno" in p}
        for n, p in pz.items():
            f = "%s/%s%s.webp" % (SL, n, "" if luce == "giorno" or n == "ombra" else "_" + luce)
            a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255
            a[..., :3] *= a[..., 3:]
            z = self.k * p["scala"]
            h, w = a.shape[:2]
            r = cv2.resize(a, (round(w * z), round(h * z)), interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC)
            self.img[n] = (r, p["cx"], p["cy"], w * p["scala"], h * p["scala"])


def presa(an, i):
    return {k: float(np.asarray(v)[min(i, len(v) - 1)]) for k, v in an.c.items()}


passo = {k: float(np.atleast_1d(v)[0]) for k, v in camminata.passo(np.array([0.06])).items()}
es = anima.esulta()
alto = int(np.argmin(es.c["figura", "y"]))
sa = anima.saluto()
POSE = {
    "ferma": {},
    "cammina": {**passo, ("bocca", "forma"): 3},
    "saluta": {**presa(sa, sa.D // 2), ("bocca", "forma"): 3, ("figura", "rot"): 4},
    "esulta": {**presa(es, alto), ("occhi", "ap"): 0, ("occhi", "felice"): 1, ("bocca", "forma"): 3},
    "felice": {("occhi", "ap"): 0, ("occhi", "felice"): 1, ("bocca", "forma"): 3, ("braccio_v", "rot"): 40, ("braccio_l", "rot"): -38},
    "dorme": {("occhi", "ap"): 0, ("testa", "rot"): 3.5, ("busto", "y"): 10, ("braccio_v", "rot"): 4},
}
if __name__ == "__main__":
    out = sys.argv[1]
    for l in ("giorno", "sera", "notte"):
        S = SloLuce(l)
        for n, c in POSE.items():
            c = {k: v for k, v in c.items() if k[0] not in ("buio_s", "buio_d")}
            a = S.rendi(c, 240 * K, 260 * K, 120 * K, 236 * K)
            m = np.maximum(a[..., 3:], 1e-6)
            a[..., :3] = a[..., :3] / m
            Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save("%s/slo_%s_%s.png" % (out, n, l))
