"""Slo che si sdraia, terzo giro di T-085: il corpo di sempre e il guscio come solido, sempre di 600 px. Una figura sola per tutto il movimento; ogni posa e' un elenco di numeri.
python sdraiata.py <pezzi> <uscita> <luce> [posa...]"""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
import cv2
import guscio as G
import guscio_solido as S
import pose as P
from pose import M, attorno, P0, kT, PERNO_T, T0, AN

C0 = (361., 860.)                                         # il centro del bordo del guscio, in piedi
_c = lambda p: [(408 + (x - 603) * .5556, 860.5 + (y - 550) * .5556) for x, y in p]
BUSTO = G.morbida(_c([(640, -20), (588, 52), (550, 110), (510, 170), (494, 215), (459, 280), (419, 330), (394, 370), (374, 430), (359, 500), (357, 560), (363, 640), (357, 740), (334, 820), (307, 900), (307, 960), (322, 1050), (330, 1110)]))
BUSTO = np.vstack([BUSTO, _c([(1260, 1110), (1260, 330), (1090, 300), (1050, 215), (1000, 130), (985, 40), (985, -20)])])       # senza guscio, ne' a sinistra ne' la punta a destra
_solidi = {}


def guscio(t, x, y, piega, clip=None, a=None):
    """Il guscio col centro del bordo in (x, y)."""
    if a is None:
        k = (round(float(piega), 2), t.luce)
        if k not in _solidi:
            b = S.luci(S.disegna(piega), t.luce).astype(np.float32); b[..., :3] *= b[..., 3:]; _solidi[k] = b
        a = _solidi[k]
    t.c["_solido"] = a; t.metti("_solido", cx=x, cy=y, scala=1 / S.K, clip=clip)


# --- la sciarpa a terra: stretta attorno al mento, non piu' larga della testa
def cuscino():
    p = G.morbida([(392, 1090), (318, 1120), (276, 1168), (300, 1214), (392, 1242), (500, 1252), (600, 1254), (700, 1250), (790, 1232), (842, 1190), (828, 1140), (760, 1110)]); l = np.hypot(*np.diff(p, axis=0).T).sum()
    return G.tubo(np.zeros((G.H, G.W, 4), np.float32), p, [60, 74, 84, 84, 80, 78, 80, 84, 84, 74, 60], [(a, a + 32) for a in np.arange(30, l, 88)])


def capo():
    o = G.tubo(np.zeros((G.H, G.W, 4), np.float32), G.morbida([(352, 1250), (286, 1276), (214, 1292), (140, 1290)]), [54, 58, 62, 64], [(70, 98), (140, 162), (204, 230)], 4); o[..., 3] *= 1 - ((cuscino()[..., 3] > .5) & (G.PX > 250)); return o


def pezzo_g(t, nome, fn, A=np.eye(3), clip=None):
    """Un pezzo disegnato sulla tela di guscio.py (sciarpa)."""
    if nome not in t.c:
        a = G.riduci(G.luci(fn(), None)[t.luce], .9); a = a.astype(np.float32).copy(); a[..., :3] *= a[..., 3:]; t.c[nome] = a
    t.metti(nome, A, cx=(G.X0 + G.X1) / 2, cy=(G.Y0 + G.Y1) / 2, scala=1 / (G.K * .9), clip=clip)


# --- versione B: il bordo sopra la nuca
ORLO_B = [(368, 812), (356, 876), (336, 950), (318, 1036), (313, 1116), (331, 1196)]


def berretto(t, x, y, piega):
    """Il guscio davanti alla nuca: finisce con lo stesso bordo rosso che ha di lato, che sale dalla sciarpa e muore sulla cima della cupola."""
    n = "_berretto"
    if n not in t.c:
        o = S.disegna(piega); N, K, L = S.N, S.K, S.L; q = lambda p: (np.asarray(p, float) - (x - L, y - L)) * K; orlo = G.morbida(ORLO_B); sag = o[..., 3].copy()
        def area(p):
            m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(q(p) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
        def riga(p, s, chiusa=False):
            m = np.zeros((N, N), np.uint8); cv2.polylines(m, [np.round(q(p) * 16).astype(np.int32)], chiusa, 255, int(round(s * K)), cv2.LINE_AA, 4); return m.astype(np.float32) / 255
        g = np.gradient(orlo, axis=0); g /= np.hypot(*g.T)[:, None]; nn = np.stack([-g[:, 1], g[:, 0]], 1); nn *= np.sign(-nn[len(nn) // 2, 0]); u = np.linspace(0, 1, len(orlo)); sp = (25 + 0 * u)[:, None]; fuori, dentro = orlo + nn * sp, orlo - nn * sp; giro = np.vstack([fuori, dentro[::-1]])
        tieni = area(np.vstack([dentro, [(dentro[-1][0], 1500), (-400, 1500), (-400, 500), (dentro[0][0], 500)]])); ombra = cv2.GaussianBlur(riga(fuori + (-14, 0), 24), (0, 0), 11 * K); o[..., :3] *= 1 - .55 * ombra[..., None] * (1 - G.col("70101A")); m = area(giro) * sag
        d1, d2 = [cv2.distanceTransform((riga(p, 1) < .5).astype(np.uint8), cv2.DIST_L2, 5) for p in (fuori, dentro)]; v = d1 / np.maximum(d1 + d2, 1e-3); c = G.col("DF2422") * np.ones((N, N, 1), np.float32); hi = np.exp(-((v - .30) / .15) ** 2)[..., None]; c = 1 - (1 - c) * (1 - G.col("FF8A7C") * .50 * hi); sh = G.liscio(.5, 1, v)[..., None]; c = c * (1 - .55 * sh * (1 - G.col("70101A"))); G.sopra(o, c, m)
        for f in (.30, .47, .64, .81):
            i = int(f * len(orlo)); G.sopra(o, G.col("240A0B"), riga([fuori[i], (fuori[i] + dentro[i]) / 2 + g[i] * 5, dentro[i]], 5.2) * m)
        G.sopra(o, G.INK, np.maximum(riga(fuori, 9), riga(dentro, 10.5)) * sag); b = o.copy(); bordo = np.clip(sag * 2, 0, 1); cima = np.zeros((N, N), np.float32)
        for c_ in S.contorni(S.campo(S.assi(piega), piega)[0] > 0):
            cima = np.maximum(cima, S.riga([c_], 10.5))
        G.sopra(b, G.INK, cima); b[..., 3] *= np.maximum(tieni, riga(dentro, 10.5)); b = S.luci(b, t.luce).astype(np.float32); b[..., :3] *= b[..., 3:]; t.c[n] = b
    e = G.morbida(ORLO_B); m = t.maschera(np.vstack([e + (46, 12), (e - (200, 0))[::-1]])); m = cv2.GaussianBlur(m, (0, 0), 12 * t.k) * .40 * np.clip(((np.arange(t.H) / t.k + t.y0) - 838) / 90, 0, 1)[:, None]; t.o[..., :3] *= 1 - m[..., None] * (1 - np.array(G.col("4A2A30"))); guscio(t, x, y, piega, a=t.c[n])


# --- la figura
FERMA = dict(testa=(0, 0, 0), busto=(0, 0, 0), piega=0., gc=C0, bv=(0, 0, 0), bl=(0, 0, 0), gv=(0, 0, 0), gl=(0, 0, 0), coda=(0, 0, 0), capo=(322, 706, 13), occhi="occhio", bocca="bocca_chiusa", terra=False, zampe=True, versione="A", acc=None, ombra=(480, 470))
P_ZAMPA, P_PANCIA = (-190, 110, -70), (0, 60, -150)       # dove stanno zampa dietro e pancia rispetto al centro del bordo


def libero(t, x, y, piega, punto):
    """1 dove il guscio non copre quel punto del corpo."""
    k = ("dav", round(float(piega), 2), punto)
    if k not in _solidi:
        _solidi[k] = np.repeat(S.davanti(piega, punto)[..., None], 4, 2)
    q = P.Tela.__new__(P.Tela); q.__dict__.update(t.__dict__); q.o = np.zeros_like(t.o); q.c = {"_solido": _solidi[k]}; q.metti("_solido", cx=x, cy=y, scala=1 / S.K); return 1 - q.o[..., 3]


def figura(t, **k):
    """busto: spostamento e giro attorno all'anca; gc: centro del bordo del guscio; testa: rispetto a dov'e' in piedi; capo: attacco e giro; braccia e gambe: spostamento e giro attorno al loro perno. Tutto sullo schermo."""
    c = {**FERMA, **k}; B = attorno(*AN, *c["busto"]); A = attorno(*PERNO_T, *c["testa"]); g, pi = c["gc"], c["piega"]; pz = lambda n, q, clip=None: t.metti(n, attorno(*P0[n]["perno"], *q), clip=clip); t.ombra(c["ombra"][0], 1280, c["ombra"][1], 42, .62)
    x, y, r = c["capo"]; capo = lambda q=None: t.metti("sciarpa_capo", M(x, y, r) @ M(-322, -706), cx=322, cy=868, scala=kT, clip=q)
    if c["terra"]:                                        # a terra: il corpo e' dentro il guscio
        t.ombra(g[0], 1262, 330, 30, .55); pz("coda", c["coda"])
        if c["zampe"]:
            pz("gamba_v", c["gv"], libero(t, *g, pi, P_ZAMPA))
        if c["versione"] == "A":
            guscio(t, *g, pi)
        D = M(c["testa"][0], c["testa"][1] - 552); capo()
        if c["zampe"]:
            pz("braccio_l", c["bl"]); pz("braccio_v", c["bv"])
        if c["versione"] == "A":
            pezzo_g(t, "_cuscino", cuscino, D)
        P.accessorio(t, A, c["acc"], True); t.metti("testa", A); P.accessorio(t, A, c["acc"]); P.viso(t, A, c["occhi"], c["bocca"])
        if c["versione"] == "B":
            sotto = 1 - SOTTO(t, A); berretto(t, *g, pi); capo(sotto); pezzo_g(t, "_cuscino", cuscino, D, clip=sotto)
        return
    pz("gamba_l", c["gl"]); pz("coda", c["coda"])
    if pi > 0:
        guscio(t, *g, pi); pz("braccio_l", c["bl"]); t.metti("corpo", B, clip=t.maschera(BUSTO, B) * libero(t, *g, pi, P_PANCIA))
    else:
        pz("braccio_l", c["bl"]); t.metti("corpo", B)
    if pi > 30:
        pz("gamba_v", c["gv"], libero(t, *g, pi, P_ZAMPA)); capo(); pz("braccio_v", c["bv"])
    else:
        capo(); pz("braccio_v", c["bv"])
    t.metti("sciarpa_fascia", M(*c["testa"][:2]) @ attorno(547, 690, 0, 0, c["testa"][2] * .5), cx=547, cy=698, scala=kT); P.accessorio(t, A, c["acc"], True); t.metti("testa", A); P.accessorio(t, A, c["acc"]); P.viso(t, A, c["occhi"], c["bocca"])
    if pi <= 30:
        pz("gamba_v", c["gv"])


def SOTTO(t, A):
    """Dove c'e' la testa."""
    q = P.Tela.__new__(P.Tela); q.__dict__.update(t.__dict__); q.o = np.zeros_like(t.o); q.metti("testa", A); return q.o[..., 3]


DORME = dict(testa=(70, 552, 4), gc=(340, 1120), piega=S.FINE, coda=(-118, 92, 4), capo=(486, 1250, 85), occhi="chiuso", terra=True, zampe=False, ombra=(460, 620))
POSE = {
    "in_piedi": dict(),
    "gambe_piegate": dict(testa=(26, 128, 5), busto=(4, 92, 5), piega=14., gc=(368, 950), bv=(26, 100, -14), bl=(26, 104, -10), gv=(-16, 0, 0), gl=(14, 0, 0), coda=(-12, 66, -6), capo=(345, 826, 10), occhi="chiuso"),
    "corpo_inclinato": dict(testa=(86, 322, 9), busto=(34, 92, 10), piega=50., gc=(352, 1046), bv=(50, 270, 2), bl=(96, 262, 4), gv=(-120, 0, 0), gl=(20, 0, 0), coda=(-90, 74, -4), capo=(395, 1030, 44), occhi="chiuso", ombra=(470, 560)),
    "mento_a_terra": {**DORME, "zampe": True, "bv": (-34, 338, 42), "bl": (142, 392, -50), "gv": (-160, 0, 0)},
    "dorme_a": DORME,
    "dorme_mascherina": {**DORME, "acc": "mascherina"}, "dorme_cappuccio": {**DORME, "acc": "cappuccio"},
    "dorme_b": {**DORME, "versione": "B", "gc": (346, 1118)},
}
if __name__ == "__main__":
    pezzi, out, luce = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[4:] or POSE:
        t = P.Tela(.6, -260, 0, 1140, 1360, luce, pezzi, 2); figura(t, **POSE[n]); im = t.fine(); im.save(os.path.join(out, "%s_%s.png" % (n, luce))); print(n, im.size)
