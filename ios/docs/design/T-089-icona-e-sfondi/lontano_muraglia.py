"""I piani lontani della Grande Muraglia (T-089): `citta` (le colline vicine con la Muraglia che ci corre sopra), `monte` (la cresta di T-077, piu' bassa) e `vetta`, il monumento: il monte grande
con la torre in cima e la Muraglia che sale a serpentina. python lontano_muraglia.py [luci] -> t089/muraglia/{citta,monte,vetta}-<luce>.png. Solo natura e Muraglia; niente case, niente lago."""
import inspect, os, sys
sys.dont_write_bytecode = True
import numpy as np
import venezia_t077 as V, muraglia_t077 as Q
from fogli import rendi, scrivi, accendi, T
LARGA, ALTA, PIEDE = 340.0, 302.0, 296.0
K = 1.95                                                                                 # la Muraglia di mezzo e' disegnata a scala 1 e poi ingrandita: cosi' anche i tratti crescono


def gruppo(f, k, disegna, x=0.0, y=0.0):
    v = V.Foglio(41); disegna(v); t = '<g transform="translate(%.2f %.2f) scale(%.3f)">%%s</g>' % (x, y, k); f.g.append(t % "".join(v.g)); f.l.append(t % "".join(v.l)) if v.l else None


COLLI = [(-20, 392), (70, 372), (160, 404), (250, 382), (330, 352), (420, 392), (510, 410), (600, 380), (690, 356), (780, 396), (870, 408), (960, 372), (1050, 350), (1140, 392), (1230, 404), (1320, 368), (1440, 388)]
VICINI = [(-20, 470), (60, 452), (150, 484), (250, 458), (350, 490), (450, 462), (560, 488), (660, 456), (770, 492), (870, 464), (980, 490), (1080, 456), (1180, 488), (1290, 460), (1440, 484)]
TORRI = [(330, 1.08), (690, 1.08), (1050, 1.08), (1330, .92)]


def citta(larga=1413, basso=603):
    f = V.Foglio(31); r = f.r; Y = Q.colline(f, COLLI, "lo", "#f7fbff", "#c3daf0", "#a9c6e4", basso)
    for x in np.arange(12, larga, 21.0):                                                  # il bosco rado sui fianchi, sotto la Muraglia
        z = x + r.uniform(-7, 7); h = r.uniform(24, 40); y = Y(z) + r.uniform(46, 74); Q.pino(f, z, y, h)
    for x, w in ((130, 30), (292, 24), (476, 32), (735, 26), (905, 32), (1176, 28), (1372, 24)): Q.roccia(f, x, Y(x) + 44, w, w * .62)
    via = [(x / K, (Y(x) + 5) / K, 1.0) for x in np.arange(-16, larga + 30, 34.0)]; gruppo(f, K, lambda v: Q.muro(v, via, 8.0, 11.0, 4.2)); [gruppo(f, K, lambda v: Q.torre(v, x / K, (Y(x) + 15) / K, s, 32, 25, 3)) for x, s in TORRI]
    Z = Q.colline(f, VICINI, "vi", "#ffffff", "#d3e4f5", "#c6daef", basso)
    for x in np.arange(6, larga, 47.0):
        n = int(r.integers(2, 4))
        for u in range(n): z = x + (u - (n - 1) / 2) * 17 + r.uniform(-3, 3); Q.pino(f, z, Z(z) + r.uniform(10, 26), r.uniform(44, 66))
    for x, w in ((108, 38), (300, 30), (505, 40), (715, 32), (925, 40), (1130, 34), (1240, 38)): Q.roccia(f, x, Z(x) + 12, w, w * .62)
    return "".join(f.g), "".join(f.l)


CIMA = [(0, 236), (26, 214), (52, 196), (76, 160), (98, 138), (118, 104), (138, 84), (152, 70), (188, 70), (204, 86), (226, 112), (246, 126), (268, 158), (292, 190), (316, 206), (340, 236)]
SU_1 = [(150, 74, .95), (126, 100, 1.0), (100, 140, 1.1), (74, 166, 1.2), (50, 200, 1.35), (18, 222, 1.5), (-14, 250, 1.6)]
SU_2 = [(190, 74, .95), (214, 102, 1.0), (244, 128, 1.1), (270, 162, 1.2), (296, 194, 1.35), (324, 214, 1.5), (356, 250, 1.6)]
SERPE = [(170, 78, 1.0), (196, 104, 1.12), (176, 126, 1.25), (134, 142, 1.4), (128, 166, 1.55), (176, 184, 1.75), (226, 202, 1.95), (222, 232, 2.2), (168, 262, 2.5), (130, 300, 2.8)]


def cresta():
    """La cresta di T-077 col solo muro in cima: le due serpentine, le loro torri e l'aquilone sono passati nei piani piu' vicini."""
    s = inspect.getsource(Q.cresta); a, b = s.index("    for z in (SERPE_1, SERPE_2):\n        muro"), s.index("    torre(f, 300, 254"); s = s[:a] + '    torre(f, 300, 254, .98); torre(f, 646, 260, .98, capra_su=True); return "".join(f.g), "".join(f.l)\n'; q = dict(vars(Q)); exec(s, q); return q["cresta"]()


def vetta():
    """Il monumento: si vede tutto il giorno. La cima resta a 6 punti dall'orlo di sopra."""
    f = V.Foglio(19); C = Q.C; r = f.r; s = "M0 302L" + "L".join("%.1f %.1f" % p for p in CIMA) + "L340 302Z"; f.g.append('<defs><linearGradient id="vt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#e6f1fb"/><stop offset="1" stop-color="#bcd6ef"/></linearGradient><clipPath id="cv"><path d="%s"/></clipPath></defs>' % s); f.p(s, "url(#vt)", 1.0, col=C); f.g.append('<g clip-path="url(#cv)">')
    for x, y, w, h, p in ((62, 184, 46, 150, 20), (104, 134, 44, 170, 16), (150, 84, 30, 90, -22), (196, 80, 58, 210, 42), (236, 122, 56, 180, 34), (284, 182, 50, 130, 22), (150, 190, 44, 120, 14)):   # costoni in ombra
        n = 9; t = np.linspace(0, 1, n); filo = [(x + p * u + (4.6 if k % 2 else -2.6) * (u > 0), y + h * u) for k, u in enumerate(t)]; fianco = [(x + p * u + w * u ** .8 * (.72 + .28 * (k % 2)) + 2, y + h * min(1, u * 1.02 + (.05 if k % 2 else 0))) for k, u in enumerate(t)]; f.p(Q.PT(filo + fianco[::-1]), "#a3c3e4", 0); f.p("M" + "L".join("%.1f %.1f" % e for e in filo), w=.9, col="#54779f")
    for _ in range(26): x = r.uniform(20, 320); y = r.uniform(120, 290); w = r.uniform(6, 15); f.p("M%.1f %.1fl%.1f -3.8l%.1f 1.6l%.1f 4l%.1f 1.8Z" % (x, y, w * .35, w * .35, w * .3, -w * .6), "#7088ad", .45, col=C)
    vie = [Q.liscia(z, 60)[:, :2] for z in (SU_1, SU_2, SERPE)]
    for _ in range(80):
        x, y = r.uniform(14, 326), r.uniform(120, 290); k = .55 + .5 * (y - 120) / 170
        if min(np.hypot(*(v - (x, y - 7)).T).min() for v in vie) > 20 and y > np.interp(x, *zip(*CIMA)) + 24: f.p("M%.1f %.1fl%.1f %.1fl%.1f %.1fZ" % (x - 7 * k, y, 7 * k, -20 * k, 7 * k, 20 * k), "#4d8474", .5, col=C); f.p("M%.1f %.1fl%.1f %.1fl%.1f %.1fl%.1f %.1fl%.1f %.1fZ" % (x - 3.4 * k, y - 10.5 * k, 3.4 * k, -9.8 * k, 3.4 * k, 9.8 * k, -2.0 * k, -2.0 * k, -2.0 * k, 2.6 * k), Q.NEVE, .36, col=C)
    f.g.append("</g>"); Q.muro(f, SU_1, 8.4, 12); Q.muro(f, SU_2, 8.4, 12); Q.muro(f, SERPE, 8.4, 11); Q.torre(f, 130, 176, 1.3, 25, 24, 2)
    Q.torre(f, 162, 84, 2.05, 28, 25.5, 3); return "".join(f.g), "".join(f.l)


if __name__ == "__main__":
    os.makedirs(T + "muraglia", exist_ok=True); g, l = citta(); A, AL = rendi(g, "mriva", 1413), rendi(l, "mriva-l", 1413); g, l = cresta(); sotto = lambda q: '<g transform="translate(0 34)">%s</g>' % q; F, FL = rendi(sotto(g), "mcresta", 846.333), rendi(sotto(l), "mcresta-l", 846.333); g, l = vetta(); W, WL = [rendi(x, "mvetta%d" % i, LARGA)[:round(ALTA * 3)] for i, x in enumerate((g, l))]
    for q in sys.argv[1:] or ["giorno"]:
        scrivi(accendi(A, AL, q, .50, .19), "citta-" + q, T + "muraglia/"); z = accendi(F, FL, q, 1, .22, "A9D2F2"); z[1500:] = 0; scrivi(z, "monte-" + q, T + "muraglia/"); scrivi(accendi(W, WL, q, .50, .10, "A9D2F2"), "vetta-" + q, T + "muraglia/"); print(q, flush=True)
