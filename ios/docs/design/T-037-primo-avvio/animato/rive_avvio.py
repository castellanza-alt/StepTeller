"""Scena Rive del primo avvio (T-037, consegna B): mondo, Slo e interfaccia in una tavola, con la macchina a stati.

Uso: python rive_avvio.py <tmp> <cartella-rive> [--senza-interfaccia]
  <tmp>: la cartella di lavoro sull'SSD con strati2/ strati_sera/ strati_notte/ (mondo.py), slo/ (luci_slo.py),
  ui2/ (ui.py). Scrive nella cartella Rive scene.rml, rive.yaml e le immagini WebP; poi:
  rive <cartella> --verify ; rive <cartella> --once  (-> build/primo-avvio.riv)

Tavola 786 x 1704 (iPhone a 2x: Rive riprende a 1x). Dal davanti al dietro: interfaccia, Slo, bagliori delle
finestre, primo piano (strada, casa, panchina, fiori, bandiere), colline vicine, colline lontane, nuvole, luna e
stelle, cielo. Ogni immagine del mondo e di Slo c'e' in tre luci (giorno sotto, sera e notte sopra, con opacita').

Macchina a stati «PrimoAvvio», ingressi nel modello di dati:
  gia_utente (si/no: chi usa gia' NEAT fa 0, 1b, 2, 3, 7b; si da' insieme a schermata = 0),
  schermata (numero 0..7, da dove partire), avanti (scatto: schermata dopo; dalla 7 Slo corre via), notte (si/no), senza_dati (si/no),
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
import atlante
import regia_b as R

PX = 2
W, H = 393 * PX, 852 * PX
TERRA = (480.0, 1280.0)
ANCHE = (270.0, 1155.0)
SCALA = 2 * R.PT
SCORRE_MAX = 390.0                                  # punti: quanto scorre al massimo la strada (3 e poi 7)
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
        self.fatte = {}                              # immagini gia' scritte: nome -> dati, per usarle piu' volte
        self.aperte = {}                             # quanto occupano aperte: nome -> larghezza x altezza x 4
        self.cache = None                            # cartella dei fogli gia' fatti
        self.vuota = None                            # con --senza-interfaccia: l'immagine vuota al posto dei pezzi ui_
        self.luce = {"sera": [], "notte": []}        # id delle immagini da accendere per ogni luce

    def asset(self, nome, im, q=88):
        f = nome + ".webp"
        p = os.path.join(self.dest, f)
        im.save(p, "WEBP", quality=q, method=6, exact=True) if q < 100 else im.save(p, "WEBP", lossless=True, method=6, exact=True)
        self.peso += os.path.getsize(p)
        self.aperte[nome] = im.width * im.height * 4
        aid = self.ids.nuovo("asset_" + nome)
        self.risorse.append(El("ImageAsset", file=f, name=nome, id=aid))
        return aid

    def immagine(self, nome, aid, x, y, scala=1.0, **altro):
        attr = dict(x=float(x), y=float(y), assetId=aid, name=nome, id=self.ids.nuovo(nome))
        if scala != 1:
            attr.update(scaleX=float(scala), scaleY=float(scala))
        attr.update(altro)
        return El("Image", **attr)

    def grande(self, nome, ass, im, cx, cy, q=88, **altro):
        """Immagine col centro in (cx, cy) dentro il suo nodo. Se conviene e' un foglio di pezzi rimessi a posto da una
        rete di vertici (atlante.py): stesso disegno, meno memoria."""
        if ass not in self.fatte:
            if self.vuota is not None and ass.startswith("ui_"):
                self.fatte[ass] = (self.vuota, None)
            else:
                meglio = None
                if im.width * im.height >= 60000:
                    for lato in (64, 48, 32):
                        fo, ve, tr = atlante.pronto(im, lato, self.cache)
                        costo = fo.width * fo.height * 4 + 400 * len(ve)
                        if meglio is None or costo < meglio[0]:
                            meglio = (costo, fo, ve, tr)
                if meglio and meglio[0] < 0.85 * im.width * im.height * 4:
                    self.fatte[ass] = (self.asset(ass, meglio[1], max(q, 92)), meglio[2:])
                else:
                    self.fatte[ass] = (self.asset(ass, im, q), None)
        aid, rete_ = self.fatte[ass]
        if rete_ is None:
            return self.immagine(nome, aid, cx, cy, **altro)
        el = self.immagine(nome, aid, cx - im.width / 2, cy - im.height / 2, **altro)
        mesh = El("Mesh", triangleIndexBytes=indici(rete_[1]), name="pezzi", id=self.ids.nuovo())
        for x, y, u, v in rete_[0]:
            mesh.add(El("MeshVertex", x=float(x), y=float(y), u=float(u), v=float(v), name="v", id=self.ids.nuovo()))
        return el.add(mesh)

    def nodo(self, nome, x=0.0, y=0.0, *figli, **altro):
        return El("Node", x=float(x), y=float(y), name=nome, id=self.ids.nuovo(nome), **altro).add(*figli)


def senza_puntini(im):
    """Toglie i tratti neri sperduti che Freestyle lascia dentro le nuvole: del nero resta solo il contorno."""
    import cv2
    from scipy.ndimage import label
    a = np.asarray(im).copy()
    nero = (a[..., 3] > 60) & (a[..., :3].max(-1) < 150)
    lab, n = label(nero, np.ones((3, 3)))
    if n < 2:
        return im
    quanti = np.bincount(lab.ravel())[1:]
    m = nero & (lab != 1 + quanti.argmax())
    m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) & ~cv2.dilate((lab == 1 + quanti.argmax()).astype(np.uint8), np.ones((3, 3), np.uint8))
    a[..., :3] = cv2.inpaint(a[..., :3].copy(), m, 4, cv2.INPAINT_TELEA)
    return Image.fromarray(a)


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

    def tre(nome, q=86, perno=None, fx=None):
        """Nodo con le tre luci di uno strato; `perno` (punti, sullo schermo a scorrimento zero) e' l'origine del
        nodo (per far dondolare i fiori attorno al gambo). Restituisce (nodo, rettangolo in pixel)."""
        s = J["giorno"][nome]
        imgs = []
        box = None
        for l in LUCI:
            p = os.path.join(tmp, dirs[l], s["file"])
            im, x0, y0 = ritaglia(p)
            if nome.startswith("nuvola"):
                im = senza_puntini(im)
            if fx is not None:                  # fuori da qui non si vede mai, neanche a strada tutta scorsa
                sx, sy = s["x"] * PX + x0, s["y"] * PX + y0
                a0 = int(max(0, -8 - sx))
                a1 = int(min(im.width, (SCORRE_MAX * fx + 393 + 4) * PX - sx))
                im = im.crop((a0, 0, a1, int(min(im.height, H + 8 - sy))))
                x0 += a0
            if box is None:
                box = (s["x"] * PX + x0, s["y"] * PX + y0, im.width, im.height)
            imgs.append((l, im, x0, y0))
        bx, by, bw, bh = box
        px_, py_ = (perno[0] * PX, perno[1] * PX) if perno else (bx + bw / 2, by + bh / 2)
        figli = []
        for l, im, x0, y0 in reversed(imgs):    # notte davanti, giorno dietro
            cx, cy = (s["x"] * PX + x0 + im.width / 2, s["y"] * PX + y0 + im.height / 2) if fx is not None else (bx + bw / 2, by + bh / 2)
            el = sc.grande("%s_%s" % (nome, l), "%s_%s" % (nome, l), im, cx - px_, cy - py_, q, opacity=1.0 if l == "giorno" else 0.0)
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
    n, _ = tre("primo_piano", q=84, fx=1.0)
    pp = sc.nodo("pp", 0, 0, *pp_figli, n)
    vic, _ = tre("colline_vicine", q=84, fx=0.55)
    lon, _ = tre("colline_lontane", q=84, fx=0.25)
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
    return verts, indici(tri)


def indici(tri):
    b = bytearray()
    for t in tri:                                # varuint
        while True:
            x = t & 0x7F
            t >>= 7
            b.append(x | (0x80 if t else 0))
            if not t:
                break
    return base64.b64encode(bytes(b)).decode()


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


def tessere(sc, tmp):
    """Le tessere N E A T della schermata 0, due volte con le stesse immagini: davanti a Slo (si nasconde) e dietro."""
    J = {l: json.load(open(os.path.join(tmp, d, "strati.json")))["strati"] for l, d in (("giorno", "strati2"), ("notte", "strati_notte"))}
    gruppi = []
    pz = json.load(open(os.path.join(tmp, "slo", "pezzi.json")))["ombra"]
    omb = Image.open(os.path.join(tmp, "slo", "ombra.webp")).convert("RGBA")
    k_o = 100.0 * PX / (omb.width * pz["scala"])
    for g in ("davanti", "dietro"):
        figli, ombre = [], []
        for i, lett in enumerate(R.TESSERE):
            imgs = []
            for l, d in (("notte", "strati_notte"), ("giorno", "strati2")):
                s = J[l]["tessera_" + lett]
                im, x0, y0 = ritaglia(os.path.join(tmp, d, s["file"]))
                el = sc.grande("tessera_%s_%s_%s" % (lett, l, g), "tessera_%s_%s" % (lett, l), im, s["x"] * PX + x0 + im.width / 2,
                               s["y"] * PX + y0 + im.height / 2 - R.Y_TESSERE * PX - 8, 88, opacity=1.0 if l == "giorno" else 0.0)
                if l == "notte":
                    sc.luce["notte"].append(el.attr["id"])
                imgs.append(el)
            figli.append(sc.nodo("tess_%s_%d" % (g, i), 0, 0, *imgs))
            ombre.append(sc.nodo("tess_ombra_%s_%d" % (g, i), 0, (R.Y_TESSERE - 1) * PX, sc.immagine(
                "tess_ombra_img_%s_%d" % (g, i), sc.ids["asset_slo_ombra"], 0, 0, pz["scala"] * k_o)))
        gruppi.append(sc.nodo("tessere_" + g, 0, 0, *figli, *ombre, opacity=0.0))
    return gruppi


# ---------------------------------------------------------------- interfaccia

BOLLE = ("bolla1", "bolla2", "bolla3", "bolla4", "bolla5", "bolla6", "bolla7")
CORTI = {1: 1, 2: 2, 3: 3, 7: 7}         # schermate con i trattini a cinque quando chi legge usa gia' NEAT


def interfaccia(sc, tmp):
    """Un nodo per pezzo, col perno al centro (le bolle sulla punta), le immagini ritagliate dentro."""
    d = os.path.join(tmp, "ui2")
    nodi, solo, rivela = {}, {}, {}
    letti = {}

    def leggi(file):
        if file not in letti:
            im, x0, y0 = ritaglia(os.path.join(d, file + ".png"))
            letti[file] = (im, x0 + im.width / 2, y0 + im.height / 2)
        return letti[file]

    def img(nome, file, px_, py_, dy=0.0, **altro):
        """L'immagine del pezzo `file` al suo posto sullo schermo, dentro un nodo col perno in (px_, py_)."""
        im, cx, cy = leggi(file)
        return sc.grande(nome, "ui_" + file, im, cx - px_, cy + dy - py_, 92, **altro)

    def nodo(nome, px_, py_, *figli):
        nodi[nome] = sc.nodo("ui_" + nome, px_, py_, *figli, opacity=0.0)     # si accendono con la prima animazione
        return nodi[nome]

    def semplice(nome, perno=None, varianti=None):
        im, cx, cy = leggi(nome)
        px_, py_ = perno(cx, cy, im.width, im.height) if perno else (cx, cy)
        figli = [img(nome, nome, px_, py_)]
        for v, quale in (varianti or []):
            el = img(v, v, px_, py_, opacity=0.0)
            figli.insert(0, el)
            quale.append((el.attr["id"], figli[-1].attr["id"]))
        return nodo(nome, px_, py_, *figli)

    def bottone(nome, dy=0.0):
        """La scritta sopra il bottone rosso, che e' la stessa immagine per tutti."""
        _, bx, by = leggi("btn_base")
        return nodo(nome, bx, by + dy, img(nome, nome, bx, by + dy), img(nome + "_base", "btn_base", bx, by + dy, dy))

    da_notte, da_dati, da_percorso = [], [], []
    out = [semplice("tastiera")]
    for nome in ("nota1", "freccia1", "nota2", "freccia2", "nota4"):
        im, cx, cy = leggi(nome)
        w, h = im.width, im.height
        im_el = img(nome, nome, cx, cy)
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
        rivela[nome] = (mid, verso)
        out.append(nodo(nome, cx, cy, im_el, maschera))
    out.append(semplice("cornice", varianti=[("cornice_notte", da_notte)]))
    out.append(semplice("salta", varianti=[("salta_notte", da_notte)]))
    # trattini in alto: sette, o cinque per chi usa gia' NEAT (li scambia il livello «percorso»)
    _, cx, cy = leggi("passi1")
    out.append(nodo("passi0", cx, cy, img("corti0", "corti0", cx, cy)))
    for i in range(1, 8):
        lunghi = sc.nodo("lunghi_%d" % i, 0, 0, img("passi%d" % i, "passi%d" % i, cx, cy))
        figli = [lunghi]
        if i in CORTI:
            corti = sc.nodo("corti_%d" % i, 0, 0, img("corti%d" % i, "corti%d" % i, cx, cy), opacity=0.0)
            da_percorso.append((corti.attr["id"], lunghi.attr["id"]))
            figli.append(corti)
        out.append(nodo("passi%d" % i, cx, cy, *figli))
    punta = lambda cx, cy, w, h: (cx - w * 0.2, cy + h / 2)
    out += [semplice("annuncio1"), semplice("annuncio2"), semplice("bolla0", punta), semplice("bolla1b", punta)]
    for b in BOLLE:
        out.append(semplice(b, punta, [("bolla5_senza", da_dati)] if b == "bolla5" else []))
    # campo: la carta una volta sola, sopra un Solo con le dodici scritte (lettere, cursore)
    _, cx, cy = leggi("campo_base")
    figli = [img("campo_%d%s" % (k, cur), "campo_%d%s" % (k, cur), cx, cy)
             for k in range(6) for cur in ("", "_cur")]
    ids_ = [el.attr["id"] for el in figli]
    sid = sc.ids.nuovo("campo_solo")
    solo["campo"] = (sid, ids_)
    out.append(nodo("campo", cx, cy, El("Solo", activeComponentId=ids_[0], name="campo", id=sid).add(*figli),
                    img("campo_carta", "campo_base", cx, cy)))
    out += [semplice("vai"), semplice("pallino"), semplice("scelte"), bottone("btn_conosci"), bottone("btn_avanti"),
            bottone("btn_capito"), bottone("btn_vabene"), bottone("btn_avvisami", -12.0 * PX), bottone("btn_andiamo")]
    # 5: il bottone segue il numero (Solo 7.000 / 7.500); senza dati c'e' «Va bene cosi'» e il Solo si spegne
    _, bx, by = leggi("btn_base")
    cosi = img("btn_cosi", "btn_cosi", bx, by, opacity=0.0)
    figli = [img(nm, nm, bx, by) for nm in ("btn_7000", "btn_7500")]
    ids_ = [el.attr["id"] for el in figli]
    sid = sc.ids.nuovo("btn5_solo")
    solo["btn_7000"] = (sid, ids_)
    segue = sc.nodo("btn5_segue", 0, 0, El("Solo", activeComponentId=ids_[0], name="btn5", id=sid).add(*figli))
    da_dati.append((cosi.attr["id"], segue.attr["id"]))
    out.append(nodo("btn_7000", bx, by, cosi, segue, img("btn5_base", "btn_base", bx, by)))
    out += [semplice("no_grazie"), semplice("card4"), semplice("notifica"), semplice("card6"), semplice("chip_si")]
    # 5: stepper
    _, cx, cy = leggi("n7500")
    figli = [sc.grande(nm, "ui_" + nm, leggi(nm)[0], 0.0, 0.0, 92) for nm in ("n7000", "n7500")]
    ids_ = [el.attr["id"] for el in figli]
    sid = sc.ids.nuovo("numero_solo")
    solo["numero"] = (sid, ids_)
    out.append(nodo("numero", cx, cy, El("Solo", activeComponentId=ids_[0], name="numero", id=sid).add(*figli)))
    out += [semplice("piu"), semplice("meno"), semplice("card5", varianti=[("card5_senza", da_dati)])]
    # chip_si si vede solo nella variante senza dati: la sua immagine la accende il livello dei dati
    chip_img = nodi["chip_si"].figli[-1]
    chip_img.attr["opacity"] = 0.0
    da_dati.append((chip_img.attr["id"], None))
    radice = sc.nodo("interfaccia", 0, 0, *out)
    return radice, nodi, solo, rivela, da_notte, da_dati, da_percorso


# ---------------------------------------------------------------- animazioni

def schermate(sc, rg, riposo, solo_slo, ui):
    """Un'animazione per schermata: le sette di sempre, piu' la 0, la 1 corta e la 7 corta per chi usa gia' NEAT."""
    nodi_ui, solo_ui, rivela = ui[:3]
    U = rg["interfaccia"]
    U["salta"] = dict(op=np.maximum(U["passi1"]["op"], U["passi2"]["op"]), sc=np.ones(rg["N"]), dy=np.zeros(rg["N"]))
    tagli = [R.s(t) for t in R.TAGLI]
    tagli[-1] = rg["N"] - 1
    pezzi = [("schermata_%d" % (i + 1), R._fetta(rg, tagli[i], tagli[i + 1])) for i in range(7)]
    pezzi += [("schermata_0", R.zero(rg)), ("schermata_1b", R.nome_corto(rg)), ("schermata_7b", R.parte_corto(rg)), ("via", R.via(rg))]
    canali = set().union(*(p["canali"] for _, p in pezzi))
    anim, tot = [], 0
    for nome_s, p in pezzi:
        N = p["N"]
        c = p["canali"]
        la = animazione(sc, nome_s, N - 1)
        n = 0
        dy = -R.KB_SU * R.ease(p["kb"], "io")
        # Slo: posizione e scala, poi le giunture
        n += chiavi(sc, la, "slo_pos", "x", p["xs"] * PX)
        n += chiavi(sc, la, "slo_pos", "y", (p["yp"] + dy) * PX)
        n += chiavi(sc, la, "slo_pos", "sx", p["scala"] * SCALA, toll=2e-5)
        n += chiavi(sc, la, "slo_pos", "sy", p["scala"] * SCALA, toll=2e-5)
        n += chiavi(sc, la, "slo_pos", "op", p.get("visibile", np.ones(N)), scatti=True)
        for (nodo, prop) in canali:
            if nodo in ("occhi", "bocca", "terreno", "scorri") or nodo not in riposo and nodo != "ombra":
                continue
            v = np.asarray(c.get((nodo, prop), np.full(N, 0.0 if (nodo, prop) == ("figura", "rot") else anima.base((nodo, prop)))), float)
            lim = LIMITI.get((nodo, prop))
            if lim:
                v = np.clip(v, *lim)
            if prop in ("x", "y"):
                v = v + riposo[nodo][0 if prop == "x" else 1]
            n += chiavi(sc, la, nodo, prop, v)
        # vista degli occhi: 0 aperto, 1 chiuso, 2 felice. Niente posa a meta': la palpebra che taglia la pupilla nera
        # sembra uno sguardo cattivo, comunque sia curva
        vista = np.where(c["occhi", "ap"] > 0.8, 0, 1)
        vista = np.where(c["occhi", "felice"] > 0.5, 2, vista)
        for o in ("s", "d"):
            n += chiavi_solo(sc, la, solo_slo["vista_" + o][0], solo_slo["vista_" + o][1], vista)
        n += chiavi_solo(sc, la, solo_slo["bocca"][0], solo_slo["bocca"][1], c["bocca", "forma"].astype(int))
        # mondo: scorrimento con la parallasse, tastiera, sera
        mondo_fermo = p.get("solo_slo")                   # la corsa finale: strada e luce restano dove le ha lasciate la 7
        for nome, fx, fy in () if mondo_fermo else (("pp", 1.0, 1.0), ("vicine", 0.55, 0.7), ("lontane", 0.25, 0.45), ("nuvole", 0.06, 0.2),
                             ("finestre_pp", 1.0, 1.0)):
            n += chiavi(sc, la, nome, "x", -p["scroll"] * fx * PX)
            n += chiavi(sc, la, nome, "y", dy * fy * PX)
        if not mondo_fermo:
            for oid in sc.luce["sera"]:
                n += chiavi(sc, la, None, "op", p["sera"], ogg_id=oid)
            n += chiavi(sc, la, "finestre", "op", np.maximum(p["luce_finestra"] * (p["sera"] > 0.3), 0))
        # tessere N E A T: solo nella 0; davanti a Slo finche' e' nascosta, dietro da quando e' in cima al salto
        for g in ("davanti", "dietro"):
            if "tessere" not in p:
                n += chiavi(sc, la, "tessere_" + g, "op", np.zeros(N))
                continue
            n += chiavi(sc, la, "tessere_" + g, "op", (p["davanti"] == (g == "dietro")).astype(float), scatti=True)
            for i, t in enumerate(p["tessere"]):
                nd, no = "tess_%s_%d" % (g, i), "tess_ombra_%s_%d" % (g, i)
                n += chiavi(sc, la, nd, "x", t["x"] * PX) + chiavi(sc, la, nd, "y", t["y"] * PX)
                n += chiavi(sc, la, nd, "rot", t["rot"]) + chiavi(sc, la, nd, "sx", t["sx"]) + chiavi(sc, la, nd, "sy", t["sy"])
                n += chiavi(sc, la, nd, "op", t["op"], scatti=True) + chiavi(sc, la, no, "x", t["x"] * PX)
                n += chiavi(sc, la, no, "op", t["op"] * np.clip(1 - t["alta"] / 260.0, 0, 1))
        # interfaccia: quello che in questa schermata non c'e' resta spento
        for nome, nd in nodi_ui.items():
            d = p["interfaccia"].get(nome)
            nid = nd.attr["id"]
            if d is None or not np.any(d["op"]):
                n += chiavi(sc, la, None, "op", np.zeros(N), ogg_id=nid)
                continue
            n += chiavi(sc, la, None, "op", d["op"], ogg_id=nid)
            n += chiavi(sc, la, None, "sx", d["sc"], ogg_id=nid)
            n += chiavi(sc, la, None, "sy", d["sc"], ogg_id=nid)
            n += chiavi(sc, la, None, "y", float(nd.attr["y"]) + d["dy"] * PX, ogg_id=nid)
            if "indice" in d:
                sid, figli = solo_ui[nome]
                n += chiavi_solo(sc, la, sid, figli, d["indice"])
            if "rivela" in d:
                mid, verso = rivela[nome]
                n += chiavi(sc, la, None, "sx" if verso == "x" else "sy", np.maximum(d["rivela"], 0.001), ogg_id=mid)
        anim.append(la)
        tot += n
    return anim, tot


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
    P = {n: ids.nuovo("p_" + n) for n in ("schermata", "avanti", "notte", "senza_dati", "esulta", "annuisce", "interfaccia", "gia_utente")}
    tipi = {"schermata": ("Number", 1.0), "avanti": ("Trigger", None), "notte": ("Boolean", False),
            "senza_dati": ("Boolean", False), "esulta": ("Trigger", None), "annuisce": ("Trigger", None),
            "interfaccia": ("Boolean", True), "gia_utente": ("Boolean", False)}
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
    # schermate: a fine animazione si sfuma nell'attesa in 0,3 s, ma la sfumatura si puo' interrompere (enableEarlyExit):
    # senza, un «avanti» dato in quei 0,3 s si perdeva (T-038)
    scatto = lambda: _cond(vm, P["avanti"], "trigger")
    gia = lambda: _cond(vm, P["gia_utente"], "bool", True)
    dove = lambda k: _cond(vm, P["schermata"], "num", k)
    nomi = ["0", "1b", "1", "2", "3", "4", "5", "6", "7", "7b"]
    st = {}
    for k in nomi:
        st[k] = ids.nuovo("st_s" + k)
        st["a" + k] = ids.nuovo("st_a" + k)
    st["via"] = ids.nuovo("st_via")
    dopo = {"0": [("1b", ())], "1b": [("2", ())], "1": [("2", ())], "2": [("3", ())], "3": [("7b", (gia,)), ("4", ())],
            "4": [("5", ())], "5": [("6", ())], "6": [("7", ())], "7": [("via", ())], "7b": [("via", ())]}

    def avanti(k):
        # verso la corsa si sfuma in 0,2 s: la 7 puo' essere ancora a meta' del salto
        return [_tr(st[v], 200 if v == "via" else 0, se=scatto()).add(*[x() for x in cond]) for v, cond in dopo.get(k, [])]

    lv = El("StateMachineLayer", name="schermate", id=ids.nuovo())
    entry = El("EntryState", x=-200.0, y=0.0)
    entry.add(_tr(st["0"], se=dove(0)), _tr(st["1b"], se=dove(1)).add(gia()), _tr(st["7b"], se=dove(7)).add(gia()))
    for i in range(1, 8):
        entry.add(_tr(st[str(i)], se=dove(i)))
    entry.add(_tr(st["1"]))
    lv.add(El("AnyState", x=0.0, y=-200.0), El("ExitState", x=900.0, y=-200.0), entry)
    for j, k in enumerate(nomi):
        sfuma = _tr(st["a" + k], 300, uscita=100)
        sfuma.attr["enableEarlyExit"] = True
        lv.add(El("AnimationState", x=float(j * 120), y=0.0, animationId=A["schermata_" + k], id=st[k]).add(*avanti(k), sfuma))
        lv.add(El("AnimationState", x=float(j * 120), y=140.0, animationId=A["attesa"], id=st["a" + k]).add(*avanti(k)))
    # la corsa non torna in attesa: Slo resta fuori, e altri «avanti» non fanno niente
    lv.add(El("AnimationState", x=float(len(nomi) * 120), y=0.0, animationId=A["via"], id=st["via"]))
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
    for nome, prop, def_ in (("notte", "notte", False), ("dati", "senza_dati", False), ("ui", "interfaccia", True),
                             ("percorso", "gia_utente", False)):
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

def scrivi(tmp, dest, con_interfaccia=True):
    sc = Scena(dest)
    sc.cache = os.path.join(tmp, "fogli")
    if not con_interfaccia:                      # nell'app testi e bottoni sono nativi: stessi nomi, immagini vuote
        sc.vuota = sc.asset("ui_vuota", Image.new("RGBA", (2, 2), (0, 0, 0, 0)), 100)
    ids = sc.ids
    tav, stile = ids.nuovo("tavola"), ids.nuovo("stile")
    el_mondo, info = mondo(sc, tmp)
    slo, riposo, solo_slo = figura(sc, tmp)
    slo.attr["opacity"] = 0.0
    tess_davanti, tess_dietro = tessere(sc, tmp)
    ui = interfaccia(sc, tmp)
    radice_ui = ui[0]
    rg = R.regia()
    anim, n_chiavi = schermate(sc, rg, riposo, solo_slo, ui[1:])
    anim.append(attesa(sc, riposo, solo_slo))
    anim.append(ambiente(sc, info))
    for k, (x0, v) in enumerate(((60, 11.0), (300, 15.0), (215, 8.0))):
        anim.append(nuvola(sc, k + 1, x0, v))
    anim += reazioni(sc)
    da_notte, da_dati, da_percorso = ui[4:]
    anim += interruttore(sc, "notte", sc.luce["notte"] + [a for a, _ in da_notte], [b for _, b in da_notte])
    anim += interruttore(sc, "dati", [a for a, _ in da_dati], [b for _, b in da_dati if b])
    anim += interruttore(sc, "ui", [radice_ui.attr["id"]])
    anim += interruttore(sc, "percorso", [a for a, _ in da_percorso], [b for _, b in da_percorso])
    m, modello, vm, ist = macchina(sc, anim)
    t = El("Artboard", width=W, height=H, styleId=stile, name="PrimoAvvio", id=tav, defaultStateMachineId=m.attr["id"],
           viewModelId=vm, viewModelInstanceId=ist, clip=True)
    t.add(El("LayoutComponentStyle", name="Stile", id=stile), radice_ui, tess_davanti, slo, tess_dietro, *el_mondo, m, *anim)
    radice = El("Rive", version="1", kind="fragment").add(t, modello, *sc.risorse)
    open(os.path.join(dest, "scene.rml"), "w").write(radice.xml())
    open(os.path.join(dest, "rive.yaml"), "w").write("name: primo-avvio\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n")
    open(os.path.join(dest, ".gitignore"), "w").write("build/\n")
    gr = {"mondo": 0, "Slo": 0, "interfaccia": 0}
    for n, b in sc.aperte.items():
        gr["interfaccia" if n.startswith("ui_") else "Slo" if n.startswith("slo_") else "mondo"] += b
    print("immagini %d, su disco %.0f KB, aperte %.1f MB (%s)" % (len(sc.aperte), sc.peso / 1024, sum(gr.values()) / 1e6,
          ", ".join("%s %.1f" % (k, v / 1e6) for k, v in gr.items())))
    print("chiavi delle schermate %d, fotogrammi del percorso lungo %d" % (n_chiavi, rg["N"]))


if __name__ == "__main__":
    scrivi(sys.argv[1], sys.argv[2], "--senza-interfaccia" not in sys.argv)
