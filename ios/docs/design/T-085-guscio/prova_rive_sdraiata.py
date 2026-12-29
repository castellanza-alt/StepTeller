"""T-085, la prova in Rive del terzo giro: le scene 1, 2 e 4 dentro la figura di oggi, con gli stessi pezzi e gli stessi numeri del video. Solo in locale.
Tutto sta in un gruppo nuovo, «sdraiata», accanto alla figura di oggi, che non si tocca: l'ingresso «guscio» vale 0 (oggi), 1 (si sdraia, poi dorme respirando), 2 (si alza, poi torna a oggi).
python prova_rive_sdraiata.py <cartella Rive di oggi> <cartella nuova>     poi: rive <nuova> --verify ; rive <nuova> --once"""
import json, os, shutil, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import xml.etree.ElementTree as ET
import numpy as np
import pose as P, quanti_disegni as Q, sdraiata as D, scene_sdraiata as S
from prova_rive import n as num

ORDINE = ["ombra_0", "ombra_1", "ombra_2", "gamba_l", "coda", "braccio_l@a", "corpo", "gamba_v@giu"] + ["guscio_%02d" % i for i in range(len(D.DISEGNI))] + ["braccio_l", "busto", "gamba_v"] + ["fronte_%02d" % i for i in range(len(D.DISEGNI))] + ["sciarpa_capo", "braccio_v", "sciarpa_fascia", "sciarpa_terra", "testa_bordo", "testa"] + [a + b for b in ("_s", "_d") for a in ("occhio", "chiuso", "felice", "ciglia")] + ["bocca_chiusa", "bocca_parla", "bocca_aperta", "bocca_felice", "guscio_sbadiglio", "gamba_v@su"]


class Registra(P.Tela):
    """Una tela che non disegna: segna che cosa si mette, dove, e quanto si vede."""
    def __init__(self):
        super().__init__(.02, 0, 0, 100, 100, "giorno", "/Volumes/SSD/Temp/NEAT/t085/pezzi", 1); self.l = []

    def metti(self, nome, A=np.eye(3), op=1., cx=None, cy=None, scala=None, clip=None):
        p = P.P0.get(nome) or {}; cx, cy = cx if cx is not None else p["cx"], cy if cy is not None else p["cy"]; self.l.append((nome, A, op, cx, cy))

    def ombra(self, cx, cy, rx, ry, op=.5):
        self.l.append(("ombra_%d" % sum(x[0].startswith("ombra") for x in self.l), (cx, cy, rx, ry), op, 0, 0))


def leggi(scena, s):
    """I nodi a quel secondo: nome -> (x, y, giro, scala x, scala y, quanto si vede)."""
    t = Registra(); scena(t, s); nomi = [x[0] for x in t.l]; o = {}
    for i, (n, A, op, cx, cy) in enumerate(t.l):
        if n.startswith("ombra"):
            x, y, rx, ry = A; o[n] = (x, y, 0., rx / 470, ry / 40, op / .62); continue
        if n == "zeta":
            continue
        q = A @ (cx, cy, 1); g, _, S_ = Q._polare(A[:2]); sx = sy = float(np.sqrt(abs(np.linalg.det(A[:2, :2]))))
        if n[:7] in ("guscio_", "fronte_") and n[7:].isdigit():
            b = Q.asse(D.DISEGNI[int(n[7:])]); E = np.array([[np.cos(b), -np.sin(b)], [np.sin(b), np.cos(b)]]); sx, sy = np.diag(E.T @ S_ @ E); g += b
        if n == "braccio_l" and "corpo" in nomi[i:]:
            n += "@a"
        if n == "gamba_v" and "testa" in nomi[:i]:
            n += "@su"
        elif n == "gamba_v" and any(x[:7] == "guscio_" and x[7:].isdigit() for x in nomi[i:]):
            n += "@giu"
        o[n] = (q[0], q[1], g, sx, sy, op)
    return o


def pochi(v, tol):
    """Solo i fotogrammi che servono: fra uno e l'altro la retta non sbaglia piu' di tol."""
    k = [0]; i = 0
    while i < len(v) - 1:
        j = i + 1
        while j + 1 < len(v):
            r = v[i] + (v[j + 1] - v[i]) * np.arange(1, j + 1 - i) / (j + 1 - i)
            if np.abs(r - v[i + 1:j + 1]).max() > tol:
                break
            j += 1
        k.append(j); i = j
    return k


def monta(base, dest):
    os.makedirs(dest, exist_ok=True); J = json.load(open(D.FUORI + "pezzi.json"))
    for f in os.listdir(base):
        if f.endswith((".webp", ".yaml")):
            shutil.copy(os.path.join(base, f), dest)
    al = ET.parse(os.path.join(base, "scene.rml")); r = al.getroot(); tav = r.find("Artboard")
    for e in r.iter():
        e.text = e.tail = None
    c = [max(int(e.get("id").split(":")[1]) for e in r.iter() if e.get("id"))]
    def nuovo():
        c[0] += 1; return "0:%d" % c[0]
    E = ET.Element; nodo = lambda nm, tag="Node": next(e for e in tav.iter(tag) if e.get("name") == nm); anim = {a.get("name"): a for a in tav.findall("LinearAnimation")}; beni = {a.get("name"): a.get("id") for a in r.findall("ImageAsset")}; scala = {i.get("assetId"): float(i.get("scaleX", 1)) for i in tav.iter("Image")}
    def chiave(la, oid, prop, fr, vv, lin=True):
        ko = next((x for x in la.findall("KeyedObject") if x.get("objectId") == oid), None); ko = ET.SubElement(la, "KeyedObject", objectId=oid) if ko is None else ko; kp = ET.SubElement(ko, "KeyedProperty", propertyKey=str(prop))
        for f, v in zip(fr, vv):
            k = ET.SubElement(kp, "KeyFrameDouble", value=num(v), frame=str(f))
            if lin:
                k.set("interpolationType", "linear")
    # --- i pezzi
    G = E("Node", x="0", y="0", name="sdraiata", id=nuovo(), opacity="0"); nid = {}
    for n in reversed(ORDINE):
        b = n.split("@")[0]; g = E("Node", x="0", y="0", name="sd_" + n.replace("@", "_"), id=nuovo(), opacity="0")
        if n.startswith("ombra"):
            ET.SubElement(g, "Image", x="0", y="0", assetId=beni["slo_ombra"], name=n + "_i", id=nuovo(), scaleX="4", scaleY="4"); G.append(g); nid[n] = g.get("id"); continue
        if b in J or "slo_" + b in beni:
            for luce in D.LUCI:
                f = b + D.suf(luce); unico = b in J and b + "_notte" not in J                      # nera: la stessa in tutte le luci
                if unico and luce != "giorno":
                    continue
                if b in J:
                    if f not in beni:
                        shutil.copy(D.FUORI + f + ".webp", dest); beni[f] = nuovo(); r.append(E("ImageAsset", file=f + ".webp", name=f, id=beni[f])); scala[beni[f]] = J[f]["scala"]
                    a = beni[f]
                else:
                    a = beni["slo_" + f]
                i = ET.SubElement(g, "Image", x="0", y="0", assetId=a, name=f + "_" + luce, id=nuovo(), scaleX=num(scala[a]), scaleY=num(scala[a]), opacity="1" if luce == "giorno" else "0")
                if b[:7] in ("guscio_", "fronte_") and b[7:].isdigit():
                    i.set("rotation", num(-Q.asse(D.DISEGNI[int(b[7:])])))
                for l in () if unico else D.LUCI:
                    chiave(anim["luce_" + l], i.get("id"), 18, [0], [float(l == luce)])
            G.append(g); nid[n] = g.get("id")
    nodo("slo_o").insert(0, G); tot = 0
    # --- le animazioni, dalle stesse funzioni del video
    def fila(nome, scena, dura, ciclo=False):
        nonlocal tot
        la = E("LinearAnimation", duration=str(dura), name=nome, id=nuovo());
        if ciclo:
            la.set("loopValue", "loop")
        fot = [leggi(scena, i / 60) for i in range(dura + 1)]
        for n in nid:
            c_ = [i for i, f in enumerate(fot) if n in f]
            if not c_:
                chiave(la, nid[n], 18, [0], [0.], False); continue
            v = np.array([fot[c_[int(np.argmin(np.abs(np.array(c_) - i)))]][n] for i in range(dura + 1)], float); v[:, 2] = np.unwrap(v[:, 2]); v[:, 5] = [fot[i][n][5] if n in fot[i] else 0. for i in range(dura + 1)]
            for col, prop, tol in ((0, 13, .2), (1, 14, .2), (2, 15, .0008), (3, 16, .0008), (4, 17, .0008), (5, 18, .012)):
                secco = prop == 18 and set(np.unique(v[:, 5])) <= {0., 1.}; k = [0] + [i for i in range(1, dura + 1) if v[i, 5] != v[i - 1, 5]] if secco else pochi(v[:, col], tol)
                if prop != 18 and np.ptp(v[:, col]) < tol:
                    k = [0]
                chiave(la, nid[n], prop, k, v[k, col], not secco); tot += len(k)
        chiave(la, G.get("id"), 18, [0], [1.]); chiave(la, nodo("figura").get("id"), 18, [0], [0.]); chiave(la, nodo("ombra").get("id"), 18, [0], [0.]); tav.append(la); return la
    A1 = fila("sdraia", S.scena1, int(round(S.DURA1 * 60))); A2 = fila("sdraiata_dorme", lambda t, s: S.scena2(t, s + S.RESPIRO), int(round(S.RESPIRO * 60)), True); A4 = fila("si_alza", S.scena4, int(round(S.DURA4 * 60)))
    no = E("LinearAnimation", duration="1", name="sdraiata_no", id=nuovo()); chiave(no, G.get("id"), 18, [0], [0.]); chiave(no, nodo("figura").get("id"), 18, [0], [1.]); chiave(no, nodo("ombra").get("id"), 18, [0], [1.]); tav.append(no)
    # --- l'ingresso e lo strato
    vm = r.find("ViewModel"); ist = vm.find("ViewModelInstance"); p = nuovo(); vm.insert(list(vm).index(ist), E("ViewModelPropertyNumber", name="guscio", id=p)); ET.SubElement(ist, "ViewModelInstanceNumber", viewModelPropertyId=p, propertyValue="0")
    sm = tav.find("StateMachine"); lv = ET.SubElement(sm, "StateMachineLayer", name="sdraiata", id=nuovo()); ET.SubElement(lv, "AnyState", x="0", y="-200"); ET.SubElement(lv, "ExitState", x="800", y="-200"); en = ET.SubElement(lv, "EntryState", x="-200", y="0"); st = [nuovo() for _ in range(4)]
    def passa(i, v=None, fine=None):
        t = E("StateTransition", stateToId=st[i], duration="0")
        if fine is not None:
            t.set("enableExitTime", "true"); t.set("exitTimeIsPercetange", "true"); t.set("exitTime", str(fine))
        if v is not None:
            q_ = ET.SubElement(t, "TransitionViewModelCondition", opValue="equal"); b = ET.SubElement(ET.SubElement(q_, "TransitionPropertyViewModelComparator"), "BindablePropertyNumber"); ET.SubElement(b, "DataBindContext", sourcePathIds="%s-%s" % (vm.get("id"), p), propertyKey="636"); ET.SubElement(q_, "TransitionValueNumberComparator", value=str(v))
        return t
    en.append(passa(0))
    for i, (la, vai) in enumerate(((no, [passa(1, 1)]), (A1, [passa(2, None, 100)]), (A2, [passa(3, 2)]), (A4, [passa(0, None, 100)]))):
        s = ET.SubElement(lv, "AnimationState", x=str(i * 200), y="0", animationId=la.get("id"), id=st[i]); [s.append(x) for x in vai]
    ET.indent(al, "    "); al.write(os.path.join(dest, "scene.rml"), encoding="unicode"); print("fotogrammi chiave", tot, "nodi", len(nid)); return tot


if __name__ == "__main__":
    monta(*sys.argv[1:3])
