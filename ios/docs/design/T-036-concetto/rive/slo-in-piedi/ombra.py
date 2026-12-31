"""L'ombra a terra come macchia morbida continua: un modello liscio adattato all'ombra che l'immagine mostra
attorno ai piedi, valido anche sotto la figura (dove l'immagine non dice nulla) e senza i residui del JPEG."""
import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import least_squares
from base import *
from regioni import PEZZI


def modello(p, X, Y):
    """Somma di macchie ellittiche a bordo morbido. p: per ogni macchia (forza, cx, cy, rx, ry, morbidezza, inclinazione)."""
    out = np.zeros(X.shape, np.float64)
    for A, cx, cy, rx, ry, w, t in np.asarray(p).reshape(-1, 7):
        c, s = np.cos(t), np.sin(t)
        u = ((X - cx) * c + (Y - cy) * s) / rx
        v = (-(X - cx) * s + (Y - cy) * c) / ry
        r = np.sqrt(u * u + v * v)
        out += A * 0.5 * (1 - np.tanh((r - 1) / max(abs(w), 0.05)))
    return out


def adatta(a, et, margine=14):
    """Parametri del modello e scurezza misurata (0..255) dell'ombra dove si vede."""
    fig = et != PEZZI.index("fondo")
    D = 255.0 - a.min(2)
    yy, xx = np.indices(et.shape)
    yy = yy + OY; xx = xx + OX
    vede = ~ndi.binary_dilation(fig, iterations=margine) & (yy >= 1740)
    ys, xs = np.where(vede)
    sel = np.random.default_rng(1).choice(len(ys), min(len(ys), 60000), replace=False)
    X, Y, T = xx[ys[sel], xs[sel]].astype(float), yy[ys[sel], xs[sel]].astype(float), D[ys[sel], xs[sel]]
    p0 = [70, 560, 1885, 330, 60, 0.35, 0.0,    40, 620, 1880, 150, 45, 0.4, 0.0,    25, 330, 1890, 120, 40, 0.4, 0.0]
    r = least_squares(lambda p: modello(p, X, Y) - T, p0, loss="soft_l1", f_scale=6.0, max_nfev=400)
    res = modello(r.x, X, Y) - T
    return r.x, D, vede, res


def ombra_pulita(a, et):
    """Scurezza (0..255) dell'ombra a terra su tutto il ritaglio, dal modello."""
    p, D, vede, res = adatta(a, et)
    yy, xx = np.indices(et.shape)
    m = modello(p, (xx + OX).astype(float), (yy + OY).astype(float))
    m[m < 0.8] = 0
    return m.astype(np.float32), p


if __name__ == "__main__":
    from PIL import Image
    a = carica()
    et = np.load(f"{TMP}/studio/etichette.npz")["et"]
    p, D, vede, res = adatta(a, et)
    print("parametri:"); print(np.round(p.reshape(-1, 7), 2))
    print("scarto dove l'ombra si vede: medio %.2f, quadratico %.2f, 99%% %.1f, max %.1f" % (
        np.abs(res).mean(), np.sqrt((res ** 2).mean()), np.percentile(np.abs(res), 99), np.abs(res).max()))
    m, _ = ombra_pulita(a, et)
    fig = et != PEZZI.index("fondo")
    v1 = np.clip(255 - D * 2.4, 0, 255); v1[fig] = 120
    v2 = np.clip(255 - m * 2.4, 0, 255)
    v3 = np.clip(128 + (m - D) * 6, 0, 255); v3[~vede] = 128
    y0, y1 = 1740 - OY, 2000 - OY
    f = np.vstack([v1[y0:y1], v2[y0:y1], v3[y0:y1]])
    Image.fromarray(f.astype(np.uint8)).save(f"{TMP}/studio/ombra-modello.png"); print(f.shape)
