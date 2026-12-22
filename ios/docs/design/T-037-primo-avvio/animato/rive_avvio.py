"""Scena Rive del primo avvio (T-037, consegna B): mondo, Slo e interfaccia in una tavola, con la macchina a stati.

Uso: python rive_avvio.py <tmp> <cartella-rive>
  <tmp>: la cartella di lavoro sull'SSD con strati2/ strati_sera/ strati_notte/ (mondo.py), slo/ (luci_slo.py),
  ui2/ (ui.py). Scrive nella cartella Rive scene.rml, rive.yaml e le immagini WebP; poi:
  rive <cartella> --verify ; rive <cartella> --once  (-> build/primo-avvio.riv)

Tavola 786 x 1704 (iPhone a 2x: Rive riprende a 1x). Dal davanti al dietro: interfaccia, Slo, bagliori delle
finestre, primo piano (strada, casa, panchina, fiori, bandiere), colline vicine, colline lontane, nuvole, luna e
stelle, cielo. Ogni immagine del mondo e di Slo c'e' in tre luci (giorno sotto, sera e notte sopra, con opacita').

Macchina a stati «PrimoAvvio», ingressi nel modello di dati:
  schermata (numero 1..7, da dove partire), avanti (scatto: schermata dopo), notte (si/no), senza_dati (si/no),
  esulta e annuisce (scatti: reazioni di Slo), interfaccia (si/no: nell'app i testi e i bottoni sono nativi).
Livelli: schermate (una animazione per schermata, poi l'attesa), reazioni, luce, dati, interfaccia, ambiente
(fiori, bandiere, stelle, finestre), una nuvola per livello.
"""
import base64, json, os, sys
import numpy as np
from PIL import Image
import slo as _slo                                  # percorso del rig di T-036
import anima
from rml import El, Ids
import regia_b as R

PX = 2
W, H = 393 * PX, 852 * PX
TERRA = (480.0, 1280.0)
ANCHE = (270.0, 1155.0)
SCALA = 2 * R.PT
LUCI = ("giorno", "sera", "notte")
FPS = 60
# limiti delle giunture della consegna B: quelli dell'ottavo giro, con le gambe provate piu' larghe
LIMITI = dict(anima.LIMITI)
LIMITI.update({("gamba_v", "x"): (-56, 56), ("gamba_l", "x"): (-56, 56), ("gamba_v", "y"): (-46, 0.3),
               ("gamba_l", "y"): (-46, 5.0), ("gamba_v", "rot"): (-10, 8), ("gamba_l", "rot"): (-10, 8)})
CHIAVE = {"x": 13, "y": 14, "rot": 15, "sx": 16, "sy": 17, "op": 18, "vx": 24, "vy": 25}
TOLL = {"x": 0.05, "y": 0.05, "rot": 0.012, "sx": 4e-4, "sy": 4e-4, "op": 0.004, "vx": 0.12, "vy": 0.12}


# ---------------------------------------------------------------- mattoni

class Scena:
    def __init__(self, dest):
        self.dest = dest
        os.makedirs(dest, exist_ok=True)
        self.ids = Ids()
        self.risorse = []
        self.peso = 0
        self.luce = {"sera": [], "notte": []}        # id delle immagini da accendere per ogni luce

    def asset(self, nome, im, q=88):
        f = nome + ".webp"
        p = os.path.join(self.dest, f)
        im.save(p, "WEBP", quality=q, method=6, exact=True) if q < 100 else im.save(p, "WEBP", lossless=True, method=6, exact=True)
        self.peso += os.path.getsize(p)
        aid = self.ids.nuovo("asset_" + nome)
        self.risorse.append(El("ImageAsset", file=f, name=nome, id=aid))
        return aid

    def immagine(self, nome, aid, x, y, scala=1.0, **altro):
        attr = dict(x=float(x), y=float(y), assetId=aid, name=nome, id=self.ids.nuovo(nome))
        if scala != 1:
            attr.update(scaleX=float(scala), scaleY=float(scala))
        attr.update(altro)
        return El("Image", **attr)

    def nodo(self, nome, x=0.0, y=0.0, *figli, **altro):
        return El("Node", x=float(x), y=float(y), name=nome, id=self.ids.nuovo(nome), **altro).add(*figli)


def ritaglia(path):
    """Immagine ritagliata al contenuto: (PIL RGBA, x0, y0) in pixel della tela originale."""
    im = Image.open(path).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 2 else 0).getbbox()
    if bb is None:
        return None, 0, 0
    x0, y0, x1, y1 = bb
    x0, y0 = max(0, x0 - 2), max(0, y0 - 2)
    x1, y1 = min(im.width, x1 + 2), min(im.height, y1 + 2)
    return im.crop((x0, y0, x1, y1)), x0, y0


def chiavi(sc, la, nome_ogg, prop, v, scatti=False, toll=None, ogg_id=None):
    """Aggiunge a `la` le chiavi di una proprieta' (valori per fotogramma). Restituisce il numero di chiavi."""
    v = np.asarray(v, float)
    if prop == "rot":
        v = np.radians(v)
    if scatti:
        idx = np.array([0] + [i for i in range(1, len(v)) if v[i] != v[i - 1]])
    else:
        t = (toll if toll is not None else TOLL[prop]) * (np.pi / 180 if prop == "rot" else 1)
        idx = anima.sfoltisci(v, t)
    kp = El("KeyedProperty", propertyKey=CHIAVE[prop])
    for i in idx:
        kp.add(El("KeyFrameDouble", value=float(v[i]), frame=int(i), interpolationType="hold" if scatti else "linear"))
    oid = ogg_id or sc.ids[nome_ogg]
    la._ko = getattr(la, "_ko", {})
    if oid not in la._ko:
        la._ko[oid] = El("KeyedObject", objectId=oid)
        la.add(la._ko[oid])
    la._ko[oid].add(kp)
    return len(idx)


def chiavi_solo(sc, la, solo_id, figli_id, indice):
    indice = np.asarray(indice).astype(int)
    idx = [0] + [i for i in range(1, len(indice)) if indice[i] != indice[i - 1]]
    kp = El("KeyedProperty", propertyKey=296)
    for i in idx:
        kp.add(El("KeyFrameId", value=figli_id[indice[i]], frame=int(i)))
    la._ko = getattr(la, "_ko", {})
    if solo_id not in la._ko:
        la._ko[solo_id] = El("KeyedObject", objectId=solo_id)
        la.add(la._ko[solo_id])
    la._ko[solo_id].add(kp)
    return len(idx)


def animazione(sc, nome, durata, ciclo=False):
    la = El("LinearAnimation", duration=int(durata), name=nome, id=sc.ids.nuovo("anim_" + nome))
    if ciclo:
        la.attr["loopValue"] = "loop"
    return la


# ---------------------------------------------------------------- mondo

def mondo(sc, tmp):
    """Strati del mondo nelle tre luci. Restituisce (elementi dal davanti al dietro, dati per le animazioni)."""
    J = {l: json.load(open(os.path.join(tmp, d, "strati.json")))["strati"]
         for l, d in (("giorno", "strati2"), ("sera", "strati_sera"), ("notte", "strati_notte"))}
    dirs = {"giorno": "strati2", "sera": "strati_sera", "notte": "strati_notte"}
    info = {}

    def tre(nome, q=86, perno=None):
        """Nodo con le tre luci di uno strato; `perno` (punti, sullo schermo a scorrimento zero) e' l'origine del
        nodo (per far dondolare i fiori attorno al gambo). Restituisce (nodo, rettangolo in pixel)."""
        s = J["giorno"][nome]
        imgs = []
        box = None
        for l in LUCI:
            p = os.path.join(tmp, dirs[l], s["file"])
            im, x0, y0 = ritaglia(p)
            if box is None:
                box = (s["x"] * PX + x0, s["y"] * PX + y0, im.width, im.height)
            aid = sc.asset("%s_%s" % (nome, l), im, q)
            imgs.append((l, aid))
        bx, by, bw, bh = box
        px_, py_ = (perno[0] * PX, perno[1] * PX) if perno else (bx + bw / 2, by + bh / 2)
        figli = []
        for l, aid in reversed(imgs):           # notte davanti, giorno dietro
            el = sc.immagine("%s_%s" % (nome, l), aid, bx + bw / 2 - px_, by + bh / 2 - py_,
                             opacity=1.0 if l == "giorno" else 0.0)
            if l != "giorno":
                sc.luce[l].append(el.attr["id"])
            figli.append(el)
        info[nome] = dict(box=box, perno=(px_, py_))
        return sc.nodo(nome, px_, py_, *figli), imgs

    # primo piano: strada, case, panchina, alberi; davanti i fiori e le bandiere
    pp_figli = []
    for k in (1, 2, 3, 4):
        im, x0, y0 = ritaglia(os.path.join(tmp, "strati2", "fiori_%d.png" % k))
        s = J["giorno"]["fiori_%d" % k]
        base = (s["x"] + (x0 + im.width / 2) / PX, s["y"] + (y0 + im.height - 6) / PX)
        n, _ = tre("fiori_%d" % k, perno=base)
        pp_figli.append(n)
    for nome in ("bandiera", "bandierina"):
        n, imgs = tre(nome)
        pp_figli.insert(0, n)
        info[nome]["mesh"] = []
        for el in n.figli:                      # una rete di vertici per ogni luce: la stoffa ondeggia
            bw, bh = info[nome]["box"][2:]
            verts, tri = rete(bw, bh, 7, 3)
            mesh = El("Mesh", triangleIndexBytes=tri, name="rete", id=sc.ids.nuovo())
            vids = []
            for (x, y, u, v) in verts:
                vid = sc.ids.nuovo()
                vids.append((vid, x, y, u, v))
                mesh.add(El("MeshVertex", x=float(x), y=float(y), u=float(u), v=float(v), name="v", id=vid))
            el.add(mesh)
            info[nome]["mesh"].append(vids)
    n, _ = tre("primo_piano", q=84)
    pp = sc.nodo("pp", 0, 0, *pp_figli, n)
    vic, _ = tre("colline_vicine", q=84)
    lon, _ = tre("colline_lontane", q=84)
    vic = sc.nodo("vicine", 0, 0, vic)
    lon = sc.nodo("lontane", 0, 0, lon)
    # nuvole: ognuna nel suo nodo che si sposta; tutte in un nodo che fa la parallasse
    nuv = []
    for k, (x0, y0) in enumerate(((60, 350), (300, 268), (215, 392))):
        n, _ = tre("nuvola_%d" % (k + 1), perno=(0, 0))
        for el in n.figli:                      # i rettangoli delle nuvole sono attorno a (0, 0) nel loro sistema
            el.attr["x"] = float(info["nuvola_%d" % (k + 1)]["box"][0] + info["nuvola_%d" % (k + 1)]["box"][2] / 2)
            sj = J["giorno"]["nuvola_%d" % (k + 1)]
            el.attr["y"] = float(info["nuvola_%d" % (k + 1)]["box"][1] + info["nuvola_%d" % (k + 1)]["box"][3] / 2
                                 - (sj["y"] + sj["h"] / 2) * PX)
        n.attr["x"], n.attr["y"] = float(x0 * PX), float(y0 * PX)
        nuv.append(n)
    nuvole = sc.nodo("nuvole", 0, 0, *nuv)
    # luna e stelle (solo di notte)
    im, x0, y0 = ritaglia(os.path.join(tmp, "strati_notte", "luna.png"))
    luna_el = sc.immagine("luna", sc.asset("luna", im), 0, 0)
    luna = sc.nodo("luna_n", 338 * PX, 338 * PX, luna_el, opacity=0.0)
    sc.luce["notte"].append(luna.attr["id"])
    rnd = np.random.RandomState(4)
    gruppi = []
    for g in range(3):
        st = []
        for _ in range(9):
            x, y = rnd.uniform(10, 383), rnd.uniform(240, 520)
            r = rnd.uniform(1.2, 2.4) * PX
            st.append(El("Shape", x=float(x * PX), y=float(y * PX), name="stella").add(
                El("Ellipse", width=float(r * 2), height=float(r * 2), name="e"),
                El("Fill", name="f").add(El("SolidColor", colorValue="FFFFF6DA", name="c"))))
        gruppi.append(sc.nodo("stelle_%d" % g, 0, 0, *st))
    stelle = sc.nodo("stelle", 0, 0, *gruppi, opacity=0.0)
    sc.luce["notte"].append(stelle.attr["id"])
    # cielo: tre sfumature una sopra l'altra
    def cielo(nome, alto, basso, op):
        el = El("Shape", x=0.0, y=0.0, name=nome, id=sc.ids.nuovo(nome), opacity=op).add(
            El("Rectangle", width=float(W), height=float(H), originX=0.0, originY=0.0, name="r"),
            El("Fill", name="f").add(El("LinearGradient", startX=0.0, startY=0.0, endX=0.0, endY=float(H * 0.62), name="g").add(
                El("GradientStop", colorValue="FF" + alto, position=0.0), El("GradientStop", colorValue="FF" + basso, position=1.0))))
        return el
    c_n = cielo("cielo_notte", "141A44", "3E4884", 0.0)
    c_s = cielo("cielo_sera", "F7C9A6", "E9A08E", 0.0)
    c_g = cielo("cielo_giorno", "FFFBF2", "FDEDD9", 1.0)
    sc.luce["notte"].append(c_n.attr["id"])
    sc.luce["sera"].append(c_s.attr["id"])
    # bagliore delle finestre accese (sopra il primo piano, sotto Slo): sera e notte
    def bagliore(nome, x, y, r):
        return El("Shape", x=float(x * PX), y=float(y * PX), name=nome, id=sc.ids.nuovo(nome), blendModeValue="screen").add(
            El("Ellipse", width=float(r * 2 * PX), height=float(r * 1.5 * PX), name="e"),
            El("Fill", name="f").add(El("RadialGradient", startX=0.0, startY=0.0, endX=float(r * PX), endY=0.0, name="g").add(
                El("GradientStop", colorValue="B0FFC867", position=0.0), El("GradientStop", colorValue="40FFB050", position=0.35),
                El("GradientStop", colorValue="00FFA040", position=1.0))))
    b_casa = bagliore("bagliore_casa", 78, 556.5, 34)
    b_casetta = bagliore("bagliore_casetta", 400, 527, 30)
    luci_f = sc.nodo("finestre", 0, 0, sc.nodo("finestre_pp", 0, 0, b_casa, b_casetta), opacity=0.0)
    elementi = [luci_f, pp, vic, lon, nuvole, stelle, luna, c_n, c_s, c_g]
    return elementi, info


def rete(w, h, nx, ny):
    """Vertici (x, y, u, v) di una griglia sull'immagine (coordinate locali, centro in 0) e triangoli in base64."""
    verts = []
    for j in range(ny):
        for i in range(nx):
            u, v = i / (nx - 1), j / (ny - 1)
            verts.append(((u - 0.5) * w, (v - 0.5) * h, u, v))
    tri = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            tri += [a, a + 1, a + nx + 1, a, a + nx + 1, a + nx]
    b = bytearray()
    for t in tri:                                # varuint
        while True:
            x = t & 0x7F
            t >>= 7
            b.append(x | (0x80 if t else 0))
            if not t:
                break
    return verts, base64.b64encode(bytes(b)).decode()


# ---------------------------------------------------------------- Slo

def figura(sc, tmp):
    """Slo con le giunture dell'ottavo giro, gli occhi (aperto, chiuso, felice) e le bocche; ogni pezzo nelle tre luci."""
    pz = json.load(open(os.path.join(tmp, "slo", "pezzi.json")))
    riposo = {}
    solo = {}

    def tre(nome, centro_padre, come=None):
        p = pz[nome]
        imgs = []
        for l in reversed(LUCI):
            f = nome + ("" if l == "giorno" else "_" + l)
            im = Image.open(os.path.join(tmp, "slo", f + ".webp")).convert("RGBA")
            aid = sc.asset("slo_" + f, im, 90)
            el = sc.immagine((come or nome) + "_" + l, aid, p["cx"] - centro_padre[0], p["cy"] - centro_padre[1],
                             p["scala"], opacity=1.0 if l == "giorno" else 0.0)
            if l != "giorno":
                sc.luce[l].append(el.attr["id"])
            imgs.append(el)
        return imgs

    def nodo(nome, perno, perno_padre, *figli):
        x, y = perno[0] - perno_padre[0], perno[1] - perno_padre[1]
        riposo[nome] = (float(x), float(y))
        return El("Node", x=float(x), y=float(y), name=nome, id=sc.ids.nuovo(nome)).add(*figli)

    def pezzo(nome, perno_padre, *sopra):
        perno = pz[nome]["perno"]
        return nodo(nome, perno, perno_padre, *sopra, *tre(nome, perno))

    def scelta(nome, perno, varianti):
        """Solo con una variante per figlio (ognuna un nodo con le tre luci)."""
        figli, ids_ = [], []
        for v in varianti:
            n = El("Node", x=0.0, y=0.0, name=v, id=sc.ids.nuovo(nome + "_" + v)).add(*tre(v, perno))
            figli.append(n)
            ids_.append(n.attr["id"])
        sid = sc.ids.nuovo(nome)
        solo[nome] = (sid, ids_)
        return El("Solo", activeComponentId=ids_[0], name=nome, id=sid).add(*figli)

    pt = pz["testa"]["perno"]
    occhi = []
    for o in ("d", "s"):
        perno = pz["occhio_" + o]["perno"]
        var = ["occhio_" + o, "chiuso_" + o, "felice_" + o]
        occhi.append(nodo("occhio_" + o, perno, pt, scelta("vista_" + o, perno, var)))
    bocca = scelta("bocca", pt, ["bocca_chiusa", "bocca_parla", "bocca_aperta", "bocca_felice"])
    testa = nodo("testa", pt, ANCHE, *occhi, bocca, *tre("testa", pt))
    busto = nodo("busto", ANCHE, TERRA, testa, pezzo("braccio_v", ANCHE), *tre("corpo", ANCHE),
                 pezzo("braccio_l", ANCHE), pezzo("coda", ANCHE))
    fig = nodo("figura", TERRA, (0, 0), pezzo("gamba_v", TERRA), busto, pezzo("gamba_l", TERRA))
    p = pz["ombra"]
    im = Image.open(os.path.join(tmp, "slo", "ombra.webp")).convert("RGBA")
    ombra = nodo("ombra", p["perno"], (0, 0), sc.immagine("ombra_img", sc.asset("slo_ombra", im, 90), p["cx"] - p["perno"][0],
                                                          p["cy"] - p["perno"][1], p["scala"]))
    reaz = sc.nodo("slo_reazione", 0, 0, sc.nodo("slo_o", -TERRA[0], -TERRA[1], fig, ombra))
    pos = sc.nodo("slo_pos", 158 * PX, R.Y_PIEDI * PX, reaz, scaleX=float(SCALA), scaleY=float(SCALA))
    return pos, riposo, solo


# ---------------------------------------------------------------- interfaccia

BOLLE = ("bolla1", "bolla2", "bolla3", "bolla4", "bolla5", "bolla6", "bolla7")
NOTTE_UI = ("cornice", "passi1", "passi3", "passi7")


def interfaccia(sc, tmp):
    """Un nodo per pezzo, col perno al centro (le bolle sulla punta), le immagini ritagliate dentro."""
    d = os.path.join(tmp, "ui2")
    U = R.interfaccia(10)
    nodi, solo, rivela = {}, {}, {}

    def img(nome, perno=None, q=92):
        im, x0, y0 = ritaglia(os.path.join(d, nome + ".png"))
        aid = sc.asset("ui_" + nome, im, q)
        cx, cy = x0 + im.width / 2, y0 + im.height / 2
        return aid, (cx, cy, im.width, im.height)

    def semplice(nome, file=None, perno=None, varianti=None):
        file = file or nome
        aid, (cx, cy, w, h) = img(file)
        px_, py_ = perno(cx, cy, w, h) if perno else (cx, cy)
        figli = [sc.immagine(file, aid, cx - px_, cy - py_)]
        for v, quale in (varianti or []):
            aid2, (cx2, cy2, w2, h2) = img(v)
            el = sc.immagine(v, aid2, cx2 - px_, cy2 - py_, opacity=0.0)
            figli.insert(0, el)
            quale.append((el.attr["id"], figli[-1].attr["id"]))
        n = sc.nodo("ui_" + nome, px_, py_, *figli)
        nodi[nome] = n
        return n

    da_notte, da_dati = [], []
    out = []
    out.append(semplice("tastiera"))
    for nome in ("nota1", "freccia1", "nota2", "freccia2", "nota4"):
        aid, (cx, cy, w, h) = img(nome)
        im_el = sc.immagine(nome, aid, 0.0, 0.0)
        verso = "y" if nome.startswith("freccia1") else ("-y" if nome == "freccia2" else "x")
        mid = sc.ids.nuovo("maschera_" + nome)
        if verso == "x":
            rect = El("Rectangle", width=float(w + 8), height=float(h + 8), originX=0.0, originY=0.5, name="r")
            mx, my = -w / 2 - 4, 0.0
        elif verso == "y":
            rect = El("Rectangle", width=float(w + 8), height=float(h + 8), originX=0.5, originY=0.0, name="r")
            mx, my = 0.0, -h / 2 - 4
        else:
            rect = El("Rectangle", width=float(w + 8), height=float(h + 8), originX=0.5, originY=1.0, name="r")
            mx, my = 0.0, h / 2 + 4
        maschera = El("Shape", x=float(mx), y=float(my), name="maschera", id=mid).add(rect)
        im_el.add(El("ClippingShape", sourceId=mid, name="clip"))
        n = sc.nodo("ui_" + nome, cx, cy, im_el, maschera)
        nodi[nome] = n
        rivela[nome] = (mid, verso)
        out.append(n)
    out.append(semplice("cornice", varianti=[("cornice_notte", da_notte)]))
    for i in range(1, 8):
        v = [("passi%d_notte" % i, da_notte)] if ("passi%d" % i) in NOTTE_UI else []
        out.append(semplice("passi%d" % i, varianti=v))
    for b in BOLLE:
        v = [("bolla5_senza", da_dati)] if b == "bolla5" else []
        out.append(semplice(b, perno=lambda cx, cy, w, h: (cx - w * 0.2, cy + h / 2), varianti=v))
    # campo: un Solo con le dodici varianti (lettere scritte, cursore)
    figli, ids_ = [], []
    for k in range(6):
        for cur in ("", "_cur"):
            aid, (cx, cy, w, h) = img("campo_%d%s" % (k, cur))
            el = sc.immagine("campo_%d%s" % (k, cur), aid, 0.0, 0.0)
            figli.append(el)
            ids_.append(el.attr["id"])
    sid = sc.ids.nuovo("campo_solo")
    solo["campo"] = (sid, ids_)
    nodi["campo"] = sc.nodo("ui_campo", cx, cy, El("Solo", activeComponentId=ids_[0], name="campo", id=sid).add(*figli))
    out.append(nodi["campo"])
    out.append(semplice("vai"))
    out.append(semplice("pallino"))
    out.append(semplice("scelte"))
    for n in ("btn_avanti", "btn_capito", "btn_vabene", "btn_avvisami", "btn_andiamo"):
        out.append(semplice(n))
    # 5: il bottone segue il numero (Solo 7.000 / 7.500); senza dati c'e' «Va bene cosi'» davanti e il Solo si spegne
    aid, (bx, by, w, h) = img("btn_cosi")
    cosi = sc.immagine("btn_cosi", aid, 0.0, 0.0, opacity=0.0)
    figli, ids_ = [], []
    for nm in ("btn_7000", "btn_7500"):
        aid, (cx, cy, w, h) = img(nm)
        el = sc.immagine(nm, aid, cx - bx, cy - by)
        figli.append(el)
        ids_.append(el.attr["id"])
    sid = sc.ids.nuovo("btn5_solo")
    solo["btn_7000"] = (sid, ids_)
    segue = sc.nodo("btn5_segue", 0, 0, El("Solo", activeComponentId=ids_[0], name="btn5", id=sid).add(*figli))
    da_dati.append((cosi.attr["id"], segue.attr["id"]))
    nodi["btn_7000"] = sc.nodo("ui_btn_7000", bx, by, cosi, segue)
    out.append(nodi["btn_7000"])
    out.append(semplice("no_grazie"))
    out.append(semplice("card4"))
    out.append(semplice("notifica"))
    out.append(semplice("card6"))
    # 5: stepper
    out.append(semplice("chip_si"))
    figli, ids_ = [], []
    for nm in ("n7000", "n7500"):
        aid, (cx, cy, w, h) = img(nm)
        el = sc.immagine(nm, aid, 0.0, 0.0)
        figli.append(el)
        ids_.append(el.attr["id"])
    sid = sc.ids.nuovo("numero_solo")
    solo["numero"] = (sid, ids_)
    nodi["numero"] = sc.nodo("ui_numero", cx, cy, El("Solo", activeComponentId=ids_[0], name="numero", id=sid).add(*figli))
    out.append(nodi["numero"])
    out.append(semplice("piu"))
    out.append(semplice("meno"))
    out.append(semplice("card5", varianti=[("card5_senza", da_dati)]))
    # chip_si si vede solo nella variante senza dati: la sua immagine la accende il livello dei dati
    chip_img = nodi["chip_si"].figli[-1]
    chip_img.attr["opacity"] = 0.0
    da_dati.append((chip_img.attr["id"], None))
    radice = sc.nodo("interfaccia", 0, 0, *out)
    return radice, nodi, solo, rivela, da_notte, da_dati


# ---------------------------------------------------------------- animazioni

def schermate(sc, rg, mondo_info, riposo, solo_slo, ui):
    nodi_ui, solo_ui, rivela, _, _ = ui
    c = rg["canali"]
    U = rg["interfaccia"]
    N = rg["N"]
    f = np.arange(N)
    kb = R.ease(rg["kb"], "io")
    dy = -R.KB_SU * kb
    anim = []
    tagli = [R.s(t) for t in R.TAGLI]
    tagli[-1] = N - 1
    # vista degli occhi: 0 aperto, 1 chiuso, 2 felice. Niente posa a meta': la palpebra che taglia la pupilla nera
    # sembra uno sguardo cattivo, comunque sia curva
    ap = c["occhi", "ap"]
    vista = np.where(ap > 0.8, 0, 1)
    vista = np.where(c["occhi", "felice"] > 0.5, 2, vista)
    bocca = c["bocca", "forma"].astype(int)
    chiavi_tot = 0
    for i in range(7):
        a, b = tagli[i], tagli[i + 1]
        sl = slice(a, b + 1)
        la = animazione(sc, "schermata_%d" % (i + 1), b - a)
        n = 0
        # Slo: posizione e scala, poi le giunture
        n += chiavi(sc, la, "slo_pos", "x", rg["xs"][sl] * PX)
        n += chiavi(sc, la, "slo_pos", "y", (rg["yp"][sl] + dy[sl]) * PX)
        n += chiavi(sc, la, "slo_pos", "sx", rg["scala"][sl] * SCALA, toll=2e-5)
        n += chiavi(sc, la, "slo_pos", "sy", rg["scala"][sl] * SCALA, toll=2e-5)
        for (nodo, prop), v in c.items():
            if nodo in ("occhi", "bocca", "terreno", "scorri") or nodo not in riposo and nodo != "ombra":
                continue
            v = np.asarray(v, float)
            lim = LIMITI.get((nodo, prop))
            if lim:
                v = np.clip(v, *lim)
            if prop in ("x", "y"):
                v = v + riposo[nodo][0 if prop == "x" else 1]
            n += chiavi(sc, la, nodo, prop, v[sl])
        for o in ("s", "d"):
            n += chiavi_solo(sc, la, solo_slo["vista_" + o][0], solo_slo["vista_" + o][1], vista[sl])
        n += chiavi_solo(sc, la, solo_slo["bocca"][0], solo_slo["bocca"][1], bocca[sl])
        # mondo: scorrimento con la parallasse, tastiera, sera
        scr = rg["scroll"][sl]
        for nome, fx, fy in (("pp", 1.0, 1.0), ("vicine", 0.55, 0.7), ("lontane", 0.25, 0.45), ("nuvole", 0.06, 0.2),
                             ("finestre_pp", 1.0, 1.0)):
            n += chiavi(sc, la, nome, "x", -scr * fx * PX)
            n += chiavi(sc, la, nome, "y", dy[sl] * fy * PX)
        for oid in sc.luce["sera"]:
            n += chiavi(sc, la, None, "op", rg["sera"][sl], ogg_id=oid)
        n += chiavi(sc, la, "finestre", "op", np.maximum(rg["luce_finestra"][sl] * (rg["sera"][sl] > 0.3), 0))
        # interfaccia
        for nome, d in U.items():
            if nome not in nodi_ui:
                continue
            nid = nodi_ui[nome].attr["id"]
            n += chiavi(sc, la, None, "op", d["op"][sl], ogg_id=nid)
            n += chiavi(sc, la, None, "sx", d["sc"][sl], ogg_id=nid)
            n += chiavi(sc, la, None, "sy", d["sc"][sl], ogg_id=nid)
            y0 = float(nodi_ui[nome].attr["y"])
            n += chiavi(sc, la, None, "y", y0 + d["dy"][sl] * PX, ogg_id=nid)
            if "indice" in d:
                sid, figli = solo_ui[nome]
                n += chiavi_solo(sc, la, sid, figli, d["indice"][sl])
            if "rivela" in d:
                mid, verso = rivela[nome]
                n += chiavi(sc, la, None, "sx" if verso == "x" else "sy", np.maximum(d["rivela"][sl], 0.001), ogg_id=mid)
        anim.append(la)
        chiavi_tot += n
    return anim, chiavi_tot


def attesa(sc, riposo, solo_slo):
    """Ciclo d'attesa, uguale per tutte le schermate: respira, batte le palpebre, bocca chiusa, guarda avanti."""
    an = anima.respiro()
    D = an.D
    la = animazione(sc, "attesa", D, ciclo=True)
    for (nodo, prop), v in an.c.items():
        if nodo in ("occhio_s", "occhio_d", "buio_s", "buio_d", "terreno", "scorri"):
            continue
        if prop in ("x", "y"):
            v = v + riposo[nodo][0 if prop == "x" else 1]
        chiavi(sc, la, nodo, prop, v)
    f = np.arange(D + 1)
    ap = np.minimum.reduce([anima.battito(f, 100, 3, 2, 5), anima.battito(f, 316, 3, 2, 5), anima.battito(f, 334, 3, 2, 5)])
    vista = np.where(ap > 0.8, 0, 1)
    for o in ("s", "d"):
        chiavi_solo(sc, la, solo_slo["vista_" + o][0], solo_slo["vista_" + o][1], vista)
        chiavi(sc, la, "occhio_" + o, "x", np.full(D + 1, riposo["occhio_" + o][0]))
        chiavi(sc, la, "occhio_" + o, "y", np.full(D + 1, riposo["occhio_" + o][1]))
    chiavi_solo(sc, la, solo_slo["bocca"][0], solo_slo["bocca"][1], np.zeros(D + 1))
    return la


def ambiente(sc, info):
    """Ciclo di 10 s: fiori che dondolano, stoffa delle bandiere, stelle, finestre che tremolano appena."""
    D = 600
    la = animazione(sc, "ambiente", D, ciclo=True)
    t = np.arange(D + 1) / FPS
    for k in range(4):
        ang = 2.2 * np.sin(2 * np.pi * 0.3 * t + k * 1.9) + 0.8 * np.sin(2 * np.pi * 0.5 * t + k)
        chiavi(sc, la, "fiori_%d" % (k + 1), "rot", ang)
    for nome, amp, lung, giri in (("bandiera", 5.0, 70.0, 8), ("bandierina", 2.6, 34.0, 10)):
        bw = info[nome]["box"][2]
        for vids in info[nome]["mesh"]:
            for (vid, x, y, u, v) in vids:
                xs = (u * bw) / PX                              # punti dall'asta
                fase = 2 * np.pi * (xs / lung) - 2 * np.pi * giri * t / 10.0
                dyv = amp * u ** 1.2 * np.sin(fase) * PX
                dxv = -amp * 0.25 * u * (1 - np.cos(fase)) * PX
                chiavi(sc, la, None, "vx", x + dxv, ogg_id=vid)
                chiavi(sc, la, None, "vy", y + dyv, ogg_id=vid)
    for g in range(3):
        chiavi(sc, la, "stelle_%d" % g, "op", 0.55 + 0.45 * np.sin(2 * np.pi * (0.2 + 0.1 * g) * t + g * 2.1))
    chiavi(sc, la, "finestre_pp", "op", 0.92 + 0.08 * np.sin(2 * np.pi * 0.5 * t) * np.sin(2 * np.pi * 0.7 * t + 1))
    return la


def nuvola(sc, k, x0, v):
    """La nuvola k va verso destra a v punti/s; uscita a destra rientra da sinistra (fuori dallo schermo)."""
    span = 393 + 160
    L = int(round(span / v * FPS))
    la = animazione(sc, "nuvola_%d" % k, L, ciclo=True)
    f = np.arange(L + 1)
    x = ((x0 + v * f / FPS + 80) % span) - 80
    kp = El("KeyedProperty", propertyKey=13)
    salto = int(np.argmax(np.diff(x) < 0)) if (np.diff(x) < 0).any() else None
    pts = [(0, x[0])]
    if salto is not None:
        pts += [(salto, x[salto]), (salto + 1, x[salto + 1])]
    pts += [(L, x[L])]
    for fr, val in pts:
        kp.add(El("KeyFrameDouble", value=float(val * PX), frame=int(fr), interpolationType="linear"))
    la.add(El("KeyedObject", objectId=sc.ids["nuvola_%d" % k]).add(kp))
    return la


def reazioni(sc):
    out = []
    for nome, d in R.reazioni().items():
        la = animazione(sc, "reazione_" + nome, d["D"])
        chiavi(sc, la, "slo_reazione", "y", d["y"] * PX / SCALA)
        chiavi(sc, la, "slo_reazione", "rot", d["rot"])
        chiavi(sc, la, "slo_reazione", "sx", d["sx"])
        chiavi(sc, la, "slo_reazione", "sy", d["sy"])
        out.append(la)
    la = animazione(sc, "reazione_riposo", 1)
    for p, v in (("y", 0.0), ("rot", 0.0), ("sx", 1.0), ("sy", 1.0)):
        chiavi(sc, la, "slo_reazione", p, np.full(2, v))
    out.append(la)
    return out


def interruttore(sc, nome, ids_on, ids_off=()):
    """Due animazioni di un fotogramma: «<nome>_no» (accesi gli ids_off) e «<nome>_si» (accesi gli ids_on)."""
    out = []
    for stato, on in (("no", 0.0), ("si", 1.0)):
        la = animazione(sc, "%s_%s" % (nome, stato), 1)
        for oid in ids_on:
            chiavi(sc, la, None, "op", np.full(2, on), ogg_id=oid)
        for oid in ids_off:
            chiavi(sc, la, None, "op", np.full(2, 1 - on), ogg_id=oid)
        out.append(la)
    return out


# ---------------------------------------------------------------- macchina a stati

def _cond(vm, prop, tipo, valore=None):
    if tipo == "trigger":
        return anima._se_scatto(vm, prop)
    if tipo == "bool":
        return anima._se_bool(vm, prop, valore)
    return El("TransitionViewModelCondition", opValue="equal").add(
        El("TransitionPropertyViewModelComparator").add(
            El("BindablePropertyNumber").add(El("DataBindContext", sourcePathIds="%s-%s" % (vm, prop), propertyKey=636))),
        El("TransitionValueNumberComparator", value=float(valore)))


def _tr(a, ms=0, uscita=None, se=None):
    return anima._passa(a, ms, uscita, se)


def macchina(sc, anim):
    ids = sc.ids
    vm, ist = ids.nuovo("modello"), ids.nuovo("istanza")
    P = {n: ids.nuovo("p_" + n) for n in ("schermata", "avanti", "notte", "senza_dati", "esulta", "annuisce", "interfaccia")}
    tipi = {"schermata": ("Number", 1.0), "avanti": ("Trigger", None), "notte": ("Boolean", False),
            "senza_dati": ("Boolean", False), "esulta": ("Trigger", None), "annuisce": ("Trigger", None),
            "interfaccia": ("Boolean", True)}
    modello = El("ViewModel", defaultInstanceId=ist, name="PrimoAvvio", id=vm)
    istanza = El("ViewModelInstance", exports=True, name="Base", id=ist)
    for n, (tp, val) in tipi.items():
        modello.add(El("ViewModelProperty" + tp, name=n, id=P[n]))
        attr = dict(viewModelPropertyId=P[n])
        if val is not None:
            attr["propertyValue"] = val
        istanza.add(El("ViewModelInstance" + tp, **attr))
    modello.add(istanza)
    A = {la.attr["name"]: la.attr["id"] for la in anim}
    m = El("StateMachine", name="PrimoAvvio", id=ids.nuovo("macchina"))
    # schermate
    st = {}
    for i in range(1, 8):
        st[i] = ids.nuovo("st_s%d" % i)
        st["a%d" % i] = ids.nuovo("st_a%d" % i)
    lv = El("StateMachineLayer", name="schermate", id=ids.nuovo())
    entry = El("EntryState", x=-200.0, y=0.0)
    for i in range(1, 8):
        entry.add(_tr(st[i], se=_cond(vm, P["schermata"], "num", i)))
    entry.add(_tr(st[1]))
    lv.add(El("AnyState", x=0.0, y=-200.0), El("ExitState", x=900.0, y=-200.0), entry)
    for i in range(1, 8):
        nxt = []
        if i < 7:
            nxt = [_tr(st[i + 1], se=_cond(vm, P["avanti"], "trigger"))]
        lv.add(El("AnimationState", x=float(i * 120), y=0.0, animationId=A["schermata_%d" % i], id=st[i]).add(
            *nxt, _tr(st["a%d" % i], 300, uscita=100)))
        nxt2 = [_tr(st[i + 1], se=_cond(vm, P["avanti"], "trigger"))] if i < 7 else []
        lv.add(El("AnimationState", x=float(i * 120), y=140.0, animationId=A["attesa"], id=st["a%d" % i]).add(*nxt2))
    m.add(lv)
    # reazioni
    r_rip, r_es, r_an = ids.nuovo(), ids.nuovo(), ids.nuovo()
    lv = El("StateMachineLayer", name="reazioni", id=ids.nuovo())
    lv.add(El("AnyState", x=0.0, y=-200.0).add(_tr(r_es, se=_cond(vm, P["esulta"], "trigger")),
                                               _tr(r_an, se=_cond(vm, P["annuisce"], "trigger"))),
           El("ExitState", x=600.0, y=-200.0), El("EntryState", x=-200.0, y=0.0).add(_tr(r_rip)),
           El("AnimationState", x=0.0, y=0.0, animationId=A["reazione_riposo"], id=r_rip),
           El("AnimationState", x=200.0, y=0.0, animationId=A["reazione_esulta"], id=r_es).add(_tr(r_rip, uscita=100)),
           El("AnimationState", x=200.0, y=140.0, animationId=A["reazione_annuisce"], id=r_an).add(_tr(r_rip, uscita=100)))
    m.add(lv)
    # interruttori: luce, dati, interfaccia
    for nome, prop, def_ in (("notte", "notte", False), ("dati", "senza_dati", False), ("ui", "interfaccia", True)):
        no, si = ids.nuovo(), ids.nuovo()
        lv = El("StateMachineLayer", name=nome, id=ids.nuovo())
        lv.add(El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0),
               El("EntryState", x=-200.0, y=0.0).add(_tr(si, se=_cond(vm, P[prop], "bool", True)), _tr(no)),
               El("AnimationState", x=0.0, y=0.0, animationId=A[nome + "_no"], id=no).add(
                   _tr(si, se=_cond(vm, P[prop], "bool", True))),
               El("AnimationState", x=200.0, y=0.0, animationId=A[nome + "_si"], id=si).add(
                   _tr(no, se=_cond(vm, P[prop], "bool", False))))
        m.add(lv)
    # cicli sempre accesi
    for nome in ("ambiente", "nuvola_1", "nuvola_2", "nuvola_3"):
        s_ = ids.nuovo()
        m.add(El("StateMachineLayer", name=nome, id=ids.nuovo()).add(
            El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0),
            El("EntryState", x=-200.0, y=0.0).add(_tr(s_)),
            El("AnimationState", x=0.0, y=0.0, animationId=A[nome], id=s_)))
    return m, modello, vm, ist


# ---------------------------------------------------------------- tutto

def scrivi(tmp, dest):
    sc = Scena(dest)
    ids = sc.ids
    tav, stile = ids.nuovo("tavola"), ids.nuovo("stile")
    el_mondo, info = mondo(sc, tmp)
    slo, riposo, solo_slo = figura(sc, tmp)
    ui = interfaccia(sc, tmp)
    radice_ui = ui[0]
    rg = R.regia()
    anim, n_chiavi = schermate(sc, rg, info, riposo, solo_slo, ui[1:])
    anim.append(attesa(sc, riposo, solo_slo))
    anim.append(ambiente(sc, info))
    for k, (x0, v) in enumerate(((60, 11.0), (300, 15.0), (215, 8.0))):
        anim.append(nuvola(sc, k + 1, x0, v))
    anim += reazioni(sc)
    da_notte, da_dati = ui[4], ui[5]
    anim += interruttore(sc, "notte", sc.luce["notte"] + [a for a, _ in da_notte], [b for _, b in da_notte])
    anim += interruttore(sc, "dati", [a for a, _ in da_dati], [b for _, b in da_dati if b])
    anim += interruttore(sc, "ui", [radice_ui.attr["id"]])
    m, modello, vm, ist = macchina(sc, anim)
    t = El("Artboard", width=W, height=H, styleId=stile, name="PrimoAvvio", id=tav, defaultStateMachineId=m.attr["id"],
           viewModelId=vm, viewModelInstanceId=ist, clip=True)
    t.add(El("LayoutComponentStyle", name="Stile", id=stile), radice_ui, slo, *el_mondo, m, *anim)
    radice = El("Rive", version="1", kind="fragment").add(t, modello, *sc.risorse)
    open(os.path.join(dest, "scene.rml"), "w").write(radice.xml())
    open(os.path.join(dest, "rive.yaml"), "w").write("name: primo-avvio\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n")
    open(os.path.join(dest, ".gitignore"), "w").write("build/\n")
    print("immagini %.0f KB, chiavi delle schermate %d, fotogrammi %d" % (sc.peso / 1024, n_chiavi, rg["N"]))


if __name__ == "__main__":
    scrivi(sys.argv[1], sys.argv[2])
