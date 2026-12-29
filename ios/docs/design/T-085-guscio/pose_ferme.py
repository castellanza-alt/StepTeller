"""T-085, le pose ferme di Slo che dorme: guscio_<luce>[_mascherina|_cappuccio].webp, 560 x 560, come dorme_*. Sono un fotogramma dello slo.riv definitivo («guscio» 2, mezzo secondo dopo), cosi' il passaggio dal fermo all'animato non si nota.
La trasparenza viene da due catture, su bianco e su nero (slo_guscio.py <oggi> <cartella> FFFFFF | 000000).
python pose_ferme.py <Rive su bianco> <Rive su nero> <uscita>"""
import os, subprocess, sys
import cv2, numpy as np
from PIL import Image

LUCI, ACC, L, QUANDO = ("giorno", "sera", "notte"), ("", "_mascherina", "_cappuccio"), 1680, 27


def cattura(cart, luce, acc, f):
    subprocess.run(["rive", cart, "--viewport=%dx%d" % (L, L), "--fit=contain", "--data=luce=%d" % luce, "--data=accessorio=%d" % acc, "--data=guscio=2", "--advance=%d" % QUANDO, "--screenshot=" + f], check=True, capture_output=True); return cv2.imread(f, -1)[..., :3].astype(np.float32) / 255


if __name__ == "__main__":
    bianco, nero, out = [os.path.abspath(a) for a in sys.argv[1:4]]; os.makedirs(out, exist_ok=True); tmp = os.path.join(nero, "build", "posa.png"); os.makedirs(os.path.dirname(tmp), exist_ok=True)
    for i, l in enumerate(LUCI):
        for j, a in enumerate(ACC):
            b, n = cattura(bianco, i, j, tmp), cattura(nero, i, j, tmp); al = np.clip(1 - (b - n).mean(-1, keepdims=True), 0, 1); q = cv2.resize(np.concatenate([n, al], 2), (560, 560), interpolation=cv2.INTER_AREA); al = q[..., 3:]; al[al < .004] = 0
            o = np.concatenate([np.where(al > 0, q[..., :3] / np.maximum(al, 1e-3), 0)[..., ::-1], al], 2); f = os.path.join(out, "guscio_%s%s.webp" % (l, a)); Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8)).save(f, "WEBP", quality=88, method=6); print(os.path.basename(f), os.path.getsize(f))
