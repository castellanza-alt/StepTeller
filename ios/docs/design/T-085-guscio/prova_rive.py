"""Prova tecnica di T-085: la posa «addormentata» dentro la figura di oggi (slo.riv), per rispondere con un file vero e non a ragionamento.
Aggiunge soltanto: l'ingresso numerico «guscio» (0 = tutto com'e' oggi, 1 = nel guscio), uno strato suo in fondo alla macchina, due gruppi e il ritaglio della testa.
python prova_rive.py <pezzi> <cartella Rive di oggi> <cartella nuova>     poi: rive <nuova> --verify ; rive <nuova> --once"""
import os, shutil, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
import guscio as G

E = ET.Element; n = lambda v: ("%.4f" % v).rstrip("0").rstrip(".") or "0"
FIG, BUS, TES = (480, 1280), (270, 1155), (490, 680)                     # origine dei nodi, px di Slo
DIETRO = ["guscio_cuscino", "guscio_labbro", "guscio_interno"]           # il primo sta davanti
DAVANTI = ["guscio_capo", "guscio_davanti", "guscio_ombra_arco"]
NASCOSTI = ["gamba_v", "gamba_l", "coda", "braccio_v", "braccio_l", "corpo", "sciarpa_fascia", "sciarpa_capo"]


def monta(pezzi, base, dest, k=.5, q=90):
    os.makedirs(dest, exist_ok=True)
    for f in os.listdir(base):
        if f.endswith((".webp", ".yaml")):
            shutil.copy(os.path.join(base, f), dest)
    al = ET.parse(os.path.join(base, "scene.rml")); r = al.getroot(); tav = r.find("Artboard"); peso = 0
    for e in r.iter():
        e.text = e.tail = None
    c = [max(int(e.get("id").split(":")[1]) for e in r.iter() if e.get("id"))]
    def nuovo():
        c[0] += 1; return "0:%d" % c[0]
    nodo = lambda nm, tag="Node": next((e for e in tav.iter(tag) if e.get("name") == nm), None)
    anim = {a.get("name"): a for a in tav.findall("LinearAnimation")}
    def chiave(la, oid, prop, v, tipo="KeyFrameDouble"):
        ko = next((x for x in la.findall("KeyedObject") if x.get("objectId") == oid), None); ko = ET.SubElement(la, "KeyedObject", objectId=oid) if ko is None else ko
        kf = ET.SubElement(ET.SubElement(ko, "KeyedProperty", propertyKey=str(prop)), tipo, value=v if isinstance(v, str) else n(v), frame="0")
        if tipo == "KeyFrameDouble":
            kf.set("interpolationType", "linear")
    def gruppo(nome, lista, org):
        nonlocal peso
        g = E("Node", x="0", y="0", name=nome, id=nuovo(), opacity="0")
        for p in lista:
            for luce in ("notte", "sera", "giorno"):
                f = p + ("" if luce == "giorno" else "_" + luce); im = Image.open(os.path.join(pezzi, f + ".png")).convert("RGBA"); s = 5 / 9; bb = im.getchannel("A").getbbox(); cx, cy = 490 + ((bb[0] + bb[2]) / 2 - im.width / 2) * s, 940 + ((bb[1] + bb[3]) / 2 - im.height / 2) * s
                im = im.crop(bb); w, h = round(im.width * s * k), round(im.height * s * k); im = im.resize((w, h), Image.LANCZOS); im.save(os.path.join(dest, f + ".webp"), "WEBP", quality=q, method=6, exact=True); peso += os.path.getsize(os.path.join(dest, f + ".webp"))
                aid = nuovo(); r.append(E("ImageAsset", file=f + ".webp", name=f, id=aid)); i = ET.SubElement(g, "Image", x=n(cx - org[0]), y=n(cy - org[1]), assetId=aid, name=p + "_" + luce, id=nuovo(), scaleX=n(1 / k), scaleY=n(1 / k), opacity="1" if luce == "giorno" else "0")
                for a in ("luce_giorno", "luce_sera", "luce_notte"):
                    chiave(anim[a], i.get("id"), 18, float(a == "luce_" + luce))
        return g
    figura, busto, testa = nodo("figura"), nodo("busto"), nodo("testa"); d, a = gruppo("guscio_dietro", DIETRO, BUS), gruppo("guscio_davanti", DAVANTI, FIG)
    corpo = [e for e in busto if e.tag == "Image"]; w = E("Node", x="0", y="0", name="corpo", id=nuovo()); busto.insert(list(busto).index(corpo[0]), w)      # il corpo in un nodo suo, per poterlo spegnere senza toccare le luci
    for e in corpo:
        busto.remove(e); w.append(e)
    busto.insert(list(busto).index(testa) + 1, d); figura.insert(0, a)
    sh = E("Shape", x="0", y="0", name="apertura", id=nuovo()); pp = ET.SubElement(sh, "PointsPath", x="0", y="0", isClosed="true", name="arco"); po = np.asarray(G.sagoma_apertura(), float); po = po[::max(1, len(po) // 90)]
    for x, y in po:
        ET.SubElement(pp, "StraightVertex", x=n(x - BUS[0]), y=n(y - BUS[1]))
    busto.append(sh); cl = E("ClippingShape", sourceId=sh.get("id"), name="ritaglio", id=nuovo(), isVisible="false"); testa.insert(0, cl)
    # --- ingresso
    vm = r.find("ViewModel"); ist = vm.find("ViewModelInstance"); p = nuovo(); vm.insert(list(vm).index(ist), E("ViewModelPropertyNumber", name="guscio", id=p)); ET.SubElement(ist, "ViewModelInstanceNumber", viewModelPropertyId=p, propertyValue="0")
    # --- le due pose di prova: «no» non tocca il corpo, cosi' con 0 resta tutto agli stati di oggi
    no = E("LinearAnimation", duration="1", name="guscio_no", id=nuovo()); si = E("LinearAnimation", duration="1", name="guscio_si", id=nuovo()); primo = list(tav).index(tav.find("LinearAnimation"))
    for la, v in ((no, 0.), (si, 1.)):
        chiave(la, d.get("id"), 18, v); chiave(la, a.get("id"), 18, v); chiave(la, cl.get("id"), 94, "true" if v else "false", "KeyFrameBool"); tav.append(la)
    for m in NASCOSTI:
        chiave(si, nodo(m).get("id"), 18, 0.); chiave(no, nodo(m).get("id"), 18, 1.)
    for e, (x, y, g) in ((figura, (*FIG, 0)), (busto, (BUS[0] - FIG[0], BUS[1] - FIG[1], 0)), (testa, (TES[0] - BUS[0] + G.TESTA_D[0], TES[1] - BUS[1] + G.TESTA_D[1], G.TESTA_R))):
        chiave(si, e.get("id"), 13, x); chiave(si, e.get("id"), 14, y); chiave(si, e.get("id"), 15, float(np.radians(g)))
    for s in ("s", "d"):
        chiave(si, nodo("vista_" + s, "Solo").get("id"), 296, nodo("chiuso_" + s).get("id"), "KeyFrameId")
    chiave(si, nodo("bocca", "Solo").get("id"), 296, nodo("bocca_chiusa").get("id"), "KeyFrameId")
    sm = tav.find("StateMachine"); lv = ET.SubElement(sm, "StateMachineLayer", name="guscio", id=nuovo()); ET.SubElement(lv, "AnyState", x="0", y="-200"); ET.SubElement(lv, "ExitState", x="600", y="-200"); en = ET.SubElement(lv, "EntryState", x="-200", y="0"); st = [nuovo(), nuovo()]
    def passa(i, v):
        t = E("StateTransition", stateToId=st[i], duration="0")
        if v is not None:
            q_ = ET.SubElement(t, "TransitionViewModelCondition", opValue="equal"); b = ET.SubElement(ET.SubElement(q_, "TransitionPropertyViewModelComparator"), "BindablePropertyNumber"); ET.SubElement(b, "DataBindContext", sourcePathIds="%s-%s" % (vm.get("id"), p), propertyKey="636"); ET.SubElement(q_, "TransitionValueNumberComparator", value=str(v))
        return t
    en.append(passa(1, 1)); en.append(passa(0, None))
    for i, la in enumerate((no, si)):
        s = ET.SubElement(lv, "AnimationState", x=str(i * 200), y="0", animationId=la.get("id"), id=st[i]); s.append(passa(1 - i, 1 - i))
    ET.indent(al, "    "); al.write(os.path.join(dest, "scene.rml"), encoding="unicode"); return peso


if __name__ == "__main__":
    print("pezzi aggiunti: %.0f KB" % (monta(*sys.argv[1:4]) / 1024))
