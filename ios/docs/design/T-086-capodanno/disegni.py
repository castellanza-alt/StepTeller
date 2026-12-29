"""T-086, i pezzi dei fuochi: contorno d'inchiostro, retino, i colori delle capsule di sera piu' giallo e rosso. Tutto in unita' della Home (393 di larghezza), 4 pixel l'una.
python disegni.py <cartella>      una webp per pezzo e pezzi.json con le misure"""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from PIL import Image

KP, SS = 4, 4                                             # pixel per unita', sovracampionamento
INCHIOSTRO = (0x14, 0x14, 0x14)
# chiaro (testa), pieno, scuro (coda)
COLORI = {"acqua": ("D6FFF7", "5FF0DA", "1FB7B0"), "azzurro": ("E1E9FF", "8AA6FF", "4A66E8"), "viola": ("F4E0FF", "C77BFF", "8437DE"),
          "rosa": ("FFE1F1", "FF62BA", "D9247F"), "giallo": ("FFF9D6", "FFD23E", "F29A12"), "rosso": ("FFDCCF", "FF5540", "CE1D16")}
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255


class Foglio:
    """Tela piccola col centro in (0, 0), in unita'. Colori non premoltiplicati con alfa a parte."""
    def __init__(s, w, h, kp=KP):
        s.w, s.h, s.k = w, h, kp * SS; s.W, s.H = int(round(w * s.k)), int(round(h * s.k)); s.c = np.zeros((s.H, s.W, 3), np.float32); s.a = np.zeros((s.H, s.W), np.float32)
        s.y, s.x = np.mgrid[0:s.H, 0:s.W].astype(np.float32); s.x = (s.x + .5) / s.k - w / 2; s.y = (s.y + .5) / s.k - h / 2

    def forma(s, p):
        m = np.zeros((s.H, s.W), np.uint8); q = np.round((np.array(p) + [s.w / 2, s.h / 2]) * s.k * 16).astype(np.int32); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255

    def ingrossa(s, m, r):
        n = int(round(r * s.k)); return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1, 2 * n + 1)))

    def su(s, col, m):
        col = np.asarray(col, np.float32); a = m + s.a * (1 - m); s.c = np.where(a[..., None] > 1e-5, (col * m[..., None] + s.c * (s.a * (1 - m))[..., None]) / np.maximum(a, 1e-5)[..., None], s.c); s.a = a

    def webp(s, f, q=88):
        p = np.dstack([s.c * s.a[..., None], s.a]); p = cv2.resize(p, (s.W // SS, s.H // SS), interpolation=cv2.INTER_AREA); a = p[..., 3:]; c = np.where(a > 1e-4, p[..., :3] / np.maximum(a, 1e-4), 0)
        Image.fromarray((np.dstack([c, a]).clip(0, 1) * 255 + .5).astype(np.uint8), "RGBA").save(f, "WEBP", quality=q, alpha_quality=92, method=6); return p


def curva(x, y, n=240):
    """Chiusa e liscia per i punti dati (Catmull-Rom)."""
    p = np.array(list(zip(x, y)), float); o = []; N = len(p)
    for i in range(N):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % N], p[(i + 2) % N]; t = np.linspace(0, 1, n // N, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o)


def retino(f, passo, r):
    """Puntini a 45 gradi, raggio r (numero o mappa) in unita'."""
    u, v = (f.x + f.y) / 2 ** .5 / passo, (f.x - f.y) / 2 ** .5 / passo; d = np.hypot(u - np.round(u), v - np.round(v)) * passo; return np.clip((r - d) * f.k + .5, 0, 1)


def goccia(col, lunga, grossa, bordo=1.7):
    """La scintilla che corre verso destra: testa tonda davanti, coda che si assottiglia."""
    ch, pi, sc = map(rgb, COLORI[col]); r = grossa / 2; f = Foglio(lunga + 2 * bordo + 2, grossa + 2 * bordo + 2); x1 = lunga / 2 - r; a = np.linspace(-np.pi / 2, np.pi / 2, 40); testa = np.c_[x1 + r * np.cos(a), r * np.sin(a)]
    t = np.linspace(0, 1, 40)[1:]; su_ = np.c_[x1 - t * (lunga - r), r * (1 - t) ** .8]; p = np.vstack([testa, su_, su_[::-1] * [1, -1]]); m = f.forma(p); f.su(rgb("141414"), f.ingrossa(m, bordo))
    q = np.clip((f.x + lunga / 2) / lunga, 0, 1)[..., None]; base = sc * (1 - np.clip(q / .55, 0, 1)) + pi * np.clip(q / .55, 0, 1); f.su(np.broadcast_to(base, f.c.shape), m)
    f.su(sc, m * retino(f, 2.3, np.clip(.95 * (1 - (q[..., 0] - .25) / .5), 0, .95)) * .9)
    f.su(ch, m * np.clip((r * .62 - np.hypot((f.x - x1 - r * .12) / 1.5, f.y + r * .12)) * f.k + .5, 0, 1)); return f


def tonda(col, d, bordo=1.6):
    ch, pi, sc = map(rgb, COLORI[col]); f = Foglio(d + 2 * bordo + 2, d + 2 * bordo + 2); g = np.hypot(f.x, f.y); m = np.clip((d / 2 - g) * f.k + .5, 0, 1); f.su(rgb("141414"), np.clip((d / 2 + bordo - g) * f.k + .5, 0, 1)); f.su(pi, m)
    f.su(sc, m * np.clip((np.hypot(f.x + d * .13, f.y + d * .13) - d * .42) * f.k + .5, 0, 1)); f.su(ch, np.clip((d * .20 - np.hypot(f.x + d * .10, f.y + d * .12)) * f.k + .5, 0, 1)); return f


def punte(n, fuori, dentro, giro=0.):
    a = np.arange(2 * n) * np.pi / n - np.pi / 2 + giro; r = np.where(np.arange(2 * n) % 2 == 0, fuori, dentro); return np.c_[r * np.cos(a), r * np.sin(a)]


def stella(col, d, n=4, dentro=.30, bordo=1.5):
    ch, pi, sc = map(rgb, COLORI[col]); f = Foglio(d + 2 * bordo + 3, d + 2 * bordo + 3); m = f.forma(punte(n, d / 2, d / 2 * dentro)); f.su(rgb("141414"), f.ingrossa(m, bordo)); f.su(pi, m); f.su(ch, f.forma(punte(n, d / 2 * .62, d / 2 * dentro * .72))); return f


def scoppio(d):
    """Il botto: la nuvola a punte dei fumetti, panna e giallo."""
    g = np.random.default_rng(4); n = 11; p = punte(n, 1, 1); a = np.arctan2(p[:, 1], p[:, 0]) + g.uniform(-.06, .06, 2 * n); r = np.where(np.arange(2 * n) % 2 == 0, g.uniform(.84, 1, 2 * n), g.uniform(.50, .58, 2 * n)); q = np.c_[r * np.cos(a), r * np.sin(a)] * d / 2
    f = Foglio(d + 7, d + 7); m = f.forma(q); f.su(rgb("141414"), f.ingrossa(m, 2.2)); f.su(rgb("FFC629"), m); f.su(rgb("F08A12"), m * retino(f, 3.4, .95) * np.clip((np.hypot(f.x, f.y) - d * .24) * f.k, 0, 1)); f.su(rgb("FFF3DA"), f.forma(q * .60)); return f


def alone(col, d):
    """La luce nel cielo: morbida in mezzo, a puntini verso fuori."""
    ch, pi, sc = map(rgb, COLORI[col]); f = Foglio(d, d, 2); g = np.hypot(f.x, f.y) / (d / 2); f.su(pi, np.clip(1 - g / .86, 0, 1) ** 1.7 * .62); f.su(pi, retino(f, 6.4, np.clip((1 - g) * 3.4, 0, 2.1)) * np.clip((1 - g) * 3, 0, 1) * .30); return f


def scia(lunga=46, grossa=6.5, bordo=1.6):
    """Il razzo che sale (disegnato verso destra come le gocce): la testa e tre tratti che si staccano."""
    f = goccia("giallo", 24, grossa, bordo); g = Foglio(lunga + 2 * bordo + 2, grossa + 2 * bordo + 2); dx = lunga / 2 - 12; M = np.float32([[1, 0, (g.w / 2 + dx - f.w / 2) * g.k], [0, 1, 0]]); al = cv2.warpAffine(f.a, M, (g.W, g.H)); co = cv2.warpAffine(f.c * f.a[..., None], M, (g.W, g.H)); g.su(np.where(al[..., None] > 1e-4, co / np.maximum(al, 1e-4)[..., None], 0), al)
    for x, l, h, c in ((-lunga / 2 + 16.5, 6.5, 3.2, "FFD23E"), (-lunga / 2 + 8.6, 4.2, 2.6, "F29A12"), (-lunga / 2 + 3, 2.6, 2.0, "CE1D16")):
        q = np.hypot(np.maximum(np.abs(g.x - x) - (l - h) / 2, 0), g.y); g.su(rgb("141414"), np.clip((h / 2 + 1.1 - q) * g.k + .5, 0, 1) * (1 - g.a)); g.su(rgb(c), np.clip((h / 2 - q) * g.k + .5, 0, 1))
    return g


def tutti(dove):
    os.makedirs(dove, exist_ok=True); j = {}
    def metti(n, f, q=88):
        f.webp(os.path.join(dove, n + ".webp"), q); j[n] = dict(w=round(f.w, 2), h=round(f.h, 2))
    for c in COLORI:
        metti("goccia-" + c, goccia(c, 30, 8.6)); metti("lunga-" + c, goccia(c, 52, 7.0)) if c in ("giallo", "rosso", "viola") else None; metti("tonda-" + c, tonda(c, 7.4)); metti("stella-" + c, stella(c, 17)); metti("alone-" + c, alone(c, 230), 60)
    metti("scoppio", scoppio(54)); metti("scia", scia()); json.dump(j, open(os.path.join(dove, "pezzi.json"), "w"), indent=1, sort_keys=True); return j


if __name__ == "__main__":
    j = tutti(sys.argv[1]); print(len(j), "pezzi", sum(os.path.getsize(os.path.join(sys.argv[1], n + ".webp")) for n in j) // 1024, "KB")
