"""Il guscio di Slo come solido, disegnato col suo inchiostro da qualunque inclinazione (T-085, terzo giro).
I due disegni di William (in piedi e a quattro zampe) sono lo stesso solido visto da due inclinazioni: mezza sfera di diametro 600 px di Slo col bordo compreso, rosso sopra e crema sotto.
La forma e' una sola e cambia l'angolo. piega: 0 in piedi, 90 a terra. La misura sullo schermo la da' misura(piega): 600 in piedi, 690 a terra.
python guscio_solido.py <uscita> [piega...]"""
import json, os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
np.seterr(all="ignore")
import cv2
from PIL import Image
import guscio as G

RT, RR, RC, DC = 36.0, 264.0, 280.0, 288.0                # bordo: raggio del tubo e dell'anello (264 + 36 = 300, meta' della misura); cupola: raggio e altezza
RT0, GIRA0 = 28.0, 65.0                                   # in piedi, come nel dipinto di oggi: il bordo crema e' piu' sottile e lei e' un poco piu' girata; la misura (300) non cambia
GIRA, ALTO, FINE = 57.0, 22.0, 83.0                                   # verso dove guarda lei; da quanto in alto la si guarda quando e' a terra; l'inclinazione di quando dorme
L, K = 370, 2.0                                           # mezzo lato della tela in px di Slo; pixel per px
N = int(2 * L * K); col = G.col


tubo = lambda piega: RT0 + (RT - RT0) * float(G.liscio(4, 55, piega))
gira_a = lambda piega: GIRA0 + (GIRA - GIRA0) * float(G.liscio(4, 55, piega))


CRESCE = .15                                              # William, 29/12/2026: mentre si sdraia il guscio cresce del 15%. Segue l'inclinazione, quindi da fermo non puo' cambiare
misura = lambda piega: 1 + CRESCE * float(np.clip((piega - 7) / 73, 0, 1))


def assi(piega, gira=None, alto=ALTO):
    """Le tre direzioni del corpo (testa, fianco verso di noi, dorso) sullo schermo: x a destra, y in alto, z verso chi guarda."""
    p, g, e = np.radians([piega, gira_a(piega) if gira is None else gira, alto * min(1., np.sin(np.radians(piega)))]); f = np.array([np.sin(g), 0, np.cos(g)]); su = np.array([0, 1., 0]); h = np.cos(p) * su + np.sin(p) * f; d = -np.cos(p) * f + np.sin(p) * su; l = np.cross(h, d); l = l if l[2] > 0 else -l
    C = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]]); return np.stack([C @ h, C @ l, C @ d])          # righe


# il disegno a quattro zampe: 1 px suo = 0,927 px di Slo se il bordo intero (647 px) e' lungo 600. Punti presi dall'ingrandimento doppio.
S4 = 600 / 647.; _z = lambda p: ((np.array(p, float) / 2 + (150, 280)) - (531.5, 806)) * (S4, -S4)


def sul_solido(xy, piega=FINE):
    """Da un punto dello schermo al punto della cupola (coordinate del corpo)."""
    A = assi(piega); o = xy[0] * A[:, 0] + xy[1] * A[:, 1]; v = A[:, 2]; q = np.array([1 / RC, 1 / RC, 1 / DC]); a, b, c = (v * q) @ (v * q), 2 * (o * q) @ (v * q), (o * q) @ (o * q) - 1; di = b * b - 4 * a * c
    t = (-b + np.sqrt(max(di, 0))) / (2 * a); p = o + v * t; return p / np.linalg.norm(p * q)


V = {k: sul_solido(_z(p)) for k, p in dict(a=(392, 628), b=(492, 668), c=(488, 845), d=(355, 948), e=(265, 852), f=(308, 690), a1=(440, 495), b1=(592, 610), c1=(615, 905), c2=(735, 838), f1=(280, 630), e1=(205, 895), d2=(352, 1110), c3=(640, 1032), e2=(195, 1040), e3=(180, 850)).items()}
LATI = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "a"), ("a", "a1"), ("b", "b1"), ("c", "c1"), ("c1", "c2"), ("c1", "c3"), ("f", "f1"), ("e", "e1"), ("e1", "e3"), ("e1", "e2"), ("d", "d2")]
Q3 = np.array([RC, RC, DC]); versore = lambda p: p / np.linalg.norm(p / Q3)


def tratto(p, q, da=0., a=1.):
    """La linea fra due punti, distesa sulla cupola; con a > 1 continua oltre."""
    t = np.linspace(da, a, 40)[:, None]; r = p * (1 - t) + q * t; return r / np.linalg.norm(r / Q3, axis=1)[:, None]


V.update({k: versore(np.array(p) * Q3) for k, p in dict(g=(.14, .16, .97), h=(.50, .08, .86), i=(.62, .42, .66), i1=(.97, .24, .02), m=(.66, .70, .28), m1=(.74, .67, .02), f2=(-.97, .22, .02), e4=(-.88, .47, .02), g1=(-.18, -.22, .96), h1=(.62, -.25, .74)).items()})
for _k, _s in (("d2", "d"), ("c3", "c1"), ("e2", "e1")):      # queste arrivano fino al bordo
    _d = V[_k] - V[_s]; V[_k] = versore(V[_s] + _d * (V[_s][2] / -_d[2]))
LATI += [("b1", "g"), ("g", "h"), ("h", "i"), ("i", "c2"), ("i", "i1"), ("c2", "m"), ("m", "m1"), ("g", "g1"), ("h", "h1"), ("a1", "g1"), ("f1", "f2"), ("e3", "e4")]
# Le stesse scaglie nel dipinto di oggi, in piedi: l'esagono e' lo stesso, visto da un'altra parte. Le altre lo seguono con la rotazione che meglio porta un disegno sull'altro.
_p = lambda x, y: (408 + (x - 603) * .5556 - 364, -(860.5 + (y - 550) * .5556 - 860))
V0 = {k: sul_solido(_p(*p), 0.) for k, p in dict(c=(207, 297), b=(103, 400), a=(82, 607), f=(193, 707), c1=(228, 150), b1=(72, 348), a1=(38, 667), f1=(228, 822), d=(330, 303), e=(268, 655)).items()}
_A, _B = np.array([V[k] / Q3 for k in V0]), np.array([V0[k] / Q3 for k in V0]); _u, _, _w = np.linalg.svd(_A.T @ _B); _R = (_u @ np.diag([1, 1, np.sign(np.linalg.det(_u @ _w))]) @ _w)
for _k in V:
    if _k not in V0:
        _q = (V[_k] / Q3) @ _R; _q[2] = max(_q[2], 0.); V0[_k] = versore(_q * Q3)


def linee(piega):
    """Le righe delle scaglie: in piedi quelle del dipinto di oggi, a terra quelle del disegno a quattro zampe; in mezzo scivolano poco alla volta."""
    w = float(np.clip(piega / FINE, 0, 1)); v = {k: versore(V0[k] * (1 - w) + V[k] * w) for k in V}; return [tratto(v[i], v[j]) for i, j in LATI]


def campo(A, piega):
    """Per ogni pixel: che cosa si vede (0 niente, 1 cupola, 2 bordo rosso, 3 bordo crema, 4 dentro), e la normale."""
    n = N // 2; g = (np.arange(n) + .5) / (K / 2) - L; X, Y = np.meshgrid(g, -g); o = X[..., None] * A[:, 0] + Y[..., None] * A[:, 1]; v = A[:, 2]; z = np.full(X.shape, -np.inf); lab = np.zeros(X.shape, np.uint8); nor = np.zeros(X.shape + (3,))
    rt = tubo(piega); rr = 300 - rt; q = 1 / Q3; a, b, c = (v * q) @ (v * q), 2 * (o * q) @ (v * q), ((o * q) ** 2).sum(-1) - 1; di = b * b - 4 * a * c; ok = di > 0; s = np.sqrt(np.maximum(di, 0))
    for sg in (1, -1):                                    # la cupola: davanti, o il suo interno
        t = (-b + sg * s) / (2 * a); p = o + v * t[..., None]; m = ok & (p[..., 2] >= 0) & (t > z); z[m] = t[m]; lab[m] = 1 if sg == 1 else 4; nn = p * q * q; nor[m] = (nn / np.linalg.norm(nn, axis=-1, keepdims=True))[m]
    t = np.full(X.shape, 420.); vivo = np.ones(X.shape, bool)                                                    # il bordo: un anello, a passi
    for _ in range(90):
        p = o + v * t[..., None]; r = np.hypot(p[..., 0], p[..., 1]); d = np.hypot(r - rr, p[..., 2]) - rt; t = np.where(vivo, t - d, t); vivo &= (d > .05) & (t > -420)
    p = o + v * t[..., None]; r = np.hypot(p[..., 0], p[..., 1]); d = np.hypot(r - rr, p[..., 2]) - rt; m = (np.abs(d) < 1.) & (t > z); lab[m] = np.where(crema(p, piega), 3, 2)[m]; z[m] = t[m]
    nn = np.dstack([p[..., 0] * (1 - rr / r), p[..., 1] * (1 - rr / r), p[..., 2]]) / rt; nor[m] = nn[m]
    return lab, nor @ A, z                                # la normale sullo schermo


def crema(p, piega):
    """Il sotto del bordo e' crema, il sopra rosso. In piedi si vede tutto crema, come nel disegno: la riga scende mentre si sdraia, e non si nota."""
    r = np.hypot(p[..., 0], p[..., 1]); return p[..., 2] + .25 * (r - 300 + tubo(piega)) < 40 - 48 * float(G.liscio(0, 50, piega))


def contorni(m, min_l=60):
    """I contorni di una maschera, lisciati, in pixel della tela grande."""
    b = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (N, N), interpolation=cv2.INTER_LINEAR), (0, 0), 2.2); cs, _ = cv2.findContours((b > .5).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); o = []
    for c in cs:
        c = c[:, 0].astype(float)
        if len(c) < min_l:
            continue
        k = 13; w = np.exp(-np.linspace(-2, 2, 2 * k + 1) ** 2); w /= w.sum(); q = np.vstack([c[-k:], c, c[:k]]); o.append(np.stack([np.convolve(q[:, i], w, "valid") for i in (0, 1)], 1))
    return o


def riga(cs, w, chiusa=True):
    m = np.zeros((N, N), np.uint8)
    for c in cs:
        cv2.polylines(m, [np.round(c * 16).astype(np.int32)], chiusa, 255, max(1, int(round(w * K))), cv2.LINE_AA, 4)
    return m.astype(np.float32) / 255


def disegna(piega, gira=None, alto=ALTO, spess=10.5):
    """Le righe sono piu' sottili di quanto il guscio crescera': sullo schermo il contorno resta quello degli altri pezzi."""
    f_ = 1 / misura(piega); spess *= f_
    A = assi(piega, gira, alto); lab, nor, z = campo(A, piega); grande = lambda m: np.clip(cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (N, N), interpolation=cv2.INTER_LINEAR), (0, 0), 1.3), 0, 1)
    n3 = cv2.GaussianBlur(cv2.resize(nor.astype(np.float32), (N, N), interpolation=cv2.INTER_LINEAR), (0, 0), 2.); cup, ros, cre, den = [grande(lab == i) for i in (1, 2, 3, 4)]; dura = cv2.resize(lab, (N, N), interpolation=cv2.INTER_NEAREST); o = np.zeros((N, N, 4), np.float32)
    # linee delle scaglie: solo dove la cupola si vede
    ln = np.zeros((N, N), np.uint8); zz = cv2.resize(z.astype(np.float32), (N, N), interpolation=cv2.INTER_NEAREST)
    def vis(p, w, dove):
        s = p @ A; x, y = (s[:, 0] + L) * K, (L - s[:, 1]) * K; xi, yi = np.clip(x, 0, N - 1).astype(int), np.clip(y, 0, N - 1).astype(int); buono = s[:, 2] > zz[yi, xi] - 14; q = np.round(np.stack([x, y], 1) * 16).astype(np.int32)
        for i in range(len(p) - 1):
            if buono[i] or buono[i + 1]:
                cv2.line(dove, tuple(int(c) for c in q[i]), tuple(int(c) for c in q[i + 1]), 255, max(1, int(round(w * K))), cv2.LINE_AA, 4)
    for p in linee(piega):
        vis(p, 6.2 * f_, ln)
    ln = ln.astype(np.float32) / 255 * cup; sag = [c for c in contorni(lab > 0)]; bc = contorni(lab == 1); br = contorni(lab == 3); tutto = np.maximum(riga(sag, spess), np.maximum(riga(bc, 9 * f_), riga(br, 9 * f_) * (cre + ros > .2)))
    # celle con lo smusso, come il guscio di prima: luce da in alto a sinistra
    celle = ((dura == 1) & (ln < .5) & (tutto < .5)).astype(np.uint8); k, cc = cv2.connectedComponents(celle, connectivity=4); dist = cv2.distanceTransform(celle, cv2.DIST_L2, 5) / K; ds = cv2.GaussianBlur(dist, (0, 0), 3.5 * K); gx, gy = cv2.Sobel(ds, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(ds, cv2.CV_32F, 0, 1) / 8; verso = (gx * -.62 + gy * -.78) / (np.hypot(gx, gy) + 1e-3)
    base = np.zeros((N, N, 3), np.float32) + col("DC2422")
    for i in range(1, k):
        c = cc == i
        if c.sum() < 200:
            continue
        u = np.clip(dist / max(dist[c].max(), 1), 0, 1); q = G.liscio(.05, .85, u)[..., None]; base = np.where(c[..., None], col("CB1E20") * (1 - q) + col("EE2622") * q, base)
    f = lambda m, s: cv2.GaussianBlur(m, (0, 0), s * K); ch = f(G.liscio(2, 7, dist) * (1 - G.liscio(10, 22, dist)) * np.clip(-verso, 0, 1), 2.6) * .62; sc = f((1 - G.liscio(3, 22, dist)) * np.clip(verso, 0, 1), 3) * .34
    base = 1 - (1 - base) * (1 - col("FF7A68") * ch[..., None]); base = base * (1 - sc[..., None] * (1 - col("8A1418")))
    luce = n3 @ np.array([-.50, .72, .48], np.float32); buio = 1 - G.liscio(-.25, .75, luce); base = base * (1 - .50 * buio[..., None] * (1 - col("70101A"))); sp = np.clip(n3 @ (np.array([-.38, .62, .69]) / np.linalg.norm([-.38, .62, .69])).astype(np.float32), 0, 1) ** 26; base = 1 - (1 - base) * (1 - .20 * sp[..., None])
    vic = f(np.maximum(ros, cre), 11); base = base * (1 - .30 * np.clip(vic * 1.6, 0, 1)[..., None])
    G.sopra(o, col("B9ACA1") * np.ones((N, N, 1), np.float32), den); G.sopra(o, base, cup); G.sopra(o, col("240A0B"), ln)
    # bordo rosso, col suo lustro
    r = col("DF2422") * np.ones((N, N, 1), np.float32); r = r * (1 - .55 * buio[..., None] * (1 - col("70101A"))); hi = np.exp(-((n3[..., 1] - .55) / .17) ** 2) * np.clip(.4 + luce, 0, 1); r = 1 - (1 - r) * (1 - col("FF8A7C") * .55 * hi[..., None]); G.sopra(o, r, ros)
    # bordo crema
    c = col("EAD9A2") * np.ones((N, N, 1), np.float32); hi = np.exp(-((luce - .62) / .26) ** 2)[..., None]; c = c * (1 - .8 * hi) + col("FFF7DC") * .8 * hi; sh = (1 - G.liscio(-.55, .35, luce))[..., None]; c = c * (1 - .75 * sh) + col("AE8E57") * .75 * sh; G.sopra(o, c, cre)
    # tacche del bordo
    ta = np.zeros((N, N), np.uint8); rt = tubo(piega); rr = 300 - rt; w = np.radians(np.linspace(-200, 160, 60))
    for g in np.radians(np.arange(6, 360, 24)):
        p = np.stack([(rr + (rt + 1) * np.cos(w)) * np.cos(g), (rr + (rt + 1) * np.cos(w)) * np.sin(g), (rt + 1) * np.sin(w)], 1); vis(p, 5.2 * f_, ta)
    ta = ta.astype(np.float32) / 255; G.sopra(o, col("240A0B"), ta * ros); G.sopra(o, col("6B5231"), ta * cre * .9); G.sopra(o, G.INK, tutto); return o


def davanti(piega, punto, gira=None, alto=ALTO):
    """Dove il guscio sta davanti a un punto del corpo (testa, fianco, dorso, dal centro del bordo): li' copre la zampa o la pancia. Cosi' chi copre chi cambia da solo mentre gira, senza scatti."""
    A = assi(piega, gira, alto); lab, _, z = campo(A, piega); m = ((lab > 0) & (lab < 4) & (z > float(np.dot(punto, A[:, 2])))).astype(np.float32); return cv2.GaussianBlur(cv2.resize(m, (N, N), interpolation=cv2.INTER_LINEAR), (0, 0), 1.2)


def luci(a, luce):
    """Le tre luci, con le stesse funzioni dei pezzi di Slo."""
    if luce == "giorno":
        return a
    import luci_slo as LS
    if luce == "sera":
        return LS.illumina(a, LS.LUCI["sera"])
    fo = G.forma_da(cv2.resize(a[..., 3], (N // 4, N // 4), interpolation=cv2.INTER_AREA), 4 / K); return LS.illumina_notte(a, L, L, 1 / K, fo)


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for p in [float(x) for x in sys.argv[2:]]:
        Image.fromarray((disegna(p) * 255 + .5).astype(np.uint8)).save(os.path.join(out, "solido_%02d.png" % p)); print(p)
