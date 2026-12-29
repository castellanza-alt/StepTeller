"""Quanti disegni del guscio servono perche' il giro non scatti. Fra un disegno e l'altro il pezzo gira e scivola rigido (in Rive e' gratis); quel che resta e' il salto quando si passa al disegno dopo.
Si misura sui punti che si vedono: incroci delle scaglie, tacche del bordo, contorno. Il metro e' quanto si sposta il guscio in un fotogramma: sotto, il salto non si distingue dal movimento."""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
import guscio_solido as S

K = .4564                                                 # px di schermo (1179) per px di Slo
AZ = np.radians(np.arange(6, 360, 24))


def punti(piega):
    """Posizione sullo schermo (px di Slo, y in basso) e se si vedono."""
    A = S.assi(piega); w = float(np.clip(piega / S.FINE, 0, 1)); rt = S.tubo(piega); v = [S.versore(S.V0[k] * (1 - w) + S.V[k] * w) for k in S.V]; n = [p / S.Q3 ** 2 for p in v]
    for g in AZ:
        for a in (-.9, 0., .9):
            v.append(np.array([(300 - rt + rt * np.cos(a)) * np.cos(g), (300 - rt + rt * np.cos(a)) * np.sin(g), rt * np.sin(a)])); n.append(np.array([np.cos(a) * np.cos(g), np.cos(a) * np.sin(g), np.sin(a)]))
    v, n = np.array(v) @ A, np.array(n) @ A; return np.stack([v[:, 0], -v[:, 1]], 1), n[:, 2] / np.linalg.norm(n, axis=1) > .12


def _pesi(piega):
    """Quanto conta ogni punto: quelli girati verso chi guarda e fuori dalla testa. Pesi morbidi, cosi' la posa non salta quando un punto si nasconde."""
    A = S.assi(piega); w = float(np.clip(piega / S.FINE, 0, 1)); rt = S.tubo(piega); n = [S.versore(S.V0[k] * (1 - w) + S.V[k] * w) / S.Q3 ** 2 for k in S.V] + [np.array([np.cos(a) * np.cos(g), np.cos(a) * np.sin(g), np.sin(a)]) for g in AZ for a in (-.9, 0., .9)]
    n = np.array(n) @ A; f = n[:, 2] / np.linalg.norm(n, axis=1); x = punti(piega)[0][:, 0]; return S.G.liscio(.02, .45, f) * (1 - .85 * S.G.liscio(20, 160, x))


FI = np.radians(np.arange(0, 360, 10)); PF = np.where((np.degrees(FI) > 60) & (np.degrees(FI) < 300), 1., .25)      # il contorno: conta di piu' a sinistra e sotto, a destra c'e' la testa


def contorno(piega):
    """Per ogni direzione sullo schermo il punto piu' in fuori del guscio (cupola o bordo) e quanto sporge."""
    A = S.assi(piega); rt = S.tubo(piega); o = []
    for f in FI:
        u = np.cos(f) * A[:, 0] - np.sin(f) * A[:, 1]; d = S.Q3 ** 2 * u / np.linalg.norm(S.Q3 * u); q = np.array([u[0], u[1], 0]) / (np.hypot(u[0], u[1]) + 1e-9); t = q * (300 - rt) + rt * u; p = d if d[2] > 0 and d @ u > t @ u else t; o.append((p @ A[:, 0], -(p @ A[:, 1]), p @ u))
    return np.array(o)


_p = {}


def _fine(i, f):
    """La mappa che meglio porta il disegno i sull'angolo f: tiene insieme il contorno e gli incroci delle scaglie."""
    a, b = punti(i)[0], punti(f)[0]; w = np.sqrt(_pesi(i) * _pesi(f)) + 1e-4; w = w / np.sqrt((w ** 2).sum()); c, h = contorno(i), contorno(f)[:, 2]; v = 1.6 * PF / np.sqrt((PF ** 2).sum()); O = np.zeros(len(a)); U = np.ones(len(a)); cx, cy = np.cos(FI), np.sin(FI)
    X = np.vstack([np.c_[a[:, 0], a[:, 1], U, O, O, O] * w[:, None], np.c_[O, O, O, a[:, 0], a[:, 1], U] * w[:, None], np.c_[cx * c[:, 0], cx * c[:, 1], cx, cy * c[:, 0], cy * c[:, 1], cy] * v[:, None]]); m = np.linalg.lstsq(X, np.r_[b[:, 0] * w, b[:, 1] * w, h * v], rcond=None)[0].reshape(2, 3); return m, (a * (w ** 2)[:, None]).sum(0)


def _polare(m):
    t = np.arctan2(m[1, 0] - m[0, 1], m[0, 0] + m[1, 1]); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); return t, R, R.T @ m[:, :2]


def asse(i):
    """La direzione, fissa per ogni disegno, lungo cui si accorcia o si allunga quando gira."""
    k = ("asse", round(float(i), 3))
    if k not in _p:
        d = _polare(_fine(i, i + 4)[0])[2] - _polare(_fine(i, i - 4)[0])[2]; _p[k] = .5 * np.arctan2(d[0, 1] + d[1, 0], d[0, 0] - d[1, 1])
    return _p[k]


def posa(i, f):
    """Dove porta il disegno i quando il guscio e' inclinato f: spostamento, giro e due scale vicine a 1 lungo un asse fisso. Proprio cio' che fa un nodo di Rive con dentro l'immagine girata."""
    k = (round(float(i), 3), round(float(f), 3))
    if k not in _p:
        m, c = _fine(i, f); t, R, S_ = _polare(m); b = asse(i); E = np.array([[np.cos(b), -np.sin(b)], [np.sin(b), np.cos(b)]]); L = R @ E @ np.diag(np.diag(E.T @ S_ @ E)) @ E.T; _p[k] = np.c_[L, m[:, :2] @ c + m[:, 2] - L @ c]
    return _p[k]


# --- la prova a fotogrammi: il guscio da solo, grande come sulla Home, lungo il movimento vero (circa 2,4 s), con n disegni; il confronto e' con un disegno diverso per ogni fotogramma
def corsa(t):
    """Angolo e centro (px di Slo) al secondo t: carica, giu', posa."""
    u = np.clip(t / 2.3, 0, 1); q = float(np.interp(u, (0, .22, .30, .66, 1), (3.5, 7, 9, 50, S.FINE))); return q, 364 - 20 * u, 860 + 272 * u ** 1.4


def prova(n, modo, base, k=K, lato=360):
    import cv2
    ang = np.linspace(7, S.FINE, n); o = []
    for i in range(int(2.4 * 60)):
        q, x, y = corsa(i / 60); q = max(q, 7.); j = int(np.clip(np.searchsorted(ang, q) - 1, 0, n - 2)); u = (q - ang[j]) / (ang[j + 1] - ang[j]); v = 0 if modo == "secco" and u < .5 else 1 if modo == "secco" else float(np.clip((u - .5) / .6 + .5, 0, 1)); im = np.zeros((lato, lato, 4), np.float32)
        for d, al in ((ang[j], 1.), (ang[j + 1], v)) if v < 1 else ((ang[j + 1], 1.),):
            if al <= 0:
                continue
            A = posa(d, q); a = base(d); h = a.shape[0]; s = k * S.misura(q); T = np.array([[A[0, 0] * s / _r, A[0, 1] * s / _r, 0], [A[1, 0] * s / _r, A[1, 1] * s / _r, 0]]); T[:, 2] = np.array([lato / 2 + (x - 354) * k + A[0, 2] * s, 110 + (y - 860) * k + A[1, 2] * s]) - T[:, :2] @ np.array([h / 2, h / 2]); w = cv2.warpAffine(a, T, (lato, lato), flags=cv2.INTER_AREA) * al; im = w + im * (1 - w[..., 3:])
        o.append(im)
    return np.stack(o)


_r = 1.0                                                   # pixel per px di Slo nei disegni usati dalla prova
if __name__ == "__main__":
    import cv2
    mem = {}
    def base(d):
        c = round(float(d), 2)
        if c not in mem:
            a = S.disegna(c).astype(np.float32); a[..., :3] *= a[..., 3:]; mem[c] = cv2.resize(a, None, fx=_r / S.K, fy=_r / S.K, interpolation=cv2.INTER_AREA)
        return mem[c]
    idea = []; cv2.setNumThreads(4)
    for i in range(int(2.4 * 60)):
        q, x, y = corsa(i / 60); a = base(max(q, 7.)); h = a.shape[0]; m = K * S.misura(max(q, 7.)); T = np.array([[m / _r, 0, 180 + (x - 354) * K - h / 2 * m / _r], [0, m / _r, 110 + (y - 860) * K - h / 2 * m / _r]]); idea.append(cv2.warpAffine(a, T, (360, 360), flags=cv2.INTER_AREA))
    idea = np.stack(idea); vivo = idea[..., 3].sum((1, 2)); su = lambda x: x[..., :3].mean(-1); di = np.abs(np.diff(su(idea), axis=0)).sum((1, 2)) / vivo[1:]
    print("ideale: cambio medio fra due fotogrammi %.4f, massimo %.4f" % (di.mean(), di.max()))
    for n in [int(x) for x in sys.argv[1:]] or (8, 12, 16, 20, 24, 32):
        for m in ("secco", "dissolve"):
            v = prova(n, m, base); dv = np.abs(np.diff(su(v), axis=0)).sum((1, 2)) / vivo[1:]; er = np.abs(su(v) - su(idea)).sum((1, 2)) / vivo; r = dv / np.maximum(di, .3 * di.mean()); print("%2d disegni, %-8s  colpo piu' forte %.2f volte il movimento, 95 su 100 %.2f, distanza dal vero %.4f" % (n, m, r.max(), np.percentile(r, 95), er.mean()), flush=True)
