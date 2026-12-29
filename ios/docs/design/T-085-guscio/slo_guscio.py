"""T-085, parte B: lo slo.riv definitivo. Alla Slo di oggi si aggiungono le quattro scene, con gli stessi pezzi e gli stessi numeri del video accettato (scene_sdraiata.py). Solo in locale.
python slo_guscio.py <cartella Rive di oggi> <cartella nuova>      poi: rive <nuova> --verify ; rive <nuova> --once

Un ingresso nuovo, «guscio»: 0 in piedi, com'e' oggi (se era giu' si rialza in fretta, da dov'e') · 1 si sdraia, poi dorme · 2 dorme gia', subito · 3 si alza con calma · 4 in piedi, subito.
Come e' fatto, perche' si possa uscire a meta' senza salti:
- Finche' e' in piedi (sbadiglio, testa che ciondola, ultimo mezzo secondo della mattina) si muove la figura di oggi, con le sue ossa e i suoi accessori: entra ed esce sfumando nel movimento, come il saluto.
- Discesa e risalita stanno in una fila sola, «strada», che un cursore (Joystick) scorre avanti e indietro. Interrompere vuol dire riportare il cursore: ogni fotogramma in mezzo e' una posa vera.
- Il respiro e' in nodi a parte («fiato_»), sopra la strada: da qualunque punto del fiato si passa al tocco o al risveglio senza scatti.
- saluta, esulta e tocco partivano da «qualunque stato»: ora partono da ognuno degli otto stati di oggi, cioe' lo stesso, ma non da quelli a terra."""
import copy, json, os, shutil, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import xml.etree.ElementTree as ET
import numpy as np
import sdraiata as D, scene_sdraiata as S, scene_guscio as V
from pose import attorno, P0, PERNO_T, AN
from prova_rive_sdraiata import ORDINE, leggi, pochi

E = ET.Element; F = 1 / 60
num = lambda v: (lambda s: "0" if s in ("-0", "") else s)(("%.6f" % v).rstrip("0").rstrip("."))
GIU0, GIU1, SU1 = 3.12, S.DURA1 + 4 * F, 3.80             # secondi: dove la scena 1 passa dalla figura di oggi alla strada; dove finisce; dove la 4 torna alla figura di oggi
OGGI = ("fermo", "passo", "corsa", "dorme", "saluta", "esulta", "tocco")
TESTA = set("testa testa_bordo occhio_s occhio_d chiuso_s chiuso_d felice_s felice_d ciglia_s ciglia_d bocca_chiusa bocca_parla bocca_aperta bocca_felice guscio_sbadiglio".split())
RIPOSO_SCIARPA = (1.941614, -.055336, -.05844, -.058601, -.046999, -.033943)
LUCI = ("notte", "sera", "giorno")                        # dal davanti al fondo


def molla(teste, verso, leva, periodo, smorza=.22, forza=1.6, tetto=13., spegni=14):
    """Piume e orecchio arrivano un attimo dopo la testa: la molla di T-077 (ritardo.py) tirata dalla testa di queste scene. teste: x, y, gradi per fotogramma; torna radianti."""
    q = np.asarray(teste, float); rot, x, y = np.radians(q[:, 2]), q[:, 0], q[:, 1]; n = len(q) - 1; d = np.array(verso, float) / np.hypot(*verso); w0 = 2 * np.pi / periodo
    def acc(v):
        s = np.r_[np.full(8, v[0]), v, np.full(8, v[-1])]; s = np.convolve(np.pad(s, 2, mode="edge"), np.array([1, 4, 6, 4, 1]) / 16, "valid"); return (np.gradient(np.gradient(s)) * 3600)[8:-8]
    f = -acc(rot) * forza + (d[0] * -acc(y) - d[1] * -acc(x)) / leva * forza; th = om = 0.; o = []
    for i in range(n + 1):
        for _ in range(8):
            om += (f[i] - w0 ** 2 * th - 2 * smorza * w0 * om) / 480; th += om / 480
        o.append(th)
    o = np.degrees(np.array(o)) * np.clip((n - np.arange(n + 1)) / spegni, 0, 1); return np.radians(tetto * np.tanh(o / tetto))


PIUME, ORECCHIO = ((-60, -140), 165, .34), ((-150, 75), 165, .42)
brezza = lambda n, g: np.radians(g * (.7 * np.sin(2 * np.pi * np.arange(n + 1) / n) + .3 * np.sin(6 * np.pi * np.arange(n + 1) / n)))


class Rml:
    """La scena di oggi, e come ci si scrive."""
    def __init__(self, base, dest):
        os.makedirs(dest, exist_ok=True); self.dest = dest
        for f in os.listdir(base):
            if f.endswith((".webp", ".yaml")):
                shutil.copy(os.path.join(base, f), dest)
        self.al = ET.parse(os.path.join(base, "scene.rml")); self.r = r = self.al.getroot(); self.tav = r.find("Artboard")
        for e in r.iter():
            e.text = e.tail = None
        self.c = max(int(e.get("id").split(":")[1]) for e in r.iter() if e.get("id")); self.anim = {a.get("name"): a for a in self.tav.findall("LinearAnimation")}; self.beni = {a.get("name"): a.get("id") for a in r.findall("ImageAsset")}
        self.scala = {i.get("assetId"): float(i.get("scaleX", 1)) for i in self.tav.iter("Image")}; self.pezzi = json.load(open(D.FUORI + "pezzi.json")); self.tot = 0

    def id(self):
        self.c += 1; return "0:%d" % self.c

    def nodo(self, nome, tag="Node", dove=None):
        return next(e for e in (self.tav if dove is None else dove).iter(tag) if e.get("name") == nome)

    def bene(self, f):
        if f not in self.beni:
            shutil.copy(D.FUORI + f + ".webp", self.dest); self.beni[f] = self.id(); self.r.append(E("ImageAsset", file=f + ".webp", name=f, id=self.beni[f])); self.scala[self.beni[f]] = self.pezzi[f]["scala"]
        return self.beni[f]

    def immagini(self, b, gira=0., px=0., py=0., nuovo=None):
        """Le tre luci di un pezzo, la notte davanti. px, py: il posto nel nodo; per i pezzi nuovi «nuovo» e' il perno, e il posto si ricava."""
        o = []
        for l in LUCI:
            f = b + D.suf(l)
            if b in self.pezzi:
                if b + "_notte" not in self.pezzi and l != "giorno":
                    continue
                a = self.bene(f); x, y = (self.pezzi[f]["cx"] - nuovo[0], self.pezzi[f]["cy"] - nuovo[1]) if nuovo else (px, py)
            else:
                a, x, y = self.beni["slo_" + f], px, py
            i = E("Image", x=num(x), y=num(y), assetId=a, name="%s_%s" % (b, l), id=self.id(), scaleX=num(self.scala[a]), scaleY=num(self.scala[a]), opacity="1" if l == "giorno" else "0")
            if gira:
                i.set("rotation", num(gira))
            o.append(i)
        return o

    def _prop(self, la, oid, prop):
        ko = next((x for x in la.findall("KeyedObject") if x.get("objectId") == oid), None); ko = ET.SubElement(la, "KeyedObject", objectId=oid) if ko is None else ko; return ET.SubElement(ko, "KeyedProperty", propertyKey=str(prop))

    def chiave(self, la, oid, prop, fr, vv, lin=True):
        kp = self._prop(la, oid, prop); self.tot += len(fr)
        for f, v in zip(fr, vv):
            k = ET.SubElement(kp, "KeyFrameDouble", value=num(v), frame=str(int(f)))
            if lin:
                k.set("interpolationType", "linear")

    def curva(self, la, oid, prop, v, tol):
        """Un valore per fotogramma, sfoltito: fra una chiave e l'altra la retta non sbaglia piu' di tol."""
        v = np.atleast_1d(np.asarray(v, float)); k = [0] if np.ptp(v) < tol / 4 else pochi(v, tol); self.chiave(la, oid, prop, k, v[k])

    def scelta(self, la, solo, *k):
        """Quale figlio di un Solo si vede: (fotogramma, id)."""
        kp = self._prop(la, solo.get("id"), 296)
        for f, v in k:
            ET.SubElement(kp, "KeyFrameId", value=v, frame=str(int(f)))

    def nuova(self, nome, dura, ciclo=False):
        la = E("LinearAnimation", duration=str(int(dura)), name=nome, id=self.id())
        if ciclo:
            la.set("loopValue", "loop")
        self.tav.insert(list(self.tav).index(self.tav.find("StateMachine")), la); return la

    def scrivi(self):
        ET.indent(self.al, "    "); self.al.write(os.path.join(self.dest, "scene.rml"), encoding="unicode")


# --- la figura di oggi, mossa dalle pose di queste scene ------------------------------------------------------------------
def ossa(p):
    """Da una posa «in piedi» di scene_sdraiata ai nodi di oggi: ogni pezzo rispetto al busto."""
    Bi = np.linalg.inv(attorno(*AN, *p["busto"])); r = p["busto"][2]
    def loc(perno, q):
        a = Bi @ (perno[0] + q[0], perno[1] + q[1], 1); return a[0] - perno[0], a[1] - perno[1], q[2] - r
    return dict(busto=p["busto"], testa=loc(PERNO_T, p["testa"]), braccio_v=loc(P0["braccio_v"]["perno"], p["bv"]), braccio_l=loc(P0["braccio_l"]["perno"], p["bl"]), coda=loc(P0["coda"]["perno"], p["coda"]), capo=p["capo"][2] - r)


def monta(base, dest, fondo=None):
    R = Rml(base, dest); r, tav = R.r, R.tav; slo_o, figura, ombra, testa, busto = (R.nodo(n) for n in ("slo_o", "figura", "ombra", "testa", "busto"))
    # --- la figura di oggi in un gruppo suo, per poterla spegnere tutta
    oggi = E("Node", x="0", y="0", name="oggi", id=R.id())
    for e in list(slo_o):
        slo_o.remove(e); oggi.append(e)
    slo_o.append(oggi)

    # --- la testa di quando e' a terra: una copia di quella di oggi, col contorno che resta spesso
    def copia(e):
        c = copy.deepcopy(e); m = {}
        for x in c.iter():
            if x.get("id"):
                m[x.get("id")] = R.id()
        for x in c.iter():
            for k, v in list(x.attrib.items()):
                if v in m:
                    x.set(k, m[v])
            if x.get("name"):
                x.set("name", "sd_" + x.get("name"))
        return c, m
    T, mt = copia(testa); T.set("x", num(PERNO_T[0])); T.set("y", num(PERNO_T[1]))
    def ciglia(l, occhio):                                # sono in px di testa, il nodo dell'occhio e' spostato
        g = E("Node", x=num(-float(occhio.get("x"))), y=num(-float(occhio.get("y"))), name="ciglia_" + l, id=R.id()); [g.append(i) for i in R.immagini("ciglia_" + l, nuovo=PERNO_T)]; return g
    def sbadiglio():
        g = E("Node", x="0", y="0", name="sbadiglio", id=R.id()); [g.append(i) for i in R.immagini("guscio_sbadiglio", nuovo=PERNO_T)]; return g
    sb = sbadiglio(); R.nodo("sd_bocca", "Solo", T).append(sb)
    for l in "sd":
        R.nodo("sd_chiuso_" + l, dove=T).insert(0, ciglia(l, next(e for e in T.iter("Node") if e.get("name") == "sd_occhio_" + l and e.get("x"))))
    # nella testa di oggi l'occhio chiuso con le ciglia grosse e lo sbadiglio sono scelte in piu': cambiano di netto, senza restare sopra l'occhio aperto
    bocca = R.nodo("bocca", "Solo"); sbo = sbadiglio(); bocca.append(sbo); grossi = {}
    def luce_di(vecchia, nuova):
        for a in ("giorno", "sera", "notte"):
            for ko in R.anim["luce_" + a].findall("KeyedObject"):
                if ko.get("objectId") == vecchia:
                    k = copy.deepcopy(ko); k.set("objectId", nuova); R.anim["luce_" + a].append(k)
    def luce_nuova(g):
        for i in g.iter("Image"):
            for l in ("sera", "notte"):
                if i.get("name").endswith("_" + l):
                    [R.chiave(R.anim["luce_" + a], i.get("id"), 18, [0], [float(a == l)]) for a in ("giorno", "sera", "notte")]
    luce_nuova(sbo)
    for l in "sd":
        v = next(e for e in testa.iter("Solo") if e.get("name") == "vista_" + l); chiuso = next(e for e in v if e.get("name") == "chiuso_" + l); g, m = copia(chiuso); g.set("name", "chiuso_ciglia_" + l)
        for x in g.iter():
            x.get("name", "").startswith("sd_") and x.set("name", x.get("name")[3:])
        [luce_di(a, b) for a, b in m.items()]; c = ciglia(l, next(e for e in testa.iter("Node") if e.get("name") == "occhio_" + l and e.get("x"))); luce_nuova(c); g.insert(0, c); v.append(g); grossi[l] = g.get("id")
    bordo = E("Node", x=num(521 - PERNO_T[0]), y=num(373 - PERNO_T[1]), name="sd_testa_bordo", id=R.id(), opacity="0"); [bordo.append(i) for i in R.immagini("testa_bordo", nuovo=(521, 373))]; T.insert([i for i, e in enumerate(T) if e.tag == "Image"][-1] + 1, bordo)
    for n in ("mascherina", "cappuccio"):
        for a in ("niente", "mascherina", "cappuccio"):
            for x in (n, n + "_dietro"):
                q = next((e for e in testa if e.get("name") == x), None)
                if q is not None:
                    R.chiave(R.anim["accessorio_" + a], mt[q.get("id")], 18, [0], [float(a == n)])

    # --- i pezzi, dal davanti al fondo; quelli che respirano stanno in un nodo «fiato_»
    DO = D.DORME; pt, gc = (PERNO_T[0] + DO["testa"][0], PERNO_T[1] + DO["testa"][1]), DO["gc"]; pc = (P0["coda"]["perno"][0] + DO["coda"][0], P0["coda"]["perno"][1] + DO["coda"][1])
    fiato = {n: E("Node", x=num(x), y=num(y), name="fiato_" + n, id=R.id()) for n, (x, y) in dict(testa=pt, guscio=gc, fronte=gc, coda=pc).items()}
    dentro = {n: ET.SubElement(e, "Node", x=num(-float(e.get("x"))), y=num(-float(e.get("y"))), name="fiato_%s_o" % n, id=R.id()) for n, e in fiato.items()}
    G = E("Node", x="0", y="0", name="sdraiata", id=R.id(), opacity="0"); nid = {}
    import quanti_disegni as Q
    for n in reversed(ORDINE):
        b = n.split("@")[0]
        if b in TESTA:
            if b == "testa":
                dentro["testa"].append(T); G.append(fiato["testa"])
            continue
        if not n.startswith("ombra") and b not in R.pezzi and "slo_" + b not in R.beni:
            continue
        g = E("Node", x="0", y="0", name="sd_" + n.replace("@", "_"), id=R.id(), opacity="0"); nid[n] = g.get("id"); disegno = b[:7] in ("guscio_", "fronte_") and b[7:].isdigit()
        if n.startswith("ombra"):
            ET.SubElement(g, "Image", x="0", y="0", assetId=R.beni["slo_ombra"], name=n + "_i", id=R.id(), scaleX="4", scaleY="4")
        else:
            [g.append(i) for i in R.immagini(b, gira=-Q.asse(D.DISEGNI[int(b[7:])]) if disegno else 0.)]
        f = b[:6] if disegno else b if b == "coda" else None
        if f:
            dentro[f].append(g); fiato[f] in list(G) or G.append(fiato[f])
        else:
            G.append(g)
    slo_o.insert(0, G)

    # --- la strada: giu' (scena 1 da GIU0) e su (scena 4 fino a SU1), un fotogramma ogni sessantesimo. I primi due sono «in piedi»: si vede la figura di oggi
    nG, nS = int(round((GIU1 - GIU0) * 60)), int(round(SU1 * 60)); X0, X1, X2 = 2, 2 + nG, 2 + nG + nS; tot = X2 + 2; cx = lambda f: 2 * f / tot - 1
    pose = [(S.scena1, GIU0 + i * F, S.S1(GIU0 + i * F)) for i in range(nG)] + [(S.scena4, i * F, S.S4(i * F)) for i in range(nS + 1)]; fot = [leggi(s, t) for s, t, _ in pose]; fot = [fot[0]] * 2 + fot + [fot[-1]] * 2; n0 = len(fot); assert n0 == tot + 1, (n0, tot)
    strada = R.nuova("strada", tot)
    ONDE = np.array([1.] * 3 + [max(0., 1 - i / 40) for i in range(1, nG)] + [0.] * (n0 - 3 - (nG - 1))); ONDE[-60:] = np.linspace(0, 1, 60)       # l'ombra in piedi e' quella di oggi (456, 1254), a terra quella del video (480, 1282)
    for n, oid in nid.items():
        c_ = np.array([i for i, f in enumerate(fot) if n in f])
        if not len(c_):
            continue
        v = np.array([fot[c_[int(np.argmin(np.abs(c_ - i)))]][n] for i in range(n0)], float); v[:, 2] = np.unwrap(v[:, 2]); v[:, 5] = [fot[i][n][5] if n in fot[i] else 0. for i in range(n0)]
        if n == "ombra_0":
            v[:, 0] -= 24 * ONDE; v[:, 1] -= 28 * ONDE
        for col, prop, tol in ((0, 13, .2), (1, 14, .2), (2, 15, .0008), (3, 16, .0008), (4, 17, .0008), (5, 18, .012)):
            if prop == 18 and set(np.unique(v[:, 5])) <= {0., 1.}:
                k = [0] + [i for i in range(1, n0) if v[i, 5] != v[i - 1, 5]]; R.chiave(strada, oid, 18, k, v[k, 5], False)
            else:
                R.curva(strada, oid, prop, v[:, col], tol)
    def teste(fila):
        o = []
        for s, t, _ in fila:
            reg = __import__("prova_rive_sdraiata").Registra(); s(reg, t); A = next(x[1] for x in reg.l if x[0] == "testa"); B = next((x[1] for x in reg.l if x[0] == "testa_bordo"), None); q = A @ (*PERNO_T, 1); o.append((q[0], q[1], np.arctan2(A[1, 0], A[0, 0]), np.hypot(A[0, 0], A[1, 0]), float(B is not None)))
        return np.array(o)
    v = teste(pose); v = np.vstack([v[:1]] * 2 + [v] + [v[-1:]] * 2); v[:, 2] = np.unwrap(v[:, 2])
    for col, prop, tol in ((0, 13, .15), (1, 14, .15), (2, 15, .0004), (3, 16, .0004), (3, 17, .0004)):
        R.curva(strada, T.get("id"), prop, v[:, col], tol)
    e = 1 + 11 * (1 / v[:, 3] - 1) / 340; k = [0] + [i for i in range(1, n0) if v[i, 4] != v[i - 1, 4]]; R.chiave(strada, bordo.get("id"), 18, k, v[k, 4], False)
    for p in (16, 17):
        R.curva(strada, bordo.get("id"), p, e, .0004)
    R.chiave(strada, G.get("id"), 18, [0, 1, X2 + 2], [0., 1., 1.], False); R.chiave(strada, oggi.get("id"), 18, [0, 1, X2 + 2], [1., 0., 0.], False)
    joy = E("Joystick", name="cursore", id=R.id(), xId=strada.get("id"), x="-1", y="0", posX="0", posY="0"); tav.insert(list(tav).index(R.nodo("slo_pos")) + 1, joy)

    # --- le animazioni degli stati
    zete = [R.nodo("zeta_%d" % i).get("id") for i in range(3)]; kz = float(R.nodo("slo_pos").get("scaleX")); zg = E("Node", x="0", y="0", name="sd_zeta", id=R.id()); tav.insert(list(tav).index(R.nodo("zeta_0")), zg); zs = []
    for i in range(2):                                    # le «z» di quando e' a terra: col cappuccio nascono piu' in alto e a destra, senno' stanno sopra l'orecchio
        g = ET.SubElement(zg, "Node", x="0", y="0", name="sd_zeta_%d" % i, id=R.id(), opacity="0"); ET.SubElement(g, "Image", x="0", y="0", assetId=R.nodo("zeta_i0", "Image").get("assetId"), name="sd_zeta_i%d" % i, id=R.id(), scaleX="0.5", scaleY="0.5"); zs.append(g.get("id"))
    for a in ("niente", "mascherina", "cappuccio"):
        for prop, v in ((13, 75.), (14, -105.)):
            R.chiave(R.anim["accessorio_" + a], zg.get("id"), prop, [0], [v * kz * (a == "cappuccio")])
    occhi = {s: {n: R.nodo("sd_%s_%s" % (n, s), dove=R.nodo("sd_vista_" + s, "Solo", T)).get("id") for n in ("occhio", "chiuso", "felice")} for s in "sd"}; Os = {s: R.nodo("sd_vista_" + s, "Solo", T) for s in "sd"}
    Ob = R.nodo("sd_bocca", "Solo", T); bocche = {n: R.nodo("sd_" + n, dove=Ob).get("id") for n in ("bocca_chiusa", "bocca_parla", "bocca_aperta", "bocca_felice")}; bocche["guscio_sbadiglio"] = sb.get("id"); mol_t = {n: R.nodo("sd_" + n, dove=T).get("id") for n in ("piume", "orecchio")}
    def facce(scena, da, n):
        """Occhi e bocca di una scena, fotogramma per fotogramma: solo i cambi."""
        o = dict(s=[], d=[], bocca=[]); P_ = __import__("prova_rive_sdraiata").Registra
        for i in range(n + 1):
            reg = P_(); scena(reg, da + i * F); nm = [x[0] for x in reg.l]
            for c, val in [(s, next(x for x in nm if x in ("occhio_" + s, "chiuso_" + s, "felice_" + s))[:-2]) for s in "sd"] + [("bocca", next(x for x in nm if x in bocche))]:
                if not o[c] or o[c][-1][1] != val:
                    o[c].append((i, val))
        return o
    def a_terra(nome, n, x, f=None, fia=None, ciclo=False, zeta=(), piume=None, orecchio=None, da=0.):
        """Uno stato a terra. x: il cursore, in fotogrammi di strada; fia: s -> (guscio, testa) in spostamenti; zeta: quando nasce ogni «z»; da: il secondo da cui parte."""
        la = R.nuova(nome, n, ciclo); x = np.broadcast_to(np.asarray(x, float), (n + 1,)); R.chiave(la, joy.get("id"), 299, [0, n] if np.ptp(x) else [0], [cx(x[0]), cx(x[-1])] if np.ptp(x) else [cx(x[0])]); f = f or dict(s=[(0, "chiuso")], d=[(0, "chiuso")], bocca=[(0, "bocca_chiusa")])
        for s in "sd":                                    # senza «s» e «d» gli occhi restano com'erano nello stato di prima
            s in f and R.scelta(la, Os[s], *[(i, occhi[s][k]) for i, k in f[s]])
        R.scelta(la, Ob, *[(i, bocche[k]) for i, k in f["bocca"]]); v = np.array([fia(i * F + da) if fia else ((0, 0, 0, 1, 1), (0, 0, 0), 0) for i in range(n + 1)], dtype=object)
        g = np.array([list(q) for q in v[:, 0]], float); h = np.array([list(q) for q in v[:, 1]], float); c = np.array(v[:, 2], float)
        for nm in ("guscio", "fronte"):
            for col, prop, tol, b in ((0, 13, .1, gc[0]), (1, 14, .1, gc[1]), (2, 15, .0003, 0), (3, 16, .0003, 0), (4, 17, .0003, 0)):
                R.curva(la, fiato[nm].get("id"), prop, g[:, col] + b, tol)
        for col, prop, tol, b in ((0, 13, .1, pt[0]), (1, 14, .1, pt[1]), (2, 15, .0003, 0)):
            R.curva(la, fiato["testa"].get("id"), prop, h[:, col] + b, tol)
        R.curva(la, fiato["coda"].get("id"), 15, c, .0003); R.curva(la, mol_t["piume"], 15, np.zeros(1) if piume is None else piume, .0008); R.curva(la, mol_t["orecchio"], 15, np.zeros(1) if orecchio is None else orecchio, .0008)
        [R.chiave(la, z, 18, [0], [0.]) for z in zete]
        for i, z in enumerate(zs):
            if i >= len(zeta):
                R.chiave(la, z, 18, [0], [0.]); continue
            q = np.array([_zeta(j * F + da, zeta[i], ciclo or da > 0) for j in range(n + 1)])
            for col, prop, tol in ((0, 13, .06), (1, 14, .06), (2, 15, .002), (3, 16, .002), (3, 17, .002), (4, 18, .008)):
                w = q[:, col] * (kz / .5 if col == 3 else 1); w = 280 + (w - 480) * kz if col == 0 else 512 + (w - 1280) * kz if col == 1 else w; R.curva(la, z, prop, w, tol)
        return la
    def _zeta(s, nasce, ciclo):
        """Una «z» a quel secondo: posto in px di Slo, giro, scala, quanto si vede. Gli stessi conti di scene_sdraiata.zeta. Dove il ciclo ricomincia la chiave salta mentre non si vede."""
        vita = 2.8; e = s - nasce
        if ciclo and e < 0 and e + S.RESPIRO < vita:
            e += S.RESPIRO
        u = min(max(e / vita, 0.), 1.); op = V.lim(u / .10) * (1 - V.morb(V.tra(u, .70, 1))) if 0 <= e < vita else 0.
        return S.ZX + 190 * u + 24 * np.sin(2 * np.pi * (u * 1.25 + .1)), S.ZY - 520 * u ** .92, np.radians(7 * np.sin(2 * np.pi * u)), V.mix(.62, 1.35, V.via(u * .9)), op
    base_g = attorno(0, 0) @ np.eye(3); i15 = len(D.DISEGNI) - 1
    def respiro(forza):
        def f(s):
            p = S.respira(min(s, S.RESPIRO - 1e-6) if s < S.RESPIRO else 0., forza); d = DO; m = np.eye(3); m[:2] = Q.posa(D.DISEGNI[i15], p["piega"]); z = np.eye(3); z[:2] = Q.posa(D.DISEGNI[i15], d["piega"]); k = m @ np.linalg.inv(z); t, _, s_ = Q._polare(k[:2]); return (p["gc"][0] - gc[0] + k[0, 2], p["gc"][1] - gc[1] + k[1, 2], t, s_[0, 0], s_[1, 1]), (p["testa"][0] - d["testa"][0], p["testa"][1] - d["testa"][1], np.radians(p["testa"][2] - d["testa"][2])), np.radians(p["coda"][2] - d["coda"][2])
        return f
    n1, nr, n3 = int(round(GIU0 * 60)), int(round(S.RESPIRO * 60)), int(round(S.DURA3 * 60)); tutta = [S.S1(i * F) for i in range(n1 + nG + 1)]; mo = lambda q, a: molla([p["testa"] for p in q], *a)
    m1 = {n: mo(tutta, a) for n, a in (("piume", PIUME), ("orecchio", ORECCHIO))}; mattina = [S.S4(i * F) for i in range(int(round(S.DURA4 * 60)) + 1)]; m4 = {n: mo(mattina, a) for n, a in (("piume", PIUME), ("orecchio", ORECCHIO))}; br = {n: brezza(nr, g) for n, g in (("piume", 1.1), ("orecchio", .5))}
    sosp = dict(s=[(0, "chiuso")], d=[(0, "chiuso")], bocca=[(0, "bocca_chiusa"), (88, "bocca_parla"), (123, "bocca_chiusa")])
    A = {}
    A["si_sdraia"] = a_terra("si_sdraia", nG, np.linspace(X0, X1, nG + 1), facce(S.scena1, GIU0, nG), **{n: v[n1:] for n, v in m1.items()})
    A["sospiro"] = a_terra("sospiro", nr, X1, sosp, respiro(1.9), zeta=(.5, 2.2), **br); A["respiro"] = a_terra("respiro", nr, X1, None, respiro(1.), zeta=(.5, 2.2), **br); A["dorme_giu"] = a_terra("dorme_giu", nr, X1, None, respiro(1.), True, (.5, 2.2), **br)
    GIA = 2.2; A["dorme_gia"] = a_terra("dorme_gia", nr - int(round(GIA * 60)), X1, None, respiro(1.), zeta=(.5, 2.2), da=GIA, **{n: v[int(round(GIA * 60)):] for n, v in br.items()})       # dorme gia': la coda di un respiro, con due «z» in aria come nella posa ferma guscio_*
    def tocco(s):
        reg = __import__("prova_rive_sdraiata").Registra(); S.scena3(reg, s); M_ = next(x[1] for x in reg.l if x[0] == "testa"); reg0 = __import__("prova_rive_sdraiata").Registra(); S.posa(reg0, DO, "chiuso", "bocca_chiusa"); M0 = next(x[1] for x in reg0.l if x[0] == "testa"); k = M_ @ np.linalg.inv(M0); q = k @ (*pt, 1); return (0, 0, 0, 1, 1), (q[0] - pt[0], q[1] - pt[1], np.arctan2(k[1, 0], k[0, 0])), 0.
    f3 = facce(S.scena3, 0, n3); t3 = [(*tocco(i * F)[1][:2], np.degrees(tocco(i * F)[1][2])) for i in range(n3 + 1)]; A["un_occhio"] = a_terra("un_occhio", n3, X1, f3, tocco, piume=molla(t3, *PIUME), orecchio=molla(t3, *ORECCHIO))
    A["si_alza"] = a_terra("si_alza", nS, np.linspace(X1, X2, nS + 1), facce(S.scena4, 0, nS), **{n: v[:nS + 1] for n, v in m4.items()})
    svegli = dict(s=[(0, "chiuso"), (26, "occhio")], d=[(0, "chiuso"), (26, "occhio")], bocca=[(0, "bocca_chiusa")]); A["torna_su"] = a_terra("torna_su", 60, X0, svegli); A["finisce_su"] = a_terra("finisce_su", 60, X2, dict(bocca=[(0, "bocca_chiusa")]))
    N = {n: R.nodo(n) for n in ("busto", "testa", "braccio_v", "braccio_l", "coda", "gamba_v", "gamba_l", "occhio_s", "occhio_d", "piume", "orecchio")}; osso = {i: next(e for e in tav.iter() if e.tag in ("Bone", "RootBone") and e.get("name") == "sciarpa_%d" % i).get("id") for i in range(1, 7)}
    vista = {s: next(e for e in tav.iter("Solo") if e.get("name") == "vista_" + s) for s in "sd"}; viso = {s: {n: next(e for e in vista[s] if e.get("name") == "%s_%s" % (n, s)).get("id") for n in ("occhio", "felice")} for s in "sd"}; [viso[s].update(chiuso=grossi[s]) for s in "sd"]; bo = {n: R.nodo(n, dove=bocca).get("id") for n in ("bocca_chiusa", "bocca_parla", "bocca_felice", "bocca_aperta")}; bo["guscio_sbadiglio"] = sbo.get("id")
    def in_piedi(nome, p, f, dritta, piume=(0.,), orecchio=(0.,)):
        """Uno stato con la figura di oggi. p: le pose, una per fotogramma; dritta: quanto e' dritto il lembo della sciarpa (1 come il pezzo rigido della strada, 0 la curva di oggi)."""
        la = R.nuova(nome, max(len(p) - 1, 1)); o = [ossa(q) for q in p]; R.chiave(la, joy.get("id"), 299, [0], [-1.])
        for n in ("busto", "testa", "braccio_v", "braccio_l", "coda"):
            v = np.array([q[n] for q in o], float); bx, by = float(N[n].get("x")), float(N[n].get("y")); R.curva(la, N[n].get("id"), 13, bx + v[:, 0], .15); R.curva(la, N[n].get("id"), 14, by + v[:, 1], .15); R.curva(la, N[n].get("id"), 15, np.radians(v[:, 2]), .0005)
        for n in ("gamba_v", "gamba_l", "occhio_s", "occhio_d"):
            R.chiave(la, N[n].get("id"), 13, [0], [float(N[n].get("x"))]); R.chiave(la, N[n].get("id"), 14, [0], [float(N[n].get("y"))])
        for q in (N["gamba_v"], N["gamba_l"], figura):
            R.chiave(la, q.get("id"), 15, [0], [0.])
        for q, x, y in ((figura, 480, 1280), (ombra, 456, None)):
            R.chiave(la, q.get("id"), 13, [0], [x]); y is None or R.chiave(la, q.get("id"), 14, [0], [y])
        for q in (figura, busto, ombra):
            R.chiave(la, q.get("id"), 16, [0], [1.]); R.chiave(la, q.get("id"), 17, [0], [1.])
        R.chiave(la, ombra.get("id"), 18, [0], [1.]); w = 1 - np.broadcast_to(np.asarray(dritta, float), (len(p),)); c = np.radians([q["capo"] for q in o]); indietro = lambda k: np.concatenate([np.full(k, c[0]), c])[:len(c)]      # il lembo: ogni osso arriva due fotogrammi dopo quello sopra
        for i in range(1, 7):
            segue = indietro(2 * (i - 1)) - indietro(2 * (i - 2)) if i > 1 else 0.; R.curva(la, osso[i], 15, (np.pi / 2 + c + w * (RIPOSO_SCIARPA[0] - np.pi / 2 - np.radians(13))) if i == 1 else w * (RIPOSO_SCIARPA[i - 1] + segue), .0008)
        for s in "sd":
            R.scelta(la, vista[s], *[(i, viso[s][k]) for i, k in f[s]])
        R.scelta(la, bocca, *[(i, bo[k]) for i, k in f["bocca"]])
        R.curva(la, N["piume"].get("id"), 15, piume, .0008); R.curva(la, N["orecchio"].get("id"), 15, orecchio, .0008); [R.chiave(la, z, 18, [0], [0.]) for z in zete + zs]; return la
    apri = dict(s=[(0, "occhio")], d=[(0, "occhio")], bocca=[(0, "bocca_chiusa")]); nh = int(round((S.DURA4 - SU1) * 60)); q = np.arange(n1 + 1) * F
    A["sbadiglia"] = in_piedi("sbadiglia", tutta[:n1 + 1], facce(S.scena1, 0, n1), [V.morb(V.tra(s, 2.4, GIU0)) for s in q], **{n: v[:n1 + 1] for n, v in m1.items()})
    A["in_piedi"] = in_piedi("in_piedi", mattina[nS:] + [S.RIPOSO] * 3, facce(S.scena4, SU1, nh), [1 - V.morb(i / nh) for i in range(nh + 1)] + [0.] * 3, **{n: v[nS:] for n, v in m4.items()})     # tre fotogrammi di riposo in piu': l'ultimo non si applica prima del cambio, e braccia e coda resterebbero spostate di un niente
    A["riposo"] = in_piedi("riposo", [S.RIPOSO] * 16, apri, 0.); A["su_sera"] = in_piedi("su_sera", [tutta[n1]] * 2, apri, 1.); A["su_mattina"] = in_piedi("su_mattina", [mattina[nS]] * 2, apri, 1.)

    # --- ingresso e stati
    vm = r.find("ViewModel"); ist = vm.find("ViewModelInstance"); vp = {e.get("name"): e.get("id") for e in vm if e.tag.startswith("ViewModelProperty")}; p = R.id(); vm.insert(list(vm).index(ist), E("ViewModelPropertyNumber", name="guscio", id=p)); ET.SubElement(ist, "ViewModelInstanceNumber", viewModelPropertyId=p, propertyValue="0")
    corpo = next(l for l in tav.find("StateMachine") if l.get("name") == "corpo"); nomi = {a.get("id"): a.get("name") for a in tav.findall("LinearAnimation")}; stato = {nomi[s.get("animationId")]: s for s in corpo.findall("AnimationState")}; assert set(stato) == set(OGGI), stato.keys(); st = {k: R.id() for k in A}
    def passa(a, ms=0, v=None, grilletto=None, dopo=None, intera=False):
        """dopo: 100 = a fine animazione (percento); un numero piu' grande = millesimi. intera: non si interrompe mentre sfuma, senno' si vedrebbe uno scattino."""
        t = E("StateTransition", stateToId=a, duration=str(ms))
        if dopo:
            t.set("enableExitTime", "true"); t.set("exitTime", str(dopo)); dopo == 100 and t.set("exitTimeIsPercetange", "true")
        if ms:
            t.set("interpolationType", "cubic"); intera or t.set("enableEarlyExit", "true"); ET.SubElement(t, "CubicEaseInterpolator", x1="0.42", y1="0", x2="0.58", y2="1")
        if v is not None:
            c = ET.SubElement(t, "TransitionViewModelCondition", opValue="equal"); b = ET.SubElement(ET.SubElement(c, "TransitionPropertyViewModelComparator"), "BindablePropertyNumber"); ET.SubElement(b, "DataBindContext", sourcePathIds="%s-%s" % (vm.get("id"), p), propertyKey="636"); ET.SubElement(c, "TransitionValueNumberComparator", value=str(v))
        if grilletto:
            c = ET.SubElement(t, "TransitionViewModelCondition"); b = ET.SubElement(ET.SubElement(c, "TransitionPropertyViewModelComparator"), "BindablePropertyTrigger"); ET.SubElement(b, "DataBindContext", sourcePathIds="%s-%s" % (vm.get("id"), vp[grilletto]), propertyKey="686"); ET.SubElement(c, "TransitionValueTriggerComparator")
        return t
    qualunque = corpo.find("AnyState"); gesti = list(qualunque)
    for g in gesti:
        qualunque.remove(g)
    for k in OGGI:                                        # prima i gesti, com'era da «qualunque stato»; poi il guscio; poi quello che c'era
        s = stato[k]; nuovi = [copy.deepcopy(g) for g in gesti if g.get("stateToId") != s.get("id")] + [passa(st["dorme_gia"], 0, 2)] + ([passa(st["sbadiglia"], 240, 1, intera=True)] if k in ("fermo", "dorme") else [])
        for i, t in enumerate(nuovi):
            s.insert(i, t)
    corpo.find("EntryState").insert(0, passa(st["dorme_gia"], 0, 2))
    poi = [t for t in stato["tocco"] if t.get("enableExitTime") == "true"]                    # da un gesto si torna a quello che dicono dorme, corre, cammina
    def ritorno(subito):
        o = []
        for t in poi:
            t = copy.deepcopy(t); subito and t.get("stateToId") == stato["fermo"].get("id") and t.set("duration", "0"); o.append(t)
        return o
    via = [passa(st["riposo"], 0, 4)]; giu = lambda: [passa(st["torna_su"], 900, 0), passa(st["riposo"], 0, 4), passa(st["si_alza"], 300, 3), passa(st["un_occhio"], 150, grilletto="tocco")]
    PASSI = dict(sbadiglia=[passa(st["riposo"], 240, 0), passa(st["riposo"], 240, 3), passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2), passa(st["si_sdraia"], 0, dopo=100)],
                 si_sdraia=[passa(st["torna_su"], 900, 0), passa(st["torna_su"], 900, 3), passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2), passa(st["sospiro"], 0, dopo=100)],
                 sospiro=giu() + [passa(st["dorme_giu"], 0, dopo=100)], respiro=giu() + [passa(st["dorme_giu"], 0, dopo=100)], dorme_gia=giu() + [passa(st["dorme_giu"], 0, dopo=100)], dorme_giu=giu(),
                 un_occhio=[passa(st["torna_su"], 900, 0), passa(st["riposo"], 0, 4), passa(st["respiro"], 0, dopo=100)],
                 si_alza=[passa(st["finisce_su"], 900, 0), passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2), passa(st["in_piedi"], 0, dopo=100)],
                 in_piedi=[passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2)] + ritorno(True), torna_su=[passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2), passa(st["su_sera"], 0, dopo=917)], finisce_su=[passa(st["riposo"], 0, 4), passa(st["dorme_gia"], 0, 2), passa(st["su_mattina"], 0, dopo=917)],
                 su_sera=[passa(st["riposo"], 250)], su_mattina=[passa(st["riposo"], 250)], riposo=[passa(st["dorme_gia"], 0, 2)] + ritorno(True))
    for i, k in enumerate(A):
        s = ET.SubElement(corpo, "AnimationState", x=str(i % 6 * 250), y=str(300 + i // 6 * 150), animationId=A[k].get("id"), id=st[k]); [s.append(t) for t in PASSI[k]]

    # --- la luce dei pezzi a terra: uno strato suo. Di solito si vede una luce sola (sotto un disegno che compare in dissolvenza non deve spuntare il giorno); mentre cambia quella di sotto resta piena
    im = {}
    for i in G.iter("Image"):
        n, l = i.get("name").rsplit("_", 1)
        if l in LUCI and not n.endswith("testa_bordo"):
            im.setdefault(i, l)
    lz = ET.SubElement(tav.find("StateMachine"), "StateMachineLayer", name="zeta_sdraiata", id=R.id()); ET.SubElement(lz, "AnyState", x="0", y="-200"); ET.SubElement(lz, "ExitState", x="800", y="-200"); ez = ET.SubElement(lz, "EntryState", x="-200", y="0"); az = {}; sz = {n: R.id() for n in ("si", "no")}
    for n, o in (("si", 1.), ("no", 0.)):                 # le «z» finiscono subito se la si sveglia di colpo: senno' una le resta addosso mentre si alza
        la = R.nuova("sd_zeta_" + n, 1); R.chiave(la, zg.get("id"), 18, [0], [o]); az[n] = ET.SubElement(lz, "AnimationState", x="0", y="0" if o else "200", animationId=la.get("id"), id=sz[n])
    ez.append(passa(sz["no"])); [az["no"].append(passa(sz["si"], 0, v)) for v in (1, 2, 3)]; az["si"].append(passa(sz["no"], 150, 0)); az["si"].append(passa(sz["no"], 0, 4))
    liv = ET.SubElement(tav.find("StateMachine"), "StateMachineLayer", name="luce_sdraiata", id=R.id()); ET.SubElement(liv, "AnyState", x="0", y="-200"); ET.SubElement(liv, "ExitState", x="800", y="-200"); en = ET.SubElement(liv, "EntryState", x="-200", y="0"); L3 = ("giorno", "sera", "notte"); sl = {l: R.id() for l in L3}
    def se(a, l):
        t = passa(a, 0, L3.index(l)); t.find(".//DataBindContext").set("sourcePathIds", "%s-%s" % (vm.get("id"), vp["luce"])); return t
    en.append(se(sl["sera"], "sera")); en.append(se(sl["notte"], "notte")); en.append(passa(sl["giorno"])); morbida = R.id(); tav.insert(list(tav).index(tav.find("StateMachine")), E("CubicEaseInterpolator", x1="0.333333", y1="0", x2="0.666667", y2="1", id=morbida))
    def sfuma(la, oid, a, b):
        """Da a a b in 36 fotogrammi, morbida (la stessa curva di V.morb): due chiavi sole."""
        kp = R._prop(la, oid, 18); R.tot += 2; ET.SubElement(kp, "KeyFrameDouble", value=num(a), frame="0", interpolationType="cubic", interpolatorId=morbida); ET.SubElement(kp, "KeyFrameDouble", value=num(b), frame="36", interpolationType="linear")
    for j, l in enumerate(L3):
        la = R.nuova("sdraiata_" + l, 1); [R.chiave(la, i.get("id"), 18, [0], [float(k == l)]) for i, k in im.items()]; s = ET.SubElement(liv, "AnimationState", x="0", y=str(j * 200), animationId=la.get("id"), id=sl[l])
        for h, l2 in enumerate(x for x in L3 if x != l):
            lb = R.nuova("sdraiata_%s_%s" % (l, l2), 36); davanti = LUCI.index(l2) < LUCI.index(l); sp = R.id(); s.append(se(sp, l2))
            for i in im:                                  # tutti i pezzi, anche quelli di passaggio: la notte comincia alle 20:30 e il giorno alle 6:30, proprio mentre si sdraia o si alza
                if im[i] == l2:
                    sfuma(lb, i.get("id"), 0., 1.) if davanti else R.chiave(lb, i.get("id"), 18, [0], [1.])
                if im[i] == l:
                    R.chiave(lb, i.get("id"), 18, [0], [1.]) if davanti else sfuma(lb, i.get("id"), 1., 0.)
            z = ET.SubElement(liv, "AnimationState", x=str(300 + h * 300), y=str(j * 200), animationId=lb.get("id"), id=sp); z.append(passa(sl[l2], 0, dopo=100))
    if fondo:                                             # bianco o nero, solo per ricavare la trasparenza delle pose ferme: mai nell'app
        sh = E("Shape", x="0", y="0", name="fondo"); ET.SubElement(sh, "Rectangle", width=tav.get("width"), height=tav.get("height"), originX="0", originY="0", name="r"); ET.SubElement(ET.SubElement(sh, "Fill", name="f"), "SolidColor", colorValue="FF" + fondo, name="c"); tav.insert(list(tav).index(tav.find("StateMachine")), sh)
    R.scrivi(); info = dict(strada=tot, X0=X0, X1=X1, X2=X2, chiavi=R.tot, sbadiglia=n1, si_sdraia=nG, respiro=nr, un_occhio=n3, si_alza=nS, in_piedi=nh); print(info); return info


if __name__ == "__main__":
    monta(*sys.argv[1:4])
