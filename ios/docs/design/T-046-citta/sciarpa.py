"""La sciarpa di Slo (T-046): una fascia fra busto e testa e un capo solo, che pende sul guscio e si muove col passo.
Disegnata come forma, non come immagine: gli angoli di quattro tratti del capo sono canali per stato, come quelli delle zampe,
e nella macchina di Rive si mescolano con la stessa dissolvenza. Unita': px dell'immagine di Slo (0,1375 punti)."""
import numpy as np
import cv2
from anima import curva, ease, segue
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
    if stato == "dorme":                                 # pende piu' dritta, segue il respiro lento
        return np.array([17, 12, 8, 6.]) + 1.5 * np.sin(2 * np.pi * f / 288 - 1.0 * s) * (.4 + .6 * s) - .8 * np.sin(2 * np.pi * f / 576 - .8 * s)
    if stato in ("saluta", "tocco", "entrata"):
        q = MOSSI.setdefault(stato, None)
        if q is None:
            q = MOSSI[stato] = mosso(stato)
        return q[min(max(int(round(f)), 0), len(q) - 1)]
    c, D, _ = FC.STATI["esulta"]; y = c["figura", "y"]; v = np.gradient(y); i = min(int(f), D); g = lambda r: v[max(0, i - r)]
    return np.array([23, 17, 11, 8.]) + np.array([np.clip(g(int(3 * k)) * (3.0 + .8 * k), -12, 95) for k in range(N)])


MOSSI = {}


def mosso(stato):
    """Dove il corpo si inclina o salta, il capo gli va dietro: resta a piombo, in ritardo e un poco oltre, la punta piu' tardi.
    Una riga per fotogramma, quattro angoli."""
    import slo_sola as SS
    if stato == "entrata":                               # il primo piano dell'avvio: sale, si ferma, arretra a passi
        import entrata as EN
        p = EN.entrata(); c, N_ = p["canali"], p["N"]; f = np.arange(N_, dtype=float); a, b = EN.s(EN.E["via"]), EN.s(EN.E["arriva"])
        q = np.clip((f - a) / (b - a), 0, 1) * EN.PASSI; m = curva(f, [(a - 2, 0), (a + 6, 1, "io"), (b - 4, 1), (b + 10, 0, "io")])
        v = np.gradient(p["yp"] / p["scala"]) / EN.PT * (f < a); D = N_ - 1; quanto, onda = .16, lambda s: m * (3 + 6 * s) * np.sin(2 * np.pi * q - 1.9 * s + .6)
        fine = 1 - ease((f - b) / (EN.FERMA - b), "io5")
    else:
        c, D, _ = getattr(SS, stato)(); v = np.gradient(c.get(("figura", "y"), np.zeros(D + 1))); quanto, onda = 1.2, lambda s: 0
        f = np.arange(D + 1.0); fine = 1 - ease((f - D + 14) / 14, "io")
    rot, bx = c.get(("figura", "rot"), np.zeros(D + 1)), c.get(("busto", "x"), np.zeros(D + 1)); fermo_ = capo("fermo", 0); o = []
    for k in range(N):
        s = k / (N - 1); z = segue(-1.1 * rot - .9 * bx, 3.0 - 1.1 * s, .42) + np.clip(segue(v * quanto * (1 + .3 * s), 5.5 - 1.5 * s, .5), -11, 60) + onda(s)
        o.append(fermo_[k] + np.clip(z, -16, 60) * fine)
    return np.stack(o, 1)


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


def testa_chiusa(img, scala):
    """Per i file di Rive, dove Slo si vede anche in primo piano: la testa col bordo basso chiuso da una curva sola. Oggi li' il contorno manca (la testa continua
    nel collo) e finisce in due punte dentro la guancia: qui la pelle arriva fino alla curva, le punte spariscono, il filo gira tutto intorno.
    img: la testa (0..1, alfa vera), `scala` px di Slo per pixel. Stessa misura e stesso posto del pezzo di oggi."""
    from scipy.ndimage import gaussian_filter1d as gf, minimum_filter1d as mf
    H, W = img.shape[:2]; q = 1 / scala; al = img[..., 3]; lum = img[..., :3].max(-1); xs = np.arange(int(.06 * W), int(.97 * W))
    ys = np.array([np.where(al[:, x] > .5)[0].max() for x in xs], float); giro = []
    for x, y in zip(xs, ys):                               # la curva: l'elastico teso sotto la testa, molto addolcito, che ai lati torna sul bordo vero
        while len(giro) > 1 and (giro[-1][0] - giro[-2][0]) * (y - giro[-2][1]) - (giro[-1][1] - giro[-2][1]) * (x - giro[-2][0]) >= 0:
            giro.pop()
        giro.append((x, y))
    n = int(150 * q); h = np.interp(xs, *np.array(giro).T); c = gf(np.pad(h, n, mode="reflect", reflect_type="odd"), 44 * q)[n:-n] + 5 * q
    a, b = int(.13 * W), int(.91 * W); l = lambda u: np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1)); k = l((xs - a) / (.13 * W)) * l((b - xs) / (.13 * W))
    vero = gf(np.pad(ys, n, mode="reflect", reflect_type="odd"), 5 * q)[n:-n]; c = vero * (1 - k) + c * k
    sp = 10.6 * q; chiaro = .8 * np.median(lum[int(c.max() - 60 * q):int(c.max() - 40 * q), int(.42 * W):int(.56 * W)])
    C = np.interp(np.arange(W), xs, c); H2 = max(H, int(c.max() + 3 * q) + 2); o = np.zeros((H2, W, 4), np.float32); o[:H] = img; col = np.zeros((W, 3), np.float32); su = np.zeros(W)
    for x in range(W):                                     # la prima pelle pulita salendo dal filo
        y = min(int(C[x] - sp * .6), H); da = max(0, int(C[x] - 44 * q)); buio = np.where((lum[da:y, x] < chiaro) | (al[da:y, x] < .99))[0]
        su[x] = (da + buio.min() if len(buio) else y) - 5 * q; t = int(max(su[x] - 3 * q, 0)); col[x] = img[max(0, t - int(3 * q)):t + 1, x, :3].mean(0)
    su = gf(mf(su, int(14 * q)), 5 * q); col = gf(col, 9 * q, axis=0); Y, X = np.arange(H2)[:, None], np.arange(W)[None]; lato = np.clip((X - a) / (9 * q), 0, 1) * np.clip((b - X) / (9 * q), 0, 1)
    k = (np.clip((Y - su[None]) / (7 * q), 0, 1) * lato)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + col[None] * k; o[..., 3:] = np.maximum(o[..., 3:], (k > 0) * (Y < C[None])[..., None])
    S = 4; m = np.zeros((H2 * S, W * S), np.uint8); i = (xs >= a) & (xs <= b); p = np.stack([(xs[i] + .5) * S, (c[i] - sp / 2 + .5) * S], 1)
    cv2.polylines(m, [np.round(p * 16).astype(np.int32)], False, 255, max(1, int(round(sp * S))), cv2.LINE_AA, 4); m = cv2.resize(m, (W, H2), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    o[..., :3] = o[..., :3] * (1 - m) + np.array([8, 8, 8], np.float32) / 255 * m
    fuori = np.clip(C[None] + .5 - Y, 0, 1)[..., None]; dentro = ((X >= a) & (X <= b))[..., None]; o[..., 3:] = np.where(dentro, np.maximum(np.where(Y[..., None] < C[None, :, None] - sp, o[..., 3:], 0), np.maximum(m, (Y[..., None] < C[None, :, None] - sp / 2) * o[..., 3:])) * np.where(m > 0, 1, fuori), o[..., 3:])
    return o[:H2]
