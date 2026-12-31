"""Monta il video del primo avvio animato (T-037, secondo giro): mondo di Blender a strati, Slo, interfaccia.

Uso: python film.py <strati> <volto> <ui> <uscita.mp4> [--fermi 1.0,9.5,...] [--da F --a F]
Ogni fotogramma e' composto qui (premoltiplicato, in virgola mobile) e passato a ffmpeg: 60 fotogrammi distinti al
secondo, 786 x 1704 (iPhone a 2x), H.264.
"""
import json, os, subprocess, sys
import numpy as np
import cv2
from PIL import Image
import regia as R
import slo as SL

PX = 2
W, H = 393 * PX, 852 * PX
ARGS = sys.argv[1:]
STRATI, VOLTO, UI, OUT = ARGS[:4]
FERMI = []
if "--fermi" in ARGS:
    FERMI = [float(x) for x in ARGS[ARGS.index("--fermi") + 1].split(",")]


def carica(p):
    a = np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a


def sopra(dst, src, x, y, op=1.0):
    """Mette src (premoltiplicato) su dst con l'angolo in (x, y) pixel interi (ritaglia ai bordi)."""
    h, w = src.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    if op < 1:
        s = s * op
    d = dst[y0:y1, x0:x1]
    d *= 1 - s[..., 3:4]
    d += s


def sopra_f(dst, src, x, y, op=1.0):
    """Come `sopra` ma con posizione frazionaria (sposta di frazioni di pixel: niente scatti negli scorrimenti lenti)."""
    xi, yi = int(np.floor(x)), int(np.floor(y))
    fx, fy = x - xi, y - yi
    if abs(fx) > 1e-3 or abs(fy) > 1e-3:
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        src = cv2.warpAffine(src, M, (src.shape[1] + 1, src.shape[0] + 1), flags=cv2.INTER_LINEAR)
    sopra(dst, src, xi, yi, op)


def ritaglia(a):
    """Riquadro dove lo strato non e' vuoto (per lavorare solo li')."""
    ys, xs = np.where(a[..., 3] > 0.002)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return a[y0:y1, x0:x1].copy(), x0, y0


class Mondo:
    def __init__(self, cart):
        j = json.load(open(os.path.join(cart, "strati.json")))
        self.S = j["strati"]
        self.img = {}
        for n, s in self.S.items():
            a, x0, y0 = ritaglia(carica(os.path.join(cart, s["file"])))
            self.img[n] = (a, s["x"] * PX + x0, s["y"] * PX + y0, s["f"])
        # cielo: crema caldo, piu' chiaro in alto a sinistra (da dove viene la luce)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        top, bot = np.array([1.0, 0.985, 0.95]), np.array([0.995, 0.93, 0.85])
        k = np.clip(yy / (H * 0.62), 0, 1)[..., None] ** 0.9
        cielo = top + (bot - top) * k
        alone = np.exp(-(((xx - W * 0.1) / (W * 0.7)) ** 2 + ((yy - H * 0.05) / (H * 0.35)) ** 2))[..., None]
        cielo = cielo + (np.array([1.0, 1.0, 0.99]) - cielo) * 0.6 * alone
        self.cielo = np.concatenate([cielo, np.ones((H, W, 1))], 2).astype(np.float32)

    def fiori(self, dst, n, x, y, ang):
        a, ax, ay, f = self.img[n]
        h, w = a.shape[:2]
        # dondola attorno alla base (in basso al centro), come l'erba al vento
        M = cv2.getRotationMatrix2D((w / 2, h - 2), ang, 1.0)
        pad = 20
        M[:, 2] += pad
        r = cv2.warpAffine(a, M, (w + 2 * pad, h + 2 * pad), flags=cv2.INTER_LINEAR)
        sopra_f(dst, r, x - pad, y - pad)

    def bandiera(self, dst, n, x, y, t, amp, lung, vel):
        """La stoffa ondeggia: onda che parte dall'asta (lato sinistro) e cresce verso la punta, con l'ombra
        nelle pieghe."""
        a, ax, ay, f = self.img[n]
        h, w = a.shape[:2]
        pad = int(amp * 2 + 6)
        src = cv2.copyMakeBorder(a, pad, pad, 0, pad, cv2.BORDER_CONSTANT, value=0)
        hh, ww = src.shape[:2]
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        u = np.clip(xx / max(w, 1), 0, 1.2)
        fase = 2 * np.pi * (xx / lung) - vel * t
        dy = amp * u ** 1.2 * np.sin(fase)
        dx = -amp * 0.25 * u * (1 - np.cos(fase))                  # la punta si accorcia quando si piega
        mx, my = xx - dx, yy - dy
        r = cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        piega = 1 - 0.13 * u * np.cos(fase)
        r[..., :3] *= piega[..., None]
        sopra_f(dst, r, x, y - pad)

    def disegna(self, dst, t, scroll, dy):
        dst[:] = self.cielo
        # nuvole: vanno piano verso destra, piu' piano le piu' lontane
        for n, (x0, y0, v) in {"nuvola_1": (60, 350, 11.0), "nuvola_2": (300, 268, 15.0), "nuvola_3": (215, 392, 8.0)}.items():
            a, ax, ay, f = self.img[n]
            span = 393 + 160
            x = ((x0 + v * t - 0.06 * scroll + 80) % span) - 80
            sopra_f(dst, a, (x * PX) - a.shape[1] / 2, (y0 + 0.2 * dy) * PX - a.shape[0] / 2)
        for n, fy in (("colline_lontane", 0.45), ("colline_vicine", 0.7), ("primo_piano", 1.0)):
            a, ax, ay, f = self.img[n]
            sopra_f(dst, a, ax - scroll * f * PX, ay + dy * fy * PX)
        for i, n in enumerate(("fiori_1", "fiori_2", "fiori_3", "fiori_4")):
            a, ax, ay, f = self.img[n]
            ang = 2.2 * np.sin(1.7 * t + i * 1.9) + 0.8 * np.sin(3.1 * t + i)
            self.fiori(dst, n, ax - scroll * PX, ay + dy * PX, ang)
        a, ax, ay, f = self.img["bandiera"]
        self.bandiera(dst, "bandiera", ax - scroll * PX, ay + dy * PX, t, 5.0, 70.0, 5.2)
        a, ax, ay, f = self.img["bandierina"]
        self.bandiera(dst, "bandierina", ax - scroll * PX, ay + dy * PX, t + 0.7, 2.6, 34.0, 6.3)


class Interfaccia:
    def __init__(self, cart):
        self.j = json.load(open(os.path.join(cart, "ui.json")))
        self.img = {}
        for n in self.j["strati"]:
            a, x0, y0 = ritaglia(carica(os.path.join(cart, n + ".png")))
            self.img[n] = (a, x0, y0)

    def metti(self, dst, n, op=1.0, scala=1.0, dx=0.0, dy=0.0, centro=None):
        if op <= 0.003:
            return
        a, x0, y0 = self.img[n]
        h, w = a.shape[:2]
        if abs(scala - 1) < 1e-3:
            sopra_f(dst, a, x0 + dx * PX, y0 + dy * PX, op)
            return
        cx, cy = centro if centro else (x0 + w / 2, y0 + h / 2)
        cx, cy = cx - x0, cy - y0
        pad = int(max(w, h) * max(0, scala - 1) / 2 + 4)
        M = np.float32([[scala, 0, (1 - scala) * cx + pad], [0, scala, (1 - scala) * cy + pad]])
        r = cv2.warpAffine(a, M, (w + 2 * pad, h + 2 * pad), flags=cv2.INTER_LINEAR)
        sopra_f(dst, r, x0 - pad + dx * PX, y0 - pad + dy * PX, op)

    def c(self, n):
        x, y = self.j["centri"][n]
        return x * PX, y * PX


def pop(t, t0, d=0.28):
    """Comparsa a fumetto: da 0,9 a 1 con un piccolo rimbalzo, e opacita' piena gia' a meta'."""
    u = np.clip((t - t0) / d, 0, 1)
    sc = 0.9 + 0.1 * R.ease(u, "back")
    return float(np.clip(u * 2.2, 0, 1)), float(sc)


def via(t, t0, d=0.16):
    u = np.clip((t - t0) / d, 0, 1)
    return float(1 - R.ease(u, "io")), float(1 - 0.05 * R.ease(u, "in"))


def premi(t, t0):
    """Bottone premuto: scende a 0,93 in 70 ms e torna con un rimbalzo."""
    return float(1 - 0.07 * R.gobba(t, t0 + 0.07, 0.1, "sin") * (t > t0 - 0.03))


def fotogramma(F, M, U, slo, rg, f, buf):
    t = f / R.FPS
    Tm = R.T
    kb = rg["kb"][f]
    kbe = float(R.ease(kb, "io"))
    dy = -R.KB_SU * kbe
    M.disegna(buf, t, rg["scroll"][f], dy)
    # il riquadro delle scelte sta dietro a Slo (quando salta gli passa davanti)
    s2, s3 = Tm["s2"], Tm["s3"]
    if s2 + 0.15 <= t < s3 + 0.2:
        op, sc = pop(t, s2 + 0.15, 0.3) if t < s3 else via(t, s3)
        U.metti(buf, "scelte", op, sc, centro=U.c("scelte"))
        if t >= Tm["scelta"]:
            u = np.clip((t - Tm["scelta"]) / 0.22, 0, 1)
            pk = 0.3 + 0.7 * float(R.ease(u, "back"))
            U.metti(buf, "pallino", op * min(1, u * 3), pk * sc, centro=U.c("pallino"))
    # Slo
    c = {k: float(v[f]) for k, v in rg["canali"].items()}
    xs = rg["xs"][f]
    bw, bh = 560, 680
    ox, oy = xs * PX, (R.Y_PIEDI + dy) * PX
    bx, by = int(ox - bw / 2), int(oy - bh + 80)
    img = slo.rendi(c, bw, bh, ox - bx, oy - by)
    sopra(buf, img, bx, by)
    # --- interfaccia
    U.metti(buf, "cornice")
    s2, s3 = Tm["s2"], Tm["s3"]
    # passi in alto: cambiano con la schermata
    if t < s2:
        U.metti(buf, "passi1")
    elif t < s3:
        k = np.clip((t - s2) / 0.25, 0, 1)
        U.metti(buf, "passi1", 1 - k); U.metti(buf, "passi2", k)
    else:
        k = np.clip((t - s3) / 0.25, 0, 1)
        U.metti(buf, "passi2", 1 - k); U.metti(buf, "passi3", k)
    cb = (U.c("bolla")[0], 214 * PX)                    # le bolle crescono dalla punta (in basso a sinistra)
    for n, t0, t1 in (("bolla1", 0.05, s2), ("bolla2", s2 + 0.05, s3), ("bolla3", s3 + 0.05, 99)):
        if t0 <= t < t1:
            op, sc = pop(t, t0)
            U.metti(buf, n, op, sc, centro=(150 * PX, 230 * PX))
        elif t1 <= t < t1 + 0.16:
            op, sc = via(t, t1)
            U.metti(buf, n, op, sc, centro=(150 * PX, 230 * PX))
    # schermata 1: campo, lettere, cursore, tastiera, bottone tondo
    if t < s2 + 0.2:
        op, sc = pop(t, 0.3) if t < s2 else via(t, s2)
        lettere = sum(t >= x for x in Tm["lettere"])
        fuoco = t >= Tm["tocca_campo"]
        cur = fuoco and (lettere < 5 or ((t - Tm["lettere"][-1]) % 1.0) < 0.55) and t < Tm["invio"]
        if fuoco and lettere < 5 and t - (Tm["lettere"][lettere - 1] if lettere else Tm["tocca_campo"]) > 0.6:
            cur = ((t * 1.0) % 1.0) < 0.55
        nome = "campo_%d%s" % (lettere, "_cur" if cur else "")
        sc2 = sc * (1 - 0.03 * float(R.gobba(t, Tm["tocca_campo"] + 0.06, 0.12)))
        U.metti(buf, nome, op, sc2)
        if lettere == 5:
            opv, scv = pop(t, Tm["lettere"][-1] + 0.05, 0.3)
            U.metti(buf, "vai", min(op, opv), scv * premi(t, Tm["invio"]) * sc, centro=U.c("vai"))
    if kb > 0.001:
        U.metti(buf, "tastiera", 1.0, 1.0, dy=(1 - kbe) * R.KB_H + (1 - kbe) * 4)
    # bottone in basso
    if s2 + 0.2 <= t:
        if t < s3:
            op, sc = pop(t, s2 + 0.2, 0.3)
            U.metti(buf, "btn_avanti", op, sc * premi(t, Tm["avanti"]), centro=U.c("btn_avanti"))
        else:
            k = float(np.clip((t - s3) / 0.2, 0, 1))
            U.metti(buf, "btn_avanti", 1 - k, centro=U.c("btn_avanti"))
            U.metti(buf, "btn_capito", k, premi(t, Tm["capito"]), centro=U.c("btn_capito"))
    # schermata 3: note scritte a mano, che si scrivono da sinistra a destra; frecce che si disegnano
    if t >= Tm["note"][0]:
        for n, t0, d, verso in (("nota1", Tm["note"][0], 0.55, "x"), ("freccia1", Tm["note"][0] + 0.45, 0.35, "y"),
                                ("nota2", Tm["note"][1], 0.6, "x"), ("freccia2", Tm["note"][1] + 0.5, 0.3, "-y")):
            u = float(np.clip((t - t0) / d, 0, 1))
            if u <= 0:
                continue
            a, x0, y0 = U.img[n]
            h, w = a.shape[:2]
            if verso == "x":
                cut = u * (w + 30)
                m = np.clip((cut - np.arange(w)) / 30.0, 0, 1)[None, :, None]
            elif verso == "y":
                cut = u * (h + 20)
                m = np.clip((cut - np.arange(h)) / 20.0, 0, 1)[:, None, None]
            else:
                cut = u * (h + 20)
                m = np.clip((cut - np.arange(h)[::-1]) / 20.0, 0, 1)[:, None, None]
            sopra(buf, a * m, x0, y0)
    return buf


def main():
    rg = R.regia()
    N = rg["N"]
    M = Mondo(STRATI)
    U = Interfaccia(UI)
    slo = SL.Slo(VOLTO, R.SCALA, ss=2)
    buf = np.zeros((H, W, 4), np.float32)
    da = int(ARGS[ARGS.index("--da") + 1]) if "--da" in ARGS else 0
    a = int(ARGS[ARGS.index("--a") + 1]) if "--a" in ARGS else N
    fermi = {int(round(x * R.FPS)) for x in FERMI}
    proc = None
    if not OUT.endswith("/"):
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", "%dx%d" % (W, H), "-r", "60", "-i", "-", "-c:v", "libx264", "-preset", "slow",
                                 "-crf", "16", "-g", "600", "-tune", "animation", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                                 "-r", "60", OUT], stdin=subprocess.PIPE)
    cart_fermi = os.path.join(os.path.dirname(OUT.rstrip("/")) if proc else OUT, "fermi")
    os.makedirs(cart_fermi, exist_ok=True)
    for f in range(da, a):
        fotogramma(None, M, U, slo, rg, f, buf)
        rgb = (np.clip(buf[..., :3], 0, 1) * 255 + 0.5).astype(np.uint8)
        if proc:
            proc.stdin.write(rgb.tobytes())
        if f in fermi or not proc:
            Image.fromarray(rgb).save(os.path.join(cart_fermi, "f%05d.png" % f))
        if f % 120 == 0:
            print("fotogramma", f, "di", N, flush=True)
    if proc:
        proc.stdin.close()
        proc.wait()


if __name__ == "__main__":
    main()
