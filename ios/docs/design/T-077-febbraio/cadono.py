"""Le forme che scendono al posto dei fiocchi (T-077): tre stelle filanti e tre cuori, in punti dello schermo. Contorno 1,4 pt come quello di Slo
sulla Home. Ogni forma: (nome, larghezza, altezza, interno dell'SVG)."""
import numpy as np
from disegni import INK, d, filo, morbida

FILO_PT = 1.35
CARTA = dict(viola=("#8a4fe0", "#5a2ca3", "#b48cf5"), giallo=("#ffc62b", "#d98a10", "#ffe58f"), verde=("#19b3a5", "#0b746c", "#74dfd3"), rosso=("#ee3a2e", "#a81a12", "#ff8d80"))


def nastro(giri, raggio, passo, largo, asse, colore, fase=0.0, pende=.55):
    """Una stella filante arrotolata attorno a un asse: si vedono la faccia di fuori davanti e quella di dentro dietro.
    raggio(t), passo in pt per giro, asse(t) = (x, y) in piu'."""
    fuori, dentro, luce = CARTA[colore]; n = int(giri * 48); t = np.linspace(0, 1, n + 1); th = 2 * np.pi * giri * t + fase; R = raggio(t); ax = np.array([asse(k) for k in t]); x = R * np.sin(th) + ax[:, 0]; y = passo * giri * t - pende * R * np.cos(th) * .5 + ax[:, 1]; davanti = np.cos(th) > 0
    w = largo * np.clip(np.minimum(t, 1 - t) * giri * 2.2 + .45, 0, 1); su, giu = np.stack([x, y - w / 2], 1), np.stack([x, y + w / 2], 1); cambi = np.flatnonzero(np.diff(davanti.astype(int))) + 1; tratti = np.split(np.arange(n + 1), cambi); o = ["", ""]
    for i, k in enumerate(tratti):
        k = np.arange(max(0, k[0] - 1), min(n, k[-1] + 1) + 1); f = bool(davanti[k[len(k) // 2]]); p = np.vstack([su[k], giu[k][::-1]]); s = filo(p, FILO_PT * 2, chiusa=True) + '<path d="%s" fill="%s"/>' % (d2(p), fuori if f else dentro)
        if f and len(k) > 10:                              # la luce sulla curva
            m = k[3:len(k) // 2]; s += '<path d="%s" fill="%s" opacity=".9"/>' % (d2(np.vstack([su[m] + (0, w[m][0] * .16), (su[m] + (0, w[m][0] * .42))[::-1]])), luce)
        o[f] += s
    return o[0] + o[1]


d2 = lambda p: "M" + "L".join("%.2f %.2f" % tuple(q) for q in p) + "Z"
STELLE = [("stella-1", 26, 74, '<g transform="translate(13 8)">' + nastro(4.0, lambda t: 6.2 + 1.8 * np.sin(np.pi * t), 14.6, 6.0, lambda t: (2.0 * np.sin(4.2 * t), 0), "viola") + "</g>"),
          ("stella-2", 28, 66, '<g transform="translate(14 8)">' + nastro(3.2, lambda t: 8.2 - 3.4 * t, 15.6, 6.2, lambda t: (-2.4 * np.sin(3.4 * t), 0), "giallo", fase=1.2) + "</g>"),
          ("stella-3", 28, 82, '<g transform="translate(15 8)">' + nastro(4.6, lambda t: 4.0 + 4.0 * t, 14.2, 5.6, lambda t: (2.6 * np.sin(5.0 * t + .6) - 1, 0), "verde", fase=.5) + "</g>")]


def cuore(cx, cy, r, gira, col, scuro, luce, sghembo=0.0):
    t = np.linspace(0, 2 * np.pi, 120, endpoint=False); x = 16 * np.sin(t) ** 3; y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)); x = x * (1 + sghembo * np.sign(x)) * 1.04; y = y + 2.5; p = np.stack([x, y], 1) / 17 * r
    a = np.radians(gira); M = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]); q = p @ M + (cx, cy); i = "h%d" % (abs(hash((cx, cy, r))) % 9999); e = (np.array([[-.50, -.44]]) * r) @ M + (cx, cy)
    return filo(q, FILO_PT * 2, chiusa=True) + '<clipPath id="%s"><path d="%s"/></clipPath><path d="%s" fill="%s"/>' % (i, d2(q), d2(q), scuro) + '<g clip-path="url(#%s)"><path d="%s" fill="%s"/></g>' % (i, d2(q + (-.10 * r, -.16 * r)), col) + '<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" transform="rotate(%.0f %.2f %.2f)"/>' % (e[0, 0], e[0, 1], r * .24, r * .15, luce, gira - 38, e[0, 0], e[0, 1])


ROSSO, ROSA = ("#ee2f2a", "#b3160f", "#ffb3a8"), ("#ff8199", "#e0506e", "#ffdbe1")
CUORI = [("cuore-1", 20, 20, cuore(10, 9.6, 7.2, 10, *ROSSO)), ("cuore-2", 19, 19, cuore(9.5, 9.2, 6.6, -14, *ROSA, sghembo=.05)), ("cuore-3", 26, 23, cuore(9.6, 9.2, 6.3, 12, *ROSA) + cuore(17.2, 14.6, 4.6, -16, *ROSSO))]
