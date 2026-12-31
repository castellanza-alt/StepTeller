#!/usr/bin/env python3
"""Slo in stile manga, ferma (T-036 sesto giro): due varianti x tre pose, piu' la prova sulla strada della Home.

  python3 build_manga.py   -> slo-manga/scene.rml (6 tavole 600x600 + home-giorno, home-notte 786x600) e svg/*.svg

Varianti: pulita (china e tinte piatte, retino solo sul guscio) e carica (retino, tratteggi, linee di movimento).
Colori dai token dell'app (App/Design/MangaTokens.swift): giorno carta FFFFFF, china 141414, rosso E5231B;
notte carta 0E1430, china E2EAFF, rosso FF3B30. Di notte Slo resta chiara: il suo bianco e' la china della notte
e le sue linee sono la carta della notte.
Linea di spessore variabile: ogni pezzo e' la sua forma con un contorno sottile, sopra la stessa forma in china
spostata in basso a destra (linea fine in alto a sinistra, grossa in basso a destra). Ogni pezzo resta una forma
intera con il perno nell'origine del gruppo. Il retino e' una trama di punti ritagliata dentro il suo pezzo.
Spazio di disegno 1200, tavola 600 (scala 0.5). In Rive il primo fratello sta sopra.
"""
import os, sys, math
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "rive"))
import build_slo as B
from build_slo import G, S, ell, liscia, fill, tratto

class Tema:
    def __init__(s, nome):
        s.nome = nome
        if nome == "notte":
            s.carta, s.linea, s.rosso = "0E1430", "E2EAFF", "FF3B30"
            s.bianco, s.china = "E2EAFF", "0E1430"       # Slo: chiara, con le linee del colore della carta
        else:
            s.carta, s.linea, s.rosso = "FFFFFF", "141414", "E5231B"
            s.bianco, s.china = "FFFFFF", "141414"
        s.luce = "FFFFFF"

def aperto(pts):
    return dict(k="path", chiusa=False, v=[(x, y, 0, 0, 0, 0) for x, y in pts])

def poligono(pts):
    return dict(k="path", chiusa=True, v=[(x, y, 0, 0, 0, 0) for x, y in pts])

def esagono(r, cx=0, cy=0):
    return poligono([(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 60)])

def pezzo(C, nome, geom, col, fine=7, grosso=8, sposta=(3, 5)):
    """La forma (sopra) e la sua china spostata (sotto): insieme fanno la linea di spessore variabile."""
    forma = S(f"{nome}-forma", [geom], [fill(col), tratto(C.china, fine)])
    china = S(f"{nome}-china", [geom], [fill(C.china), tratto(C.china, grosso)], x=sposta[0], y=sposta[1])
    return forma, china

def retino(nome, forma, col, dentro, lato, passo=24, rmax=7.5, cx=0, cy=0):
    """Punti a 45 gradi, ritagliati nella forma. dentro(x, y) -> 0..1: quanto e' grosso il punto (0 = niente)."""
    punti, n, d = [], int(lato / passo) + 2, passo / math.sqrt(2)
    for i in range(-2 * n, 2 * n + 1):
        for j in range(-2 * n, 2 * n + 1):
            x, y = (i + j) * d, (i - j) * d
            if abs(x) > lato or abs(y) > lato: continue
            r = rmax * dentro(x, y)
            if r >= 1.6: punti.append(ell(round(2 * r, 1), round(2 * r, 1), round(cx + x, 1), round(cy + y, 1)))
    return S(nome, punti, [fill(col)], clip=forma["id"]) if punti else None

def falce(ox, oy, rx, ry, forza=3.5):
    """Ombra a falce: fuori da un'ellisse spostata verso la luce; i punti crescono verso il bordo in ombra."""
    def f(x, y):
        d = math.hypot((x - ox) / rx, (y - oy) / ry)
        return 0 if d < 1 else min(1, 0.3 + (d - 1) * forza)
    return f

def tratteggio(nome, col, x, y, n, passo, vett, w=6, accorcia=0.0):
    segni = []
    for i in range(n):
        k = 1 - accorcia * abs(i - (n - 1) / 2) / max(1, (n - 1) / 2)
        px, py = x + passo[0] * i, y + passo[1] * i
        segni.append(aperto([(px, py), (px + vett[0] * k, py + vett[1] * k)]))
    return S(nome, segni, [tratto(col, w)])

def ciglio(bx, by, ang, lung, larg):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    return poligono([(bx - s * larg / 2, by + c * larg / 2), (bx + c * lung, by + s * lung), (bx + s * larg / 2, by - c * larg / 2)])

def occhio(C, st, nome, x, y, rx, ry, lato):
    """Occhio da manga: nero pieno, due luci, retino chiaro in basso, palpebra spessa e tre ciglia a punta."""
    nero = S(f"{nome}-nero", [ell(rx * 2, ry * 2)], [fill(C.china)])
    k = [S(f"{nome}-luce-grande", [ell(rx * 0.74, rx * 0.84)], [fill(C.luce)], x=-rx * 0.30, y=-ry * 0.40),
         S(f"{nome}-luce-piccola", [ell(rx * 0.30, rx * 0.30)], [fill(C.luce)], x=rx * 0.38, y=ry * 0.42)]
    riflesso = retino(f"{nome}-riflesso", nero, C.bianco, lambda px, py: 0 if py < ry * 0.25 else min(1, 0.35 + (py - ry * 0.25) / (ry * 0.75)), rx * 1.1,
                      passo=15 if st == "carica" else 17, rmax=4.6 if st == "carica" else 3.6)
    if riflesso: k.append(riflesso)
    arco = liscia([(-rx * 0.99, -ry * 0.44), (-rx * 0.74, -ry * 0.82), (0, -ry * 1.05), (rx * 0.74, -ry * 0.82), (rx * 0.99, -ry * 0.44)], k=0.2, chiusa=False)
    cg = [ciglio(lato * rx * bx, -ry * by, a if lato > 0 else 180 - a, l, 18) for a, l, bx, by in [(-14, 44, 1.0, 0.46), (-40, 54, 0.88, 0.70), (-66, 46, 0.66, 0.90)]]
    palpebra = G(f"{nome}-palpebra", 0, 0, [S(f"{nome}-ciglia", cg, [fill(C.china), tratto(C.china, 4)]),
                                            S(f"{nome}-palpebra-linea", [arco], [tratto(C.china, 14)])])
    return G(nome, x, y, [palpebra] + k + [nero])

def guancia(C, st, nome, x, y, w, h, clip=None):
    k = []
    if st == "carica":   # i tre trattini del rossore
        k.append(tratteggio(f"{nome}-trattini", C.china, -w * 0.26, h * 0.20, 3, (w * 0.24, 0), (w * 0.13, -h * 0.44), w=5))
    k.append(S(f"{nome}-rosso", [ell(w, h)], [fill(C.rosso)], clip=clip))
    return G(nome, x, y, k)

def bocca(C, aperta):
    if aperta:
        d = dict(k="path", chiusa=True, v=[(-44, 0, 0, 0, 0, 0), (44, 0, 0, 0, 0, 32), (0, 52, 28, 0, -28, 0), (-44, 0, 0, 32, 0, 0)])
        forma = S("bocca-forma", [d], [fill(C.china), tratto(C.china, 8)])
        return [S("bocca-lingua", [ell(54, 38)], [fill(C.rosso)], y=44, clip=forma["id"]), forma]
    return [S("bocca-forma", [liscia([(-34, -4), (-20, 14), (0, 20), (20, 14), (34, -4)], k=0.22, chiusa=False)], [tratto(C.china, 9)])]

def testa(C, st, x, y, vista, rot=0, aperta=False):
    if vista == "tq":
        geom = liscia([(0, -250), (175, -205), (275, -60), (270, 95), (160, 215), (0, 245), (-160, 215), (-270, 95), (-275, -60), (-175, -205)], k=0.18)
        forma, china = pezzo(C, "testa", geom, C.bianco)
        viso = [occhio(C, st, "occhio-sinistro", -72, 58, 86, 100, -1), occhio(C, st, "occhio-destro", 172, 54, 58, 92, +1),
                guancia(C, st, "guancia-sinistra", -180, 172, 96, 58), guancia(C, st, "guancia-destra", 246, 160, 62, 54, clip=forma["id"]),
                G("bocca", 76, 168, bocca(C, aperta))]
        ombra = falce(46, -56, 282, 256, forza=5)
    else:
        geom = liscia([(0, -230), (170, -180), (250, -40), (235, 110), (120, 210), (-30, 228), (-180, 185), (-250, 60), (-240, -80), (-150, -190)], k=0.18)
        forma, china = pezzo(C, "testa", geom, C.bianco)
        viso = [occhio(C, st, "occhio", 66, 40, 74, 94, -1), guancia(C, st, "guancia", -62, 150, 92, 58),
                G("bocca", 106, 172, bocca(C, aperta))]
        ombra = falce(46, -56, 258, 238, forza=5)
    extra = []
    if st == "carica":
        r = retino("testa-retino", forma, C.china, ombra, 300, passo=22, rmax=4.6)
        if r: extra.append(r)
    return G("testa", x, y, viso + extra + [forma, china], rot=math.radians(rot))

def guscio(C, st, x, y, vista):
    if vista == "tq":
        pts = [(-230, 60), (-225, -70), (-140, -185), (0, -225), (150, -185), (235, -60), (235, 70), (150, 150), (0, 172), (-150, 150)]
        bordo_p = [(-244, 58), (-160, 142), (0, 166), (160, 142), (244, 58), (262, 104), (170, 196), (0, 224), (-170, 196), (-262, 104)]
        centro, r, om = (-50, -40), 84, falce(70, -80, 230, 205)
        lucidi = [poligono([(-170, -120), (-128, -160), (-150, -92), (-186, -60)]), poligono([(-196, -34), (-178, -50), (-190, -8), (-204, 6)])]
    else:
        pts = [(-270, 70), (-255, -60), (-160, -180), (0, -222), (160, -180), (255, -60), (270, 70), (190, 122), (0, 136), (-190, 122)]
        bordo_p = [(-284, 62), (-190, 112), (0, 128), (190, 112), (284, 62), (298, 110), (196, 166), (0, 184), (-196, 166), (-298, 110)]
        centro, r, om = (0, -50), 84, falce(70, -90, 262, 205)
        lucidi = [poligono([(-190, -110), (-146, -152), (-168, -84), (-206, -52)]), poligono([(-218, -26), (-200, -42), (-212, 0), (-226, 14)])]
    forma, china = pezzo(C, "guscio", liscia(pts, k=0.18), C.rosso)
    bordo, bordo_china = pezzo(C, "guscio-bordo", liscia(bordo_p, k=0.16), C.rosso)
    passo = r * math.sqrt(3)
    centri = [centro] + [(centro[0] + passo * math.cos(math.radians(a)), centro[1] + passo * math.sin(math.radians(a))) for a in (30, 90, 150, 210, 270, 330)]
    piastre = S("guscio-piastre", [esagono(r, cx, cy) for cx, cy in centri], [tratto(C.china, 8)], clip=forma["id"])
    k = [bordo, bordo_china, S("guscio-lucidi", lucidi, [fill(C.luce), tratto(C.luce, 10)], clip=forma["id"])]
    tono = retino("guscio-retino", forma, C.china, om, 320, passo=24 if st == "carica" else 28, rmax=8 if st == "carica" else 5.5)
    if tono: k.append(tono)
    if st == "carica":
        tb = retino("guscio-bordo-retino", bordo, C.china, lambda px, py: 0.75 if px < -40 else 0, 320, passo=22, rmax=6)
        if tb: k.insert(0, tb)
    return G("guscio", x, y, k + [piastre, forma, china])

def zampa(C, st, nome, x, y, rot, lontana=False, s=1.0):
    """Una forma sola, piu' larga al piede, con due dita accennate. Perno in alto, dentro il corpo."""
    geom = liscia([(-50, -48), (50, -48), (60, 46), (74, 112), (48, 142), (-48, 142), (-74, 112), (-60, 46)], k=0.2)
    forma, china = pezzo(C, nome, geom, C.bianco)
    k = [S(f"{nome}-dita", [aperto([(-22, 116), (-22, 141)]), aperto([(22, 116), (22, 141)])], [tratto(C.china, 6)])]
    if lontana and st == "carica":
        k.append(retino(f"{nome}-retino", forma, C.china, lambda px, py: 0.55, 170, passo=24, rmax=6, cy=40))
    return G(nome, x, y, k + [forma, china], rot=math.radians(rot), sx=s, sy=s)

def pancia(C, st, x, y, w):
    forma, china = pezzo(C, "pancia", ell(w, 150), C.bianco)
    k = [tratteggio("pancia-tratteggio", C.china, -w * 0.30, 34, 7, (w * 0.085, 0), (-14, 30), w=5)] if st == "carica" else []
    return G("pancia", x, y, k + [forma, china])

def coda(C, st, x, y, rot=0):
    forma, china = pezzo(C, "coda", liscia([(0, -34), (-100, 4), (0, 40), (30, 0)], k=0.2, angoli=(1,)), C.bianco)
    return G("coda", x, y, [forma, china], rot=math.radians(rot))

def terra(C, st, x, y, w):
    if st == "carica":   # ombra a tratteggio
        return tratteggio("ombra-tratteggio", C.linea, x - w / 2, y + 16, 22, (w / 21, 0), (-30, -30), w=6, accorcia=0.75)
    return S("terra", [aperto([(x - w / 2, y), (x + w / 2, y)])], [tratto(C.linea, 7)])

def scintilla(nome, col, x, y, r, w=7):
    return S(nome, [aperto([(-r, 0), (r, 0)]), aperto([(0, -r), (0, r)])], [tratto(col, w)], x=x, y=y)

def tre_quarti(C, st, saluto=False):
    pezzi = []
    if st == "carica":
        if saluto:   # il gesto: due archi e tre trattini accanto alla zampa alzata
            pezzi += [S("saluto-archi", [liscia([(318, 566), (296, 600), (292, 640)], k=0.25, chiusa=False), liscia([(280, 540), (250, 588), (246, 640)], k=0.25, chiusa=False)], [tratto(C.linea, 8)]),
                      tratteggio("saluto-trattini", C.linea, 1000, 300, 3, (26, 34), (46, -30), w=8), scintilla("scintilla", C.linea, 300, 420, 26)]
        else:
            pezzi += [scintilla("scintilla-1", C.linea, 1030, 300, 30), scintilla("scintilla-2", C.linea, 1090, 380, 16, w=6)]
    pezzi.append(testa(C, st, 730, 520, "tq", rot=-5 if saluto else 0, aperta=saluto))
    pezzi.append(zampa(C, st, "zampa-davanti-vicina", 440, 790, 168) if saluto else zampa(C, st, "zampa-davanti-vicina", 585, 815, -6))
    pezzi += [zampa(C, st, "zampa-dietro-vicina", 315, 815, 8), guscio(C, st, 440, 640, "tq"), pancia(C, st, 500, 790, 470),
              zampa(C, st, "zampa-davanti-lontana", 770, 800, -8, lontana=True), zampa(C, st, "zampa-dietro-lontana", 440, 808, 4, lontana=True),
              coda(C, st, 222, 742, rot=-8), terra(C, st, 560, 968, 760)]
    return pezzi

def di_lato(C, st, terreno=True):
    pezzi = []
    if st == "carica":   # linee di movimento e polvere dietro
        pezzi += [S("linee-movimento", [aperto([(40, 560), (170, 560)]), aperto([(10, 640), (150, 640)]), aperto([(60, 720), (150, 720)]), aperto([(30, 860), (120, 860)])], [tratto(C.linea, 8)]),
                  S("polvere", [liscia([(150, 940), (170, 905), (205, 915), (215, 945)], k=0.3, chiusa=False), liscia([(90, 948), (102, 926), (126, 932), (132, 950)], k=0.3, chiusa=False)], [tratto(C.linea, 7)])]
    pezzi += [testa(C, st, 800, 540, "lato", rot=-3),
              zampa(C, st, "zampa-davanti-vicina", 640, 812, -24), zampa(C, st, "zampa-dietro-vicina", 320, 812, 22),
              guscio(C, st, 470, 660, "lato"), pancia(C, st, 490, 790, 500),
              zampa(C, st, "zampa-davanti-lontana", 610, 800, 22, lontana=True), zampa(C, st, "zampa-dietro-lontana", 350, 800, -24, lontana=True),
              coda(C, st, 200, 752, rot=-14)]
    if terreno: pezzi.append(terra(C, st, 540, 968, 780))
    return pezzi

POSE = [("tre-quarti", lambda C, st: tre_quarti(C, st)), ("lato", di_lato), ("saluto", lambda C, st: tre_quarti(C, st, True))]
VARIANTI = ["pulita", "carica"]

# ---------- la strada della Home ----------
def home(C):
    L, A = 786, 600
    notte = C.nome == "notte"
    k = []
    # Slo che cammina, variante carica, sulla strada
    k.append(G("slo", 70, 146, di_lato(C, "carica", terreno=False), sx=0.36, sy=0.36))
    k.append(tratteggio("slo-ombra", C.linea, 140, 502, 18, (15, 0), (-12, -12), w=3, accorcia=0.7))
    # orme rosse dietro, tratteggio della strada davanti, bandierina
    k.append(S("orme", [ell(20, 12, x, y) for x, y in [(18, 478), (52, 500), (88, 478), (122, 500)]], [fill(C.rosso)]))
    k.append(S("strada-tratti", [aperto([(x, 489), (x + 34, 489)]) for x in range(420, 760, 62)], [tratto(C.linea, 4)]))
    k.append(S("bandierina-drappo", [poligono([(0, -150), (64, -126), (0, -100)])], [fill(C.rosso), tratto(C.linea, 4)], x=706, y=455))
    k.append(S("bandierina-asta", [aperto([(0, -156), (0, 0)])], [tratto(C.linea, 5)], x=706, y=455))
    k.append(S("strada-bordi", [aperto([(0, 452), (L, 452)]), aperto([(0, 528), (L, 528)])], [tratto(C.linea, 5)]))
    k.append(S("strada-carta", [poligono([(0, 452), (L, 452), (L, 528), (0, 528)])], [fill(C.carta)]))
    k.append(S("erba", [aperto([(x, 560), (x - 8, 544)]) for x in (90, 104, 380, 394, 408, 640)] + [aperto([(x, 560), (x + 6, 540)]) for x in (97, 387, 401, 647)], [tratto(C.linea, 4)]))
    # colline: forme di carta con il contorno, coprono il retino del cielo
    vicina = liscia([(-20, 452), (-20, 380), (130, 330), (300, 372), (430, 352), (600, 300), (806, 356), (806, 452)], k=0.2, angoli=(0, 1, 6, 7))
    lontana = liscia([(-20, 452), (-20, 300), (180, 250), (330, 300), (520, 228), (700, 280), (806, 250), (806, 452)], k=0.2, angoli=(0, 1, 6, 7))
    fv = S("collina-vicina", [vicina], [fill(C.carta), tratto(C.linea, 5)])
    k.append(tratteggio("collina-tratteggio", C.linea, 560, 322, 7, (17, -4), (-14, 24), w=3))
    k.append(fv)
    fl = S("collina-lontana", [lontana], [fill(C.carta), tratto(C.linea, 4)])
    tl = retino("collina-retino", fl, C.linea, lambda px, py: 0.5 if py > -40 + px * 0.12 else 0, 420, passo=16, rmax=4, cx=393, cy=330)
    k += [tl, fl]
    if notte:
        k.append(S("stelle", [aperto([(x - r, y), (x + r, y)]) for x, y, r in [(120, 90, 9), (300, 150, 6), (470, 70, 8), (240, 60, 5)]] +
                             [aperto([(x, y - r), (x, y + r)]) for x, y, r in [(120, 90, 9), (300, 150, 6), (470, 70, 8), (240, 60, 5)]], [tratto(C.linea, 3)]))
        k.append(S("luna-ombra", [ell(92, 92)], [fill(C.carta)], x=664, y=108))
        k.append(S("luna", [ell(104, 104)], [fill(C.linea)], x=636, y=120))
    else:
        k.append(S("sole-raggi", [aperto([(636 + 72 * math.cos(math.radians(a)), 120 + 72 * math.sin(math.radians(a))), (636 + 96 * math.cos(math.radians(a)), 120 + 96 * math.sin(math.radians(a)))]) for a in range(0, 360, 30)], [tratto(C.linea, 5)]))
        k.append(S("sole", [ell(104, 104)], [fill(C.rosso), tratto(C.linea, 5)], x=636, y=120))
    # cielo: retino che sfuma verso il basso
    cielo = S("cielo", [poligono([(0, 0), (L, 0), (L, 300), (0, 300)])], [fill(C.carta)])
    k.append(retino("cielo-retino", cielo, C.linea, lambda px, py: max(0, 0.95 - (py + 150) / 230), 420, passo=18, rmax=4.6, cx=393, cy=150))
    k.append(cielo)
    return G("home", 0, 0, k), L, A

def tavola(nome, radice, ax, ay, w, h, carta):
    sid = B.nid()
    o = [f'    <Artboard styleId="{sid}" x="{ax}" y="{ay}" width="{w}" height="{h}" name="{nome}" id="{B.nid()}">',
         f'        <LayoutComponentStyle name="Stile" id="{sid}"/>',
         f'        <Fill name="Sfondo"><SolidColor colorValue="FF{carta}" name="C"/></Fill>']
    return o + B.rml(radice) + ["    </Artboard>"]

def pulisci(n):
    if n["t"] == "g": n["kids"] = [pulisci(x) for x in n["kids"] if x is not None]
    return n

if __name__ == "__main__":
    doc = ['<Rive version="1" kind="fragment">']
    os.makedirs(os.path.join(QUI, "svg"), exist_ok=True)
    giorno = Tema("giorno")
    for r, v in enumerate(VARIANTI):
        for c, (posa, fa) in enumerate(POSE):
            radice = pulisci(G("slo", 0, 0, fa(giorno, v), sx=0.5, sy=0.5))
            doc += tavola(f"{v}-{posa}", radice, c * 700, r * 700, 600, 600, giorno.carta)
            B.scrivi_svg(os.path.join(QUI, "svg", f"{v}-{posa}.svg"), radice)
    for i, t in enumerate(["giorno", "notte"]):
        C = Tema(t); radice, L, A = home(C)
        doc += tavola(f"home-{t}", pulisci(radice), i * 900, 1400, L, A, C.carta)
    doc.append("</Rive>")
    open(os.path.join(QUI, "slo-manga", "scene.rml"), "w").write("\n".join(doc) + "\n")
    print("scritte 8 tavole e 6 svg")
