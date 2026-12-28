#!/usr/bin/env python3
"""Taglia i piani del Designer nei pezzi che l'app legge (T-042): python3 scripts/strada.py <consegna> [App/Strada]

Dentro: `<piano>-<luce>.png` interi, 3 pixel per punto, con le quote di `T-041-consegna.md`. Fuori: un pezzo ogni LATO punti, senza le
righe vuote o coperte, e `mondo.json`. Serve solo Pillow (il python3 di Xcode ce l'ha). Le immagini si cambiano rifacendo la cartella:
l'app non cambia. Una stagione e' questa cartella (T-047): anche che cosa scende dal cielo, `CADE`. Il formato si decide qui sotto, in un punto solo; l'app lo legge da `mondo.json`."""
import json, os, sys
from PIL import Image

TIPO, SCALA = "webp", 3                      # formato e pixel per punto (provvisori: si decide su un iPhone vero)
QUALITA = dict(quality=80, alpha_quality=90, method=6)
LATO = 256                                   # punti
LUCI = ("giorno", "sera", "notte")
P = 3                                        # pixel per punto dei piani interi
PIEDI, STRADA, SLO, PRIMA, DOPO = 1863, 2107, 112, 100, 60
# velocita' e ultima riga che serve: cielo e monte sono coperti dalla collina, sotto la strada c'e' il pannello
PIANI = [("cielo", .10, 1500), ("monte", .20, 1500), ("citta", .45, 1809), ("case", .80, 1940), ("strada", 1.0, 2016)]
# che cosa scende: dict(what="snow"), la neve; dict(what="leaves", box=...), foglie o petali da un albero (`petalo-<luce>.png`, e il
# riquadro della chioma coi punti di `mondo.json`: il ciliegio di T-042 era x=185, y=305, w=190, h=90); None, niente
CADE = dict(what="snow")
SOPRA = 20                                   # il disegno comincia 20 punti sopra lo schermo


def salva(im, file):
    if SCALA != P:
        im = im.resize((max(1, round(im.width * SCALA / P)), max(1, round(im.height * SCALA / P))), Image.LANCZOS)
    im.save(file + "." + TIPO, **(QUALITA if TIPO == "webp" else {}))
    return os.path.getsize(file + "." + TIPO)


def main(da, a):
    leggi = lambda n: Image.open(os.path.join(da, n + ".png")).convert("RGBA")
    piani, pronti, peso = [], [], 0
    for nome, v, fine in PIANI:
        interi = [leggi("%s-%s" % (nome, l)) for l in LUCI]
        largo = interi[0].width; tagli = []; assert all(i.size == interi[0].size for i in interi), nome
        for n, x in enumerate(range(0, largo, LATO * P)):
            pezzi = [i.crop((x, 0, min(x + LATO * P, largo), fine)) for i in interi]
            # le righe dipinte, uguali nelle tre luci; a gruppi di 3, cosi' le quote sono punti interi
            r = [b for b in (p.getchannel("A").point(lambda q: 255 if q > 2 else 0).getbbox() for p in pezzi) if b]
            if not r:
                tagli.append(dict(y=0, h=0)); continue
            y0 = min(b[1] for b in r) // P * P; y1 = min(fine, -(-max(b[3] for b in r) // P) * P)
            tagli.append(dict(y=y0 // P, h=(y1 - y0) // P))
            # l'app li stende su un numero intero di punti: un pixel in piu' li schiaccerebbe
            if (y1 - y0) % P:
                raise SystemExit("%s %d: alto %d pixel, non un multiplo di %d; correggere l'ultima riga in PIANI" % (nome, n, y1 - y0, P))
            for l, p in zip(LUCI, pezzi):
                p = p.crop((0, y0, p.width, y1))
                pronti.append((p.convert("RGB") if p.getchannel("A").getextrema()[0] == 255 else p, "%s_%s_%d" % (nome, l, n)))
        piani.append(dict(name=nome, speed=v, width=round(largo / P, 3), tiles=tagli)); print(nome, len(tagli), "pezzi")
    # solo adesso, coi tagli giusti, si svuota la cartella
    os.makedirs(a, exist_ok=True)
    for f in os.listdir(a):
        if os.path.isfile(os.path.join(a, f)):          # gli sfondi delle feste sono cartelle, e restano (T-078)
            os.remove(os.path.join(a, f))
    for p, nome in pronti:
        peso += salva(p, os.path.join(a, nome))
    for l in LUCI:
        peso += salva(leggi("treno-" + l), os.path.join(a, "treno_" + l))
        for k in range(12):
            peso += salva(leggi("acqua-%s-%02d" % (l, k)), os.path.join(a, "acqua_%s_%d" % (l, k)))
        if CADE and CADE["what"] == "leaves":
            peso += salva(leggi("petalo-" + l), os.path.join(a, "petalo_" + l))
    for n in ("luna", "bagliore") + (() if CADE and CADE["what"] == "snow" else ("lucciola",)):          # con la neve niente lucciole
        peso += salva(leggi(n), os.path.join(a, n))
    q = lambda x, y, w, h: dict(x=x, y=y + SOPRA, w=w, h=h)
    json.dump(dict(type=TIPO, tile=LATO, road=STRADA, slo=SLO, feet=PIEDI / P, before=PRIMA, after=DOPO, planes=piani, falls=CADE,
                   moon=q(318 - 90, 126 - 90, 180, 180), train=dict(box=q(0, 293.4, 440, 222), **{"from": 150, "to": 700}),
                   water=dict(box=q(1058, 505, 290, 77), frames=12, seconds=1), lamps=[[1582.7, 515.3 + SOPRA]]),
              open(os.path.join(a, "mondo.json"), "w"), indent=1)
    print("%.1f MB in %d file" % (peso / 1e6, len(os.listdir(a))))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../App/Strada"))
