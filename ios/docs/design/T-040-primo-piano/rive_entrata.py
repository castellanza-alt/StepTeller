"""La scena Rive dell'entrata (T-040, D2): solo Slo, grande, su sfondo trasparente. Si suona una volta sopra la scena del primo
avvio e poi si butta via con le sue immagini. Uso: python rive_entrata.py <tmp di T-037> <pezzi del primo piano> <cartella-rive>
Tavola e macchina «Entrata», modello «Entrata» con l'ingresso notte (si/no)."""
import json, os, shutil, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [QUI, os.path.join(QUI, "../T-037-primo-avvio/animato"), os.path.join(QUI, "../T-036-concetto/rive/slo-in-piedi")]
import numpy as np
import rive_avvio as A
import entrata as EN
from rml import El


def scrivi(tmp, pezzi, dest, fondo=None):
    A.LUCI = ("giorno", "notte")
    lav = os.path.join(os.path.dirname(os.path.abspath(pezzi)), "slo-entrata-pezzi")
    shutil.rmtree(lav, ignore_errors=True)
    shutil.copytree(pezzi, os.path.join(lav, "slo"))
    pz = json.load(open(os.path.join(lav, "slo", "pezzi.json")))
    pz["ombra"] = json.load(open(os.path.join(tmp, "slo", "pezzi.json")))["ombra"]
    json.dump(pz, open(os.path.join(lav, "slo", "pezzi.json"), "w"))
    shutil.copy(os.path.join(tmp, "slo", "ombra.webp"), os.path.join(lav, "slo"))
    sc = A.Scena(dest)
    ids = sc.ids
    tav, stile = ids.nuovo("tavola"), ids.nuovo("stile")
    slo, riposo, solo = A.figura(sc, lav)
    p = EN.entrata()
    N, c = p["N"], p["canali"]
    slo.attr.update(x=float(p["xs"][0] * A.PX), y=float(p["yp"][0] * A.PX), scaleX=float(p["scala"][0] * A.SCALA), scaleY=float(p["scala"][0] * A.SCALA))
    la = A.animazione(sc, "entrata", N - 1)
    n = A.chiavi(sc, la, "slo_pos", "x", p["xs"] * A.PX) + A.chiavi(sc, la, "slo_pos", "y", p["yp"] * A.PX)
    for q in ("sx", "sy"):
        n += A.chiavi(sc, la, "slo_pos", q, p["scala"] * A.SCALA, toll=2e-5)
    tagliati = {}
    for (nodo, prop), v in c.items():
        if nodo in ("occhi", "bocca", "terreno", "scorri") or nodo not in riposo:
            continue
        lim = A.LIMITI.get((nodo, prop))
        if lim:
            fuori = max(lim[0] - v.min(), v.max() - lim[1])
            if fuori > 0.02:
                tagliati[nodo, prop] = round(float(fuori), 3)
            v = np.clip(v, *lim)
        if prop in ("x", "y"):
            v = v + riposo[nodo][0 if prop == "x" else 1]
        n += A.chiavi(sc, la, nodo, prop, v)
    vista = np.where(c["occhi", "felice"] > 0.5, 2, np.where(c["occhi", "ap"] > 0.8, 0, 1))
    for o in ("s", "d"):
        n += A.chiavi_solo(sc, la, solo["vista_" + o][0], solo["vista_" + o][1], vista)
        n += A.chiavi(sc, la, "vista_%s_occhio_%s" % (o, o), "sy", p["palpebra"])         # si schiaccia solo il disegno aperto
    n += A.chiavi_solo(sc, la, solo["bocca"][0], solo["bocca"][1], c["bocca", "forma"].astype(int))
    anim = [la] + A.interruttore(sc, "notte", sc.luce["notte"])
    nome = {x.attr["name"]: x.attr["id"] for x in anim}
    vm, ist, pn = ids.nuovo("modello"), ids.nuovo("istanza"), ids.nuovo("p_notte")
    modello = El("ViewModel", defaultInstanceId=ist, name="Entrata", id=vm).add(
        El("ViewModelPropertyBoolean", name="notte", id=pn),
        El("ViewModelInstance", exports=True, name="Base", id=ist).add(El("ViewModelInstanceBoolean", viewModelPropertyId=pn, propertyValue=False)))
    m = El("StateMachine", name="Entrata", id=ids.nuovo("macchina"))
    e, no, si = ids.nuovo(), ids.nuovo(), ids.nuovo()
    tr = A._tr
    m.add(El("StateMachineLayer", name="entrata", id=ids.nuovo()).add(
        El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0), El("EntryState", x=-200.0, y=0.0).add(tr(e)),
        El("AnimationState", x=0.0, y=0.0, animationId=nome["entrata"], id=e)))
    m.add(El("StateMachineLayer", name="notte", id=ids.nuovo()).add(
        El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0),
        El("EntryState", x=-200.0, y=0.0).add(tr(si, se=A._cond(vm, pn, "bool", True)), tr(no)),
        El("AnimationState", x=0.0, y=0.0, animationId=nome["notte_no"], id=no).add(tr(si, se=A._cond(vm, pn, "bool", True))),
        El("AnimationState", x=200.0, y=0.0, animationId=nome["notte_si"], id=si).add(tr(no, se=A._cond(vm, pn, "bool", False)))))
    t = El("Artboard", width=A.W, height=A.H, styleId=stile, name="Entrata", id=tav, defaultStateMachineId=m.attr["id"],
           viewModelId=vm, viewModelInstanceId=ist, clip=True)
    pieno = [] if not fondo else [El("Shape", x=0.0, y=0.0, name="fondo").add(         # solo per le riprese: bianco o nero, per ricavare la trasparenza
        El("Rectangle", width=float(A.W), height=float(A.H), originX=0.0, originY=0.0, name="r"),
        El("Fill", name="f").add(El("SolidColor", colorValue=fondo, name="c")))]
    t.add(El("LayoutComponentStyle", name="Stile", id=stile), slo, *pieno, m, *anim)
    open(os.path.join(dest, "scene.rml"), "w").write(El("Rive", version="1", kind="fragment").add(t, modello, *sc.risorse).xml())
    open(os.path.join(dest, "rive.yaml"), "w").write("name: slo-entrata\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n")
    open(os.path.join(dest, ".gitignore"), "w").write("build/\n")
    shutil.rmtree(lav)
    print("entrata: %d fotogrammi, %d chiavi, immagini %.0f KB, aperte %.1f MB, oltre i limiti %s" % (N, n, sc.peso / 1024, sum(sc.aperte.values()) / 1e6, tagliati))


if __name__ == "__main__":
    scrivi(*sys.argv[1:5])
