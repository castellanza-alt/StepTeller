"""Il mondo della Home di NEAT 2.0 (T-039), con la mano di mondo.py di T-037 (stessi materiali, luce, camera, contorno).

Uso:  blender -b --factory-startup --python mondo_home.py -- <cartella> <giorno|sera|notte> [solo nome,nome]
Rende gli strati grezzi (PNG trasparenti a 2x) e grezzi.json con la posizione di ognuno; poi taglia_mondo.py li ritaglia,
li divide in pezzi da 2048 px al massimo e scrive mondo.json. 1 unita' di Blender = 1 punto su uno schermo largo 393.
x = 0 e' il bordo sinistro dello schermo quando Slo e' a casa; Slo sta a 131 + 1572 * p.
"""
import os, random
QUI = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(QUI, "../../T-037-primo-avvio/animato/mondo.py")).read()
_a, _r = SRC.split("# ---------------------------------------------------------------- oggetti\n")
exec(_a.replace("vertices=40)", "vertices=40 if smusso else 96)"))   # tondi lisci: con 40 lati e lo smusso la linea resta pulita
TESSERE = []
SOLO = ARGS[2].split(",") if len(ARGS) > 2 else None
X0, X1 = -140, 2166                                  # quanto e' lungo il primo piano
R_O = "9C8A88"
rosso = lambda b=0.22: mat(ROSSO, lucido=0.35, ombra=R_O, bordo=b)
VETRO = mat("FFD27A", bordo=0.0, ombra="FFE8B0", acceso=True) if not GIORNO else mat("56607E", bordo=0.0, ombra="9AA0B4")
ACQUA = mat("A9D3E6", bordo=0.10, ombra="9FB4C4", lucido=0.25)
ERBA = mat("A6C866", bordo=0.12, ombra="8C9E74")

PP = coll("primo_piano")
L_ = X1 - X0 + 800
CX = (X0 + X1) / 2
scatola(PP, mat(PRATO, bordo=0.0), (CX, -700, -10), (L_, 1400, 20), smusso=0)
scatola(PP, mat(STRADA, bordo=0.0, ombra="D4C3A4"), (CX, 36, -3), (L_, 72, 8), smusso=3, seg=3)
scatola(PP, mat(PRATO2, bordo=0.0), (CX, 240, -10), (L_, 336, 20), smusso=0)
random.seed(7)


def ciuffo(c, x, y, h):
    for k, (dx, a) in enumerate(((-2.6, -24), (0, 0), (2.6, 24))):
        bpy.ops.mesh.primitive_cone_add(radius1=2.4, radius2=0.3, depth=h * (0.75 if k != 1 else 1.0),
                                        location=(x + dx, y, h * 0.4), rotation=(0, math.radians(a), 0), vertices=16)
        metti(bpy.context.object, c, ERBA)


def bordo_strada(c, a, b, prato=True):
    x = a
    while x < b:
        for yy in (-5, 77):
            if random.random() < 0.55:
                sfera(c, mat(BORDO_S, bordo=0.1), (x + random.uniform(-6, 6), yy + random.uniform(-3, 3), 0.5),
                      (random.uniform(4, 7), random.uniform(3, 5), 2.6), 24)
        if random.random() < 0.7:
            ciuffo(c, x + random.uniform(-5, 5), -14 + random.uniform(-6, 3), random.uniform(11, 16))
        if prato and random.random() < 0.4:
            ciuffo(c, x + 8, 100 + random.uniform(0, 60), random.uniform(7, 10))
        x += 19.5


bordo_strada(PP, X0 - 20, X1 + 20)
# collinette del prato: si sovrappongono sempre, il bordo dietro del prato non si vede mai
x, i = X0 - 120, 0
while x < X1 + 200:
    r = random.uniform(235, 285)
    sfera(PP, mat(PRATO2, bordo=0.26, ombra="A9B98A"), (x, 330, -40), (r, 60, 40 + (44, 58, 40, 54)[i % 4]))
    x += r * 0.95
    i += 1


NERO = mat("141414", bordo=0.0, ombra="FFFFFF")
NL = coll("senza_linea")


def nl(o):
    NL.objects.link(o)
    return o


def oblo(c, x, y, z, r):
    """Finestra tonda: contorno nero, cornice crema, vetro (la linea automatica qui viene a pezzi)."""
    for k, (rr, m) in enumerate(((r + 3.7, NERO), (r + 2.5, mat(CREMA2, bordo=0.0)), (r + 0.9, NERO), (r, VETRO))):
        nl(cilindro(c, m, (x, y - 0.6 * k, z), rr, 1.2, rot=(math.radians(90), 0, 0)))


def casa(c, cx):
    scatola(c, mat(CREMA), (cx, 150, 34), (86, 66, 68), smusso=7)
    for s in (-1, 1):
        scatola(c, rosso(), (cx + s * 25, 150, 92), (66, 82, 14), smusso=6, rot=(0, math.radians(s * 38), 0))
    scatola(c, rosso(), (cx + 22, 150, 112), (14, 14, 28), smusso=4)
    scatola(c, mat(SCURO, ombra="808080"), (cx - 14, 116, 22), (20, 4, 42), smusso=5)
    sfera(c, mat("D9B25B" if GIORNO else "E8C35A", bordo=0.0), (cx - 9, 113, 22), 2.2, 16)
    for k, (g, m) in enumerate(((2.4, NERO), (0, mat(CREMA2, bordo=0.0)), (-5.2, NERO), (-7.6, VETRO))):
        nl(scatola(c, m, (cx + 20, 116 - 0.8 * k, 40), (26 + g, 1.6, 24 + g), smusso=0.7))


def casetta(c, cx, y):
    scatola(c, mat(CREMA), (cx, y, 26), (56, 44, 52), smusso=6)
    for s_ in (-1, 1):
        scatola(c, rosso(), (cx + s_ * 17, y, 70), (44, 56, 11), smusso=5, rot=(0, math.radians(s_ * 40), 0))
    oblo(c, cx + 8, y - 22.5, 32, 7)
    scatola(c, mat(SCURO, ombra="808080"), (cx - 12, y - 22, 16), (14, 3, 30), smusso=4)


CH = mat(CHIOMA, bordo=0.26, ombra="8FA06E", lucido=0.15)


def albero(x, y, h, r):
    cilindro(PP, mat(TRONCO), (x, y, h / 2), 6, h)
    palle(PP, CH, [(x - r * .45, y, h + r * .2, r * .62), (x + r * .45, y, h + r * .15, r * .6),
                   (x, y, h + r * .7, r * .7), (x, y - r * .3, h + r * .1, r * .5)])


def cespuglio(x, y, r):
    palle(PP, CH, [(x - r * .5, y, r * .35, r * .55), (x + r * .5, y, r * .3, r * .5), (x, y, r * .55, r * .62)])


casa(PP, 58)
casetta(PP, 420, 232)
casetta(PP, 1580, 236)
for a in ((-26, 230, 46, 58), (300, 262, 52, 54), (770, 250, 48, 58), (905, 272, 56, 50), (1225, 262, 50, 56),
          (1650, 262, 54, 54), (1960, 240, 50, 58), (2130, 262, 48, 52)):
    albero(*a)
for a in ((246, 112, 28), (455, 118, 26), (862, 112, 30), (1160, 116, 26), (1545, 112, 28), (1905, 114, 30), (2070, 112, 26)):
    cespuglio(*a)
# mulino (le pale sono uno strato a parte: girano)
MX, MY = 1128, 205
bpy.ops.mesh.primitive_cone_add(radius1=30, radius2=20, depth=96, location=(MX, MY, 48), vertices=48)
b_ = bpy.context.object.modifiers.new("s", "BEVEL"); b_.width, b_.segments, b_.limit_method = 4, 4, "NONE"
metti(bpy.context.object, PP, mat(CREMA))
bpy.ops.mesh.primitive_cone_add(radius1=27, radius2=2, depth=30, location=(MX, MY, 110), vertices=48)
b_ = bpy.context.object.modifiers.new("s", "BEVEL"); b_.width, b_.segments = 2, 3
metti(bpy.context.object, PP, rosso())
scatola(PP, mat(SCURO, ombra="808080"), (MX, MY - 28, 16), (16, 6, 32), smusso=5)
oblo(PP, MX, MY - 27.5, 56, 5.5)
PALE = coll("pale")
for k in range(4):
    a = math.radians(90 * k + 22)
    ux, uz = math.cos(a), math.sin(a)
    scatola(PALE, mat(CREMA2), (ux * 26, 0, uz * 26), (52, 3, 4), smusso=1.2, rot=(0, -a, 0))
    scatola(PALE, rosso(0.1), (ux * 33 - uz * 7, 0.5, uz * 33 + ux * 7), (36, 2.4, 13), smusso=1.6, rot=(0, -a, 0))
sfera(PALE, rosso(), (0, -3, 0), 6, 24)

# oggetti delle tappe, ognuno centrato in x = 0
PAN = coll("panchina")
for dz, dy in ((14, 0), (30, 10)):
    scatola(PAN, rosso(), (0, 105 + dy, dz + 6), (74, 9, 7), smusso=3)
scatola(PAN, rosso(), (0, 120, 40), (74, 5, 9), smusso=3)
for sx in (-30, 30):
    scatola(PAN, mat(SCURO, ombra="808080"), (sx, 105, 7), (5, 5, 14), smusso=2)
    scatola(PAN, mat(SCURO, ombra="808080"), (sx, 118, 18), (5, 5, 36), smusso=2)


def tubo(c, m, pti, r):
    cu = bpy.data.curves.new("t", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 6, True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(pti) - 1)
    for p, q in zip(sp.points, pti):
        p.co = (*q, 1)
    sp.use_endpoint_u, sp.order_u = True, 3
    o = bpy.data.objects.new("t", cu)
    sc.collection.objects.link(o)
    for a in bpy.context.view_layer.objects:
        a.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target="MESH")
    return metti(bpy.context.object, c, m)


FON = coll("fontana")
fy = 135
cilindro(FON, mat(CREMA), (0, fy, 9), 46, 20, smusso=5)
cilindro(FON, rosso(), (0, fy, 21), 48, 7, smusso=3)
cilindro(FON, ACQUA, (0, fy, 23.5), 40, 4, smusso=1)
cilindro(FON, mat(CREMA2), (0, fy, 40), 7, 40)
cilindro(FON, rosso(), (0, fy, 60), 24, 8, smusso=3.5)
cilindro(FON, ACQUA, (0, fy, 63.5), 19, 3, smusso=1)
cilindro(FON, mat(CREMA2), (0, fy, 70), 4.5, 16)
sfera(FON, rosso(), (0, fy, 82), 7, 32)
GETTO = mat("D9EEF6", bordo=0.12, ombra="B4C8D4")
for a in (-1, -0.45, 0.45, 1):
    w = 33 * a
    dy = -14 if abs(a) < 0.6 else 0
    tubo(FON, GETTO, [(a * 5, fy + dy * .2, 84), (w * .55, fy + dy * .5, 100), (w * .95, fy + dy, 84), (w * 1.02, fy + dy, 26)], 2.3)

PON = coll("ponte")
pr = 105
palle(PON, ACQUA, [(-26, pr + 12, 0, 30, (1.6, 0.85, 0.10)), (26, pr + 10, 0, 32, (1.7, 0.9, 0.10)), (0, pr + 12, 0, 34, (1.6, 1.0, 0.10))], soglia=0.3)
for sx, sy, r in ((-72, 4, 7), (-60, -8, 5), (70, 0, 7), (60, -9, 5), (-20, -16, 4.5), (18, -17, 5)):
    sfera(PON, mat("E6DCC8", bordo=0.18), (sx, pr + sy, 1.5), (r, r * .8, r * .7), 24)
zt = lambda x: 7 + 30 * (1 - (x / 62.0) ** 2)
tav = 15
for i in range(tav):
    x = -58 + 116 * i / (tav - 1)
    ang = math.atan(-2 * 30 * x / 62.0 ** 2)
    scatola(PON, rosso(0.12), (x, pr + 26, zt(x)), (9.2, 30, 5), smusso=1.6, seg=3, rot=(0, -ang, 0))
for yy in (pr + 9, pr + 43):
    tubo(PON, rosso(), [(x, yy, zt(x) + 20) for x in range(-60, 61, 12)], 3.0)
    for x in (-58, -30, 0, 30, 58):
        if yy < pr + 20:
            cilindro(PON, mat(CREMA), (x, yy, zt(x) + 7), 3.4, 26)
        sfera(PON, rosso(), (x, yy, zt(x) + 23), 4.0, 24)

# bandierina dell'obiettivo: asta e stoffa a parte
AS = coll("asta")
cilindro(AS, mat(CREMA), (0, 88, 62), 3.2, 124, smusso=1.5)
sfera(AS, rosso(), (0, 88, 126), 6.5, 24)
cilindro(AS, rosso(), (0, 88, 4), 13, 9, smusso=3.5)


def stoffa(c, m, x, z, w, h, y=86, onda=0.0):
    """Stoffa con una piega morbida."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=2, size=1)
    o = bpy.context.object
    for v in o.data.vertices:
        u = v.co.x + 0.5
        v.co = (u * w, onda * 6 * math.sin(u * 6.0), v.co.y * h + onda * 2.6 * math.sin(u * 6.0) * u)
    so = o.modifiers.new("sp", "SOLIDIFY"); so.thickness = 1.8
    o.location = (x, y, z)
    return metti(o, c, m)


stoffa(coll("bandiera"), rosso(0.05), 3, 104, 56, 35)
for nome, m in (("gagliardetto_rosso", rosso(0.05)), ("gagliardetto_bianco", mat("FFFDF6", bordo=0.12, ombra="D8CDBE"))):
    c = coll(nome)
    cilindro(c, mat(CREMA), (0, 92, 34), 2.4, 68, smusso=1)
    sfera(c, rosso() if "rosso" in nome else mat("FFFDF6", bordo=0.2, ombra="D8CDBE"), (0, 92, 70), 4.8, 24)
    stoffa(c, m, 2, 56, 28, 19, y=90, onda=0.7)

FIORI = []


def fiori(nome, x, y, n, seme):
    c = coll(nome)
    rnd = random.Random(seme)
    for i in range(n):
        fx_, fy_ = x + rnd.uniform(-22, 22), y + rnd.uniform(-8, 8)
        h = rnd.uniform(16, 28)
        cilindro(c, mat("9DB873"), (fx_, fy_, h / 2), 1.1, h)
        for k in range(5):
            a = 2 * math.pi * k / 5 + rnd.uniform(0, 1)
            sfera(c, mat("E5231B", lucido=0.25, ombra=R_O), (fx_ + 4.2 * math.cos(a), fy_ - 1, h + 4.2 * math.sin(a)), 3.6, 20)
        sfera(c, mat("F7E2A2", bordo=0.0), (fx_, fy_ - 3, h), 2.4, 16)
    FIORI.append((nome, x))


for k, (x, n) in enumerate(((-12, 3), (346, 4), (480, 3), (890, 4), (1190, 3), (1620, 4), (1880, 4), (2020, 3))):
    fiori("fiori_%d" % (k + 1), x, 76, n, k + 1)

# colline: ognuna lunga quanto serve alla sua parallasse
CV, CL = coll("colline_vicine"), coll("colline_lontane")
W_V, W_L = 1440, 940
x, i = -90, 0
while x < W_V + 160:
    r, h = (230, 260, 240, 255, 225)[i % 5], (150, 190, 158, 204, 170)[i % 5]
    sfera(CV, mat(COLL_V, bordo=0.32, ombra="93A877"), (x, 0, -20), (r, 120, h))
    sfera(CV, mat(COLL_V, bordo=0.32, ombra="93A877"), (x + r * 0.45, -30, -40), (r * 0.5, 90, h * 0.72))
    x += r * 1.16
    i += 1
x, i = 40, 0
while x < W_L + 160:
    r, h = (220, 260, 230, 250)[i % 4], (230, 270, 240, 262)[i % 4]
    sfera(CL, mat(COLL_L, bordo=0.24, ombra="AFBC9A"), (x, 0, -20), (r, 120, h))
    x += r * 1.15
    i += 1
for i, r in enumerate((24, 19, 15)):
    palle(coll("nuvola_%d" % (i + 1)), mat("FFFDF8", bordo=0.16, ombra="E2DCD3"),
          [(0, 0, -r * .2, r * 1.0, (2.0, 0.8, 0.55)), (-r * 1.05, 0, -r * .05, r * .62), (-r * .35, 0, r * .35, r * .8),
           (r * .5, 0, r * .3, r * .72), (r * 1.15, 0, -r * .05, r * .55)], soglia=0.5)
sfera(coll("luna"), mat("FFF6D8", bordo=0.18, ombra="E9D9A8", acceso=True), (0, 0, 0), 22, 48)

# storico: pezzo di strada che si ripete (4 giorni da 56 punti), sasso del Jolly, casa da sola
PASSO_G = 56 * 4
ST = coll("strada_giorni")
scatola(ST, mat(PRATO, bordo=0.0), (0, -700, -10), (1600, 1400, 20), smusso=0)
scatola(ST, mat(STRADA, bordo=0.0, ombra="D4C3A4"), (0, 36, -3), (1600, 72, 8), smusso=3, seg=3)
scatola(ST, mat(PRATO2, bordo=0.0), (0, 240, -10), (1600, 336, 20), smusso=0)
for rip in (-2, -1, 0, 1, 2):
    random.seed(21)
    bordo_strada(ST, rip * PASSO_G, (rip + 1) * PASSO_G - 25)
SA = coll("sasso")
sfera(SA, mat("DDD2C0", bordo=0.3, ombra="A79C92", lucido=0.2), (0, 92, 12), (24, 18, 19), 48)
sfera(SA, mat("DDD2C0", bordo=0.3, ombra="A79C92", lucido=0.2), (19, 88, 5), (11, 9, 9), 32)
casa(coll("casa"), 0)


def stella(c, m, r, z, y, sp=5):
    me = bpy.data.meshes.new("st")
    pt = [(math.sin(math.pi * k / 5) * (r if k % 2 == 0 else r * .5), 0, math.cos(math.pi * k / 5) * (r if k % 2 == 0 else r * .5)) for k in range(10)]
    me.from_pydata(pt, [], [list(range(10))[::-1]])
    o = bpy.data.objects.new("st", me)
    sc.collection.objects.link(o)
    o.location = (0, y, z)
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness, so.offset = sp, 0
    b = o.modifiers.new("b", "BEVEL"); b.width, b.segments, b.limit_method = 2.0, 4, "ANGLE"
    return metti(o, c, m, liscio=False)


# il Jolly: tessera rossa come quelle di NEAT, con la stella crema
J = coll("jolly")
scatola(J, rosso(0.3), (0, 0, 60), (92, 26, 116), smusso=16, seg=8)
stella(J, mat("FFF8EA", bordo=0.12, ombra="D9C9B4"), 35, 60, -15, 8)
# il regalo: scatola crema col nastro rosso
G_ = coll("regalo")
scatola(G_, mat("FFF8EA", bordo=0.2), (0, 0, 40), (104, 84, 80), smusso=8, seg=6)
scatola(G_, mat("FFF8EA", bordo=0.2), (0, 0, 86), (116, 96, 22), smusso=7, seg=6)
scatola(G_, rosso(), (0, 0, 40), (20, 87, 81), smusso=3)
scatola(G_, rosso(), (0, 0, 86.5), (21, 99, 24), smusso=3)
for s_ in (-1, 1):
    tubo(G_, rosso(), [(0, -20, 99), (s_ * 26, -20, 128), (s_ * 46, -20, 118), (s_ * 34, -20, 102), (0, -20, 101)], 6.5)
sfera(G_, rosso(), (0, -22, 103), 9, 32)

_l = _r.split("# ---------------------------------------------------------------- luce, camera, resa\n")[1].split("\nif TESSERE:\n    p = ")[0]
exec(_l)

strati = {}


def fai(nome, *a, **k):
    if SOLO is None or nome in SOLO:
        strati[nome] = rendi(nome, [nome], *a, **k)


fai("primo_piano", X0, X1, -80, 330, 1.0)
fai("colline_vicine", -60, W_V, 60, 420, 0.55)
fai("colline_lontane", -60, W_L, 60, 420, 0.25)
for n, x in FIORI:
    fai(n, x - 40, x + 40, -10, 90, 1.0)
for n in ("panchina", "fontana", "ponte"):
    fai(n, -90, 90, 10, 180, 1.0)
fai("asta", -30, 30, 10, 190, 1.0)
fai("bandiera", -10, 70, 100, 160, 1.0)
for n in ("gagliardetto_rosso", "gagliardetto_bianco"):
    fai(n, -20, 50, 10, 130, 1.0)
fai("pale", -65, 65, -65, 65, 1.0)
for i in (1, 2, 3):
    fai("nuvola_%d" % i, -70, 70, -45, 45, 0.06)
if MODO == "notte":
    fai("luna", -30, 30, -30, 30, 0.0)
fai("strada_giorni", 0, PASSO_G, -30, 80, 1.0)
fai("sasso", -40, 40, 10, 90, 1.0)
fai("casa", -70, 70, 10, 220, 1.0)
fai("jolly", -70, 70, -20, 130, 1.0)
fai("regalo", -80, 80, -40, 160, 1.0)
p = os.path.join(OUT, "grezzi.json")
D = json.load(open(p)) if SOLO and os.path.exists(p) else {"mulino": [MX, Y0 - (MY - 34) * math.sin(INCL) - 101 * math.cos(INCL)], "strati": {}}
D["strati"].update(strati)
json.dump(D, open(p, "w"), indent=1)
print("FATTO", len(strati))
