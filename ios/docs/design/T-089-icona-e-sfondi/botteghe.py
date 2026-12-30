"""Le botteghe di Parigi (T-089): python botteghe.py
Dal foglio `t089/grezzi/fila-a.png` (tre case basse: bistrot, libreria, fioraio) ricava otto case diverse: colori, tetti e facciate scambiati, a volte a specchio.
Scrive t089/pezzi/pa-*.png e .json nel formato di T-046 (`luci`: i vetri che si accendono; la neve e' gia' dipinta)."""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
S46 = "/Volumes/SSD/Temp/NEAT/t077/sorgenti/ios/docs/design/T-046-citta"; sys.path[:0] = [S46, S46 + "/../T-041-mondo"]
from pezzi import dal_grigio
T = "/Volumes/SSD/Temp/NEAT/t089/"; hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255
# le tre case nel foglio: bordo sinistro e destro del muro, e i vetri (x0, y0, x1, y1), tutto in pixel del foglio
LARGA = 155.0
SUOLO, TETTO, MURO, NEGOZIO = 1392, 40, 424, 800
CASE = dict(bistrot=(157, 966, [(365, 240, 440, 372), (707, 240, 782, 372), (352, 508, 476, 800), (696, 508, 822, 800), (240, 996, 426, 1224), (484, 1010, 676, 1306), (722, 996, 906, 1224)]),
            libri=(966, 1724, [(1290, 240, 1402, 378), (1118, 508, 1240, 800), (1450, 508, 1576, 800), (1022, 932, 1230, 1266), (1270, 932, 1414, 1246), (1456, 932, 1660, 1266)]),
            fiori=(1724, 2566, [(1898, 246, 1994, 372), (2256, 246, 2354, 372), (1880, 508, 2008, 800), (2240, 508, 2366, 800), (1784, 932, 1930, 1246), (1976, 932, 2176, 1262), (2204, 932, 2474, 1262)]))


def hsv(c): return cv2.cvtColor(np.clip(c, 0, 1).astype(np.float32), cv2.COLOR_BGR2HSV)


def tingi(o, da, a, zona=None):
    """Le tinte fra `da`=(h0, h1, smin) diventano `a`=(h, moltiplica s, moltiplica v); le ombre restano. `zona`: y0, y1."""
    q = hsv(o[..., :3]); m = np.clip((q[..., 1] - da[2]) / .10, 0, 1) * np.clip((q[..., 2] - .10) / .08, 0, 1); h = q[..., 0]
    m = m * np.clip(np.minimum(h - da[0], da[1] - h) / 6 + 1, 0, 1) if da[0] <= da[1] else m * np.maximum(np.clip((h - da[0]) / 6 + 1, 0, 1), np.clip((da[1] - h) / 6 + 1, 0, 1))
    if zona is not None:
        y = np.arange(o.shape[0])[:, None]; m = m * ((y >= zona[0]) & (y < zona[1]))
    n = q.copy(); n[..., 0] = a[0]; n[..., 1] = np.clip(q[..., 1] * a[1], 0, 1); n[..., 2] = np.clip(q[..., 2] * a[2], 0, 1); n = cv2.cvtColor(n, cv2.COLOR_HSV2BGR); m = m[..., None]; r = o.copy(); r[..., :3] = o[..., :3] * (1 - m) + n * m; return r


def muro(o, k):
    """La pietra: `k` moltiplica i tre colori, solo sul crema chiaro del primo piano."""
    q = hsv(o[..., :3]); y = np.arange(o.shape[0])[:, None]; m = np.clip((q[..., 1] - .10) / .05, 0, 1) * np.clip((q[..., 2] - .55) / .15, 0, 1) * ((q[..., 0] > 28) & (q[..., 0] < 52)) * ((y > MURO - TETTO - 50) & (y < NEGOZIO - TETTO)); m = m[..., None]; r = o.copy(); r[..., :3] = np.clip(o[..., :3] * (1 - m) + o[..., :3] * np.array(k, np.float32) * m, 0, 1); return r


def ripassa(o):
    """Il tratto delle case di oggi: inchiostro piu' grosso e la neve col suo contorno nero (nel foglio non ce l'ha)."""
    e = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); c, al = o[..., :3], o[..., 3]; q = hsv(c); y = np.arange(o.shape[0])[:, None]; x = np.arange(o.shape[1])[None]; L = c.mean(2)
    ink = np.clip((.34 - L) / .14, 0, 1) * al; ferro = (y > 670) & (y < 806); piu = np.where(ferro, cv2.dilate(ink, e(3)) * .5, cv2.dilate(ink, e(5)) * .85); piu = np.clip(piu - ink, 0, 1)[..., None]; c = c * (1 - piu) + .06 * piu
    n = ((q[..., 2] > .86) & (q[..., 1] < .16) & (al > .6)).astype(np.uint8); n = cv2.morphologyEx(n, cv2.MORPH_OPEN, e(7)); k, lab, st, _ = cv2.connectedComponentsWithStats(n); buone = np.zeros(k, bool); buone[1:] = st[1:, 4] > 500; tenda = (y > 836) & (y < 990) & (x < 966); n = (buone[lab] & ~tenda).astype(np.uint8)
    largo = ((q[..., 2] > .62) & (q[..., 1] < .30) & (al > .4) & ~((q[..., 0] > 20) & (q[..., 0] < 60) & (q[..., 1] > .06)) & ~tenda).astype(np.uint8)
    for _ in range(5): n = cv2.dilate(n, e(3)) & (largo | n)                              # fino all'ombra azzurra dell'orlo
    n = cv2.morphologyEx(n, cv2.MORPH_CLOSE, e(9)); m = cv2.GaussianBlur(n.astype(np.float32), (0, 0), 1.6); m = np.clip((m - .4) / .2, 0, 1); fuori = cv2.GaussianBlur(cv2.dilate(n, e(11)).astype(np.float32), (0, 0), 1.6); fuori = np.clip((fuori - .4) / .2, 0, 1); filo = (fuori * (1 - m) * ~(tenda & (y > 843) & (y < 990)))[..., None]
    c = c * (1 - filo) + .06 * filo; return np.dstack([c, np.maximum(al, filo[..., 0])]).astype(np.float32)


def neve_tenda(o):
    """I due cumuli sulla tenda del bistrot, ridipinti netti e col contorno come il resto della neve; via la sbavatura chiara sotto la gronda."""
    o = o.copy(); o[842:850, 440:726] = o[850:851, 440:726]
    for p in ([(164, 934), (163, 914), (173, 896), (196, 892), (222, 898), (252, 908), (292, 915), (332, 921), (353, 929), (334, 934), (250, 933), (188, 936)], [(849, 936), (872, 926), (902, 920), (926, 909), (940, 893), (953, 891), (959, 905), (958, 932), (944, 939), (900, 937)]):
        q = np.vstack([p[-1:], p, p[:2]]).astype(float); t = np.linspace(0, 1, 12, endpoint=False)[:, None]; g = np.concatenate([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(q, q[1:], q[2:], q[3:])])
        g = np.round(g * 16).astype(np.int32); m, f = np.zeros(o.shape[:2], np.uint8), np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [g], 255, cv2.LINE_AA, 4); cv2.polylines(f, [g], True, 255, 6, cv2.LINE_AA, 4); m, f = m[..., None] / 255., f[..., None] / 255.
        giu = np.clip(cv2.GaussianBlur(1 - np.roll(m[..., 0], -9, 0), (0, 0), 3), 0, 1)[..., None]; bianco = 1 - giu * np.array([.03, .10, .20]); o[..., :3] = o[..., :3] * (1 - m) + bianco * m; o[..., :3] = o[..., :3] * (1 - f) + .06 * f; o[..., 3:] = np.maximum(o[..., 3:], np.maximum(m, f))
    return o.astype(np.float32)


def casa(nome):
    a, b, luci = CASE[nome]; return FOGLIO[TETTO:SUOLO, a:b].copy(), [(x0 - a, y0 - TETTO, x1 - a, y1 - TETTO) for x0, y0, x1, y1 in luci]


def largo(o, luci, w):
    k = w / o.shape[1]; return cv2.resize(o, (w, o.shape[0]), interpolation=cv2.INTER_AREA), [(x0 * k, y0, x1 * k, y1) for x0, y0, x1, y1 in luci]


def monta(tetto, piano, negozio, w=800):
    """Tetto, primo piano e bottega da tre case: stesse quote, stessa larghezza."""
    o = np.zeros((SUOLO - TETTO, w, 4), np.float32); l = []
    for n, y0, y1 in ((tetto, 0, MURO - TETTO), (piano, MURO - TETTO, NEGOZIO - TETTO), (negozio, NEGOZIO - TETTO, SUOLO - TETTO)):
        p, q = largo(*casa(n), w); o[y0:y1] = p[y0:y1]; l += [r for r in q if y0 <= (r[1] + r[3]) / 2 < y1]
    return o, l


def filo(o, w=5):
    """I due fianchi tagliati riprendono il loro contorno d'inchiostro: solo lungo il muro e la bottega, non su gronda e tende."""
    al = o[..., 3]; y = np.arange(o.shape[0]); y = y[((y > MURO - TETTO + 14) & (y < NEGOZIO - TETTO - 40)) | (y > 1010 - TETTO)]
    for i, c in ((slice(None, w), w + 3), (slice(-w, None), -w - 4)): z = y[al[y, c] > .5]; o[z, i, :3] = .05; o[z, i, 3] = 1
    return o


def salva(n, o, l, specchio=False):
    """Alla misura finale (155 punti a 3 pixel), cosi' l'ultimo passo e' la nitidezza e nessuno la sfuma piu'."""
    h, w = o.shape[:2]
    if specchio: o = o[:, ::-1]; l = [(w - x1, y0, w - x0, y1) for x0, y0, x1, y1 in l]
    k = LARGA * 3 / w; p = np.dstack([o[..., :3] * o[..., 3:], o[..., 3]]); p = cv2.resize(p, (round(w * k), round(h * k)), interpolation=cv2.INTER_AREA); al = p[..., 3:]; c = p[..., :3] / np.maximum(al, 1e-3)
    c = np.clip(c + .9 * (c - cv2.GaussianBlur(c, (0, 0), 1.1)), 0, 1); al = np.clip((al - .5) * 1.5 + .5, 0, 1); r = np.dstack([c, al]); cv2.imwrite(T + "pezzi/pa-%s.png" % n, (r * 255 + .5).astype(np.uint8)); l = sorted(l, key=lambda r: -r[1])      # prima le vetrine: le prime tre si accendono sempre
    json.dump(dict(luci=[[round(v * k) for v in r] for r in l], neve=[], w=r.shape[1], h=r.shape[0]), open(T + "pezzi/pa-%s.json" % n, "w")); return o


ORLI, TENDA = (340, 14, .10), (842 - TETTO, 986 - TETTO)      # il filo rosato fra una riga e l'altra della tenda
VERDE, BLU, ROSSO, LEGNO = (120, 172, .30), (200, 224, .42), (345, 14, .55), (12, 34, .45); G = (NEGOZIO - TETTO - 40, SUOLO - TETTO); SU = (MURO - TETTO, NEGOZIO - TETTO - 14)
if __name__ == "__main__":
    im = cv2.imread(T + "grezzi/fila-a.png"); FOGLIO = neve_tenda(ripassa(dal_grigio(im, 0, 0, im.shape[1], im.shape[0], 0) / 255)); r = []
    b, bl = casa("bistrot"); r.append(salva("bistrot", filo(b), bl)); b, bl = casa("libri"); r.append(salva("libri", filo(b), bl)); b, bl = casa("fiori"); r.append(salva("fiori", filo(b), bl))
    b, bl = monta("libri", "fiori", "bistrot"); b = tingi(tingi(tingi(b, ROSSO, (152, .82, .62), G), ORLI, (152, .82, .62), TENDA), BLU, (152, .75, .75), SU); b = muro(tingi(b, LEGNO, (8, 1.05, .62), G), (1.05, 1.0, .98)); r.append(salva("caffe", filo(b), bl, True))
    b, bl = monta("bistrot", "libri", "fiori"); b = tingi(tingi(b, BLU, (345, .60, 1.12), G), VERDE, (212, .22, 1.75), SU); b = muro(b, (1.02, .97, .99)); r.append(salva("rosa", filo(b), bl, True))
    b, bl = monta("fiori", "bistrot", "libri"); b = tingi(b, VERDE, (352, 1.15, 1.35), G); b = muro(b, (1.10, 1.03, .99)); r.append(salva("bordo", filo(b), bl))
    b, bl = monta("bistrot", "fiori", "libri"); b = tingi(tingi(b, VERDE, (37, 1.55, 2.5), G), BLU, (190, .55, 1.0), SU); r.append(salva("senape", filo(b), bl, True))
    b, bl = monta("libri", "bistrot", "bistrot"); b = tingi(tingi(tingi(b, ROSSO, (216, .85, .72), G), ORLI, (216, .85, .72), TENDA), LEGNO, (206, .70, .60), G); b = muro(b, (1.08, 1.02, .97)); r.append(salva("blu", filo(b), bl))
    v = np.concatenate([np.pad(x[..., :3] * x[..., 3:] + np.array([.94, .82, .62]) * (1 - x[..., 3:]), ((0, 0), (0, 12), (0, 0))) for x in r], 1); cv2.imwrite(T + "viste/botteghe.png", (cv2.resize(v, None, fx=.3, fy=.3, interpolation=cv2.INTER_AREA) * 255).astype(np.uint8))
