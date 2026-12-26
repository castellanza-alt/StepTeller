#!/usr/bin/env python3
"""Variante «pezzi come immagini»: la testa ritagliata dal riferimento di William sopra il corpo, in Rive.

  python3 taglia_foto.py && python3 build_foto.py   ->  slo-foto/scene.rml
Solo respiro e battito di ciglia: le zampe non sono ritagliate.
"""
import os
from build_slo import G, S, ell, liscia, fill, tratto, rml, rml_anim, anim, battito, macchina, nid, SY, Y, ROT, QUI

x0, y0, x1, y1 = map(int, open(os.path.join(QUI, "slo-foto", "testa-pos.txt")).read().split())
PX, PY = 720, 770            # perno della testa: il collo
CX, CY = 600, 1050           # perno del corpo: a terra
P = {}
P["occhio_sx"] = G("occhio-sinistro-finto", 0, 0, [])      # battito() vuole un occhio da schiacciare: qui e' vuoto
P["occhio_dx"] = G("occhio-destro-finto", 0, 0, [])
def palpebra(nome, cx, cy, w, h, arco):
    return G(nome, 0, 0, [
        S(nome + "-arco", [liscia(arco, k=0.2, chiusa=False)], [tratto(w=8)]),
        S(nome + "-pelle", [ell(w, h)], [fill("F6F1E5")], x=cx - PX, y=cy - PY),
    ], op=0)
P["chiuso_sx"] = palpebra("palpebra-sinistra", 686, 584, 186, 220, [(596 - PX, 600 - PY), (636 - PX, 628 - PY), (676 - PX, 636 - PY), (716 - PX, 628 - PY), (756 - PX, 600 - PY)])
P["chiuso_dx"] = palpebra("palpebra-destra", 930, 580, 92, 180, [(898 - PX, 588 - PY), (918 - PX, 608 - PY), (936 - PX, 614 - PY), (954 - PX, 608 - PY), (974 - PX, 588 - PY)])
testa_img, corpo_img, a_testa, a_corpo = nid(), nid(), nid(), nid()
testa = G("testa", PX, PY, [P["chiuso_sx"], P["chiuso_dx"], P["occhio_sx"], P["occhio_dx"]])
corpo = G("corpo", CX, CY, [])
radice = G("radice", 0, 0, [testa, corpo], sx=0.5, sy=0.5)

D = 180
respiro = anim("respiro", D, [
    (corpo, SY, [(0, 1), (80, 1.014), (D, 1)]),
    (testa, Y, [(0, PY), (95, PY - 9), (D, PY)]),
    (testa, ROT, [(0, 0), (95, -0.02), (D, 0)]),
])
ciglia = anim("ciglia", 240, battito(P, 150, 240))
mid, sm = macchina("Slo", [("corpo", respiro), ("ciglia", ciglia)])
sid = nid()
righe = rml(radice)
# le immagini vanno come ultimi figli (cioe' sotto) dei due nodi
def inserisci(righe, nodo, img):
    apre = next(i for i, r in enumerate(righe) if f'id="{nodo["id"]}"' in r)
    rientro = len(righe[apre]) - len(righe[apre].lstrip())
    chiude = next(i for i in range(apre + 1, len(righe)) if righe[i] == " " * rientro + "</Node>")
    return righe[:chiude] + [" " * (rientro + 4) + img] + righe[chiude:]
righe = inserisci(righe, testa, f'<Image x="{(x0 + x1) / 2 - PX}" y="{(y0 + y1) / 2 - PY}" assetId="{a_testa}" name="testa-immagine" id="{testa_img}"/>')
righe = inserisci(righe, corpo, f'<Image x="{600 - CX}" y="{600 - CY}" assetId="{a_corpo}" name="corpo-immagine" id="{corpo_img}"/>')
doc = ['<Rive version="1" kind="fragment">',
       f'    <Artboard defaultStateMachineId="{mid}" styleId="{sid}" width="600" height="600" name="SloFoto" id="{nid()}">',
       f'        <LayoutComponentStyle name="Stile" id="{sid}"/>',
       '        <Fill name="Sfondo"><SolidColor colorValue="FFFFFFFF" name="C"/></Fill>']
doc += righe + sm + rml_anim(respiro) + rml_anim(ciglia) + ["    </Artboard>",
       f'    <ImageAsset file="testa.webp" name="testa" id="{a_testa}"/>',
       f'    <ImageAsset file="corpo.jpg" name="corpo" id="{a_corpo}"/>', "</Rive>"]
open(os.path.join(QUI, "slo-foto", "scene.rml"), "w").write("\n".join(doc) + "\n")
print("scritto slo-foto/scene.rml")
