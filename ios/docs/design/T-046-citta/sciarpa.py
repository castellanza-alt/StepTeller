"""La sciarpa di Slo (T-046): una fascia fra busto e testa e un capo solo, che pende sul guscio e si muove col passo.
Disegnata come forma, non come immagine: gli angoli di quattro tratti del capo sono canali per stato, come quelli delle zampe,
e nella macchina di Rive si mescolano con la stessa dissolvenza. Unita': px dell'immagine di Slo (0,1375 punti)."""
import numpy as np
import cv2
from anima import gobba
import figura_citta as FC

INK, ROSSO, ROSSO_S, BIANCO, BIANCO_S = [np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255 for h in ("141414", "E5231B", "B3140F", "FFFDF6", "D8D3CC")]
ATTACCO = (322.0, 706.0)                                 # dove il capo esce da sotto la testa, sulla spalla dietro
LUNGO, LARGO = 292.0, (74.0, 92.0)
CONTORNO = 8.5
N = 4
TINTE = dict(giorno=(1, 1, 1), sera=(1, .90, .82), notte=(.81, .80, .87))     # come la testa di Slo nelle stesse luci
LUCE = [np.ones(3, np.float32)]


def capo(stato, t):
    """Angoli dei quattro tratti, gradi dalla verticale, positivi verso dietro."""
    f = t * 60; s = np.arange(N) / (N - 1)
    if stato == "fermo":
        return np.array([23, 17, 11, 8.]) + 2.6 * np.sin(2 * np.pi * f / 144 - 1.1 * s) * (.4 + .6 * s)
    if stato == "passo":                                 # due oscillazioni a ciclo: una per appoggio
        return np.array([33, 30, 27, 25.]) + (5 + 9 * s) * np.sin(4 * np.pi * f / 36 - 1.9 * s + .6)
    if stato == "corsa":
        return np.array([64, 74, 80, 82.]) + (5 + 15 * s) * np.sin(4 * np.pi * f / 26 - 2.5 * s)
    c, D, _ = FC.STATI["esulta"]; y = c["figura", "y"]; v = np.gradient(y); i = min(int(f), D); g = lambda r: v[max(0, i - r)]
    return np.array([23, 17, 11, 8.]) + np.array([np.clip(g(int(3 * k)) * (3.0 + .8 * k), -12, 95) for k in range(N)])


def linea(ang, n=33):
    """Il mezzo del capo: gli angoli passano dall'uno all'altro senza spigoli."""
    s = np.linspace(0, 1, n); a = np.radians(np.interp(s, np.arange(N) / (N - 1), ang)); a = np.convolve(np.pad(a, 4, "edge"), np.ones(9) / 9, "valid"); d = LUNGO / (n - 1)
    return np.concatenate([[[0, 0]], np.cumsum(np.stack([-np.sin(a), np.cos(a)], 1)[:-1] * d, 0)]), a, s


def pieno(o, p, col, A, alfa=1.0):
    """Poligono pieno e liscio, in pixel d'uscita."""
    q = (np.c_[p, np.ones(len(p))] @ A[:2].T); m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    k = (m.astype(np.float32) / 255 * alfa)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + col * LUCE[0] * k; o[..., 3:] = o[..., 3:] * (1 - k) + k


def tratto(o, p, A, w, chiuso=False):
    k = np.hypot(A[0, 0], A[1, 0]); q = np.round((np.c_[p, np.ones(len(p))] @ A[:2].T) * 16).astype(np.int32); m = np.zeros(o.shape[:2], np.uint8)
    cv2.polylines(m, [q], chiuso, 255, max(1, round(w * k)), cv2.LINE_AA, 4); z = (m.astype(np.float32) / 255)[..., None]
    o[..., :3] = o[..., :3] * (1 - z) + INK * z; o[..., 3:] = o[..., 3:] * (1 - z) + z


def disegna_capo(o, A, ang):
    c, a, s = linea(ang); w = LARGO[0] + (LARGO[1] - LARGO[0]) * s; nrm = np.stack([np.cos(a), np.sin(a)], 1)
    L, R = c - nrm * w[:, None] / 2 + ATTACCO, c + nrm * w[:, None] / 2 + ATTACCO
    fine = c[-1] + ATTACCO; d = np.array([-np.sin(a[-1]), np.cos(a[-1])])
    # la frangia: cinque lingue corte
    fr = []; k = 5
    for i in range(k):
        for u, h in ((.04, 0), (.14, 26), (.5, 32), (.86, 26), (.96, 0)):
            fr.append(R[-1] + (L[-1] - R[-1]) * (i + u) / k + d * h)
    tutto = np.concatenate([L, L[-1:] + (R[-1:] - L[-1:]) * 0, np.array(fr)[::-1], R[::-1]])
    tratto(o, tutto, A, CONTORNO * 2, True); pieno(o, tutto, ROSSO, A)
    for u0, u1 in ((.17, .29), (.47, .59), (.77, .89)):   # le righe bianche
        i = (s >= u0 - .001) & (s <= u1 + .001); pieno(o, np.concatenate([L[i], R[i][::-1]]), BIANCO, A)
    pieno(o, np.concatenate([L, (L + (R - L) * .26)[::-1]]), INK, A, .16)      # ombra dal lato del guscio
    for u in (.2, .4, .6, .8):
        p = R[-1] + (L[-1] - R[-1]) * u; tratto(o, np.array([p, p + d * 24]), A, CONTORNO * .55)


def disegna_fascia(o, A):
    """Gira sotto il mento, sopra le spalle, e sparisce dietro la testa: la testa ne copre il bordo alto."""
    u = np.linspace(0, 1, 61); x = 288 + (806 - 288) * u; su = 638 + 76 * np.sin(np.pi * u ** .92) ** .8; h = 88 * np.sin(np.pi * (.045 + .91 * u)) ** .42
    T, B = np.stack([x, su - 46], 1), np.stack([x + 14 * (.5 - u) * np.abs(2 * u - 1) ** 3, su + h], 1)
    p = np.concatenate([T, B[::-1]]); tratto(o, p, A, CONTORNO * 2, True); pieno(o, p, ROSSO, A)
    f = lambda P, q: np.stack([np.interp(q, u, P[:, 0]), np.interp(q, u, P[:, 1])], 1); giro = lambda q: (1 - np.cos(np.pi * np.clip(q, 0, 1))) / 2 * .55 + np.clip(q, 0, 1) * .45
    for a in np.arange(.06, 1, .148):                     # righe bianche, piu' strette dove la fascia gira
        i = np.linspace(a, a + .054, 9); pieno(o, np.concatenate([f(T, giro(i + .012)), f(B, giro(i - .012))[::-1]]), BIANCO, A)
    q = np.stack([x, su + 26], 1); pieno(o, np.concatenate([T, q[::-1]]), INK, A, .20)      # ombra del mento
    tratto(o, B, A, CONTORNO)


def mento(img, cx, cy, w, h):
    """Il bordo basso della testa, dove oggi il contorno manca perche' continua nel collo: punti in px di Slo, dal pezzo stesso."""
    al = img[..., 3]; H_, W_ = al.shape; xs = np.arange(int(.20 * W_), int(.83 * W_)); ys = np.array([np.where(al[:, x] > .5)[0].max() for x in xs], float)
    ys = np.convolve(np.pad(ys, 20, "edge"), np.ones(41) / 41, "valid"); return np.stack([cx + (xs / W_ - .5) * w, cy + (ys / H_ - .5) * h - 3.0], 1)
