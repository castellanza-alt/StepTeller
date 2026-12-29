"""T-085, il video: le quattro scene nella Home vera. Fuori dall'app, dalle due schermate vuote (home.sh) e da scene_guscio.py.
  py video_guscio.py prova t1 t2 ...   fotogrammi singoli -> vista.jpg
  py video_guscio.py video             T-085-home.mp4, 1178 x 2556, 60 fps
  py video_guscio.py striscia          T-085-passaggio-1-2.jpg: i 30 fotogrammi del passaggio, uno per uno
  py video_guscio.py lento             T-085-rallentato.mp4: scene 1 e 4 ingrandite, gli stessi fotogrammi a un quarto di velocita'"""
import multiprocessing as mp, os, subprocess, sys
sys.dont_write_bytecode = True; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import cv2, numpy as np
import pose as P, scene_guscio as S
from scene_guscio import lim, tra, morb, via, mix, F

T = "/Volumes/SSD/Temp/NEAT/t085/"; W, H, FPS = 1179, 2556, 60; R = W / 1320; U = W / 393
K, PX, PY = .511 * R, 376.3 * R, 2126.2 * R                                  # Slo sullo schermo, misurata su uno scatto dell'app (allinea.py)
VEGLIA = .8; T1 = VEGLIA; T2 = T1 + S.DURA1; T3 = T2 + 2 * S.RESPIRO; T4 = T3 + S.DURA3; T5 = T4 + S.RESPIRO; FINE = T5 + S.DURA4 + 1.3
ALBA0, ALBA1 = T4 + .5, T4 + 2.6; TOCCO = T3 - .10; FUM0, FUM1 = T3 + .36, T3 + 2.30
alba = lambda t: float(morb(tra(t, ALBA0, ALBA1))); META = (ALBA0 + ALBA1) / 2


def figura(tl, t):
    """Slo al tempo t del video."""
    if t < T1:
        S.piedi(tl, 0, resp=t + .6, quanto=1 - morb(tra(t, .35, T1)))
    elif t < T2:
        S.scena1(tl, t - T1)
    elif t < T3:
        S.scena2(tl, t - T2)
    elif t < T4:
        S.scena3(tl, t - T3); q = 1 - lim((t - T3) / .14)
        if q > 0:
            S.zeta(tl, t - T2, quanto=q)
    elif t < T5:
        S.scena2(tl, t - T4, fino=.6)
    else:
        S.scena4(tl, t - T5)


def slo(t, k, box):
    a = alba(t); o = None
    for l, q in (("notte", 1 - a), ("giorno", a)):
        if q > 0:
            tl = P.Tela(k, *box, l, T + "pezzi", 2); figura(tl, t); g = cv2.resize(tl.o, (tl.W // 2, tl.H // 2), interpolation=cv2.INTER_AREA) * q; o = g if o is None else o + g
    return o


# --- la Home -------------------------------------------------------------------------------------------------------------
_g = np.random.default_rng(21); NF = 46
FIOCCHI = np.stack([_g.uniform(0, 440, NF), _g.uniform(0, 690, NF), _g.beta(1.3, 2.4, NF), _g.uniform(0, 6.28, NF), _g.uniform(.20, .34, NF)], 1)


def fiocchi(o, t, a):
    col = mix(np.array([.80, .87, 1.0]), np.array([1, 1, 1.]), a)
    for x, y, z, f, w in FIOCCHI:
        r = (1.3 + 2.9 * z) * U; yy = ((y + (24 + 30 * z) * t) % 690 - 20) * U; xx = ((x + (5 + 6 * z) * np.sin(6.283 * w * t + f)) % 440 - 22) * U; n = int(r * 1.6) + 3; X, Y = int(xx), int(yy)
        if X - n < 0 or Y - n < 0 or X + n >= W or Y + n >= H:
            continue
        gy, gx = np.mgrid[Y - n:Y + n + 1, X - n:X + n + 1]; d = np.hypot(gx - xx, gy - yy); m = np.clip((r - d) / (.32 * r) + .2, 0, 1)[..., None] * (.80 + .2 * z) * tra(yy / U, 118, 140); g = o[Y - n:Y + n + 1, X - n:X + n + 1]; om = np.clip((r * 1.45 - d) / (.6 * r), 0, 1)[..., None] * .20 * tra(yy / U, 118, 140)
        g[:] = g * (1 - om) + np.array([.22, .40, .66]) * om; g[:] = g * (1 - m) + col * m


leggi = lambda f: cv2.imread(T + f)[..., ::-1].astype(np.float32) / 255
G = {}


def fumetto():
    """Il fumetto vero, ritagliato dallo scatto dell'app: carta e contorno; l'ombra si rifa'."""
    a = leggi("vera/slo-notte.png")[1110:1350, 30:820]; m = (a.min(2) > .60).astype(np.uint8); n, e, st, _ = cv2.connectedComponentsWithStats(m); i = 1 + int(np.argmax(st[1:, 4])); c, _ = cv2.findContours((e == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    piena = np.zeros(m.shape, np.uint8); cv2.fillPoly(piena, [max(c, key=cv2.contourArea)], 255); piena = cv2.dilate(piena, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    return a, piena


def prepara():
    for l in ("notte", "giorno"):
        a = leggi("home-%s.png" % l); G[l] = cv2.resize(a, (W, round(2868 * R)), interpolation=cv2.INTER_AREA)[:H]
    s = W / 660; pan = np.zeros((H, W), np.uint8); cv2.fillPoly(pan, [np.round(np.array([(-5, 1124), (30, 1100), (52, 1088), (354, 1082), (354, 1094), (470, 1088), (665, 1074), (665, 1440), (-5, 1440)]) * s).astype(np.int32)], 255); G["pan"] = (pan > 0).astype(np.float32)[..., None]
    ora = np.zeros((H, W), np.float32); z = (slice(60, 115), slice(140, 300)); ora[z] = np.maximum(G["notte"][z].min(2), G["giorno"][z].min(2)); G["ora"] = cv2.GaussianBlur(cv2.dilate((ora > .45).astype(np.float32), np.ones((3, 3))), (0, 0), .8)[..., None]
    a, m = fumetto(); q = m.astype(np.float32) / 255; q = cv2.GaussianBlur(q, (0, 0), .8); q = np.clip((q - .30) / .55, 0, 1); f = np.dstack([a * q[..., None], q]); f = cv2.resize(f, None, fx=R, fy=R, interpolation=cv2.INTER_AREA); p = 40; f = cv2.copyMakeBorder(f, p, p, p, p, cv2.BORDER_CONSTANT); al = f[..., 3]
    om = np.maximum(np.roll(al, 12, 0) * .14, cv2.GaussianBlur(np.roll(al, 22, 0), (0, 0), 13) * .22); om = om * (1 - al); G["fum"] = np.dstack([f[..., :3], al + om]).astype(np.float32); ys, xs = np.where(al > .5); G["punta"] = (float(xs[ys > ys.max() - 4].mean()), float(ys.max()))


def posa(o, a, x, y, op=1.):
    x, y = int(x), int(y); h, w = a.shape[:2]; y0, x0 = max(0, -y), max(0, -x); y1, x1 = min(h, o.shape[0] - y), min(w, o.shape[1] - x); q = a[y0:y1, x0:x1] * op; g = o[y + y0:y + y1, x + x0:x + x1]; g[:] = q[..., :3] + g * (1 - q[..., 3:])


def fondo(t):
    a = alba(t); v = float(morb(tra(t, META - .16, META + .16))); q = a + (v - a) * np.maximum(G["pan"], G["ora"]) if 0 < a < 1 else a; ui = G["notte"] * (1 - q) + G["giorno"] * q; o = ui.copy(); fiocchi(o, t, a); g = G["pan"]; y = int(1070 * W / 660); o[y:] = o[y:] * (1 - g[y:]) + ui[y:] * g[y:]; return o


BOX = (-250, -60, 1300, 1330)


def fotogramma(t):
    o = fondo(t); posa(o, slo(t, K, BOX), round(PX + (BOX[0] - 480) * K), round(PY + (BOX[1] - 1280) * K))
    if TOCCO < t < TOCCO + .42:                                              # il dito: un cerchio chiaro, come nelle registrazioni dello schermo
        u = (t - TOCCO) / .42; r = mix(.8, 1.15, via(u)) * 21 * U; cx, cy = PX + 40 * K, PY - 470 * K; n = int(r) + 4; X, Y = int(cx), int(cy); gy, gx = np.mgrid[Y - n:Y + n + 1, X - n:X + n + 1]; d = np.hypot(gx - cx, gy - cy); m = (np.clip(r - d, 0, 1) * .42 + np.clip(2.2 - np.abs(d - r + 2.5), 0, 1) * .45)[..., None] * lim(u / .15) * (1 - tra(u, .5, 1)); g = o[Y - n:Y + n + 1, X - n:X + n + 1]; g[:] = g * (1 - m) + m
    if FUM0 < t < FUM1:
        e = t - FUM0; k = 1 - .16 * S.mol(e, 2.6, 13); op = lim(e / .10) * (1 - morb(tra(t, FUM1 - .20, FUM1))); f = G["fum"]; px, py = G["punta"]; X, Y = PX - 4 * U, PY - 764 * K; A = np.array([[k, 0, 60 + px - k * px], [0, k, 60 + py - k * py]]); q = cv2.warpAffine(f, A, (f.shape[1] + 120, f.shape[0] + 120), flags=cv2.INTER_LINEAR) if e < .5 else f
        d = 60 if e < .5 else 0; posa(o, q, round(X - px - d), round(Y - py - d), op)
    return o


def _uno(i):
    cv2.setNumThreads(1); return (np.clip(fotogramma(i / FPS), 0, 1) * 255 + .5).astype(np.uint8).tobytes()


# --- ingrandito e rallentato ---------------------------------------------------------------------------------------------
LK, LB, LW = .675, (-300, -330, 1300, 1430), 1080; LH = 1188
LENTI = [(T1, T2), (T5, T5 + S.DURA4)]


def _lento(t):
    cv2.setNumThreads(1); l = "giorno" if alba(t) > .5 else "notte"; k = .511; x, y = 376.3 + (LB[0] - 480) * k, 2126.2 + (LB[1] - 1280) * k; s = LK / k; A = np.array([[s, 0, -x * s], [0, s, -y * s]]); o = cv2.warpAffine(leggi("home-%s.png" % l), A, (LW, LH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    posa(o, slo(t, LK, LB), 0, 0); o = (np.clip(o, 0, 1) * 255 + .5).astype(np.uint8).copy(); cv2.putText(o, "%.2f s" % (t - (T1 if t < T2 else T5)), (LW - 150, 50), cv2.FONT_HERSHEY_SIMPLEX, 1., (255, 255, 255), 2, cv2.LINE_AA); return o.tobytes()


# 1179 e' dispari e il 4:2:0 vuole lati pari: si perde l'ultima colonna, il file e' 1178 x 2556 come i video di prima
VF = "crop=trunc(iw/2)*2:ih:0:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"


def scrivi(nome, w, h, giro, crf, tetto, volte=1):
    p = subprocess.Popen(["/opt/homebrew/bin/ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (w, h), "-r", str(FPS), "-i", "-", "-vf", VF,
                          "-c:v", "libx264", "-preset", "slow", "-x264-params", "keyint=1500:scenecut=0" if volte == 1 else "keyint=300", "-crf", str(crf), "-maxrate", tetto, "-bufsize", "16M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", T + nome], stdin=subprocess.PIPE)
    for i, b in enumerate(giro):
        for _ in range(volte):
            p.stdin.write(b)
        if i % 200 == 0:
            print(i, flush=True)
    p.stdin.close(); p.wait(); print(nome, "codice", p.returncode, "%.1f MB" % (os.path.getsize(T + nome) / 1e6), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]; prepara(); print("tempi", dict(T1=T1, T2=T2, T3=T3, T4=T4, T5=T5, FINE=FINE), flush=True)
    with mp.get_context("fork").Pool(5) as pool:
        if a[0] == "prova":
            b = [np.frombuffer(x, np.uint8).reshape(H, W, 3) for x in pool.map(_uno, [round(float(x) * FPS) for x in a[1:]])]; cv2.imwrite(T + "vista.jpg", np.hstack(b)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
        elif a[0] == "striscia":                                             # il passaggio 1 -> 2: un riquadro per ogni fotogramma del video, nessuno saltato
            i0 = round((T1 + S.CADE) * FPS) - 1; ii = list(range(i0, i0 + 30)); n = 6; w, h, y0 = 540, 470, 124; o = np.zeros((h * (len(ii) // n), w * n, 3), np.uint8)
            for j, x in enumerate(pool.map(_lento, [i / FPS for i in ii])):
                q = np.frombuffer(x, np.uint8).reshape(LH, LW, 3)[60:].copy(); q = cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)[y0 - 30:y0 - 30 + h]; q[:, :2] = 20; q[:2] = 20; cv2.putText(q, str(j + 1), (14, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 2, cv2.LINE_AA); o[j // n * h:j // n * h + h, j % n * w:j % n * w + w] = q
            cv2.imwrite(T + "T-085-passaggio-1-2.jpg", o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
        elif a[0] == "video":
            scrivi("T-085-home.mp4", W, H, pool.imap(_uno, range(int(FINE * FPS)), 4), 14, "12M")
        else:
            tt = [x + i / FPS for x, y in LENTI for i in range(int(round((y - x) * FPS)))]; scrivi("T-085-rallentato.mp4", LW, LH, pool.imap(_lento, tt, 4), 18, "12M", volte=4)
