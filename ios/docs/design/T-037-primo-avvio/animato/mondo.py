"""Il mondo del primo avvio modellato in Blender e reso a strati trasparenti (T-037, secondo giro).

Uso:  blender -b --factory-startup --python mondo.py -- <cartella> [giorno|sera|notte] [tessere]
Con «tessere» rende solo le quattro tessere N E A T della schermata 0 e le aggiunge a strati.json.
Scrive un PNG per strato e strati.json (dove sta ogni strato sullo schermo, in punti, a scorrimento zero, e quanto
scorre: 1 = con la strada, meno = piu' lontano). Unita': 1 di Blender = 1 punto dello schermo (393 x 852).
Camera ortogonale inclinata di INCL gradi verso il basso, 2 pixel per punto. Luce dall'alto a sinistra come su Slo,
ombre morbide, colore compresso in poche tinte morbide, contorno nero Freestyle dello stesso peso di quello di Slo.
"""
import bpy, math, json, os, sys
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "/Volumes/SSD/Temp/NEAT/t037-animato/strati"
MODO = ARGS[1] if len(ARGS) > 1 else "giorno"
os.makedirs(OUT, exist_ok=True)
PX = 2.0                    # pixel per punto
INCL = math.radians(24)     # quanto la camera guarda in giu'
Y0 = 640.0                  # riga dello schermo (punti) dove cade il bordo davanti della strada (y=0, z=0)
LINEA = 2.6                 # spessore del contorno in pixel (quello di Slo alla sua scala)
SU = Vector((0, math.sin(INCL), math.cos(INCL)))
DIR = Vector((0, math.cos(INCL), -math.sin(INCL)))

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


MATS = {}


def mescola(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]
    cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "".join("%02X" % round(x + (y - x) * t) for x, y in zip(ca, cb))


# la luce di ogni momento: (ombra verso cui scurire, quanto, colore della parte in luce)
LUCI = {"giorno": (None, 0.0, "FFFFFF"), "sera": ("A86A86", 0.38, "FFE7CC"), "notte": ("27305E", 0.78, "9DB0E8")}


def mat(h, lucido=0.0, ombra="CDBFB2", bordo=0.22, acceso=False):
    """Colore pieno `h` schiarito dalla luce e scurito (verso `ombra`) dove la luce non arriva; i bordi rivolti
    altrove scuriscono un poco (`bordo`), come le forme di Slo; `lucido` aggiunge il riflesso bianco morbido."""
    k = (h, lucido, ombra, bordo, acceso)
    if k in MATS:
        return MATS[k]
    m = bpy.data.materials.new("m" + h)
    m.use_nodes = True
    nt = m.node_tree
    N, Lk = nt.nodes, nt.links.new
    N.clear()
    d = N.new("ShaderNodeBsdfDiffuse")
    s = N.new("ShaderNodeShaderToRGB")
    r = N.new("ShaderNodeValToRGB")
    Lk(d.outputs[0], s.inputs[0])
    k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = 0.5   # la luce va da 0,66
    Lk(s.outputs[0], k.inputs[0]); Lk(k.outputs[0], r.inputs[0])                           # (ombra) a 1,45 (pieno sole)
    e0, e1 = r.color_ramp.elements
    t_o, q, chiaro = LUCI[MODO]
    if acceso:                                # luce propria (finestre accese): non la tocca la luce del momento
        t_o, q, chiaro = None, 0.0, "FFFFFF"
    e0.position, e0.color = 0.34, lin(mescola(ombra, t_o, q) if t_o else ombra)
    e1.position, e1.color = 0.70, lin(chiaro)
    r.color_ramp.interpolation = "EASE"
    mul = N.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1
    mul.inputs[6].default_value = lin(h)
    Lk(r.outputs[0], mul.inputs[7])
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.35
    pw = N.new("ShaderNodeMath"); pw.operation = "MULTIPLY"; pw.inputs[1].default_value = bordo
    Lk(lw.outputs["Facing"], pw.inputs[0])
    inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    Lk(pw.outputs[0], inv.inputs[1])
    sc2 = N.new("ShaderNodeMix"); sc2.data_type = "RGBA"; sc2.blend_type = "MULTIPLY"
    sc2.inputs["Factor"].default_value = 1
    Lk(mul.outputs[2], sc2.inputs[6])
    cm = N.new("ShaderNodeCombineColor")
    for i in range(3):
        Lk(inv.outputs[0], cm.inputs[i])
    Lk(cm.outputs[0], sc2.inputs[7])
    col = sc2.outputs[2]
    if lucido and MODO == "notte":
        lucido *= 0.45
    if lucido:
        g = N.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value = 0.32
        g2 = N.new("ShaderNodeShaderToRGB")
        Lk(g.outputs[0], g2.inputs[0])
        rr = N.new("ShaderNodeValToRGB")
        a0, a1 = rr.color_ramp.elements
        a0.position, a0.color = 0.55, (0, 0, 0, 1)
        a1.position, a1.color = 1.0, (lucido, lucido, lucido, 1)
        rr.color_ramp.interpolation = "EASE"
        kg = N.new("ShaderNodeMath"); kg.operation = "MULTIPLY"; kg.inputs[1].default_value = 0.5
        Lk(g2.outputs[0], kg.inputs[0]); Lk(kg.outputs[0], rr.inputs[0])
        add = N.new("ShaderNodeMix"); add.data_type = "RGBA"; add.blend_type = "ADD"
        add.inputs["Factor"].default_value = 1
        Lk(col, add.inputs[6]); Lk(rr.outputs[0], add.inputs[7])
        col = add.outputs[2]
    em = N.new("ShaderNodeEmission")
    Lk(col, em.inputs[0])
    o = N.new("ShaderNodeOutputMaterial")
    Lk(em.outputs[0], o.inputs[0])
    MATS[k] = m
    return m


def coll(nome):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
    if c.name not in sc.collection.children:
        sc.collection.children.link(c)
    return c


def metti(o, c, m, liscio=True):
    for u in o.users_collection:
        u.objects.unlink(o)
    c.objects.link(o)
    if m is not None:
        o.data.materials.clear()
        o.data.materials.append(m)
    if liscio and o.type == "MESH":
        for p in o.data.polygons:
            p.use_smooth = True
    return o


def sfera(c, m, loc, r, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object
    o.scale = r if isinstance(r, tuple) else (r, r, r)
    return metti(o, c, m)


def scatola(c, m, loc, dim, smusso=6, seg=5, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    b = o.modifiers.new("smusso", "BEVEL")
    b.width, b.segments, b.limit_method = smusso, seg, "NONE"
    return metti(o, c, m, liscio=smusso > 0)


def cilindro(c, m, loc, r, h, rot=(0, 0, 0), smusso=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=40)
    o = bpy.context.object
    if smusso:
        b = o.modifiers.new("smusso", "BEVEL")
        b.width, b.segments, b.limit_method = smusso, 4, "NONE"
    return metti(o, c, m)


def palle(c, m, centri, soglia=0.6):
    """Forma gonfia fatta di sfere fuse (nuvole, chiome, cespugli), convertita in mesh per il contorno."""
    mb = bpy.data.metaballs.new("mb")
    mb.resolution = 2.0
    mb.render_resolution = 1.5
    mb.threshold = soglia
    for (x, y, z, r, *s) in centri:
        el = mb.elements.new()
        el.co = (x, y, z)
        el.radius = r
        if s:
            el.type = "ELLIPSOID"
            el.size_x, el.size_y, el.size_z = s[0]
    o = bpy.data.objects.new("palle", mb)
    sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    for a in bpy.context.view_layer.objects:
        a.select_set(False)
    o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    o = bpy.context.object
    return metti(o, c, m)


GIORNO = MODO == "giorno"
CREMA, CREMA2 = "FBF4E4", "F6EBD3"
ROSSO = "D8262B"
PRATO, PRATO2 = "EEF0CF", "DCE8B4"
COLL_V, COLL_L = "C6DC94", "DCE7BC"
STRADA, BORDO_S = "F3E3BB", "D9BF8E"
CHIOMA, TRONCO = "A8CC6C", "C99B66"
SCURO = "3A2A24"

# ---------------------------------------------------------------- oggetti
# le stesse forme della Home (T-039, mondo_home.py): colline senza macchia, stoffa ondulata, finestra tonda pulita
def mat_colle(h, ombra, bordo, z0, z1):
    """Come mat(), ma tra le quote z1 e z0 la forma si spiana (normale verso l'alto, bordo a zero): il piede della collina
    prende lo stesso colore del prato e le pieghe tra una collina e l'altra svaniscono scendendo. Le ombre restano."""
    m = mat(h, bordo=bordo, ombra=ombra).copy()
    N, Lk = m.node_tree.nodes, m.node_tree.links.new
    g = N.new("ShaderNodeNewGeometry")
    sx = N.new("ShaderNodeSeparateXYZ"); Lk(g.outputs["Position"], sx.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = z0, z1
    Lk(sx.outputs[2], mr.inputs["Value"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "VECTOR"
    mx.inputs[4].default_value = (0, 0, 1)
    Lk(mr.outputs[0], mx.inputs[0]); Lk(g.outputs["Normal"], mx.inputs[5])
    nn = N.new("ShaderNodeVectorMath"); nn.operation = "NORMALIZE"; Lk(mx.outputs[1], nn.inputs[0])
    for q in list(N):
        if q.type == "BSDF_DIFFUSE":
            Lk(nn.outputs[0], q.inputs["Normal"])
        if q.type == "MATH" and q.operation == "MULTIPLY" and q.inputs[0].is_linked and q.inputs[0].links[0].from_node.type == "LAYER_WEIGHT":
            k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = bordo
            Lk(mr.outputs[0], k.inputs[0]); Lk(k.outputs[0], q.inputs[1])
    return m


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


NERO = mat("141414", bordo=0.0, ombra="FFFFFF")
NL = coll("senza_linea")


def nl(o):
    NL.objects.link(o)
    return o


PP = coll("primo_piano")
COLLINA = mat_colle(PRATO2, "A9B98A", 0.26, 16, 60)
# terreno davanti alla strada e prato dietro
scatola(PP, mat(PRATO, bordo=0.0), (420, -700, -10), (1600, 1400, 20), smusso=0)
scatola(PP, mat(STRADA, bordo=0.0, ombra="D4C3A4"), (420, 36, -3), (1500, 72, 8), smusso=3, seg=3)
scatola(PP, mat(PRATO2, bordo=0.0), (420, 240, -10), (1400, 336, 20), smusso=0)
# sassolini sul bordo della strada (danno il passo quando scorre)
import random
random.seed(7)
for i in range(46):
    x = -60 + i * 21 + random.uniform(-6, 6)
    for yy in (-5, 77):
        if random.random() < 0.55:
            sfera(PP, mat(BORDO_S, bordo=0.1), (x, yy + random.uniform(-3, 3), 0.5), (random.uniform(4, 7), random.uniform(3, 5), 2.6), 24)
# ciuffi d'erba: tre foglie gonfie, sul bordo della strada e sparsi sul prato
ERBA = mat("A6C866", bordo=0.12, ombra="8C9E74")


def ciuffo(c, x, y, h):
    for k, (dx, a) in enumerate(((-2.6, -24), (0, 0), (2.6, 24))):
        bpy.ops.mesh.primitive_cone_add(radius1=2.4, radius2=0.3, depth=h * (0.75 if k != 1 else 1.0),
                                        location=(x + dx, y, h * 0.4), rotation=(0, math.radians(a), 0), vertices=16)
        metti(bpy.context.object, c, ERBA)


for i in range(60):
    x = -50 + i * 17.5 + random.uniform(-5, 5)
    if random.random() < 0.6:
        ciuffo(PP, x, -14 + random.uniform(-6, 3), random.uniform(11, 16))
    if random.random() < 0.35:
        ciuffo(PP, x + 8, 100 + random.uniform(0, 60), random.uniform(7, 10))

# collinette del prato (il bordo dietro del prato non si vede mai)
for (x, r, h) in ((-90, 240, 52), (200, 260, 40), (470, 250, 58), (760, 280, 44), (1010, 240, 54)):
    sfera(PP, COLLINA, (x, 330, -40), (r, 60, 40 + h))

# casa
cx = 58
scatola(PP, mat(CREMA), (cx, 150, 34), (86, 66, 68), smusso=7)
for s in (-1, 1):
    scatola(PP, mat(ROSSO, lucido=0.35, ombra="9C8A88"), (cx + s * 25, 150, 92), (66, 82, 14), smusso=6,
            rot=(0, math.radians(s * 38), 0))
scatola(PP, mat(ROSSO, lucido=0.3, ombra="9C8A88"), (cx + 22, 150, 112), (14, 14, 28), smusso=4)   # comignolo
scatola(PP, mat(SCURO, ombra="808080"), (cx - 14, 116, 22), (20, 4, 42), smusso=5)                   # porta
sfera(PP, mat("E8C35A" if not GIORNO else "D9B25B", bordo=0.0), (cx - 9, 113, 22), 2.2, 16)          # maniglia
scatola(PP, mat(CREMA2), (cx + 20, 117, 40), (26, 4, 24), smusso=3)                                  # cornice
VETRO = mat("FFD27A", bordo=0.0, ombra="FFE8B0", acceso=True) if not GIORNO else mat("56607E", bordo=0.0, ombra="9AA0B4")
scatola(PP, VETRO, (cx + 20, 115.5, 40), (19, 2, 17), smusso=2)


def oblo(c, x, y, z, r):
    """Finestra tonda: contorno nero, cornice crema, vetro (la linea automatica qui viene a pezzi)."""
    for k, (rr, m) in enumerate(((r + 3.7, NERO), (r + 2.5, mat(CREMA2, bordo=0.0)), (r + 0.9, NERO), (r, VETRO))):
        nl(cilindro(c, m, (x, y - 0.6 * k, z), rr, 1.2, rot=(math.radians(90), 0, 0)))


def casetta(c, cx, y):
    """La casetta vicino alla panchina: tetto rosso, finestra tonda che di sera si accende."""
    scatola(c, mat(CREMA), (cx, y, 26), (56, 44, 52), smusso=6)
    for s_ in (-1, 1):
        scatola(c, mat(ROSSO, lucido=0.35, ombra="9C8A88"), (cx + s_ * 17, y, 70), (44, 56, 11), smusso=5,
                rot=(0, math.radians(s_ * 40), 0))
    oblo(c, cx + 8, y - 22.5, 32, 7)
    scatola(c, mat(SCURO, ombra="808080"), (cx - 12, y - 22, 16), (14, 3, 30), smusso=4)


casetta(PP, 392, 230)

# alberi e cespugli
def albero(x, y, h, r):
    cilindro(PP, mat(TRONCO), (x, y, h / 2), 6, h, smusso=3)
    palle(PP, mat(CHIOMA, bordo=0.26, ombra="8FA06E", lucido=0.15), [(x - r * .45, y, h + r * .2, r * .62), (x + r * .45, y, h + r * .15, r * .6),
                                        (x, y, h + r * .7, r * .7), (x, y - r * .3, h + r * .1, r * .5)])


albero(-20, 230, 46, 58)
albero(336, 262, 52, 54)
albero(930, 240, 50, 56)


def cespuglio(x, y, r):
    palle(PP, mat(CHIOMA, bordo=0.26, ombra="8FA06E", lucido=0.15), [(x - r * .5, y, r * .35, r * .55), (x + r * .5, y, r * .3, r * .5), (x, y, r * .55, r * .62)])


cespuglio(300, 110, 30)
cespuglio(410, 120, 26)
cespuglio(740, 110, 30)

# panchina della tappa
bx = 545
for dz, dy in ((14, 0), (30, 10)):
    scatola(PP, mat(ROSSO, lucido=0.3, ombra="9C8A88"), (bx, 105 + dy, dz + 6), (74, 9, 7), smusso=3)
scatola(PP, mat(ROSSO, lucido=0.3, ombra="9C8A88"), (bx, 120, 40), (74, 5, 9), smusso=3)
for sx in (-30, 30):
    scatola(PP, mat(SCURO, ombra="808080"), (bx + sx, 105, 7), (5, 5, 14), smusso=2)
    scatola(PP, mat(SCURO, ombra="808080"), (bx + sx, 118, 18), (5, 5, 36), smusso=2)
# paletto della tappa (la bandierina piccola e' uno strato a parte)
cilindro(PP, mat(CREMA), (bx - 48, 92, 32), 2.2, 64, smusso=1)
sfera(PP, mat(ROSSO, lucido=0.4, ombra="9C8A88"), (bx - 48, 92, 65), 4.5, 24)
# asta della bandierina dell'obiettivo
fx = 650
cilindro(PP, mat(CREMA), (fx, 88, 62), 3.2, 124, smusso=1.5)
sfera(PP, mat(ROSSO, lucido=0.4, ombra="9C8A88"), (fx, 88, 126), 6.5, 24)
cilindro(PP, mat(ROSSO, lucido=0.35, ombra="9C8A88"), (fx, 88, 4), 13, 9, smusso=3.5)             # base

# fiori (strati a parte, per farli dondolare)
FIORI = []


def fiori(nome, x, y, n, seme):
    c = coll(nome)
    rnd = random.Random(seme)
    for i in range(n):
        fx_, fy = x + rnd.uniform(-22, 22), y + rnd.uniform(-8, 8)
        h = rnd.uniform(16, 28)
        cilindro(c, mat("9DB873"), (fx_, fy, h / 2), 1.1, h)
        for k in range(5):
            a = 2 * math.pi * k / 5 + rnd.uniform(0, 1)
            sfera(c, mat("E5231B", lucido=0.25, ombra="9C8A88"), (fx_ + 4.2 * math.cos(a), fy - 1, h + 4.2 * math.sin(a)), 3.6, 20)
        sfera(c, mat("F7E2A2", bordo=0.0), (fx_, fy - 3, h), 2.4, 16)
    FIORI.append(nome)


fiori("fiori_1", 336, 70, 4, 1)
fiori("fiori_2", -10, 80, 3, 2)
fiori("fiori_3", 470, 76, 3, 3)
fiori("fiori_4", 705, 64, 4, 4)

# bandierine (stoffa): strati a parte, ondeggiano in 2D attaccate all'asta
stoffa(coll("bandiera"), mat(ROSSO, lucido=0.35, ombra="9C8A88", bordo=0.05), fx + 3, 104, 58, 36, onda=1.25)
stoffa(coll("bandierina"), mat(ROSSO, lucido=0.35, ombra="9C8A88", bordo=0.05), bx - 48 + 2, 54, 28, 19, y=90, onda=0.7)

# colline
M_V, M_L = mat_colle(COLL_V, "93A877", 0.32, 55, 150), mat_colle(COLL_L, "AFBC9A", 0.24, 110, 225)
CV = coll("colline_vicine")
for (x, r, h) in ((-60, 230, 150), (240, 260, 190), (520, 240, 160), (760, 260, 200)):
    sfera(CV, M_V, (x, 0, -20), (r, 120, h))
    sfera(CV, M_V, (x + r * 0.45, -30, -40), (r * 0.5, 90, h * 0.72))
CL = coll("colline_lontane")
for (x, r, h) in ((40, 220, 230), (330, 260, 270), (600, 230, 240)):
    sfera(CL, M_L, (x, 0, -20), (r, 120, h))

# nuvole
NUV = []
for i, (x, z, r) in enumerate(((0, 0, 24), (0, 0, 19), (0, 0, 15))):
    c = coll("nuvola_%d" % (i + 1))
    palle(c, mat("FFFDF8", bordo=0.16, ombra="E2DCD3"),
          [(0, 0, -r * .2, r * 1.0, (2.0, 0.8, 0.55)), (-r * 1.05, 0, -r * .05, r * .62), (-r * .35, 0, r * .35, r * .8),
           (r * .5, 0, r * .3, r * .72), (r * 1.15, 0, -r * .05, r * .55)], soglia=0.5)
    NUV.append(c.name)

LUNA = coll("luna")
sfera(LUNA, mat("FFF6D8", bordo=0.18, ombra="E9D9A8", acceso=True), (0, 0, 0), 22, 48)

# schermata 0: la scritta NEAT, quattro tessere giocattolo in piedi sulla strada (strati a parte: saltano una per una)
TESSERE = []
CARATTERE = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"
if "tessere" in ARGS:
    for lett in "NEAT":
        c = coll("tessera_" + lett)
        scatola(c, mat(ROSSO, lucido=0.35, ombra="9C8A88", bordo=0.3), (0, 0, 76), (80, 30, 152), smusso=13, seg=8)
        bpy.ops.object.text_add(rotation=(math.radians(90), 0, 0))
        o = bpy.context.object
        o.data.body = lett
        o.data.font = bpy.data.fonts.load(CARATTERE)
        o.data.align_x = "CENTER"
        o.data.size, o.data.extrude, o.data.bevel_depth, o.data.bevel_resolution = 78, 2.5, 2.2, 4
        o.data.resolution_u = 24
        bpy.ops.object.convert(target="MESH")
        o = bpy.context.object
        xs = [v.co.x for v in o.data.vertices]
        ys = [v.co.y for v in o.data.vertices]
        larg, alt = max(xs) - min(xs), max(ys) - min(ys)
        sx, sy = 54 / larg, 84 / alt
        for v in o.data.vertices:
            v.co.x, v.co.y = (v.co.x - (max(xs) + min(xs)) / 2) * sx, (v.co.y - (max(ys) + min(ys)) / 2) * sy
        o.location = (0, -17, 78)
        metti(o, c, mat("FFF8EA", bordo=0.12, ombra="D9C9B4"), liscio=False)
        coll("senza_linea").objects.link(o)
        # contorno intero della lettera: la sua sagoma allargata, nera, appena dietro (Freestyle lo lascia a pezzi)
        bpy.ops.object.text_add(rotation=(math.radians(90), 0, 0))
        n = bpy.context.object
        n.data.body, n.data.font, n.data.align_x = lett, bpy.data.fonts["Arial Rounded MT Bold"] if "Arial Rounded MT Bold" in bpy.data.fonts else bpy.data.fonts.load(CARATTERE), "CENTER"
        n.data.size, n.data.extrude, n.data.offset, n.data.resolution_u = 78, 0.4, 3.0, 24
        bpy.ops.object.convert(target="MESH")
        n = bpy.context.object
        for v in n.data.vertices:
            v.co.x, v.co.y = (v.co.x - (max(xs) + min(xs)) / 2) * sx, (v.co.y - (max(ys) + min(ys)) / 2) * sy
        n.location = (0, -15.6, 78)
        metti(n, c, mat("141414", bordo=0.0, ombra="FFFFFF"), liscio=False)
        coll("senza_linea").objects.link(n)
        TESSERE.append(c.name)

# ---------------------------------------------------------------- luce, camera, resa
bpy.ops.object.light_add(type="SUN")
L = bpy.context.object
L.data.energy = 3.2
L.data.angle = math.radians(18)
L.rotation_euler = Vector((0.75, 0.9, -1.0)).normalized().to_track_quat("-Z", "Y").to_euler()   # da sinistra, davanti, in alto
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs[0].default_value = lin("FFF4E2")
bg.inputs[1].default_value = 0.9

bpy.ops.object.camera_add()
cam = bpy.context.object
cam.data.type = "ORTHO"
cam.data.clip_start, cam.data.clip_end = 1, 10000
cam.rotation_euler = (math.radians(90) - INCL, 0, 0)
sc.camera = cam
sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
sc.render.film_transparent = True
sc.render.use_freestyle = True
sc.render.line_thickness_mode = "ABSOLUTE"
fs = sc.view_layers[0].freestyle_settings
fs.crease_angle = math.radians(120)
ls = fs.linesets[0]
ls.select_by_visibility = True
ls.select_by_collection = True
ls.collection, ls.collection_negation = coll("senza_linea"), "EXCLUSIVE"
ls.select_silhouette = ls.select_border = ls.select_crease = True
st = ls.linestyle
st.color = lin("141414")[:3]
st.thickness = LINEA
st.caps = "ROUND"
sc.render.image_settings.color_mode = "RGBA"
try:
    sc.eevee.taa_render_samples = 64
except Exception:
    pass


def rendi(nome, colls, x0, x1, su0, su1, f, ombre=True):
    """Rende le collezioni `colls` nel rettangolo del mondo x0..x1 (punti) e su0..su1 (altezza sullo schermo sopra
    il bordo davanti della strada). Restituisce dove va lo strato sullo schermo a scorrimento zero."""
    for c in sc.collection.children:
        c.hide_render = c.name not in colls + ["Collection"]      # "Collection": luce e camera
    W, H = x1 - x0, su1 - su0
    cam.data.ortho_scale = max(W, H)
    sc.render.resolution_x, sc.render.resolution_y = int(round(W * PX)), int(round(H * PX))
    centro = Vector(((x0 + x1) / 2, 0, 0)) + SU * ((su0 + su1) / 2)
    cam.location = centro - DIR * 4000
    sc.render.filepath = os.path.join(OUT, nome + ".png")
    bpy.ops.render.render(write_still=True)
    return {"file": nome + ".png", "x": x0, "y": Y0 - su1, "w": W, "h": H, "f": f}


if TESSERE:
    p = os.path.join(OUT, "strati.json")
    J = json.load(open(p))
    for n in TESSERE:
        J["strati"][n] = rendi(n, [n], -50, 50, -20, 170, 1.0)
    json.dump(J, open(p, "w"), indent=1)
    print("FATTE", len(TESSERE))
    sys.exit(0)

strati = {}
strati["colline_lontane"] = rendi("colline_lontane", ["colline_lontane"], -60, 640, 120, 520, 0.25)
strati["colline_vicine"] = rendi("colline_vicine", ["colline_vicine"], -60, 820, 100, 480, 0.55)
strati["primo_piano"] = rendi("primo_piano", ["primo_piano"], -60, 1000, -380, 330, 1.0)
for n in FIORI + ["bandiera", "bandierina"]:
    strati[n] = rendi(n, [n] + ["primo_piano"] * 0, -60, 1000, -20, 200, 1.0)
for i, n in enumerate(NUV):
    strati[n] = rendi(n, [n], -70, 70, -45, 45, 0.0)
if MODO == "notte":
    strati["luna"] = rendi("luna", ["luna"], -30, 30, -30, 30, 0.0)
json.dump({"px": PX, "y0": Y0, "incl": math.degrees(INCL), "strati": strati}, open(os.path.join(OUT, "strati.json"), "w"), indent=1)
print("FATTO", len(strati))
