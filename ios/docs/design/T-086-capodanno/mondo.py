"""T-086, la Home vera a strati: i piani del mondo presi dai file dell'app, messi dove li mette PaintedRoad, e sopra l'interfaccia presa da uno scatto. Serve a far scoppiare i fuochi dietro i monti.
Misure: W pixel di larghezza; tutto quello che entra ed esce e' premoltiplicato, 0..1."""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__)); STRADA = os.path.join(QUI, "../../../App/Strada/"); MAPPA = json.load(open(STRADA + "mondo.json"))
leggi = lambda f: (lambda a: np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]]))(np.asarray(Image.open(f).convert("RGBA"), np.float32) / 255)


class Mondo:
    """punti: (larghezza, altezza) dello schermo, sopra: area sicura in alto. px: larghezza in pixel del disegno."""
    def __init__(s, punti, sopra, px, luce="notte"):
        s.w, s.h = punti; s.s = px / s.w; s.W, s.H = px, int(round(s.h * s.s)); s.u = s.w / 393; s.corto = sopra < 30; s.base = s.h - 852 * s.u + (11 * s.u if s.corto else 0); s.su = sopra - 59 * s.u
        s.piedi = s.base + 631 * s.u; s.z = s.u * 1.06; s.cima = s.piedi - MAPPA["feet"] * s.z; s.luce = luce

    def piano(s, nome, camera, o=None, y1=None):
        """Il piano come sta sullo schermo con la camera in quel punto."""
        o = np.zeros((s.H, s.W, 4), np.float32) if o is None else o; p = next(q for q in MAPPA["planes"] if q["name"] == nome); z, k = s.z, s.s; gx = MAPPA["slo"] * s.u - (MAPPA["slo"] + camera * p["speed"]) * z
        for i, t in enumerate(p["tiles"]):
            if not t["h"]: continue
            w = min(256, p["width"] - i * 256); x, y, h = gx + (i * 256 - MAPPA["before"] * p["speed"]) * z, s.cima + t["y"] * z, t["h"] * z
            if x > s.w or x + w * z < 0: continue
            if nome == "cielo" and y > 0: h, y = h + y, 0
            s.metti(o, leggi(STRADA + "%s_%s_%d.webp" % (nome, s.luce, i)), x, y, w * z, h)
        return o

    def metti(s, o, a, x, y, w, h):
        k = s.s; X0, Y0, X1, Y1 = x * k, y * k, (x + w) * k, (y + h) * k; ax, ay = max(int(np.floor(X0)), 0), max(int(np.floor(Y0)), 0); bx, by = min(int(np.ceil(X1)), s.W), min(int(np.ceil(Y1)), s.H)
        if ax >= bx or ay >= by: return
        sx, sy = a.shape[1] / (X1 - X0), a.shape[0] / (Y1 - Y0); q = cv2.warpAffine(a, np.float32([[1 / sx, 0, X0 - ax + .5 / sx - .5], [0, 1 / sy, Y0 - ay + .5 / sy - .5]]), (bx - ax, by - ay), flags=cv2.INTER_AREA if sx > 1.6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); g = o[ay:by, ax:bx]; g[:] = q + g * (1 - q[..., 3:])

    def luna(s, o):
        b = MAPPA["moon"]
        if not s.corto: s.metti(o, leggi(STRADA + "luna.webp"), MAPPA["slo"] * s.u + (b["x"] - MAPPA["slo"]) * s.z, s.cima + b["y"] * s.z, b["w"] * s.z, b["h"] * s.z)
        return o

    def fuochi(s, F):
        """Dove cadono le unita' dei fuochi: dal mondo dipinto, o dall'alto dei segni se il cielo e' poco."""
        return (lambda x, y: (x * s.u * s.s, (s.su + y * s.u) * s.s, s.u * s.s)) if s.corto else (lambda x, y: (x * s.u * s.s, (s.cima + y * s.z) * s.s, s.z * s.s))
