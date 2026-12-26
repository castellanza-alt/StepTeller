"""Monta Slo in Rive: scrive scena/scene.rml dai pezzi esportati (scena/pezzi.json) e dalle animazioni di anima.py.

Uso: python monta.py [fermo | pose]
  (niente)  la scena vera: quattro animazioni e la macchina a stati
  fermo     solo la figura a riposo, per il confronto col riferimento
  pose      la figura in una serie di pose di prova (una per fotogramma), per tarare i limiti delle giunture
Scrive anche due copie di prova col fondo pieno (bianco e scuro) nella cartella temporanea sull'SSD.
Poi: rive scena --verify ; rive scena --screenshot=... --advance=N ; rive scena --once (-> scena/build/slo-in-piedi.riv)

Struttura (da dietro a davanti; nel file RML il primo fratello e' quello davanti):
  terreno (segni che scorrono, solo nel passo) - ombra - figura [ gamba_l - busto [ coda - braccio_l - corpo -
  braccio_v - testa [ immagine - occhio_s [ immagine - velo ] - occhio_d [ immagine - velo ] ] ] - gamba_v ]
Le gambe stanno fuori dal busto: restano a terra mentre il busto respira, oscilla o si abbassa.
"""
import json
import shutil
import sys
from base import *
from rml import El, Ids

SCENA = os.path.join(QUI, "scena")
LARGH, ALTEZ = 1200, 1560            # tavola: margini per il salto (sopra) e per il braccio alzato (a destra)
MX, MY = 110, 160                    # dove cade l'origine del ritaglio di lavoro sulla tavola
TERRA = (480.0, 1280.0)              # punto a terra tra i piedi (ritaglio): perno della figura intera
ANCHE = (270.0, 1155.0)              # perno del busto: all'altezza della riga della pancia, sul nodo tra coda, guscio
                                     # e gamba vicina (l'unico punto dove il contorno del corpo prosegue in quello di una
                                     # gamba: se il busto ruota li' attorno, le due righe restano allineate)
PROVE = {"bianco": "FFFFFF", "scuro": "0E1430"}        # i due fondi dell'app (carta di giorno e di notte)


def figura(dati, ids):
    """Restituisce (elementi della tavola da davanti a dietro, risorse immagine, posa di riposo dei nodi)."""
    pz = dati["pezzi"]
    riposo = {}                       # nome del nodo -> (x, y) locali a riposo
    risorse = []

    def immagine(nome, perno_padre, come=None, **altro):
        """`come`: nome con cui le animazioni ritrovano l'immagine (per quelle che animano da sole, senza nodo)."""
        p = pz[nome]
        aid = ids.nuovo("asset_" + nome)
        risorse.append(El("ImageAsset", file=p["file"], name=nome, id=aid))
        attr = dict(x=float(p["cx"] - perno_padre[0]), y=float(p["cy"] - perno_padre[1]), assetId=aid,
                    name=nome + "-immagine", id=ids.nuovo(come or "img_" + nome))
        if p["scala"] != 1:
            attr.update(scaleX=float(p["scala"]), scaleY=float(p["scala"]))
        attr.update(altro)
        return El("Image", **attr)

    def nodo(nome, perno, perno_padre, *figli):
        x, y = perno[0] - perno_padre[0], perno[1] - perno_padre[1]
        riposo[nome] = (float(x), float(y))
        return El("Node", x=float(x), y=float(y), name=nome, id=ids.nuovo(nome)).add(*figli)

    def pezzo(nome, perno_padre, *sopra):
        """Nodo col perno del pezzo e dentro la sua immagine; `sopra` sono figli che stanno davanti all'immagine."""
        perno = pz[nome]["perno"]
        return nodo(nome, perno, perno_padre, *sopra, immagine(nome, perno))

    origine = (-MX, -MY)              # il "perno" della tavola, in coordinate del ritaglio
    pt = pz["testa"]["perno"]
    # sopra ogni occhio, nello stesso nodo (si schiaccia con lui), il velo scuro che copre i riflessi mentre si chiude
    occhi = [pezzo("occhio_" + o, pt, immagine("buio_" + o, pz["occhio_" + o]["perno"], come="buio_" + o, opacity=0.0))
             for o in ("d", "s")]
    testa = nodo("testa", pt, ANCHE, *occhi, immagine("testa", pt))
    busto = nodo("busto", ANCHE, TERRA, testa, pezzo("braccio_v", ANCHE), immagine("corpo", ANCHE),
                 pezzo("braccio_l", ANCHE), pezzo("coda", ANCHE))
    fig = nodo("figura", TERRA, origine, pezzo("gamba_v", TERRA), busto, pezzo("gamba_l", TERRA))
    ombra = pezzo("ombra", origine)
    return [fig, ombra], risorse, riposo


def scrivi(modo="vero", sfondo=None, dest=None):
    """Scrive il progetto Rive. `sfondo` (es. "FFFFFF"): colore pieno dietro la figura, per le prove; la scena
    consegnata non ne ha (fondo trasparente). `dest`: altra cartella (ci copia anche le immagini)."""
    import anima
    dati = json.load(open(os.path.join(SCENA, "pezzi.json")))
    dest = dest or SCENA
    if dest != SCENA:
        os.makedirs(dest, exist_ok=True)
        for p in dati["pezzi"].values():
            shutil.copyfile(os.path.join(SCENA, p["file"]), os.path.join(dest, p["file"]))
    ids = Ids()
    tavola_id, stile_id = ids.nuovo("tavola"), ids.nuovo("stile")
    elementi, risorse, riposo = figura(dati, ids)
    radice = El("Rive", version="1", kind="fragment")
    tavola = El("Artboard", width=LARGH, height=ALTEZ, styleId=stile_id, name="Slo", id=tavola_id)
    tavola.add(El("LayoutComponentStyle", name="Stile", id=stile_id))
    if sfondo:
        tavola.add(El("Fill", name="Sfondo").add(El("SolidColor", colorValue="FF" + sfondo, name="C")))
    s = anima.tutto(ids, riposo, modo)
    tavola.attr.update(s["tavola"])
    tavola.add(*s["davanti"], *elementi, *s["dietro"], s["macchina"], *s["animazioni"])
    radice.add(tavola, *s["radice"], *risorse)
    with open(os.path.join(dest, "scene.rml"), "w") as f:
        f.write(radice.xml())
    for nome, testo in (("rive.yaml", "name: slo-in-piedi\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n"),
                        (".gitignore", "build/\n")):
        with open(os.path.join(dest, nome), "w") as f:
            f.write(testo)
    return ids, riposo


if __name__ == "__main__":
    modo = "fermo" if "fermo" in sys.argv else "pose" if "pose" in sys.argv else "vero"
    ids, riposo = scrivi(modo)
    for nome, colore in PROVE.items():                 # copie di prova col fondo pieno, fuori dal repo
        scrivi(modo, colore, os.path.join(TMP, "scena-" + nome))
    print("scritto scena/scene.rml (%s), %d oggetti con nome" % (modo, len(ids.nomi)))
