"""Gli accessori di Slo dentro i file Rive (T-077): si parte dalla scena da cui escono i file di oggi e si aggiunge solo il nuovo.
Un ingresso numerico «accessorio» (0 niente, 1 mascherina, 2 cappuccio) e uno strato suo nella macchina, come quello della luce: accende un gruppo
e spegne gli altri in qualunque stato. I gruppi stanno nel nodo «testa», davanti al disegno della testa e dietro a occhi, ciglia e bocca.

metti(base, dest, gruppi, fondo): base = cartella Rive di oggi; gruppi = [(nome, [Pezzo...])], il primo e' l'1; fondo RRGGBB solo per le prove.
Poi: rive <dest> --verify ; rive <dest> --once"""
import os, shutil
import xml.etree.ElementTree as ET
import numpy as np

TESTA = (490.0, 680.0)                                   # il perno della testa, px di Slo
LUCI = {"slo": {"giorno": None, "sera": "luce_sera", "notte": "luce_notte"}, "slo-entrata": {"giorno": None, "notte": "notte_si"}}
SPENTE = {"slo": ("luce_giorno", "luce_sera", "luce_notte"), "slo-entrata": ("notte_no", "notte_si")}
E = ET.Element


class Pezzo:
    """Un'immagine per luce. (cx, cy) e perno in px di Slo; k = px di Slo per pixel dell'immagine. `gira`: funzione stato -> gradi per fotogramma."""
    def __init__(self, nome, luci, cx, cy, k, dietro=False, perno=None, gira=None):
        self.nome, self.luci, self.cx, self.cy, self.k, self.dietro, self.perno, self.gira = nome, luci, cx, cy, k, dietro, perno or (cx, cy), gira


def n(v):
    s = ("%.6f" % v).rstrip("0").rstrip("."); return "0" if s in ("-0", "") else s


def metti(base, dest, gruppi, fondo=None, q=90):
    os.makedirs(dest, exist_ok=True)
    for f in os.listdir(base):
        if f.endswith((".webp", ".yaml")):
            shutil.copy(os.path.join(base, f), dest)
    al = ET.parse(os.path.join(base, "scene.rml")); r = al.getroot(); ma = {f: p for p in r.iter() for f in p}
    for e in r.iter():                                   # il rientro lo rifa' indent()
        e.text = e.tail = None
    cont = [max(int(e.get("id").split(":")[1]) for e in r.iter() if e.get("id"))]
    def nuovo():
        cont[0] += 1; return "0:%d" % cont[0]
    def nome(tag, nm):
        return next(e for e in r.iter(tag) if e.get("name") == nm)
    file_ = open(os.path.join(base, "rive.yaml")).read().split("name: ")[1].split()[0]; tav = r.find("Artboard"); luci = LUCI[file_]
    testa = nome("Node", "testa"); disegni = [f for f in testa if f.tag == "Image" and f.get("name").startswith("testa_")]
    anim = {a.get("name"): a for a in tav.findall("LinearAnimation")}; peso, gruppo_id = 0, []
    def chiave(la, oid, prop, valori, toll=0.0):
        import anima
        v = np.asarray(valori, float); idx = anima.sfoltisci(v, toll) if len(v) > 1 else [0]
        ko = next((k for k in la.findall("KeyedObject") if k.get("objectId") == oid), None)
        if ko is None:
            ko = ET.SubElement(la, "KeyedObject", objectId=oid)
        kp = ET.SubElement(ko, "KeyedProperty", propertyKey=str(prop))
        for i in idx:
            ET.SubElement(kp, "KeyFrameDouble", value=n(v[i]), frame=str(int(i)), interpolationType="linear")
    for g, pezzi in gruppi:
        ids = []
        for dietro in (False, True):
            qui = [p for p in pezzi if p.dietro == dietro]
            if not qui:
                continue
            nodo = E("Node", x="0", y="0", name=g + ("_dietro" if dietro else ""), id=nuovo(), opacity="0"); ids.append(nodo.get("id"))
            for p in qui:                                # il primo figlio sta davanti
                pn = ET.SubElement(nodo, "Node", x=n(p.perno[0] - TESTA[0]), y=n(p.perno[1] - TESTA[1]), name=p.nome, id=nuovo())
                for l in reversed(list(luci)):
                    f = "acc_%s%s" % (p.nome, "" if l == "giorno" else "_" + l); p.luci[l].save(os.path.join(dest, f + ".webp"), "WEBP", quality=q, method=6, exact=True)
                    peso += os.path.getsize(os.path.join(dest, f + ".webp")); aid = nuovo(); r.append(E("ImageAsset", file=f + ".webp", name=f, id=aid))
                    im = ET.SubElement(pn, "Image", x=n(p.cx - p.perno[0]), y=n(p.cy - p.perno[1]), assetId=aid, name=p.nome + "_" + l, id=nuovo(), scaleX=n(p.k), scaleY=n(p.k), opacity="1" if l == "giorno" else "0")
                    if l != "giorno":
                        for a in SPENTE[file_]:
                            chiave(anim[a], im.get("id"), 18, [float(a == luci[l])])
                if p.gira:
                    for a, la in anim.items():
                        v = p.gira(a)
                        if v is not None:
                            chiave(la, pn.get("id"), 15, np.radians(v), np.radians(.06))
            pos = list(testa).index(disegni[-1]) + 1 if dietro else list(testa).index(disegni[0]); testa.insert(pos, nodo)
        gruppo_id.append((g, ids))
    # --- ingresso
    vm = r.find("ViewModel"); ist = vm.find("ViewModelInstance"); p = nuovo(); vm.insert(list(vm).index(ist), E("ViewModelPropertyNumber", name="accessorio", id=p)); ET.SubElement(ist, "ViewModelInstanceNumber", viewModelPropertyId=p, propertyValue="0")
    # --- una animazione di un fotogramma per scelta, poi lo strato
    primo = tav.find("LinearAnimation"); st = []
    for i, scelto in enumerate(["niente"] + [g for g, _ in gruppo_id]):
        la = E("LinearAnimation", duration="1", name="accessorio_" + scelto, id=nuovo()); tav.append(la); st.append((nuovo(), la.get("id")))
        for g, ids in gruppo_id:
            for oid in ids:
                chiave(la, oid, 18, [float(g == scelto)])
    def passa(a, v):
        t = E("StateTransition", stateToId=st[a][0], duration="0")
        if v is not None:
            c = ET.SubElement(t, "TransitionViewModelCondition", opValue="equal"); b = ET.SubElement(ET.SubElement(c, "TransitionPropertyViewModelComparator"), "BindablePropertyNumber")
            ET.SubElement(b, "DataBindContext", sourcePathIds="%s-%s" % (vm.get("id"), p), propertyKey="636"); ET.SubElement(c, "TransitionValueNumberComparator", value=str(v))
        return t
    lv = ET.SubElement(tav.find("StateMachine"), "StateMachineLayer", name="accessorio", id=nuovo())
    ET.SubElement(lv, "AnyState", x="0", y="-200"); ET.SubElement(lv, "ExitState", x="600", y="-200"); en = ET.SubElement(lv, "EntryState", x="-200", y="0")
    for i in range(1, len(st)):
        en.append(passa(i, i))
    en.append(passa(0, None))
    for i, (sid, aid) in enumerate(st):
        s = ET.SubElement(lv, "AnimationState", x=str(i * 200), y="0", animationId=aid, id=sid)
        for j in range(len(st)):
            if j != i:
                s.append(passa(j, j))
    if fondo:                                            # bianco o nero, per ricavare la trasparenza: mai nell'app
        sh = E("Shape", x="0", y="0", name="fondo"); ET.SubElement(sh, "Rectangle", width=tav.get("width"), height=tav.get("height"), originX="0", originY="0", name="r")
        ET.SubElement(ET.SubElement(sh, "Fill", name="f"), "SolidColor", colorValue="FF" + fondo, name="c"); tav.insert(list(tav).index(tav.find("StateMachine")), sh)
    ET.indent(al, "    "); al.write(os.path.join(dest, "scene.rml"), encoding="unicode"); return peso
