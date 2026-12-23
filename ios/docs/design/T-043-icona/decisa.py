"""T-043, secondo giro: Slo decisa e calma, dagli esempi di William («Una cosa così»). Tutto a vettori, nessuna immagine dentro.
python decisa.py [A B C AC BC CC]   (la C in coda = con le ciglia)  ->  t043/<nome>.icon e t043/rese/"""
import math, sys
sys.dont_write_bytecode = True
import numpy as np, cv2
from icone import scrivi, svg, INK

PELLE, LUCE, OMBRA = "#FFE9D0", "#FFFCF4", "#D9B8A4"
ROSSO, ROSSO_L, ROSSO_S, ORLO, PANCIA, PANCIA_S, SUOLA = "#E5231B", "#FF5344", "#A9120D", "#F6D79B", "#FBD48D", "#D9A45F", "#4A4A55"
CREMA, BLU_N = "#FFF1DA", "#0B2A78"


def curva(p, t=1 / 6, chiusa=True):
    """Curva liscia che passa per i punti: Catmull-Rom scritta come Bezier."""
    p = np.array(p, float); n = len(p); g = (lambda i: p[i % n]) if chiusa else (lambda i: p[min(max(i, 0), n - 1)]); s = "M%.1f,%.1f" % tuple(p[0])
    for i in range(n if chiusa else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); s += " C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (*(b + (c - a) * t), *(c - (d - b) * t), *c)
    return s + (" Z" if chiusa else "")


def campiona(p, k=12):
    p = np.array(p, float); n = len(p); o = []
    for i in range(n):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]; q, r = b + (c - a) / 6, c - (d - b) / 6
        for t in np.linspace(0, 1, k, False):
            o.append((1 - t) ** 3 * b + 3 * (1 - t) ** 2 * t * q + 3 * (1 - t) * t * t * r + t ** 3 * c)
    return np.float32(o)


class Disegno:
    def __init__(self, tratto):
        self.w = tratto; self.s = ""; self.d = ""; self.n = 0

    def pezzo(self, p, base, dentro="", w=None):
        """Forma piena, quello che le sta dentro (ritagliato), poi il contorno."""
        self.n += 1; c = curva(p); k = "c%d" % self.n
        self.d += '<clipPath id="%s"><path d="%s"/></clipPath>' % (k, c)
        self.s += '<path d="%s" fill="%s"/><g clip-path="url(#%s)">%s</g><path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (c, base, k, dentro, c, INK, w or self.w)

    def tondo(self, p, sposta, luce=(-8, 12), retino=None, w=None):
        """Pelle: ombra sotto, base spostata in su, filo di luce in alto, retino dal lato in ombra."""
        c = curva(p); x, y = sposta
        s = '<path d="%s" fill="%s" transform="translate(%g,%g)"/>' % (c, LUCE, x, y) + '<path d="%s" fill="%s" transform="translate(%g,%g)"/>' % (c, PELLE, x + luce[0], y + luce[1])
        self.pezzo(p, OMBRA, s + (punti(p, *retino) if retino else ""), w)


def punti(p, passo, dove, largo, rmax, ang=28):
    """Retino: puntini su una griglia girata, grandi al bordo in ombra e via via piu' piccoli. dove = direzione dell'ombra in gradi."""
    q = campiona(p); m = q.mean(0); u = np.array([math.cos(math.radians(dove)), math.sin(math.radians(dove))]); mx = ((q - m) @ u).max(); s = ""
    a = math.radians(ang); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    for i in range(-60, 61):
        for j in range(-60, 61):
            z = m + R @ np.array([(i + (j % 2) / 2) * passo, j * passo * .87]); d = cv2.pointPolygonTest(q.reshape(-1, 1, 2), (float(z[0]), float(z[1])), True)
            t = (((z - m) @ u) - (mx - largo)) / largo
            if d > passo * .2 and t > 0:
                r = rmax * min(1, t * 1.25) ** .7
                if r > rmax * .28:
                    s += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (*z, r, INK)
    return s


def trasf(p, k, x, y, rot=0):
    a = math.radians(rot); c, s = math.cos(a), math.sin(a)
    return [(x + k * (c * q[0] - s * q[1]), y + k * (s * q[0] + c * q[1])) for q in p]


# ---- la testa, centrata in (0,0), larga circa 1000: il muso guarda a destra e un po' in su
TESTA = [(-500, 70), (-478, -90), (-392, -238), (-250, -338), (-70, -385), (120, -372), (292, -300), (420, -180), (492, -30), (498, 130), (436, 268), (318, 350), (160, 372), (-20, 345), (-200, 296), (-360, 238), (-462, 160)]


def testa(D, k, x, y, rot, occhio, ciglia, w=None, passo=30, rmax=8.6, largo=250, bocca=(338, 128)):
    T = lambda p: trasf(p, k, x, y, rot)
    D.tondo(T(TESTA), (20 * k, -92 * k), (-14 * k, 20 * k), (passo, 180 + rot - 14, largo * k, rmax), w)
    s = ""
    lucido = T([(150, -300), (232, -286), (330, -222), (400, -128), (404, -88), (366, -92), (268, -150), (178, -232)])
    s += '<path d="%s" fill="%s"/>' % (curva(lucido), LUCE)
    if occhio == "pieno":                      # palpebra dritta che scende appena verso il muso: decisa, non arrabbiata
        e = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % tuple(np.ravel(T([(-196, -66), (-60, -52), (90, -34), (208, -14), (226, -10), (226, 4), (212, 16), (120, 86), (-120, 74), (-196, -66)])))
        c = [((-120, -48), (-286, -132), 20), ((-120, -22), (-276, -40), 19)]
    else:                                       # fessura sottile, a riposo
        e = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % tuple(np.ravel(T([(-170, -14), (-60, -62), (90, -66), (212, -46), (110, 8), (-60, 10), (-170, -14)])))
        c = [((-70, -30), (-246, -92), 17), ((-80, -14), (-250, -6), 15)]
    s += '<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"/>' % (e, INK, INK, 12 * k)
    if ciglia:
        for a, b, g in c:
            a, b = np.array(a, float), np.array(b, float); n = (b - a) / np.hypot(*(b - a)); o = np.array([-n[1], n[0]]); m = (a + b) / 2 + o * 14
            s += '<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"/>' % (*np.ravel(T([a + o * g, m + o * g * .4, b, m - o * g * .7, a - o * g])), INK, INK, 7 * k)
    g = T([(-168, 142)])[0]; s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(%g %.1f %.1f)" fill="#F5322B"/>' % (*g, 122 * k, 68 * k, rot + (0 if occhio == "pieno" else -4), *g)
    bx, by = bocca; b = T([(bx - 66, by - 34), (bx - 34, by + 30), (bx + 36, by + 38), (bx + 80, by - 2)])
    s += '<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (*np.ravel(b), INK, 26 * k)
    D.s += s


def linea(p, w, col=INK, chiusa=False):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round"/>' % (curva(p, chiusa=chiusa), col, w)


# ---- il corpo che sale: coordinate dell'icona A
GUSCIO = [(372, 560), (262, 596), (176, 682), (140, 790), (160, 888), (232, 944), (340, 940), (430, 880), (460, 720), (440, 600)]
PLACCHE = [[(300, 700), (372, 690)], [(300, 700), (246, 640), (228, 606)], [(300, 700), (262, 790)], [(262, 790), (168, 782), (130, 780)], [(262, 790), (300, 872)], [(300, 872), (250, 930), (238, 960)], [(300, 872), (400, 868)], [(372, 690), (420, 600)]]


def corpo(D, k, x, y):
    T = lambda p: trasf(p, k, x, y); w = D.w
    orlo = T([(q[0] + 34, q[1] + 6) for q in GUSCIO]); D.pezzo(orlo, ORLO)                                                                          # il bordo crema del guscio
    g = T(GUSCIO); D.pezzo(g, ROSSO_S, '<path d="%s" fill="%s" transform="translate(%g,%g)"/>' % (curva(g), ROSSO, 10 * k, -46 * k) + '<path d="%s" fill="%s"/>' % (curva(T([(250, 612), (190, 672), (164, 742), (196, 752), (232, 700), (270, 640)])), ROSSO_L) + "".join(linea(T(q), 16 * k) for q in PLACCHE))
    p = T([(452, 560), (590, 590), (706, 612), (752, 700), (736, 800), (640, 890), (500, 940), (412, 930), (398, 820), (412, 680)])
    D.pezzo(p, PANCIA_S, '<path d="%s" fill="%s" transform="translate(%g,%g)"/>' % (curva(p), PANCIA, 26 * k, -50 * k) + "".join(linea(T(q), 9 * k, "#8A5A24") for q in ([(400, 720), (560, 690), (760, 712)], [(390, 800), (520, 770), (640, 770)], [(672, 600), (706, 690), (706, 800)])))
    D.tondo(T([(128, 1010), (196, 940), (262, 866), (350, 838), (424, 868), (430, 930), (376, 990), (330, 1046), (262, 1078), (176, 1080), (126, 1056)]), (6 * k, -20 * k), (4 * k, 10 * k))   # gamba dietro
    gamba = T([(470, 880), (492, 800), (560, 742), (650, 722), (724, 748), (788, 776), (796, 830), (764, 920), (700, 990), (610, 1018), (548, 1006), (486, 950)]); gamba = [(a + 40 * k, b - 52 * k) for a, b in gamba]
    D.tondo(gamba, (12 * k, -20 * k), (-2 * k, 12 * k), (24 * k, 175, 120 * k, 6 * k))
    s = T([(780, 780), (796, 838), (760, 928), (696, 992), (600, 1016), (578, 976), (606, 894), (668, 818), (736, 778)]); s = [(a + 40 * k, b - 52 * k) for a, b in s]
    D.pezzo(s, SUOLA, "".join(linea([(a + 40 * k, b - 52 * k) for a, b in T(q)], 13 * k, "#22222A") for q in ([(640, 850), (800, 800)], [(600, 914), (790, 852)], [(580, 976), (770, 912)])))
    D.tondo(T([(470, 572), (546, 580), (572, 628), (538, 702), (470, 766), (404, 802), (334, 802), (286, 762), (288, 706), (336, 640), (404, 592)]), (12 * k, -20 * k), (-4 * k, 12 * k), (24 * k, 185, 110 * k, 6 * k))   # braccio vicino


def strisce(q):
    return "".join('<path d="M%s Z" fill="%s"/>' % (" L".join("%g,%g" % p for p in z), CREMA) for z in q)


VEL = [[(-20, 330), (150, 214), (430, 40), (330, 160), (180, 262), (250, 232), (60, 372), (-20, 440)], [(60, 190), (250, 60), (330, 20), (180, 130)], [(-20, 560), (70, 470), (30, 560), (-20, 610)], [(800, 130), (960, 20), (1044, -20), (1044, 70), (930, 90)]]


def cammina(ciglia=False):
    D = Disegno(30); corpo(D, .93, 62, -14); testa(D, .66, 566, 334, -4, "fessura", ciglia, w=36, passo=23, rmax=6.6)
    cerchi = [(-30, 470, 90), (60, 420, 96), (160, 452, 74), (236, 486, 50)]
    nube = "".join('<circle cx="%d" cy="%d" r="%d" fill="#fff"/>' % c for c in cerchi) + '<rect x="-60" y="450" width="346" height="86" rx="43" fill="#fff"/>'
    bordo = [(-40, 1000), (190, 968), (420, 942), (640, 900), (830, 836), (1064, 760)]; su = lambda d: " L".join("%d,%d" % (x, y + d) for x, y in bordo)
    sasso = '<path d="M%s V1074 H-40 Z" fill="#8B7A73"/><path d="M%s L%s Z" fill="#F1D3A4"/><path d="M868,880 L820,960 L846,1060 M590,962 L560,1060" fill="none" stroke="%s" stroke-width="18" stroke-linejoin="round"/><path d="M%s" fill="none" stroke="%s" stroke-width="32" stroke-linejoin="round"/>' % (su(0), su(0), " L".join("%d,%d" % (x, y + 50) for x, y in bordo[::-1]), INK, su(0), INK)
    scrivi("A-cammina" + "-ciglia" * ciglia, ("#0B56D9", "#4FB4FF"), ("#0A1848", "#25479C"), [("Slo", [("slo.svg", svg(D.s, D.d), None)], .3), ("Roccia", [("roccia.svg", svg(sasso), {"": 1, "dark": .85, "tinted": .45})], 0), ("Nuvola", [("nuvola.svg", svg(nube), {"": 1, "dark": .22, "tinted": .25})], 0)])


def muso(ciglia=False):
    D = Disegno(38); q = [(330, 560), (170, 590), (40, 690), (-40, 830), (-60, 1100), (560, 1100), (610, 900), (520, 660)]
    D.pezzo([(a + 62, b + 14) for a, b in q], ORLO)
    D.pezzo(q, ROSSO_S, '<path d="%s" fill="%s" transform="translate(16,-60)"/>' % (curva(q), ROSSO) + '<path d="%s" fill="%s"/>' % (curva([(196, 616), (92, 680), (22, 778), (50, 800), (120, 730), (214, 668)]), ROSSO_L)
            + "".join(linea(z, 24) for z in ([(120, 830), (290, 800)], [(120, 830), (40, 770), (-60, 730)], [(120, 830), (90, 940), (40, 1060)], [(290, 800), (340, 690), (420, 600)], [(290, 800), (400, 900)], [(400, 900), (360, 1060)], [(400, 900), (520, 880), (650, 884)])))
    testa(D, .79, 556, 440, 4, "pieno", ciglia, w=44, passo=29, rmax=8.6, bocca=(318, 150))
    scrivi("B-muso" + "-ciglia" * ciglia, ("#0A2F96", "#0A1E5E"), ("#0A1238", "#050818"), [("Slo", [("slo.svg", svg(D.s, D.d), None)], .3), ("Linee", [("linee.svg", svg(strisce(VEL)), {"": 1, "dark": .8, "tinted": .45})], 0)])


def insieme(ciglia=False):
    D = Disegno(32); corpo(D, .82, 138, 104); testa(D, .745, 560, 382, -3, "pieno", ciglia, w=40, passo=26, rmax=7.6)
    scrivi("C-insieme" + "-ciglia" * ciglia, ("#0D47C4", "#0A2A80"), ("#0A1238", "#0A1A4C"), [("Slo", [("slo.svg", svg(D.s, D.d), None)], .3), ("Linee", [("linee.svg", svg(strisce(VEL + [[(-20, 800), (120, 720), (80, 800), (-20, 870)], [(1044, 640), (930, 730), (1044, 720)]])), {"": 1, "dark": .8, "tinted": .45})], 0)])


if __name__ == "__main__":
    for a in sys.argv[1:] or ["A", "B", "C", "BC"]:
        dict(A=cammina, B=muso, C=insieme)[a[0]](len(a) > 1)
