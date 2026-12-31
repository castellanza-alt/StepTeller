"""Prova di Rive (consegna B, primo passo): mondo del primo avvio e Slo che cammina, nella stessa tavola,
ripresi dalla riga di comando di Rive. Serve solo a vedere se Rive regge prima di costruire il resto.

Uso: python prova_rive.py <strati> <cartella-rive>
"""
import json, os, sys, shutil
import numpy as np
from PIL import Image
import slo as SL
import monta, anima
from rml import El, Ids

PX = 2
W, H = 393 * PX, 852 * PX
PT = 177 / 1244.0
SCALA = 2 * PT
Y_PIEDI = 626


def main(strati, dest):
    os.makedirs(dest, exist_ok=True)
    ids = Ids()
    tav, stile = ids.nuovo("tavola"), ids.nuovo("stile")
    radice = El("Rive", version="1", kind="fragment")
    tavola = El("Artboard", width=W, height=H, styleId=stile, name="PrimoAvvio", id=tav)
    tavola.add(El("LayoutComponentStyle", name="Stile", id=stile))
    risorse = []

    # cielo
    cielo = El("Shape", x=0.0, y=0.0, name="cielo", id=ids.nuovo("cielo")).add(
        El("Rectangle", width=float(W), height=float(H), originX=0.0, originY=0.0, name="r"),
        El("Fill", name="f").add(El("LinearGradient", startX=0.0, startY=0.0, endX=0.0, endY=float(H * 0.62), name="g").add(
            El("GradientStop", colorValue="FFFFFBF2", position=0.0), El("GradientStop", colorValue="FFFDEDD9", position=1.0))))

    j = json.load(open(os.path.join(strati, "strati.json")))["strati"]
    mondo = []
    for n in ("colline_lontane", "colline_vicine", "primo_piano", "fiori_1", "fiori_2", "fiori_3", "fiori_4",
              "bandiera", "bandierina"):
        s = j[n]
        im = Image.open(os.path.join(strati, s["file"]))
        f = n + ".webp"
        im.save(os.path.join(dest, f), "WEBP", quality=90, method=6, exact=True)
        aid = ids.nuovo("asset_" + n)
        risorse.append(El("ImageAsset", file=f, name=n, id=aid))
        mondo.append(El("Image", x=float(s["x"] * PX + im.width / 2), y=float(s["y"] * PX + im.height / 2),
                        assetId=aid, name=n, id=ids.nuovo(n)))

    # Slo: la figura dell'ottavo giro, scalata
    dati = json.load(open(os.path.join(SL.SCENA, "pezzi.json")))
    for p in dati["pezzi"].values():
        shutil.copyfile(os.path.join(SL.SCENA, p["file"]), os.path.join(dest, p["file"]))
    elementi, ris_slo, riposo = monta.figura(dati, ids)
    risorse += ris_slo
    slo = El("Node", x=200.0, y=float(Y_PIEDI * PX), scaleX=float(SCALA), scaleY=float(SCALA), name="slo",
             id=ids.nuovo("slo")).add(El("Node", x=float(-monta.TERRA[0]), y=float(-monta.TERRA[1]), name="slo_o",
                                         id=ids.nuovo("slo_o")).add(*[e for e in elementi]))

    # passo in ciclo (animazione dell'ottavo giro) e la strada che scorre sotto alla velocita' dei piedi
    an = anima.passo()
    an.c = {k: v for k, v in an.c.items() if k[0] not in ("terreno", "scorri")}
    la, n = anima.emetti(an, ids, riposo)
    D = an.D
    v = anima.V_TERRA * SCALA                       # px della tavola per fotogramma
    scorri = El("LinearAnimation", duration=D, loopValue="loop", name="scorri", id=ids.nuovo("anim_scorri"))
    # il mondo scorre di v per fotogramma: qui per la prova solo il primo piano e i fiori, in ciclo corto
    for nome in ("primo_piano", "fiori_1", "fiori_2", "fiori_3", "fiori_4", "bandiera", "bandierina"):
        x0 = float(json.loads("0") + j[nome]["x"] * PX + Image.open(os.path.join(strati, j[nome]["file"])).width / 2)
        scorri.add(El("KeyedObject", objectId=ids[nome]).add(El("KeyedProperty", propertyKey=13).add(
            El("KeyFrameDouble", value=x0, frame=0, interpolationType="linear"),
            El("KeyFrameDouble", value=x0 - v * D, frame=D, interpolationType="linear"))))
    sm = El("StateMachine", name="macchina", id=ids.nuovo("sm"))
    for nome_l, anim_id in (("slo", la.attr["id"]), ("mondo", scorri.attr["id"])):
        st = ids.nuovo("st_" + nome_l)
        sm.add(El("StateMachineLayer", name=nome_l, id=ids.nuovo("lay_"+nome_l)).add(
            El("AnyState", x=0.0, y=-160.0), El("ExitState", x=400.0, y=-160.0),
            El("EntryState", x=-80.0, y=0.0).add(El("StateTransition", stateToId=st, duration=0)),
            El("AnimationState", x=200.0, y=0.0, animationId=anim_id, id=st)))
    tavola.attr["defaultStateMachineId"] = sm.attr["id"]
    # ordine: nel RML il primo fratello sta davanti
    tavola.add(slo, *reversed(mondo), cielo, sm, la, scorri)
    radice.add(tavola, *risorse)
    open(os.path.join(dest, "scene.rml"), "w").write(radice.xml())
    open(os.path.join(dest, "rive.yaml"), "w").write("name: prova\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n")
    print("chiavi", n)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
