"""La strada intera rimontata dai file dell'app (T-046): legge consegna/Strada/mondo.json e i webp e li mette come PaintedRoad e RoadLife (zoom 1,06, piedi fermi).
python intera.py fermi | prova <luce> <cam>... | video"""
import json, os, subprocess, sys
sys.dont_write_bytecode = True
import multiprocessing as mp
import cv2, numpy as np
import citta as C, figura_citta as FC, sciarpa as SC
T = C.T; D = T + "consegna/Strada/"; U, Z = 3.0, 3.18; W, H = 1179, 2050; PIEDI = 631
mappa = json.load(open(D + "mondo.json")); CIMA = PIEDI * U - mappa["feet"] * Z
VC, FPS, G = 98.5, 60, {}


def leggi(n):
    a = cv2.imread(D + n + ".webp", -1); a = a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); al = a[..., 3:].astype(np.float32) / 255
    return np.dstack([a[..., 2::-1] * al, al * 255]).round().astype(np.uint8)


def carica(luce):
    P = {}
    for p in mappa["planes"]:
        z = np.zeros((740 * 3, round(p["width"] * 3), 4), np.uint8)
        for i, t in enumerate(p["tiles"]):
            if t["h"]:
                q = leggi("%s_%s_%d" % (p["name"], luce, i)); z[t["y"] * 3:t["y"] * 3 + q.shape[0], i * 768:i * 768 + q.shape[1]] = q
        P[p["name"]] = z
    P["treno"] = leggi("treno_" + luce); P["acqua"] = [leggi("acqua_%s_%d" % (luce, k)) for k in range(12)]; P["luna"], P["bagliore"] = leggi("luna"), leggi("bagliore")
    G.update(P=P, luce=luce, fig=FC.SloCitta(FC.OGGI, .1375 * Z, luce, ss=2))


def su(o, a, x, y, op=1.0, da=None, fino=None):
    """Un'immagine a 3 px per punto, a (x, y) dello schermo in pixel, ingrandita 1,06: come un layer."""
    k = Z / 3; x0, y0 = max(0, int(np.floor(x))), max(0, int(np.floor(y))); x1, y1 = min(W, int(np.ceil(x + a.shape[1] * k))), min(H, int(np.ceil(y + a.shape[0] * k)))
    if da is not None:
        x0, x1 = max(x0, round(da)), min(x1, round(fino))
    if x1 <= x0 or y1 <= y0:
        return
    M = np.float32([[1 / k, 0, (x0 + .5 - x) / k - .5], [0, 1 / k, (y0 + .5 - y) / k - .5]]); q = cv2.warpAffine(a, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT).astype(np.float32) * (op / 255); t = o[y0:y1, x0:x1]; t[:] = q[..., :3] + t * (1 - q[..., 3:])


def schermo(cam, t=0.0, treno=None, canali=None, capo=None, slo=True, neve=True):
    P, luce = G["P"], G["luce"]; o = np.zeros((H, W, 3), np.float32)
    for p in mappa["planes"]:
        v = p["speed"]; X = 112 * U - (112 + cam * v) * Z; q = lambda x: X + x * Z
        if p["name"] == "case" and treno is not None:
            b, tr = mappa["train"]["box"], mappa["train"]; su(o, P["treno"], q(treno), CIMA + b["y"] * Z, 1, q(tr["from"]), q(tr["to"]))
        su(o, P[p["name"]], q(-mappa["before"] * v), CIMA)
        if p["name"] == "cielo" and luce == "notte":
            m = mappa["moon"]; su(o, P["luna"], 112 * U + (m["x"] - 112) * Z, CIMA + m["y"] * Z)
        if p["name"] == "case":
            b = mappa["water"]["box"]; su(o, P["acqua"][int(t * 12) % 12], q(b["x"]), CIMA + b["y"] * Z)
            for x, y in mappa["lamps"] if luce != "giorno" else ():
                su(o, P["bagliore"], q(x - 60), CIMA + (y - 60) * Z, float(np.interp(t % 2.6 / 2.6 * 6, range(7), [.25, .34, .22, .3, .17, .31, .25])))
    if neve:
        import video as V
        V.cam, V.U, V.W, V.H = lambda _: cam, U, W, H; V.fiocchi(o, t + 40, luce)
    if slo:
        c = FC.per_figura(canali or FC.canali("fermo", t)); capo = SC.capo("fermo", t) if capo is None else capo; b = round(250 * U); X, Y = round(112 * U) - b // 2, round((PIEDI - 232) * U)
        f = G["fig"].rendi(c, b, b, 112 * U - X, PIEDI * U - Y, capo); x0 = max(0, -X); f = f[:, x0:]; g = o[Y:Y + b, X + x0:X + x0 + f.shape[1]]; f = f[:g.shape[0]]; g[:] = f[..., :3] + g * (1 - f[..., 3:])
    return np.clip(o, 0, 1)


scrivi = lambda n, o: cv2.imwrite(T + n, (o[..., ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
LUOGHI = (("ponte", 1255), ("piazza", 1660), ("parco", 2107))
T0, FINE = .4, .4 + 2107 / VC + .24; DUR = FINE + 2.2


def camera(t):
    r = .24; f = lambda a: 0.0 if t <= a else ((t - a) ** 2 / (2 * r) if t < a + r else t - a - r / 2); return float(np.clip(VC * (f(T0) - f(T0 + 2107 / VC)), 0, 2107))


STATI = [(-1.2, "fermo"), (T0, "corsa"), (FINE - .24, "fermo"), (FINE, "esulta"), (FINE + 128 / 60, "fermo")]


def _uno(i):
    cv2.setNumThreads(1); t = i / FPS; c = k = None
    for t0, s in STATI:
        if t < t0:
            break
        a, b = FC.canali(s, t - t0), SC.capo(s, t - t0); u = 1.0 if c is None else float(np.clip((t - t0) / FC.VOLTI, 0, 1)); c = a if c is None else FC.misto(c, a, u); k = b if k is None else k * (1 - u) + b * u
    tr = mappa["train"]; m = (t - 1.2) / 6.5; treno = tr["from"] - 440 + m * (tr["to"] - tr["from"] + 440) if 0 < m < 1 else None; return (schermo(camera(t), t, treno, c, k) * 255 + .5).astype(np.uint8).tobytes()


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "fermi":
        r = []
        for l in ("giorno", "sera", "notte"):
            carica(l); z = [schermo(c, 1.3) for _, c in LUOGHI]; [scrivi("T-046-A-%s-%s.jpg" % (n, l), q) for (n, _), q in zip(LUOGHI, z)]; r.append(np.hstack(z)[420:]); print(l, flush=True)
        scrivi("T-046-A-tre-luci.jpg", cv2.resize(np.vstack(r), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    elif a[0] == "prova":
        carica(a[1]); scrivi("giro/p-%s.jpg" % a[1], cv2.resize(np.hstack([schermo(float(c), 1.3, 330) for c in a[2:]]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    else:
        carica("giorno"); n = int(DUR * FPS); f = T + "T-046-A-strada-giorno.mp4"
        p = subprocess.Popen(["/opt/homebrew/bin/ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-vf", "crop=1178:2050:0:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-maxrate", "16M", "-bufsize", "22M",
                              "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", f], stdin=subprocess.PIPE)
        with mp.get_context("fork").Pool(5) as pool:
            for i, b in enumerate(pool.imap(_uno, range(n), 4)):
                p.stdin.write(b)
                if i % 200 == 0:
                    print(i, n, flush=True)
        p.stdin.close(); p.wait(); print("codice", p.returncode, os.path.getsize(f) / 1e6, "MB", "%.1f s" % DUR)
