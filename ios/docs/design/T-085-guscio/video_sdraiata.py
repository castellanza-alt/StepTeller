"""T-085, il video del terzo giro: le quattro scene nella Home vera, coi 16 disegni del guscio che andrebbero nell'app. La Home, la neve, il fumetto e la luce sono quelli di video_guscio.py.
  py video_sdraiata.py prova t1 t2 ...   fotogrammi singoli -> vista.jpg
  py video_sdraiata.py video             T-085-si-sdraia-2.mp4, 1178 x 2556, 60 fps
  py video_sdraiata.py foglio            T-085-foglio-10fps-2.jpg: scene 1 e 4, un fotogramma ogni decimo di secondo
  py video_sdraiata.py salti             dove il movimento salta: cambio fra due fotogrammi contro i vicini"""
import multiprocessing as mp, sys, os
sys.dont_write_bytecode = True; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import cv2, numpy as np
import pose as P, scene_sdraiata as S, video_guscio as V
from scene_guscio import lim, tra, morb, via, mix, mol

T, W, H, FPS, R, U, K, PX, PY = V.T, V.W, V.H, V.FPS, V.R, V.U, V.K, V.PX, V.PY
VEGLIA = .9; T1 = VEGLIA; T2 = T1 + S.DURA1; T3 = T2 + 2 * S.RESPIRO; T4 = T3 + S.DURA3; T5 = T4 + S.RESPIRO; FINE = T5 + S.DURA4 + 1.1
V.ALBA0, V.ALBA1 = T4 + .3, T4 + 2.6; V.META = (V.ALBA0 + V.ALBA1) / 2                                  # la luce passa da notte a giorno mentre lei respira
TOCCO = T3 - .10; FUM0, FUM1 = T3 + .38, T3 + 2.30


def figura(tl, t):
    if t < T1:
        S.veglia(tl, t + .6, 1 - morb(tra(t, .35, T1)))
    elif t < T2:
        S.scena1(tl, t - T1)
    elif t < T3:
        S.scena2(tl, t - T2)
    elif t < T4:
        S.scena3(tl, t - T3); q = 1 - lim((t - T3) / .14)
        if q > 0:
            S.zeta(tl, t - T2, quanto=q)
    elif t < T5:
        S.scena2(tl, t - T4, fino=.6, sospiro=False)
    else:
        S.scena4(tl, t - T5); S.zeta(tl, t - T4, fino=.6)


V.figura = figura
BOX = (-250, -60, 1300, 1370)


def fotogramma(t):
    o = V.fondo(t); V.posa(o, V.slo(t, K, BOX), round(PX + (BOX[0] - 480) * K), round(PY + (BOX[1] - 1280) * K))
    if TOCCO < t < TOCCO + .42:                                              # il dito: un cerchio chiaro, come nelle registrazioni dello schermo
        u = (t - TOCCO) / .42; r = mix(.8, 1.15, via(u)) * 21 * U; cx, cy = PX + 70 * K, PY - 410 * K; n = int(r) + 4; X, Y = int(cx), int(cy); gy, gx = np.mgrid[Y - n:Y + n + 1, X - n:X + n + 1]; d = np.hypot(gx - cx, gy - cy); m = (np.clip(r - d, 0, 1) * .42 + np.clip(2.2 - np.abs(d - r + 2.5), 0, 1) * .45)[..., None] * lim(u / .15) * (1 - tra(u, .5, 1)); g = o[Y - n:Y + n + 1, X - n:X + n + 1]; g[:] = g * (1 - m) + m
    if FUM0 < t < FUM1:
        e = t - FUM0; k = 1 - .16 * mol(e, 2.6, 13); op = lim(e / .10) * (1 - morb(tra(t, FUM1 - .20, FUM1))); f = V.G["fum"]; px, py = V.G["punta"]; X, Y = PX + 40 * K, PY - 668 * K; A = np.array([[k, 0, 60 + px - k * px], [0, k, 60 + py - k * py]]); q = cv2.warpAffine(f, A, (f.shape[1] + 120, f.shape[0] + 120), flags=cv2.INTER_LINEAR) if e < .5 else f; d = 60 if e < .5 else 0; V.posa(o, q, round(X - px - d), round(Y - py - d), op)
    return o


def _uno(i):
    cv2.setNumThreads(1); return (np.clip(fotogramma(i / FPS), 0, 1) * 255 + .5).astype(np.uint8).tobytes()


FK, FB = .30, (-190, -40, 1070, 1350)


def _riquadro(a):
    """Un fotogramma del foglio: Slo sulla strada vera, col suo tempo."""
    cv2.setNumThreads(1); t, s0 = a; l = "giorno" if V.alba(t) > .5 else "notte"; k = .511; x, y = 376.3 + (FB[0] - 480) * k, 2126.2 + (FB[1] - 1280) * k; s = FK / k; w, h = int(round((FB[2] - FB[0]) * FK)), int(round((FB[3] - FB[1]) * FK)); o = cv2.warpAffine(V.leggi("home-%s.png" % l), np.array([[s, 0, -x * s], [0, s, -y * s]]), (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    V.posa(o, V.slo(t, FK, FB), 0, 0); o = (np.clip(o, 0, 1) * 255 + .5).astype(np.uint8).copy(); cv2.putText(o, "%.1f" % (t - s0), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 5, cv2.LINE_AA); cv2.putText(o, "%.1f" % (t - s0), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2, cv2.LINE_AA); o[:2] = 20; o[:, :2] = 20; return o


def _solo(i):
    cv2.setNumThreads(1); return cv2.resize(V.slo(i / FPS, .30, BOX), None, fx=1, fy=1)


if __name__ == "__main__":
    a = sys.argv[1:]; V.prepara(); print("tempi", {k: round(v, 2) for k, v in dict(T1=T1, T2=T2, T3=T3, T4=T4, T5=T5, FINE=FINE).items()}, flush=True)
    with mp.get_context("fork").Pool(5) as pool:
        if a[0] == "prova":
            b = [np.frombuffer(x, np.uint8).reshape(H, W, 3) for x in pool.map(_uno, [round(float(x) * FPS) for x in a[1:]])]; cv2.imwrite(T + "vista.jpg", np.hstack(b)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
        elif a[0] == "foglio":
            nc = 10; righe = []
            for s0, d in ((T1, S.DURA1 + .05), (T5, S.DURA4 + .05)):
                v = pool.map(_riquadro, [(s0 + i / 10, s0) for i in range(int(d * 10) + 1)]); v += [np.full_like(v[0], 24)] * (-len(v) % nc); righe += [np.hstack(v[i:i + nc]) for i in range(0, len(v), nc)] + [np.full((26, v[0].shape[1] * nc, 3), 24, np.uint8)]
            o = np.vstack(righe[:-1]); cv2.imwrite(T + "T-085-foglio-10fps-2.jpg", o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90]); print(o.shape)
        elif a[0] == "salti":
            n = int(FINE * FPS); p = None; d = []
            for q in pool.imap(_solo, range(n), 8):
                if p is not None:
                    d.append(float(np.abs(q - p).sum() / max(q[..., 3].sum(), 1)))
                p = q
            d = np.array(d); np.save(T + "salti.npy", d); m = np.array([np.median(np.r_[d[max(0, i - 4):i], d[i + 1:i + 5]]) for i in range(len(d))]); r = d / np.maximum(m, .004); print("i colpi oltre 1,8 volte i vicini:")
            for i in np.argsort(-r)[:26]:
                if r[i] > 1.8:
                    t = (i + 1) / FPS; print("  %.2f s (scena %s + %.2f)  %.1f volte" % (t, *[(k, t - x) for k, x in ((4, T5), ("2b", T4), (3, T3), (2, T2), (1, T1), (0, 0)) if t >= x][0], r[i]))
        elif a[0] == "video":
            V.scrivi("T-085-si-sdraia-2.mp4", W, H, pool.imap(_uno, range(int(FINE * FPS)), 4), 14, "12M")
