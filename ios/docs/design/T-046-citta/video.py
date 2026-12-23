"""Il video di prova di T-046: la Home di oggi nella citta' con la neve. Slo si muove come nell'app: attesa, passo, corsa, arrivo, festa, fumetto.
python video.py prova t1 t2 ... [notte]  -> t046/giro/f-*.jpg   |   python video.py  -> t046/T-046-home-giorno.mp4   |   python video.py fermo -> t046/T-046-home-notte.png"""
import os, subprocess, sys
sys.dont_write_bytecode = True
import multiprocessing as mp
import cv2, numpy as np
import citta as C, interfaccia as I, figura_citta as FC, sciarpa as SC
import strada as M
T, W, H, U, S = C.T, C.W, C.H, C.U, C.S
FPS, DUR, CAM = 60, 10.0, 2107
N0, N1, META = 60, 2512, 10000
T0, T1 = .35, 1.50                                       # parte al passo; arrivano altri passi e corre
VP, VC, R = 34.8, 98.5, .24
P0, P1 = N0 / META * CAM, N1 / META * CAM


def _tempi():
    """Posizione della camera nel tempo, come RoadWorld.Move: rampe di 0,24 s, velocita' costante in mezzo."""
    f = 6000; t = np.arange(int(DUR * f)) / f; ramp = lambda a: np.clip((t - a) / R, 0, 1); v = VP * ramp(T0) + (VC - VP) * ramp(T1)
    fatto = np.cumsum(v) / f; tot = P1 - P0; fine = t[np.searchsorted(fatto, tot - VC * R / 2)] + R; v = v * (1 - ramp(fine - R)); x = np.cumsum(v) / f
    return t, P0 + x * tot / x[-1], fine


_t, _x, ARRIVO = _tempi()
cam = lambda t: float(np.interp(t, _t, _x))
passi = lambda t: N1 if t >= ARRIVO else int(cam(t) / CAM * META)
FESTA = 2.1; PARLA = ARRIVO + FESTA; TESTO = "<b>Un quarto è fatto!</b> Avanti così."
STATI = [(-1.2, "fermo"), (T0, "passo"), (T1, "corsa"), (ARRIVO - R, "fermo"), (ARRIVO, "esulta"), (ARRIVO + 128 / 60, "fermo")]
_r = np.random.RandomState(5); FORME = []
while len(FORME) < 220:
    FORME += [int(_r.choice([1, 2, 2, 1, 3, 0], p=[.24, .22, .16, .14, .08, .16]))] * int(_r.randint(4, 8))


def slo(t):
    """Canali e sciarpa: ogni stato entra sull'altro con la dissolvenza di Rive, 0,24 s."""
    c = k = None
    for t0, s in STATI:
        if t < t0:
            break
        a, b = FC.canali(s, t - t0), SC.capo(s, t - t0); u = 1.0 if c is None else float(np.clip((t - t0) / FC.VOLTI, 0, 1)); c = a if c is None else FC.misto(c, a, u); k = b if k is None else k * (1 - u) + b * u
    if PARLA <= t < PARLA + .6 + .035 * 32:
        c["bocca"] = FORME[int((t - PARLA) * 60) % 220]
    return FC.per_figura(c), k


riga = lambda n: next((x for f, x in ((.01, "SI PARTE"), (.15, "ANCORA ALL'INIZIO"), (.25, "QUASI A UN QUARTO"), (.40, "UN QUARTO È FATTO")) if n / META < f))
minuti = lambda n: int(np.ceil((META - n) / 100))
_g = np.random.default_rng(21); NF = 46
FIOCCHI = np.stack([_g.uniform(0, 440, NF), _g.uniform(0, 690, NF), _g.beta(1.3, 2.4, NF), _g.uniform(0, 6.28, NF), _g.uniform(.20, .34, NF)], 1)


def fiocchi(o, t, luce):
    """Pochi, lenti, dietro a Slo: sul viso sembrerebbero macchie. Scorrono con la strada quanto sono vicini."""
    col = np.array([1, 1, 1.]) if luce != "notte" else np.array([.80, .87, 1.0])
    for x, y, z, f, w in FIOCCHI:
        r = (1.3 + 2.9 * z) * U; yy = ((y + (24 + 30 * z) * t) % 690 - 20) * U; xx = ((x - (.35 + .65 * z) * cam(t) + (5 + 6 * z) * np.sin(6.283 * w * t + f)) % 440 - 22) * U; n = int(r * 1.6) + 3; X, Y = int(xx), int(yy)
        if X - n < 0 or Y - n < 0 or X + n >= W or Y + n >= H:
            continue
        gy, gx = np.mgrid[Y - n:Y + n + 1, X - n:X + n + 1]; d = np.hypot(gx - xx, gy - yy); a = np.clip((r - d) / (.32 * r) + .2, 0, 1)[..., None] * (.80 + .2 * z); t_ = o[Y - n:Y + n + 1, X - n:X + n + 1]
        om = np.clip((r * 1.45 - d) / (.6 * r), 0, 1)[..., None] * .20; t_[:] = t_ * (1 - om) + np.array([.22, .40, .66]) * om; t_[:] = t_ * (1 - a) + col * a


def sopra(o, a, x, y, op=1.0):
    h, w = a.shape[:2]; y1 = min(o.shape[0], y + h); g = o[y:y1, x:x + w]; q = a[:y1 - y, :g.shape[1]] * op; g[:] = q[..., :3] + g * (1 - q[..., 3:])


G = {}


def prepara(luce, tempi):
    """Tutto cio' che non cambia, piu' una striscia bassa per ogni stato diverso."""
    G["luce"] = luce; G["P"], G["N"] = C.piani(luce); G["fig"] = FC.SloCitta(FC.OGGI, .1375 * C.Z * U, luce, ss=2); G["ora"] = "09:41" if luce == "giorno" else "21:12"
    G["alto"] = {r: I.alto(luce, G["ora"], "22 GIORNI", r, 3, U, W) for r in sorted({riga(passi(t)) for t in tempi} | {riga(passi(max(0, t - .2))) for t in tempi})}; G["fum"] = I.fumetto(TESTO, luce, U, W)
    st = {}
    for t in tempi:
        st.setdefault(stato(t), len(st))
    G["st"] = st; G["basso"] = I.fogli(list(st), luce, U, W); y = np.arange(H) / U; G["ombra"] = (.58 * np.clip((93 - y) / 46, 0, 1))[:, None, None].astype(np.float32)


def stato(t):
    n = passi(t); v = n / META if t >= ARRIVO else cam(t) / CAM; m = t - T0; return n, round(v, 5), minuti(n), round(1.5 * abs(np.sin(m * np.pi * 2.6)), 2) if 0 < m < ARRIVO - T0 else 0.0


def fotogramma(t, treno=None):
    luce = G["luce"]; x = cam(t); o = C.scena(G["P"], G["N"], x, treno if treno is not None else (248 + 135 * (t - .8) - C.LUNGO_TRENO if t > .8 else None), luna=luce == "notte")
    o = np.concatenate([o, np.zeros((H - o.shape[0], W, 3), np.float32)]) if o.shape[0] < H else o[:H]; k = G["ombra"]; o = o * (1 - k) + np.array([.02, .071, .2], np.float32) * k
    fiocchi(o, t, luce); c, capo = slo(t); b = round(250 * U), round(250 * U); X, Y = round(112 * U) - b[0] // 2, round(C.PIEDI * U) - round(232 * U)
    f = G["fig"].rendi(c, b[0], b[1], 112 * U - X, C.PIEDI * U - Y, capo); x0 = max(0, -X); sopra(o, f[:, x0:], X + x0, Y)
    sopra(o, G["basso"][G["st"][stato(t)]], 0, round(I.BASSO0 * U)); r, r0 = riga(passi(t)), riga(passi(max(0, t - .2)))
    if r == r0:
        sopra(o, G["alto"][r], 0, 0)
    else:                                                 # la riga rossa cambia in 0,2 s
        q = next(i / 24 for i in range(25) if riga(passi(max(0, t - .2 + i / 120))) == r); u = 1 - q; a = G["alto"][r0] * (1 - u) + G["alto"][r] * u; sopra(o, a, 0, 0)
    if t > PARLA:                                         # il fumetto cresce dal suo angolo e torna indietro di un niente
        m = t - PARLA; s = 1 - .10 * np.exp(-13 * m) * np.cos(15 * m); a = G["fum"]; cx, cy = 16 * U, 85 * U; a = cv2.warpAffine(a, np.float32([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]]), (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR) if m < .5 else a; sopra(o, a, 0, round(340 * U), min(1, m / .15))
    return (np.clip(o, 0, 1) * 255 + .5).astype(np.uint8)


def _uno(i):
    cv2.setNumThreads(1); return fotogramma(i / FPS).tobytes()


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "prova":
        luce = "notte" if "notte" in a else "giorno"; tt = [float(q) for q in a[1:] if q != "notte"]; prepara(luce, tt)
        for t in tt:
            cv2.imwrite(T + "giro/f-%s-%05.2f.jpg" % (luce, t), fotogramma(t)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
    elif a and a[0] == "fermo":
        prepara("notte", [9.6]); cv2.imwrite(T + "T-046-home-notte.png", fotogramma(9.6, treno=262)[..., ::-1])
    else:
        n = int(DUR * FPS); prepara("giorno", [i / FPS for i in range(n)]); print("stati", len(G["st"]), "arrivo %.2f" % ARRIVO, flush=True)
        p = subprocess.Popen(["/opt/homebrew/bin/ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-maxrate", "19M", "-bufsize", "24M",
                              "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", T + "T-046-home-giorno.mp4"], stdin=subprocess.PIPE)
        with mp.get_context("fork").Pool(5) as pool:
            for i, b in enumerate(pool.imap(_uno, range(n), 4)):
                p.stdin.write(b)
                if i % 100 == 0:
                    print(i, flush=True)
        p.stdin.close(); p.wait(); print("codice", p.returncode, os.path.getsize(T + "T-046-home-giorno.mp4") / 1e6, "MB")
