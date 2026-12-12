#!/usr/bin/env python3
"""Slo tartaruga per Rive: un solo disegno a pezzi, scritto due volte.

  python3 build_slo.py            -> slo/scene.rml  (sorgente Rive)  e  slo/slo-tre-quarti.svg, slo/slo-lato.svg
  python3 build_slo.py saluto     -> come sopra, ma la macchina a stati parte dal saluto (solo per i video)

Coordinate nello spazio del riferimento di William (1200x1200); la tavola Rive e' 600x600 (scala 0.5).
In Rive il primo fratello dichiarato sta sopra; nell'SVG l'ultimo: l'SVG e' scritto al contrario.
"""
import math, sys, os

QUI = os.path.dirname(os.path.abspath(__file__))
INK, CREMA, CREMA_L, CREMA_O = "141414", "F4EEDD", "FFFDF6", "D9CDB4"
ROSSO, ROSSO_L, ROSSO_O, ROSSO_R = "E5231B", "FF5246", "B3140E", "8F0F0A"
GUANCIA, PANCIA = "F2675C", "F3E7C4"
TRATTO = 7

_n = [100]
def nid():
    _n[0] += 1
    return f"0:{_n[0]}"

# ---------- albero ----------
def G(name, x=0, y=0, kids=(), rot=0, sx=1, sy=1, op=1):
    return dict(t="g", name=name, id=nid(), x=x, y=y, rot=rot, sx=sx, sy=sy, op=op, kids=list(kids))

def S(name, geoms, paints, x=0, y=0, rot=0, sx=1, sy=1, op=1, clip=None):
    return dict(t="s", name=name, id=nid(), x=x, y=y, rot=rot, sx=sx, sy=sy, op=op, geoms=geoms, paints=paints, clip=clip)

def ell(w, h, cx=0, cy=0):
    return dict(k="ell", w=w, h=h, cx=cx, cy=cy)

def liscia(pts, k=0.17, chiusa=True, angoli=()):
    """Curva morbida per i punti dati (Catmull-Rom). Ogni vertice: (x, y, in_dx, in_dy, out_dx, out_dy)."""
    n, out = len(pts), []
    for i, (x, y) in enumerate(pts):
        if i in angoli or (not chiusa and i in (0, n - 1)):
            if chiusa or i in angoli:
                out.append((x, y, 0, 0, 0, 0)); continue
            a = pts[i + 1] if i == 0 else pts[i - 1]
            dx, dy = (a[0] - x) * k * 2, (a[1] - y) * k * 2
            out.append((x, y, 0, 0, dx, dy) if i == 0 else (x, y, dx, dy, 0, 0)); continue
        p, q = pts[(i - 1) % n], pts[(i + 1) % n]
        tx, ty = (q[0] - p[0]) * k, (q[1] - p[1]) * k
        dp = math.hypot(x - p[0], y - p[1]); dq = math.hypot(q[0] - x, q[1] - y)
        tot = (dp + dq) or 1
        a, b = 2 * dp / tot, 2 * dq / tot
        out.append((x, y, -tx * a, -ty * a, tx * b, ty * b))
    return dict(k="path", v=out, chiusa=chiusa)

def fill(col, op=1.0):
    return dict(p="fill", col=col, op=op)

def radiale(cx, cy, r, stops):
    return dict(p="rad", cx=cx, cy=cy, r=r, stops=stops)

def sfuma(col, op, forza, dx=0, dy=0, dentro=False):
    return dict(p="feather", col=col, op=op, forza=forza, dx=dx, dy=dy, dentro=dentro)

def tratto(col=INK, w=TRATTO, op=1.0):
    return dict(p="stroke", col=col, w=w, op=op)

def argb(col, op=1.0):
    return f"{round(op * 255):02X}{col}"

# ---------- RML ----------
def rml_tf(n):
    a = f' x="{n["x"]:.2f}" y="{n["y"]:.2f}"'
    if n["rot"]: a += f' rotation="{n["rot"]:.5f}"'
    if n["sx"] != 1: a += f' scaleX="{n["sx"]}"'
    if n["sy"] != 1: a += f' scaleY="{n["sy"]}"'
    if n["op"] != 1: a += f' opacity="{n["op"]}"'
    return a

def rml(n, ind=2):
    p = "    " * ind
    if n["t"] == "g":
        o = [f'{p}<Node{rml_tf(n)} name="{n["name"]}" id="{n["id"]}">']
        for k in n["kids"]: o += rml(k, ind + 1)
        return o + [f"{p}</Node>"]
    o = [f'{p}<Shape{rml_tf(n)} name="{n["name"]}" id="{n["id"]}">']
    q = p + "    "
    for g in n["geoms"]:
        if g["k"] == "ell":
            o.append(f'{q}<Ellipse x="{g["cx"]}" y="{g["cy"]}" originX="0.5" originY="0.5" width="{g["w"]}" height="{g["h"]}" name="Ellisse"/>')
        else:
            o.append(f'{q}<PointsPath isClockwise="true" isClosed="{"true" if g["chiusa"] else "false"}" name="Tracciato">')
            for (x, y, ix, iy, ox, oy) in g["v"]:
                if not (ix or iy or ox or oy):
                    o.append(f'{q}    <StraightVertex x="{x:.1f}" y="{y:.1f}"/>')
                else:
                    o.append(f'{q}    <CubicDetachedVertex x="{x:.1f}" y="{y:.1f}" inRotation="{math.atan2(iy, ix):.4f}" inDistance="{math.hypot(ix, iy):.1f}" outRotation="{math.atan2(oy, ox):.4f}" outDistance="{math.hypot(ox, oy):.1f}"/>')
            o.append(f"{q}</PointsPath>")
    for pa in n["paints"]:
        if pa["p"] == "fill":
            o.append(f'{q}<Fill name="Colore"><SolidColor colorValue="{argb(pa["col"], pa["op"])}" name="C"/></Fill>')
        elif pa["p"] == "rad":
            o.append(f'{q}<Fill name="Volume"><RadialGradient startX="{pa["cx"]}" startY="{pa["cy"]}" endX="{pa["cx"] + pa["r"]}" endY="{pa["cy"]}" name="G">')
            for pos, col in pa["stops"]:
                o.append(f'{q}    <GradientStop colorValue="FF{col}" position="{pos}"/>')
            o.append(f"{q}</RadialGradient></Fill>")
        elif pa["p"] == "feather":
            o.append(f'{q}<Fill fillRule="clockwise" name="Sfumato"><SolidColor colorValue="{argb(pa["col"], pa["op"])}" name="C"/><Feather strength="{pa["forza"]}" offsetX="{pa["dx"]}" offsetY="{pa["dy"]}" inner="{"true" if pa["dentro"] else "false"}" spaceValue="local" name="F"/></Fill>')
        else:
            o.append(f'{q}<Stroke thickness="{pa["w"]}" cap="round" join="round" name="Contorno"><SolidColor colorValue="{argb(pa["col"], pa["op"])}" name="C"/></Stroke>')
    if n["clip"]:
        o.append(f'{q}<ClippingShape sourceId="{n["clip"]}" name="Ritaglio"/>')
    return o + [f"{p}</Shape>"]

# ---------- SVG ----------
def svg_tf(n):
    t = f'translate({n["x"]:.2f} {n["y"]:.2f})'
    if n["rot"]: t += f' rotate({math.degrees(n["rot"]):.2f})'
    if n["sx"] != 1 or n["sy"] != 1: t += f' scale({n["sx"]} {n["sy"]})'
    return t

def svg(n, defs, ind=1):
    p = "  " * ind
    op = f' opacity="{n["op"]}"' if n["op"] != 1 else ""
    if n["t"] == "g":
        o = [f'{p}<g id="{n["name"]}" transform="{svg_tf(n)}"{op}>']
        for k in reversed(n["kids"]): o += svg(k, defs, ind + 1)
        return o + [f"{p}</g>"]
    d = []
    for g in n["geoms"]:
        if g["k"] == "ell":
            rx, ry, cx, cy = g["w"] / 2, g["h"] / 2, g["cx"], g["cy"]
            d.append(f"M{cx - rx},{cy}A{rx},{ry} 0 1 1 {cx + rx},{cy}A{rx},{ry} 0 1 1 {cx - rx},{cy}Z")
        else:
            v = g["v"]; s = f"M{v[0][0]:.1f},{v[0][1]:.1f}"
            m = len(v) if g["chiusa"] else len(v) - 1
            for i in range(m):
                a, b = v[i], v[(i + 1) % len(v)]
                s += f"C{a[0] + a[4]:.1f},{a[1] + a[5]:.1f} {b[0] + b[2]:.1f},{b[1] + b[3]:.1f} {b[0]:.1f},{b[1]:.1f}"
            d.append(s + ("Z" if g["chiusa"] else ""))
    d = "".join(d)
    o = [f'{p}<g id="{n["name"]}" transform="{svg_tf(n)}"{op}' + (f' clip-path="url(#clip-{n["clip"].replace(":", "-")})"' if n["clip"] else "") + ">"]
    defs.append(f'<clipPath id="clip-{n["id"].replace(":", "-")}"><path d="{d}"/></clipPath>')
    for pa in n["paints"]:
        if pa["p"] == "fill":
            o.append(f'{p}  <path d="{d}" fill="#{pa["col"]}" fill-opacity="{pa["op"]}"/>')
        elif pa["p"] == "rad":
            gid = f"g{len(defs)}"
            st = "".join(f'<stop offset="{pos}" stop-color="#{col}"/>' for pos, col in pa["stops"])
            defs.append(f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{pa["cx"]}" cy="{pa["cy"]}" r="{pa["r"]}">{st}</radialGradient>')
            o.append(f'{p}  <path d="{d}" fill="url(#{gid})"/>')
        elif pa["p"] == "feather":
            fid = f"f{len(defs)}"
            defs.append(f'<filter id="{fid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{pa["forza"] / 2.5:.1f}"/></filter>')
            o.append(f'{p}  <path d="{d}" fill="#{pa["col"]}" fill-opacity="{pa["op"]}" filter="url(#{fid})" transform="translate({pa["dx"]} {pa["dy"]})"/>')
        else:
            o.append(f'{p}  <path d="{d}" fill="none" stroke="#{pa["col"]}" stroke-opacity="{pa["op"]}" stroke-width="{pa["w"]}" stroke-linecap="round" stroke-linejoin="round"/>')
    return o + [f"{p}</g>"]

# ---------- animazioni ----------
X, Y, ROT, SX, SY, OP = 13, 14, 15, 16, 17, 18
MORBIDO = (0.42, 0, 0.58, 1)

def anim(name, durata, tracce, ciclo=True):
    """tracce: [(nodo, chiave, [(fotogramma, valore), ...])]; ogni tratto e' morbido."""
    a = dict(name=name, id=nid(), durata=durata, ciclo=ciclo, tracce=tracce)
    return a

def rml_anim(a, ind=2):
    p = "    " * ind
    giro = 'loopValue="loop" ' if a["ciclo"] else ""
    o = [f'{p}<LinearAnimation {giro}duration="{a["durata"]}" name="{a["name"]}" id="{a["id"]}">']
    per = {}
    for nodo, chiave, kf in a["tracce"]:
        per.setdefault(nodo["id"], []).append((chiave, kf))
    for oid, props in per.items():
        o.append(f'{p}    <KeyedObject objectId="{oid}">')
        for chiave, kf in props:
            o.append(f'{p}        <KeyedProperty propertyKey="{chiave}">')
            for k in kf:
                f, v = k[0], k[1]
                if len(k) > 2 and k[2] == "lin":
                    o.append(f'{p}            <KeyFrameDouble value="{v:.5f}" frame="{f}" interpolationType="linear"/>')
                else:
                    o.append(f'{p}            <KeyFrameDouble value="{v:.5f}" frame="{f}" interpolationType="cubic"><CubicEaseInterpolator x1="{MORBIDO[0]}" y1="{MORBIDO[1]}" x2="{MORBIDO[2]}" y2="{MORBIDO[3]}"/></KeyFrameDouble>')
            o.append(f"{p}        </KeyedProperty>")
        o.append(f"{p}    </KeyedObject>")
    return o + [f"{p}</LinearAnimation>"]

# ---------- pezzi comuni ----------
VOL_CREMA = lambda cx, cy, r: radiale(cx, cy, r, [(0, CREMA_L), (0.55, CREMA), (1, CREMA_O)])
VOL_ROSSO = lambda cx, cy, r: radiale(cx, cy, r, [(0, ROSSO_L), (0.45, ROSSO), (1, ROSSO_O)])

def zampa(name, x, y, s, rot=0):
    piede = liscia([(-52, -60), (52, -60), (66, 80), (80, 165), (58, 205), (-58, 205), (-80, 165), (-66, 80)], k=0.2)
    dita = [S(f"{name}-dito-{i}", [ell(36, 30)], [fill(CREMA_L), tratto(w=5)], x=dx, y=dy) for i, (dx, dy) in enumerate([(-40, 190), (0, 196), (40, 190)])]
    return G(name, x, y, dita + [S(f"{name}-forma", [piede], [VOL_CREMA(-20, 40, 190), tratto()])], rot=rot, sx=s, sy=s)

def occhio(name, x, y, rx, ry, luce, lucina):
    return G(name, x, y, [
        S(f"{name}-luce", [ell(luce[2] * 2, luce[2] * 2)], [fill("FFFFFF")], x=luce[0], y=luce[1]),
        S(f"{name}-lucina", [ell(lucina[2] * 2, lucina[2] * 2)], [fill("FFFFFF", 0.9)], x=lucina[0], y=lucina[1]),
        S(f"{name}-riflesso", [ell(rx * 1.3, ry * 0.7)], [fill("4A3D3A", 0.5)], y=ry * 0.62, clip=None),
        S(f"{name}-pupilla", [ell(rx * 2, ry * 2)], [fill(INK)]),
    ])

# ---------- Slo di tre quarti ----------
def tre_quarti():
    P = {}
    # testa: centro (720, 555)
    forma_testa = liscia([(-10, -245), (150, -205), (250, -90), (268, 40), (238, 150), (130, 215), (-20, 236),
                          (-170, 215), (-255, 120), (-266, -20), (-215, -150), (-120, -220)], k=0.175)
    testa_forma = S("testa-forma", [forma_testa], [VOL_CREMA(-70, -90, 430), tratto()])
    P["occhio_sx"] = occhio("occhio-sinistro", -48, 35, 88, 100, (-20, -45, 25), (52, 40, 9))
    P["occhio_dx"] = occhio("occhio-destro", 214, 25, 44, 82, (-10, -42, 14), (18, 38, 5))
    P["occhio_sx"]["kids"][2]["clip"] = P["occhio_sx"]["kids"][3]["id"]
    P["occhio_dx"]["kids"][2]["clip"] = P["occhio_dx"]["kids"][3]["id"]
    bocca = S("bocca", [liscia([(72, 112), (92, 131), (118, 138), (144, 130), (162, 106)], k=0.2, chiusa=False)], [tratto(w=6)])
    piega = S("palpebra-sinistra", [liscia([(-128, 95), (-152, 40), (-140, -25), (-105, -68)], k=0.2, chiusa=False)], [tratto(w=4)])
    guance = G("guance", 0, 0, [
        S("guancia-sinistra", [ell(100, 64)], [fill(GUANCIA)], x=-117, y=145, clip=testa_forma["id"]),
        S("guancia-destra", [ell(46, 58)], [fill(GUANCIA)], x=250, y=120, clip=testa_forma["id"]),
    ])
    lucido = S("testa-lucido", [ell(190, 120)], [sfuma("FFFFFF", 0.75, 50)], x=-100, y=-135, rot=-0.5, clip=testa_forma["id"])
    P["chiuso_sx"] = S("occhio-chiuso-sinistro", [liscia([(-128, 42), (-88, 68), (-48, 76), (-8, 68), (32, 42)], k=0.2, chiusa=False)], [tratto(w=8)], op=0)
    P["chiuso_dx"] = S("occhio-chiuso-destro", [liscia([(176, 34), (196, 54), (214, 60), (232, 54), (252, 34)], k=0.2, chiusa=False)], [tratto(w=8)], op=0)
    occhi = G("occhi", 0, 0, [P["chiuso_sx"], P["chiuso_dx"], P["occhio_sx"], P["occhio_dx"], piega])
    P["testa"] = G("testa", 720, 555, [occhi, bocca, guance, lucido, testa_forma])

    # guscio (coordinate del riferimento)
    forma_guscio = liscia([(212, 800), (232, 690), (300, 572), (420, 498), (540, 520), (615, 620), (632, 740), (592, 842),
                           (500, 884), (400, 888), (290, 858)], k=0.17, angoli=(0,))
    guscio_forma = S("guscio-forma", [forma_guscio], [VOL_ROSSO(350, 610, 360), tratto()])
    cx, cy, r = 392, 668, 86
    esa = [(cx + r * math.cos(math.radians(a)), cy + r * 0.93 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    righe = [dict(k="path", v=[(x, y, 0, 0, 0, 0) for x, y in esa], chiusa=True)]
    for (x, y) in esa:
        dx, dy = x - cx, y - cy
        righe.append(dict(k="path", v=[(x, y, 0, 0, 0, 0), (x + dx * 1.9, y + dy * 1.9, 0, 0, 0, 0)], chiusa=False))
    orlo = liscia([(222, 762), (292, 822), (400, 846), (510, 842), (600, 800)], k=0.19, chiusa=False)
    piastre = S("guscio-piastre", righe + [orlo], [tratto(ROSSO_R, 5)], clip=guscio_forma["id"])
    guscio_lucido = S("guscio-lucido", [ell(170, 90)], [sfuma("FFFFFF", 0.45, 45)], x=330, y=575, rot=-0.6, clip=guscio_forma["id"])
    guscio_dietro = S("guscio-lato-lontano", [ell(100, 62)], [fill(ROSSO_O), tratto()], x=812, y=806)
    P["guscio"] = G("guscio", 0, 0, [piastre, guscio_lucido, guscio_forma])

    # corpo
    forma_corpo = liscia([(300, 850), (450, 800), (700, 745), (850, 790), (868, 880), (770, 950), (570, 978), (400, 955), (312, 905)], k=0.18)
    pancia = S("pancia", [ell(230, 92)], [fill(PANCIA), tratto(INK, 4, 0.55)], x=690, y=895, rot=-0.12)
    corpo = G("corpo", 0, 0, [pancia, S("corpo-forma", [forma_corpo], [VOL_CREMA(600, 800, 330), tratto()])])
    P["coda"] = G("coda", 262, 838, [S("coda-forma", [liscia([(10, -30), (-92, -22), (-18, 28), (30, 20)], k=0.16, angoli=(1,))], [VOL_CREMA(-20, -10, 110), tratto()])])

    P["zampa_dv"] = zampa("zampa-davanti-vicina", 575, 860, 1.0)
    P["zampa_dl"] = zampa("zampa-davanti-lontana", 812, 832, 0.84)
    P["zampa_pv"] = zampa("zampa-dietro-vicina", 302, 852, 0.8)
    P["zampa_pl"] = zampa("zampa-dietro-lontana", 472, 852, 0.64)

    # busto: guscio, corpo e coda respirano insieme, perno a terra
    bx, by = 520, 960
    P["busto_alto"] = G("busto-guscio", bx, by, [G("sposta", -bx, -by, [P["guscio"]])])
    P["busto_basso"] = G("busto-corpo", bx, by, [G("sposta", -bx, -by, [guscio_dietro, corpo])])
    P["coda_g"] = G("busto-coda", bx, by, [G("sposta", -bx, -by, [P["coda"]])])
    ombra = S("ombra", [ell(700, 70)], [sfuma("000000", 0.16, 40)], x=590, y=1042)
    P["ombra"] = ombra
    P["slo"] = G("slo", 0, 0, [P["testa"], P["busto_alto"], P["zampa_dv"], P["zampa_pv"], P["busto_basso"],
                              P["zampa_dl"], P["zampa_pl"], P["coda_g"]])
    radice = G("radice", 0, 0, [P["slo"], ombra], sx=0.5, sy=0.5)
    return radice, P

def anim_tre_quarti(P):
    t, ba, bb, co = P["testa"], P["busto_alto"], P["busto_basso"], P["coda_g"]
    D = 180  # tre secondi
    respiro = anim("respiro", D, [
        (ba, SY, [(0, 1), (80, 1.03), (D, 1)]), (ba, SX, [(0, 1), (80, 0.992), (D, 1)]),
        (bb, SY, [(0, 1), (80, 1.018), (D, 1)]),
        (co, SY, [(0, 1), (80, 1.03), (D, 1)]),
        (t, Y, [(0, 555), (95, 545), (D, 555)]),
        (t, ROT, [(0, 0), (95, -0.018), (D, 0)]),
        (P["coda"], ROT, [(0, 0), (60, 0.12), (120, -0.06), (D, 0)]),
        (P["ombra"], SX, [(0, 1), (80, 1.012), (D, 1)]),
    ])
    B = 240  # un battito ogni quattro secondi, piu' uno doppio
    ciglia = anim("ciglia", B, battito(P, 150, B))
    Z, W = P["zampa_dl"], 150
    saluto = anim("saluto", W, [
        (Z, ROT, [(0, 0), (22, -1.35), (36, -1.8), (50, -1.3), (64, -1.8), (78, -1.3), (92, -1.8), (106, -1.4), (W, 0)]),
        (Z, X, [(0, 812), (22, 842), (106, 842), (W, 812)]),
        (Z, Y, [(0, 832), (22, 800), (106, 800), (W, 832)]),
        (t, ROT, [(0, 0), (24, 0.06), (106, 0.06), (W, 0)]),
        (t, Y, [(0, 555), (24, 546), (106, 546), (W, 555)]),
        (ba, SY, [(0, 1), (24, 1.02), (106, 1.02), (W, 1)]), (ba, SX, [(0, 1), (W, 1)]),
        (bb, SY, [(0, 1), (24, 1.012), (106, 1.012), (W, 1)]),
        (co, SY, [(0, 1), (W, 1)]),
        (P["coda"], ROT, [(0, 0), (30, 0.2), (55, -0.15), (80, 0.2), (105, -0.15), (W, 0)]),
        (P["ombra"], SX, [(0, 1), (W, 1)]),
    ], ciclo=False)
    return [respiro, ciglia, saluto]

def battito(P, quando, durata):
    """Occhi che si schiacciano e lasciano il posto a un arco chiuso, per sei fotogrammi."""
    a, b, c, d = quando, quando + 5, quando + 11, quando + 16
    schiaccia = [(0, 1), (a, 1), (b, 0.08), (c, 0.08), (d, 1), (durata, 1)]
    via = [(0, 1), (a + 3, 1), (b, 0), (c, 0), (c + 2, 1), (durata, 1)]
    ecco = [(0, 0), (a + 3, 0), (b, 1), (c, 1), (c + 2, 0), (durata, 0)]
    o = []
    for nome in ("sx", "dx"):
        if "occhio_" + nome in P:
            o += [(P["occhio_" + nome], SY, schiaccia), (P["occhio_" + nome], OP, via), (P["chiuso_" + nome], OP, ecco)]
    return o

# ---------- Slo di lato, per il passo ----------
def di_lato():
    P = {}
    forma_testa = liscia([(0, -228), (140, -185), (225, -70), (240, 40), (264, 98), (236, 152), (150, 205), (10, 230),
                          (-140, 195), (-225, 90), (-235, -40), (-170, -160)], k=0.175)
    testa_forma = S("testa-forma", [forma_testa], [VOL_CREMA(-70, -90, 410), tratto()])
    P["occhio_sx"] = occhio("occhio", 78, 35, 78, 90, (-18, -40, 23), (46, 38, 8))
    P["occhio_sx"]["kids"][2]["clip"] = P["occhio_sx"]["kids"][3]["id"]
    P["chiuso_sx"] = S("occhio-chiuso", [liscia([(6, 42), (42, 66), (78, 74), (114, 66), (150, 42)], k=0.2, chiusa=False)], [tratto(w=8)], op=0)
    piega = S("palpebra", [liscia([(-2, 92), (-24, 40), (-14, -22), (18, -60)], k=0.2, chiusa=False)], [tratto(w=4)])
    bocca = S("bocca", [liscia([(186, 128), (200, 141), (218, 143), (242, 122)], k=0.2, chiusa=False)], [tratto(w=6)])
    guancia = S("guancia", [ell(104, 66)], [fill(GUANCIA)], x=-42, y=128, clip=testa_forma["id"])
    lucido = S("testa-lucido", [ell(180, 115)], [sfuma("FFFFFF", 0.75, 50)], x=-95, y=-125, rot=-0.5, clip=testa_forma["id"])
    P["testa"] = G("testa", 830, 470, [G("occhi", 0, 0, [P["chiuso_sx"], P["occhio_sx"], piega]), bocca, guancia, lucido, testa_forma])

    forma_guscio = liscia([(232, 800), (255, 690), (330, 572), (470, 492), (620, 505), (720, 590), (762, 720), (730, 830),
                           (600, 872), (440, 880), (310, 858)], k=0.17, angoli=(0,))
    guscio_forma = S("guscio-forma", [forma_guscio], [VOL_ROSSO(400, 610, 390), tratto()])
    cx, cy, r = 478, 672, 90
    esa = [(cx + r * math.cos(math.radians(a)), cy + r * 0.93 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    righe = [dict(k="path", v=[(x, y, 0, 0, 0, 0) for x, y in esa], chiusa=True)]
    for (x, y) in esa:
        righe.append(dict(k="path", v=[(x, y, 0, 0, 0, 0), (x + (x - cx) * 2.2, y + (y - cy) * 2.2, 0, 0, 0, 0)], chiusa=False))
    orlo = liscia([(244, 765), (320, 822), (450, 846), (600, 838), (745, 790)], k=0.19, chiusa=False)
    piastre = S("guscio-piastre", righe + [orlo], [tratto(ROSSO_R, 5)], clip=guscio_forma["id"])
    guscio_lucido = S("guscio-lucido", [ell(180, 90)], [sfuma("FFFFFF", 0.45, 45)], x=390, y=580, rot=-0.55, clip=guscio_forma["id"])
    P["guscio"] = G("guscio", 0, 0, [piastre, guscio_lucido, guscio_forma])

    forma_corpo = liscia([(330, 850), (480, 805), (720, 745), (830, 730), (862, 800), (800, 900), (610, 948), (420, 932), (338, 898)], k=0.18)
    pancia = S("pancia", [ell(330, 70)], [fill(PANCIA), tratto(INK, 4, 0.55)], x=600, y=905, rot=-0.05)
    corpo = G("corpo", 0, 0, [pancia, S("corpo-forma", [forma_corpo], [VOL_CREMA(650, 780, 330), tratto()])])
    P["coda"] = G("coda", 278, 838, [S("coda-forma", [liscia([(10, -30), (-92, -22), (-18, 28), (30, 20)], k=0.16, angoli=(1,))], [VOL_CREMA(-20, -10, 110), tratto()])])

    P["zampa_dv"] = zampa("zampa-davanti-vicina", 705, 850, 0.82)
    P["zampa_dl"] = zampa("zampa-davanti-lontana", 795, 846, 0.78)
    P["zampa_pv"] = zampa("zampa-dietro-vicina", 388, 860, 0.82)
    P["zampa_pl"] = zampa("zampa-dietro-lontana", 476, 858, 0.78)

    bx, by = 520, 900
    P["busto_alto"] = G("busto-guscio", bx, by, [G("sposta", -bx, -by, [P["guscio"]])])
    P["busto_basso"] = G("busto-corpo", bx, by, [G("sposta", -bx, -by, [corpo])])
    P["coda_g"] = G("busto-coda", bx, by, [G("sposta", -bx, -by, [P["coda"]])])
    P["ombra"] = S("ombra", [ell(720, 66)], [sfuma("000000", 0.16, 40)], x=570, y=1022)
    P["slo"] = G("slo", 0, 0, [P["testa"], P["busto_alto"], P["zampa_dv"], P["zampa_pv"], P["busto_basso"],
                              P["zampa_dl"], P["zampa_pl"], P["coda_g"]])
    return G("radice", 0, 0, [P["slo"], P["ombra"]], sx=0.5, sy=0.5), P

def anim_passo(P):
    D, A, SU = 72, 0.34, 16
    q, m, tq = D // 4, D // 2, 3 * D // 4
    tr = []
    for nome, fase in (("zampa_dv", 0), ("zampa_pl", 0), ("zampa_dl", 1), ("zampa_pv", 1)):
        z = P[nome]; y0 = z["y"]
        if fase == 0:   # appoggio 0->meta', poi volo
            tr += [(z, ROT, [(0, -A, "lin"), (m, A), (tq, -A * 0.1), (D, -A)]),
                   (z, Y, [(0, y0), (m, y0), (tq, y0 - SU), (D, y0)])]
        else:           # volo 0->meta', poi appoggio
            tr += [(z, ROT, [(0, A), (q, -A * 0.1), (m, -A, "lin"), (D, A)]),
                   (z, Y, [(0, y0), (q, y0 - SU), (m, y0), (D, y0)])]
    su = [(0, 900), (q, 893), (m, 900), (tq, 893), (D, 900)]
    for g in ("busto_alto", "busto_basso", "coda_g"):
        tr.append((P[g], Y, su))
    tr += [(P["busto_alto"], ROT, [(0, -0.018), (m, 0.018), (D, -0.018)]),
           (P["testa"], Y, [(0, 470), (q + 5, 461), (m + 5, 470), (tq + 5, 461), (D, 470)]),
           (P["testa"], ROT, [(0, 0.03), (m, -0.03), (D, 0.03)]),
           (P["coda"], ROT, [(0, -0.2), (m, 0.2), (D, -0.2)])]
    passo = anim("passo", D, tr)
    ciglia = anim("ciglia-lato", 216, battito(P, 140, 216))
    return [passo, ciglia]

def macchina(name, strati, saluto=None):
    """strati: [(nome, animazione)] -> ogni strato parte dalla sua animazione.
    saluto: (animazione, percorso del dato) -> il primo strato passa al saluto finche' il dato e' vero."""
    mid = nid()
    o = [f'        <StateMachine name="{name}" id="{mid}">']
    for i, (nome, a) in enumerate(strati):
        sid, wid = nid(), nid()
        o += [f'            <StateMachineLayer name="{nome}" id="{nid()}">',
              '                <AnyState x="200" y="-120"/>', '                <ExitState x="400" y="-120"/>',
              f'                <EntryState><StateTransition stateToId="{sid}"/></EntryState>']
        if i == 0 and saluto:
            o += [f'                <AnimationState x="200" animationId="{a["id"]}" id="{sid}">',
                  f'                    <StateTransition stateToId="{wid}" duration="180">',
                  '                        <TransitionViewModelCondition opValue="equal">',
                  '                            <TransitionPropertyViewModelComparator><BindablePropertyBoolean>',
                  f'                                <DataBindContext sourcePathIds="{saluto[1]}" propertyKey="634"/>',
                  '                            </BindablePropertyBoolean></TransitionPropertyViewModelComparator>',
                  '                            <TransitionValueBooleanComparator value="true"/>',
                  '                        </TransitionViewModelCondition>',
                  '                    </StateTransition>',
                  '                </AnimationState>',
                  f'                <AnimationState x="440" animationId="{saluto[0]["id"]}" reset="true" id="{wid}">',
                  f'                    <StateTransition stateToId="{sid}" duration="200" enableExitTime="true" exitTimeIsPercetange="true" exitTime="100"/>',
                  '                </AnimationState>']
        else:
            o.append(f'                <AnimationState x="200" animationId="{a["id"]}" id="{sid}"/>')
        o.append('            </StateMachineLayer>')
    return mid, o + ["        </StateMachine>"]

def tavola(name, radice, anims, strati, lato=600, ax=0, saluto=None, vm=None):
    mid, sm = macchina("Slo", strati, saluto)
    sid = nid()
    dati = f' viewModelId="{vm[0]}" viewModelInstanceId="{vm[1]}"' if vm else ""
    o = [f'    <Artboard defaultStateMachineId="{mid}"{dati} styleId="{sid}" x="{ax}" width="{lato}" height="{lato}" name="{name}" id="{nid()}">',
         f'        <LayoutComponentStyle name="Stile" id="{sid}"/>']
    if SFONDO:  # solo per i video di prova: nel file consegnato la tavola e' trasparente
        o.append(f'        <Fill name="Sfondo"><SolidColor colorValue="FF{SFONDO}" name="C"/></Fill>')
    o += rml(radice) + sm
    for a in anims: o += rml_anim(a)
    return o + ["    </Artboard>"]

def scrivi_svg(path, radice, lato=600):
    defs = []
    corpo = svg(radice, defs)
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {lato} {lato}" width="{lato}" height="{lato}">\n<defs>\n' + "\n".join(defs) + "\n</defs>\n" + "\n".join(corpo) + "\n</svg>\n")

SFONDO = os.environ.get("SLO_SFONDO", "")

if __name__ == "__main__":
    r3, P = tre_quarti()
    a3 = anim_tre_quarti(P)
    rl, L = di_lato()
    al = anim_passo(L)
    vm, ist, prop = nid(), nid(), nid()
    doc = ['<Rive version="1" kind="fragment">']
    doc += tavola("Slo", r3, a3, [("corpo", a3[0]), ("ciglia", a3[1])], saluto=(a3[2], f"{vm}-{prop}"), vm=(vm, ist))
    doc += tavola("SloCammina", rl, al, [("passo", al[0]), ("ciglia", al[1])], ax=700)
    doc += [f'    <ViewModel defaultInstanceId="{ist}" name="Slo" id="{vm}">',
            f'        <ViewModelPropertyBoolean name="saluta" id="{prop}"/>',
            f'        <ViewModelInstance exports="true" name="Base" id="{ist}">',
            f'            <ViewModelInstanceBoolean propertyValue="false" viewModelPropertyId="{prop}"/>',
            '        </ViewModelInstance>', '    </ViewModel>', "</Rive>"]
    open(os.path.join(QUI, "slo", "scene.rml"), "w").write("\n".join(doc) + "\n")
    scrivi_svg(os.path.join(QUI, "slo", "slo-tre-quarti.svg"), r3)
    scrivi_svg(os.path.join(QUI, "slo", "slo-lato.svg"), rl)
    print("scritti scene.rml, slo-tre-quarti.svg, slo-lato.svg")
