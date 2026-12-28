"""Le pose ferme di Slo con un accessorio (T-077): due scatti di slo.riv, su bianco e su nero, danno la trasparenza vera. Stesse pose, stessi fotogrammi e stessa misura
(560 x 560) di quelle di oggi in `Shared/Mondo/slo/`. Non cancella niente.
python pose_ferme.py <scena su bianco> <scena su nero> <uscita> <accessorio 0|1|2> : scrive <posa>_<luce>[_mascherina|_cappuccio].webp"""
import os, sys
sys.dont_write_bytecode = True
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
S = "/Volumes/SSD/Temp/NEAT/t077/sorgenti/ios/docs/design/"; sys.path[:0] = [S + "T-037-primo-avvio/animato", S + "T-036-concetto/rive/slo-in-piedi"]
from riprendi_b import scatta, argomenti
POSE = {"ferma": ([], [], 40), "cammina": (["cammina=true"], [], 84), "saluta": ([], [(10, "saluta=1")], 68), "esulta": ([], [(10, "esulta=1")], 40), "felice": ([], [(10, "tocco=1")], 26), "dorme": (["dorme=true"], [], 160)}
LUCI, NOMI = ("giorno", "sera", "notte"), ("", "_mascherina", "_cappuccio")


def uno(bianco, nero, out, acc, posa, l, q=90):
    p, ev, F = POSE[posa]; im = []; lav = os.path.join(out, "scatti"); os.makedirs(lav, exist_ok=True)
    for k, sc in enumerate((bianco, nero)):
        f = os.path.join(lav, "%s%d%d%d.png" % (posa, l, k, acc)); scatta(sc, f, argomenti(p + ["accessorio=%d" % acc, "luce=%d" % l], ev, F)); im.append(np.asarray(Image.open(f).convert("RGB")).astype(float))
    a = np.clip(1 - (im[0] - im[1]).mean(-1) / 255, 0, 1); c = np.where(a[..., None] > .004, im[1] / np.maximum(a[..., None], .004), 0)
    o = Image.fromarray(np.dstack([np.clip(c, 0, 255), a * 255]).round().astype(np.uint8)); f = os.path.join(out, "%s_%s%s.webp" % (posa, LUCI[l], NOMI[acc])); o.save(f, quality=q, method=6); return f


if __name__ == "__main__":
    b, n, out, acc = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(6) as ex:
        f = list(ex.map(lambda q: uno(b, n, out, int(acc), *q), [(p, l) for p in POSE for l in range(3)]))
    print(len(f), "immagini, %.0f KB" % (sum(map(os.path.getsize, f)) / 1024))
