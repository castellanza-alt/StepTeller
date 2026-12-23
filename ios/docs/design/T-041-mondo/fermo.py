"""Il fermo della Home (M1) e la tavola delle due teste."""
import sys
sys.dont_write_bytecode = True
import numpy as np
import cv2
from PIL import Image
from figura import Figura
from camminata import passo
import comandi as ui
D = "/Volumes/SSD/Temp/NEAT/t041/"


def sopra(b, a, x=0, y=0):
    h, w = a.shape[:2]
    b[y:y + h, x:x + w] = a[..., :3] + b[y:y + h, x:x + w] * (1 - a[..., 3:4])


def carica(f):
    a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    return a


def striscia():
    s = np.asarray(Image.open(D + "rif/striscia-dal-video.png").convert("RGB")).astype(np.float32) / 255
    s[:168] = s[168:336][::-1]                            # via la barra del video: il cielo e i rami si specchiano sotto quella nuova
    return s


def velo(b, W, H):
    y = np.arange(H)[:, None, None] / H * 852
    su = np.clip(1 - y / 130, 0, 1) ** 1.3 * .55
    giu = np.clip((y - 628) / 92, 0, 1); giu = giu * giu * (3 - 2 * giu)
    n = np.array([12, 19, 32], np.float32) / 255
    b[:] = b * (1 - su) + np.array([6, 24, 62], np.float32) / 255 * su
    b[:] = b * (1 - giu) + n * giu


def fermo(out, x0=1985, testa="nuova", W=1179, frase="Eccoci al <b>ponte</b>. Più di metà strada!", **k):
    H = round(W * 852 / 393); s = striscia(); u = 720 / 393
    x0 = max(0, x0)
    b = cv2.resize(s[:1560, x0:x0 + 720], (W, H), interpolation=cv2.INTER_LANCZOS4).clip(0, 1)
    velo(b, W, H)
    p = W / 393
    F = Figura(D + "slo/" + testa, .1375 * p, ss=2)
    f = F.rendi({("bocca", "forma"): 2.0, ("testa", "rot"): -1.5, ("occhio_s", "x"): 5, ("occhio_d", "x"): 4}, W, H, round(112 * p), round(601 * p))
    sopra(b, f)
    ui.png(ui.html(**k) + ui.fumetto(frase), D + "giro/ui.png", p)
    sopra(b, carica(D + "giro/ui.png")[:H, :W])
    Image.fromarray((b.clip(0, 1) * 255 + .5).astype(np.uint8)).save(out)


def tavola(out):
    p = 1.0; L, A = 590, 690
    o = np.zeros((2 * A + 20, 4 * L, 3), np.float32); o[:] = np.array([255, 243, 223]) / 255
    c = {k: float(np.atleast_1d(x)[5]) for k, x in passo(np.arange(120) / 60).items()}
    for r, v in enumerate(("oggi", "nuova")):
        F = Figura(D + "slo/" + v, .5)
        for i, q in enumerate(({}, c, {("bocca", "forma"): 2.0, ("testa", "rot"): -2.0}, {("occhi", "ap"): 0.0})):
            sopra(o, F.rendi(q, L, A - 45, L // 2, A - 75), i * L, r * A + 45)
    h = ""
    for r, t in enumerate(("Oggi", "Testa nuova")):
        h += '<div class="p" style="left:24px;top:%dpx;font:900 34px R;color:#141414">%s</div>' % (r * A + 8, t)
    ui.png(h, D + "giro/ui.png", 1, 4 * L, 2 * A + 20)
    sopra(o, carica(D + "giro/ui.png")[:o.shape[0], :o.shape[1]])
    Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8)).save(out)


if __name__ == "__main__":
    fermo(D + "M1-home.png", passi="5.330", avanti=.533, manca="54 min alla bandierina")
    tavola(D + "M1-testa.png")
