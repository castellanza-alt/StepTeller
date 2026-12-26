#!/usr/bin/env python3
"""Slo da fumetto, ferma (T-036 settimo giro): in piedi (tre pose) e a quattro zampe, una vignetta, la Home.

  python3 build_fumetto.py -> slo-fumetto/scene.rml e svg/*.svg
  tavole 600x600: piedi-tre-quarti, piedi-lato, piedi-saluto, quattro-zampe; vignetta 600x760; home-giorno, home-notte 786x600

Il tratto: ogni segno a china e' una "pennellata", un poligono che parte a punta, ingrossa e torna a punta;
il volume viene da neri pieni (falce nera dentro il pezzo), tratteggio incrociato che segue la forma e retino.
Vincolo per animare: ogni pezzo mobile e' un gruppo con la sua forma, il suo contorno e le sue ombre RITAGLIATE
dentro la forma; nessuna ombra sta a cavallo di due pezzi. Spazio 1200, tavola 600. In Rive il primo fratello sta sopra.
"""
import os, sys, math
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "rive")); sys.path.insert(0, os.path.join(QUI, "..", "manga"))
import build_slo as B
import build_manga as M
from build_slo import G, S, ell, liscia, fill, tratto
from build_manga import aperto, poligono, retino, falce, pezzo

class Tema(M.Tema):
    def __init__(s, nome):
        super().__init__(nome)
        s.bianco = "FFFFFF"            # testa bianca anche di notte; le linee di Slo di notte sono il blu della carta

# ---------- la pennellata ----------
def campiona(pts, per=7):
    v = liscia(pts, k=0.2, chiusa=False)["v"]; out = []
    for i in range(len(v) - 1):
        a, b = v[i], v[i + 1]
        p = [(a[0], a[1]), (a[0] + a[4], a[1] + a[5]), (b[0] + b[2], b[1] + b[3]), (b[0], b[1])]
        for j in range(per):
            t = j / per; m = 1 - t
            out.append(tuple(m**3 * p[0][c] + 3 * m * m * t * p[1][c] + 3 * m * t * t * p[2][c] + t**3 * p[3][c] for c in (0, 1)))
    return out + [(v[-1][0], v[-1][1])]

def pennellata(pts, w, punte=(1, 1), per=7):
    P = campiona(pts, per); n = len(P); sx, dx = [], []
    for i, (x, y) in enumerate(P):
        u = i / (n - 1)
        a = math.sin(math.pi / 2 * min(1, u / 0.45)) ** 0.8 if punte[0] else 1
        b = math.sin(math.pi / 2 * min(1, (1 - u) / 0.45)) ** 0.8 if punte[1] else 1
        h = w / 2 * min(a, b)
        p, q = P[max(0, i - 1)], P[min(n - 1, i + 1)]
        tx, ty = q[0] - p[0], q[1] - p[1]; l = math.hypot(tx, ty) or 1
        sx.append((x - ty / l * h, y + tx / l * h)); dx.append((x + ty / l * h, y - tx / l * h))
    return poligono(sx + dx[::-1])

def arco(rx, ry, a0, a1, f=1.0, n=5, cx=0, cy=0):
    return [(cx + rx * f * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + ry * f * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]

def china(nome, C, tratti, clip=None, col=None, x=0, y=0, rot=0):
    return S(nome, tratti, [fill(col or C.china)], clip=clip, x=x, y=y, rot=rot)

def incrociato(C, nome, forma, rx, ry, a0, a1, w=8, giri=(0.93, 0.84, 0.75), cx=0, cy=0):
    """Tratteggio che segue la forma: un ventaglio di pennellate corte dal bordo verso dentro, lunghe al centro
    dell'ombra e corte ai lati. (Incrociato con archi paralleli al bordo sembrava una cucitura sul viso: tolto.)"""
    t, n = [], int((a1 - a0) / 4.5)
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; k = math.sin(math.pi * i / n) ** 0.7
        f = 0.985 - (1 - giri[-1]) * 0.85 * k * (0.75 + 0.25 * math.sin(i * 2.1))
        t.append(pennellata([arco(rx, ry, a, a, 1.0, 2, cx, cy)[0], arco(rx, ry, a + 5, a + 5, f, 2, cx, cy)[0]], w, punte=(0, 1)))
    return china(nome, C, t, clip=forma["id"])

def nero_a_falce(C, nome, forma, geom, col, w, h, off):
    """Ombra nera piena dentro il pezzo: la forma in nero e sopra un'ellisse del colore del pezzo, spostata verso la luce."""
    return [S(f"{nome}-luce", [ell(w, h)], [fill(col)], x=off[0], y=off[1], clip=forma["id"]),
            S(f"{nome}-nero", [geom], [fill(C.china)])]

# ---------- viso ----------
def occhio(C, nome, x, y, rx, ry, lato, chiuso=False):
    if chiuso:   # occhi chiusi contenti: un arco spesso e le ciglia
        t = [pennellata(arco(rx, ry * 0.55, 200, 340, 1.0, 6), 24)]
        t += [pennellata([(lato * rx * bx, -ry * by), (lato * rx * (bx + ex), -ry * (by + ey))], 13, punte=(0, 1)) for bx, by, ex, ey in [(0.92, 0.22, 0.42, 0.10), (0.78, 0.40, 0.36, 0.34), (0.5, 0.52, 0.18, 0.44)]]
        return G(nome, x, y, [china(f"{nome}-chiuso", C, t)])
    nero = S(f"{nome}-nero", [ell(rx * 2, ry * 2)], [fill(C.china)])
    luci = [S(f"{nome}-luce-grande", [ell(rx * 0.92, rx * 1.06)], [fill(C.luce)], x=-rx * 0.26, y=-ry * 0.36, rot=-0.35),
            S(f"{nome}-luce-media", [ell(rx * 0.40, rx * 0.40)], [fill(C.luce)], x=rx * 0.40, y=ry * 0.36),
            S(f"{nome}-luce-piccola", [ell(rx * 0.17, rx * 0.17)], [fill(C.luce)], x=-rx * 0.46, y=ry * 0.44),
            china(f"{nome}-bordo-luce", C, [pennellata(arco(rx, ry, 35, 145, 0.80, 6), 8)], col=C.luce, clip=nero["id"])]
    riflesso = retino(f"{nome}-riflesso", nero, C.luce, lambda px, py: 0 if py < ry * 0.2 else min(1, 0.3 + (py - ry * 0.2) / (ry * 0.6)), rx * 1.1, passo=17, rmax=4.6)
    est = lato
    palpebra = [pennellata([(-est * rx * 0.98, -ry * 0.40), (-est * rx * 0.62, -ry * 0.90), (0, -ry * 1.07), (est * rx * 0.72, -ry * 0.88), (est * rx * 1.12, -ry * 0.44), (est * rx * 1.34, -ry * 0.40)], 30, punte=(1, 1), per=6)]
    ciglia = [pennellata([(est * rx * bx, -ry * by), (est * rx * (bx + ex * 0.6), -ry * (by + ey * 0.5)), (est * rx * (bx + ex), -ry * (by + ey + 0.06))], 15, punte=(0, 1))
              for bx, by, ex, ey in [(1.02, 0.52, 0.50, 0.14), (0.86, 0.76, 0.40, 0.36), (0.60, 0.94, 0.22, 0.44)]]
    sotto = [pennellata(arco(rx, ry, 20 if est > 0 else 110, 70 if est > 0 else 160, 1.10, 4), 7)]
    sopracciglio = [pennellata([(-rx * 0.5, -ry * 1.52), (0, -ry * 1.66), (rx * 0.5, -ry * 1.56)], 10)]
    return G(nome, x, y, [china(f"{nome}-palpebra", C, palpebra + ciglia + sotto), china(f"{nome}-sopracciglio", C, sopracciglio)] + luci + [riflesso, nero])

def guancia(C, nome, x, y, w, h, clip=None):
    tr = [pennellata([(-w * 0.26 + i * w * 0.24, h * 0.24), (-w * 0.12 + i * w * 0.24, -h * 0.26)], 7) for i in range(3)]
    return G(nome, x, y, [china(f"{nome}-trattini", C, tr), S(f"{nome}-rosso", [ell(w, h)], [fill(C.rosso)], clip=clip)])

def bocca(C, aperta):
    if aperta:
        d = dict(k="path", chiusa=True, v=[(-48, 0, 0, 0, 0, 0), (48, 0, 0, 0, 0, 36), (0, 60, 30, 0, -30, 0), (-48, 0, 0, 36, 0, 0)])
        forma = S("bocca-forma", [d], [fill(C.china), tratto(C.china, 8)])
        return [S("bocca-lingua", [ell(60, 42)], [fill(C.rosso)], y=52, clip=forma["id"]), forma]
    return [china("bocca-forma", C, [pennellata([(-36, -6), (-20, 14), (0, 20), (20, 14), (36, -6)], 12)])]

def testa(C, x, y, vista, rot=0, aperta=False, chiusi=False):
    if vista == "tq":
        geom = liscia([(0, -250), (175, -205), (275, -60), (270, 95), (160, 215), (0, 245), (-160, 215), (-270, 95), (-275, -60), (-175, -205)], k=0.18)
        forma, cont = pezzo(C, "testa", geom, C.bianco, fine=8, grosso=10, sposta=(5, 8))
        viso = [occhio(C, "occhio-sinistro", -84, 44, 100, 116, -1, chiusi), occhio(C, "occhio-destro", 176, 40, 68, 108, +1, chiusi),
                guancia(C, "guancia-sinistra", -204, 178, 92, 54, clip=forma["id"]), guancia(C, "guancia-destra", 250, 166, 60, 52, clip=forma["id"]),
                G("bocca", 62, 190, bocca(C, aperta))]
        ombre = [incrociato(C, "testa-tratteggio", forma, 275, 248, 96, 176)]
    else:
        geom = liscia([(0, -230), (170, -180), (250, -40), (235, 110), (120, 210), (-30, 228), (-180, 185), (-250, 60), (-240, -80), (-150, -190)], k=0.18)
        forma, cont = pezzo(C, "testa", geom, C.bianco, fine=8, grosso=10, sposta=(5, 8))
        viso = [occhio(C, "occhio", 56, 30, 86, 108, -1, chiusi), guancia(C, "guancia", -110, 140, 92, 56),
                G("bocca", 70, 176, bocca(C, aperta))]
        ombre = [incrociato(C, "testa-tratteggio", forma, 250, 228, 100, 178)]
    return G("testa", x, y, viso + ombre + [forma, cont], rot=math.radians(rot))

# ---------- corpo ----------
def guscio(C, x, y, tipo, rot=0):
    """Rosso, con bordo, falce nera, retino di passaggio e piastre in rilievo disegnato."""
    if tipo == "zaino":      # in piedi: sulla schiena
        pts = [(0, -215), (125, -160), (165, 0), (120, 160), (0, 210), (-115, 172), (-180, 20), (-125, -150)]
        w, h, centro, r, off = 350, 430, (-50, -20), 78, (30, -34)
    elif tipo == "tq":
        pts = [(-230, 60), (-225, -70), (-140, -185), (0, -225), (150, -185), (235, -60), (235, 70), (150, 150), (0, 172), (-150, 150)]
        w, h, centro, r, off = 470, 400, (-50, -40), 84, (34, -36)
    geom = liscia(pts, k=0.18)
    forma, cont = pezzo(C, "guscio", geom, C.rosso, fine=8, grosso=10, sposta=(5, 8))
    bordo, bordo_c = pezzo(C, "guscio-bordo", liscia([(px * 1.11, py * 1.10 + 6) for px, py in pts], k=0.18), C.rosso, fine=8, grosso=10, sposta=(5, 8))
    passo = r * math.sqrt(3); linee, luci, graffi = [], [], []
    for cx, cy in [centro] + [(centro[0] + passo * math.cos(math.radians(a)), centro[1] + passo * math.sin(math.radians(a))) for a in (30, 90, 150, 210, 270, 330)]:
        v = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        linee += [pennellata([v[i], v[i + 1]], 13, per=4) for i in range(3)] + [pennellata([v[i], v[(i + 1) % 6]], 13, per=4) for i in range(3, 6)]
        luci.append(pennellata(arco(r, r, 195, 265, 0.66, 4, cx, cy), 11))
        graffi += [pennellata([(cx + r * 0.20 + i * 13, cy + r * 0.52 - i * 9), (cx + r * 0.42 + i * 13, cy + r * 0.26 - i * 9)], 6) for i in range(3)]
    tono = retino("guscio-retino", forma, C.china, falce(off[0] * 1.5, off[1] * 1.5, w * 0.44, h * 0.44, forza=6), max(w, h) * 0.6, passo=26, rmax=8)
    k = [china("guscio-luci", C, luci, clip=forma["id"], col=C.luce), china("guscio-graffi", C, graffi, clip=forma["id"]),
         china("guscio-piastre", C, linee, clip=forma["id"]), tono] + nero_a_falce(C, "guscio", forma, geom, C.rosso, w * 0.99, h * 0.99, off)
    return G("guscio", x, y, k + [forma, cont, bordo, bordo_c], rot=math.radians(rot))

def arto(C, nome, x, y, rot, pts, dita, s=1.0, lontano=False):
    geom = liscia(pts, k=0.2)
    forma, cont = pezzo(C, nome, geom, C.bianco, fine=8, grosso=9, sposta=(4, 7))
    lung = max(p[1] for p in pts)
    k = [china(f"{nome}-dita", C, [pennellata([(dx, lung - 30), (dx, lung - 2)], 8, punte=(1, 0)) for dx in dita]),
         china(f"{nome}-tratteggio", C, [pennellata([(-70 + i * 4, 20 + i * 24), (-22 + i * 4, 44 + i * 24)], 7) for i in range(4 if not lontano else 6)], clip=forma["id"])]
    return G(nome, x, y, k + [forma, cont], rot=math.radians(rot), sx=s, sy=s)

BRACCIO = [(-36, -34), (36, -34), (46, 48), (42, 116), (0, 140), (-42, 116), (-46, 48)]
ZAMPA = [(-50, -48), (50, -48), (60, 46), (74, 112), (48, 142), (-48, 142), (-74, 112), (-60, 46)]
def braccio(C, nome, x, y, rot, **k): return arto(C, nome, x, y, rot, BRACCIO, (-14, 14), **k)
def zampa(C, nome, x, y, rot, **k): return arto(C, nome, x, y, rot, ZAMPA, (-22, 22), **k)

def busto(C, x, y, sx=1.0):
    """In piedi: il piastrone. Ombra nera del mento in alto (dentro il pezzo), righe del piastrone, tratteggio sul fianco."""
    pts = [(0, -150), (95, -120), (125, 0), (105, 110), (0, 150), (-105, 110), (-125, 0), (-95, -120)]
    geom = liscia(pts, k=0.18)
    forma, cont = pezzo(C, "busto", geom, C.bianco, fine=8, grosso=9, sposta=(4, 7))
    righe = [pennellata([(8, -70), (14, 20), (6, 128)], 8), pennellata([(-92, -4), (-30, 16), (10, 12), (70, 2), (112, -14)], 8), pennellata([(-84, 70), (-20, 90), (10, 88), (96, 62)], 7)]
    k = [china("busto-righe", C, righe, clip=forma["id"]), incrociato(C, "busto-tratteggio", forma, 125, 150, 100, 200, w=7, giri=(0.90, 0.76)),
         S("busto-ombra-mento", [ell(300, 120)], [fill(C.china)], y=-150, clip=forma["id"])]
    return G("busto", x, y, k + [forma, cont], sx=sx)

def pancia(C, x, y, w):
    forma, cont = pezzo(C, "pancia", ell(w, 150), C.bianco, fine=8, grosso=9, sposta=(4, 7))
    k = [china("pancia-tratteggio", C, [pennellata([(-w * 0.34 + i * w * 0.075, 66), (-w * 0.30 + i * w * 0.075, 26)], 7) for i in range(9)], clip=forma["id"]),
         S("pancia-ombra", [ell(w * 1.1, 90)], [fill(C.china)], y=-62, clip=forma["id"])]
    return G("pancia", x, y, k + [forma, cont])

def coda(C, x, y, rot=0):
    forma, cont = pezzo(C, "coda", liscia([(0, -34), (-100, 4), (0, 40), (30, 0)], k=0.2, angoli=(1,)), C.bianco, fine=8, grosso=9, sposta=(4, 7))
    return G("coda", x, y, [forma, cont], rot=math.radians(rot))

def terra(C, x, y, w, n=26):
    t = []
    for i in range(n):
        u = i / (n - 1); k = math.sin(math.pi * u) ** 0.6
        px = x - w / 2 + w * u
        t.append(pennellata([(px + 16 * k, y - 20 * k), (px - 22 * k - 4, y + 18 * k + 4)], 9))
    return china("ombra-tratteggio", C, t, col=C.linea)

def scintilla(C, nome, x, y, r):
    return china(nome, C, [pennellata([(-r, 0), (r, 0)], r * 0.42), pennellata([(0, -r * 1.3), (0, r * 1.3)], r * 0.42)], col=C.linea, x=x, y=y)

# ---------- pose ----------
def in_piedi(C, posa="ferma", terreno=True):
    saluto, festa = posa == "saluto", posa == "festa"
    p = []
    if saluto:
        p.append(china("saluto-archi", C, [pennellata(arco(120, 120, -62, -8, 1, 5, 900, 620), 12), pennellata(arco(165, 165, -58, -14, 1, 5, 900, 620), 10),
                                           pennellata([(980, 420), (1030, 380)], 10), pennellata([(1010, 470), (1070, 450)], 10)], col=C.linea))
        p.append(braccio(C, "braccio-destro", 742, 706, -128))          # sopra la testa: stacca dal guscio e dal muso
    if festa:
        p += [braccio(C, "braccio-destro", 742, 706, -138), braccio(C, "braccio-sinistro", 468, 706, 138)]
    p.append(testa(C, 600, 430, "tq", rot=4 if saluto else 0, aperta=saluto or festa, chiusi=festa))
    if not (saluto or festa): p.append(braccio(C, "braccio-destro", 712, 712, -20))
    if not festa: p.append(braccio(C, "braccio-sinistro", 498, 712, 22))
    p += [busto(C, 600, 772), zampa(C, "gamba-destra", 660, 900, -5, s=0.82), zampa(C, "gamba-sinistra", 545, 900, 5, s=0.82),
          guscio(C, 452, 728, "zaino", rot=-6), coda(C, 372, 905, rot=-20)]
    if terreno: p.append(terra(C, 600, 1026, 520))
    return p

def in_piedi_lato(C, terreno=True, linee=True):
    p = []
    if linee:
        p.append(china("linee-movimento", C, [pennellata([(60, y), (60 + l, y)], 12) for y, l in [(520, 190), (610, 130), (700, 170), (850, 120)]], col=C.linea))
        p.append(china("polvere", C, [pennellata(arco(40, 34, 180, 360, 1, 5, 290, 1010), 9), pennellata(arco(26, 22, 180, 360, 1, 5, 220, 1016), 8)], col=C.linea))
    p += [testa(C, 660, 440, "lato", rot=-4), braccio(C, "braccio-vicino", 590, 706, -42),
          zampa(C, "gamba-vicina", 590, 900, -24, s=0.82), busto(C, 565, 775, sx=0.92),
          zampa(C, "gamba-lontana", 545, 900, 26, s=0.82, lontano=True), braccio(C, "braccio-lontano", 540, 706, 44, lontano=True),
          guscio(C, 430, 742, "zaino", rot=-10), coda(C, 372, 905, rot=-24)]
    if terreno: p.append(terra(C, 580, 1026, 520))
    return p

def quattro_zampe(C):
    return [scintilla(C, "scintilla", 1050, 300, 26), testa(C, 730, 520, "tq"),
            zampa(C, "zampa-davanti-vicina", 585, 815, -6), zampa(C, "zampa-dietro-vicina", 315, 815, 8),
            guscio(C, 440, 640, "tq"), pancia(C, 500, 790, 470),
            zampa(C, "zampa-davanti-lontana", 770, 800, -8, lontano=True), zampa(C, "zampa-dietro-lontana", 440, 808, 4, lontano=True),
            coda(C, 212, 742, rot=-8), terra(C, 560, 972, 760)]

# ---------- vignetta ----------
def vignetta(C):
    L, A, cx, cy = 600, 760, 300, 450
    k = [S("riquadro", [poligono([(22, 22), (L - 22, 22), (L - 22, A - 22), (22, A - 22)])], [tratto(C.linea, 9)])]
    k += [S(f"margine-{i}", [poligono(p)], [fill(C.carta)]) for i, p in enumerate([[(0, 0), (L, 0), (L, 22), (0, 22)], [(0, A - 22), (L, A - 22), (L, A), (0, A)], [(0, 0), (22, 0), (22, A), (0, A)], [(L - 22, 0), (L, 0), (L, A), (L - 22, A)]])]
    # onomatopea: «ドン!!» a pennellate, rossa con il bordo a china
    segni = [[(0, 0), (4, 60), (0, 124)], [(4, 44), (30, 56), (52, 72)], [(46, -6), (58, 18)], [(70, -16), (82, 8)],           # ド
             [(100, 14), (120, 28), (134, 44)], [(96, 122), (150, 100), (196, 22)],                                             # ン
             [(232, -10), (228, 40), (226, 82)], [(224, 104), (224, 126)], [(272, -18), (266, 34), (262, 78)], [(260, 100), (260, 122)]]   # !!
    k.append(G("onomatopea", 62, 70, [china("onomatopea-rosso", C, [pennellata(s, 22, punte=(0, 1)) for s in segni], col=C.rosso),
                                      S("onomatopea-china", [pennellata(s, 22, punte=(0, 1)) for s in segni], [fill(C.linea), tratto(C.linea, 13)])], rot=math.radians(-7)))
    k += [scintilla(C, "scintilla-1", 500, 150, 20), scintilla(C, "scintilla-2", 90, 560, 14), scintilla(C, "scintilla-3", 520, 600, 12)]
    k.append(G("slo", 0, 130, in_piedi(C, "festa"), sx=0.5, sy=0.5))
    # linee cinetiche: cunei dal bordo verso Slo
    cunei = []
    for i in range(72):
        a = math.radians(i * 5 + 1.5 * math.sin(i * 2.3)); r0 = 262 + 46 * math.sin(i * 1.7) + 22 * math.sin(i * 4.1); r1 = 760
        g = math.radians(0.9 + 0.7 * (math.sin(i * 3.3) + 1))
        cunei.append(poligono([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a - g), cy + r1 * math.sin(a - g)), (cx + r1 * math.cos(a + g), cy + r1 * math.sin(a + g))]))
    k.append(S("linee-cinetiche", cunei, [fill(C.linea)]))
    return G("vignetta", 0, 0, k), L, A

def tavola(nome, radice, ax, ay, w, h, carta):
    return M.tavola(nome, M.pulisci(radice), ax, ay, w, h, carta)

if __name__ == "__main__":
    doc = ['<Rive version="1" kind="fragment">']
    os.makedirs(os.path.join(QUI, "svg"), exist_ok=True)
    g = Tema("giorno")
    pose = [("piedi-tre-quarti", lambda: in_piedi(g)), ("piedi-lato", lambda: in_piedi_lato(g)), ("piedi-saluto", lambda: in_piedi(g, "saluto")), ("quattro-zampe", lambda: quattro_zampe(g))]
    for i, (nome, fa) in enumerate(pose):
        radice = M.pulisci(G("slo", 0, -20 if nome.startswith("piedi") else 0, fa(), sx=0.5, sy=0.5))
        doc += tavola(nome, radice, i * 700, 0, 600, 600, g.carta)
        B.scrivi_svg(os.path.join(QUI, "svg", f"{nome}.svg"), radice)
    radice, L, A = vignetta(g)
    doc += tavola("vignetta", radice, 0, 700, L, A, g.carta)
    M.di_lato = lambda C, st, terreno=True: in_piedi_lato(C, terreno=False)      # la Home del sesto giro, con Slo in piedi
    for i, t in enumerate(["giorno", "notte"]):
        C = Tema(t); radice, L, A = M.home(C)
        doc += tavola(f"home-{t}", radice, 700 + i * 900, 700, L, A, C.carta)
    doc.append("</Rive>")
    open(os.path.join(QUI, "slo-fumetto", "scene.rml"), "w").write("\n".join(doc) + "\n")
    print("scritte 7 tavole e 4 svg")
