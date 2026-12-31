#!/usr/bin/env python3
"""Slo piatta, ferma (T-036 quinto giro): tre varianti x tre pose, scritte per Rive e in SVG.

  python3 build_piatta.py   -> slo-piatta/scene.rml (9 tavole 600x600) e svg/<variante>-<posa>.svg

Varianti: contorno (tinta unita + contorno nero), senza (solo tinta unita), rilievo (senza contorno, con la
sfumatura vettoriale di Rive ritagliata dentro ogni pezzo). Pose: tre-quarti, lato (cammina), saluto.
Ogni pezzo mobile e' una forma intera con il perno nell'origine del suo gruppo; i pezzi si sovrappongono.
Spazio di disegno 1200x1200, tavola 600 (scala 0.5). In Rive il primo fratello sta sopra.
"""
import os, sys, math
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "rive"))
import build_slo as B
from build_slo import G, S, ell, liscia, fill, sfuma, tratto

INK, BIANCO = "141414", "FFFFFF"
ROSSO, ROSSO_S = "E5231B", "B8160F"      # guscio e piastre
CREMA, CREMA_S = "F6EBD3", "E3D3B0"      # pelle; zampe lontane (un tono solo piu' scuro)
GUANCIA, LINGUA = "F2675C", "F2675C"
K = 0.5523

def capsula(w, l):
    """Zampa: perno in (0,0) al centro del mezzo cerchio in alto, lunga l verso il basso."""
    r = w / 2; k = K * r
    return dict(k="path", chiusa=True, v=[(0, -r, -k, 0, k, 0), (r, 0, 0, -k, 0, 0), (r, l, 0, 0, 0, k),
                                         (0, l + r, k, 0, -k, 0), (-r, l, 0, k, 0, 0), (-r, 0, 0, 0, 0, -k)])

def poligono(pts):
    return dict(k="path", chiusa=True, v=[(x, y, 0, 0, 0, 0) for x, y in pts])

def esagono(r, cx=0, cy=0):
    return poligono([(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 60)])

class Stile:
    def __init__(s, nome):
        s.nome, s.contorno, s.rilievo = nome, nome == "contorno", nome == "rilievo"
    def pelle(s, col=CREMA):
        return [fill(col)] + ([tratto(INK, 10)] if s.contorno else [])
    def ombra(s, nome, forma, col, op, w, h, x, y):
        """Solo nella variante rilievo: macchia morbida ritagliata dentro il suo pezzo (si muove con lui)."""
        return [S(nome, [ell(w, h)], [sfuma(col, op, 60)], x=x, y=y, clip=forma["id"])] if s.rilievo else []

def zampa(st, nome, x, y, rot, lontana=False, w=128, l=74):
    col = CREMA_S if lontana else CREMA
    forma = S(f"{nome}-forma", [capsula(w, l)], st.pelle(col))
    return G(nome, x, y, st.ombra(f"{nome}-ombra", forma, "8A6A3A", 0.35, w * 1.4, 80, 0, l + 50) + [forma], rot=math.radians(rot))

def ciglia(nome, lato):
    """Tre ciglia sul bordo esterno alto dell'occhio; lato=-1 a sinistra, +1 a destra."""
    segni = []
    for i, (a, lung) in enumerate([(-152, 40), (-128, 48), (-104, 40)]):
        a = math.radians(a if lato < 0 else -180 - a)
        segni.append(dict(k="path", chiusa=False, v=[(0, 0, 0, 0, 0, 0), (math.cos(a) * lung, math.sin(a) * lung, 0, 0, 0, 0)]))
    return segni

def occhio(nome, x, y, rx, ry, lato=-1):
    cg = []
    for i, g in enumerate(ciglia(nome, lato)):
        a = math.radians([-152, -128, -104][i] if lato < 0 else -180 - [-152, -128, -104][i])
        cg.append(S(f"{nome}-ciglio-{i+1}", [g], [tratto(INK, 13)], x=math.cos(a) * rx * 0.96, y=math.sin(a) * ry * 0.96))
    return G(nome, x, y, [
        S(f"{nome}-luce", [ell(rx * 0.62, rx * 0.62)], [fill(BIANCO)], x=-rx * 0.28, y=-ry * 0.38),
        S(f"{nome}-pupilla", [ell(rx * 2, ry * 2)], [fill(INK)]),
        G(f"{nome}-ciglia", 0, 0, cg)])

def bocca(aperta):
    if aperta:
        d = dict(k="path", chiusa=True, v=[(-46, 0, 0, 0, 0, 0), (46, 0, 0, 0, 0, 34), (0, 54, 30, 0, -30, 0), (-46, 0, 0, 34, 0, 0)])
        forma = S("bocca-forma", [d], [fill(INK), tratto(INK, 8)])
        lingua = S("bocca-lingua", [ell(56, 40)], [fill(LINGUA)], y=46, clip=forma["id"])
        return [lingua, forma]
    return [S("bocca-forma", [liscia([(-40, 0), (-18, 20), (18, 20), (40, 0)], k=0.22, chiusa=False)], [tratto(INK, 10)])]

def testa(st, x, y, vista, rot=0, aperta=False):
    """Una forma sola. vista: 'tq' (tre quarti, guarda a destra) o 'lato'."""
    if vista == "tq":
        forma = S("testa-forma", [liscia([(0, -250), (175, -205), (275, -60), (270, 95), (160, 215), (0, 245),
                                          (-160, 215), (-270, 95), (-275, -60), (-175, -205)], k=0.18)], st.pelle())
        viso = [G("occhio-sinistro-perno", 0, 0, [occhio("occhio-sinistro", -70, 60, 84, 98, -1)]),
                occhio("occhio-destro", 176, 56, 56, 90, +1),
                S("guancia-sinistra", [ell(92, 58)], [fill(GUANCIA)], x=-178, y=168),
                S("guancia-destra", [ell(66, 56)], [fill(GUANCIA)], x=250, y=156, clip=forma["id"]),
                G("bocca", 82, 158, bocca(aperta))]
        luce = st.ombra("testa-ombra", forma, "8A6A3A", 0.30, 620, 200, 0, 270) + st.ombra("testa-luce", forma, BIANCO, 0.9, 260, 130, -110, -170)
    else:
        forma = S("testa-forma", [liscia([(0, -230), (170, -180), (250, -40), (235, 110), (120, 210), (-30, 228),
                                          (-180, 185), (-250, 60), (-240, -80), (-150, -190)], k=0.18)], st.pelle())
        viso = [occhio("occhio", 84, 48, 68, 88, -1),
                S("guancia", [ell(90, 58)], [fill(GUANCIA)], x=-40, y=158),
                G("bocca", 126, 172, bocca(aperta))]
        luce = st.ombra("testa-ombra", forma, "8A6A3A", 0.30, 580, 190, 0, 255) + st.ombra("testa-luce", forma, BIANCO, 0.9, 240, 120, -90, -150)
    return G("testa", x, y, viso + luce + [forma], rot=math.radians(rot))

def guscio(st, x, y, vista, rot=0):
    if vista == "tq":
        pts = [(-230, 60), (-225, -70), (-140, -185), (0, -225), (150, -185), (235, -60), (235, 70), (150, 150), (0, 172), (-150, 150)]
        centro, r = (-40, -40), 78
    else:
        pts = [(-270, 70), (-255, -60), (-160, -180), (0, -222), (160, -180), (255, -60), (270, 70), (190, 128), (0, 142), (-190, 128)]
        centro, r = (0, -50), 80
    forma = S("guscio-forma", [liscia(pts, k=0.18)], [fill(ROSSO_S)] + ([tratto(INK, 10)] if st.contorno else []))
    passo = r * 1.95
    piastre = []
    for i, a in enumerate([None, 30, 90, 150, 210, 270, 330]):
        cx, cy = centro if a is None else (centro[0] + passo * math.cos(math.radians(a)), centro[1] + passo * math.sin(math.radians(a)))
        piastre.append(S(f"piastra-{i+1}", [esagono(r - 16)], [fill(ROSSO), tratto(ROSSO, 20)], x=cx, y=cy, clip=forma["id"]))
    extra = st.ombra("guscio-ombra", forma, "5E0703", 0.45, 620, 170, 0, 190) + st.ombra("guscio-luce", forma, "FF8A7A", 0.8, 230, 110, -80, -150)
    bordo = [S("guscio-contorno", [liscia(pts, k=0.18)], [tratto(INK, 10)])] if st.contorno else []
    return G("guscio", x, y, bordo + extra + [G("piastre", 0, 0, piastre), forma], rot=math.radians(rot))

def coda(st, x, y, rot=0):
    f = S("coda-forma", [liscia([(0, -34), (-96, 6), (0, 40), (30, 0)], k=0.2)], st.pelle())
    return G("coda", x, y, [f], rot=math.radians(rot))

def pancia(st, x, y, w):
    return G("pancia", x, y, [S("pancia-forma", [ell(w, 150)], st.pelle(CREMA_S))])

def ombra_terra(st, x, y, w):
    return S("ombra-terra", [ell(w, 46)], [fill("EFEAE0")], x=x, y=y)

def tre_quarti(st, saluto=False):
    pezzi = [testa(st, 730, 520, "tq", rot=-5 if saluto else 0, aperta=saluto)]
    if saluto:   # la zampa davanti vicina alzata: stessa forma, solo ruotata sul perno, sopra il guscio
        pezzi.append(zampa(st, "zampa-davanti-vicina", 452, 800, 166, l=150))
    else:
        pezzi.append(zampa(st, "zampa-davanti-vicina", 585, 815, -6))
    pezzi += [zampa(st, "zampa-dietro-vicina", 315, 815, 8),
              guscio(st, 440, 640, "tq"),
              pancia(st, 500, 790, 470),
              zampa(st, "zampa-davanti-lontana", 770, 800, -8, lontana=True),
              zampa(st, "zampa-dietro-lontana", 440, 808, 4, lontana=True),
              coda(st, 222, 742, rot=-8),
              ombra_terra(st, 560, 952, 760)]
    return G("slo", 0, 0, pezzi, sx=0.5, sy=0.5)

def di_lato(st):
    pezzi = [testa(st, 800, 540, "lato", rot=-3),
             zampa(st, "zampa-davanti-vicina", 640, 812, -24),
             zampa(st, "zampa-dietro-vicina", 320, 812, 22),
             guscio(st, 470, 660, "lato"),
             pancia(st, 490, 790, 500),
             zampa(st, "zampa-davanti-lontana", 610, 800, 22, lontana=True),
             zampa(st, "zampa-dietro-lontana", 350, 800, -24, lontana=True),
             coda(st, 212, 752, rot=-14),
             ombra_terra(st, 540, 952, 780)]
    return G("slo", 0, 0, pezzi, sx=0.5, sy=0.5)

POSE = [("tre-quarti", lambda st: tre_quarti(st)), ("lato", di_lato), ("saluto", lambda st: tre_quarti(st, True))]
VARIANTI = ["contorno", "senza", "rilievo"]

def tavola(nome, radice, ax, ay):
    sid = B.nid()
    o = [f'    <Artboard styleId="{sid}" x="{ax}" y="{ay}" width="600" height="600" name="{nome}" id="{B.nid()}">',
         f'        <LayoutComponentStyle name="Stile" id="{sid}"/>',
         '        <Fill name="Sfondo"><SolidColor colorValue="FFFFFFFF" name="C"/></Fill>']
    return o + B.rml(radice) + ["    </Artboard>"]

if __name__ == "__main__":
    doc = ['<Rive version="1" kind="fragment">']
    os.makedirs(os.path.join(QUI, "svg"), exist_ok=True)
    for r, v in enumerate(VARIANTI):
        for c, (posa, fa) in enumerate(POSE):
            radice = fa(Stile(v))
            doc += tavola(f"{v}-{posa}", radice, c * 700, r * 700)
            B.scrivi_svg(os.path.join(QUI, "svg", f"{v}-{posa}.svg"), radice)
    doc.append("</Rive>")
    open(os.path.join(QUI, "slo-piatta", "scene.rml"), "w").write("\n".join(doc) + "\n")
    print("scritte 9 tavole e 9 svg")
