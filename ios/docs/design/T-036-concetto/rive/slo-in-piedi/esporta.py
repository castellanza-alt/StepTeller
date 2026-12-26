"""Esporta i pezzi di Slo per Rive: immagini ritagliate (WebP senza perdita) e pezzi.json con posizioni e perni.

Uso: python esporta.py   -> scrive in scena/ (la cartella del progetto Rive) e aggiorna la copia di lavoro
dei pezzi nello studio temporaneo (tutti.npz), che usano le prove di posa.
Le coordinate in pezzi.json sono in pixel del ritaglio di lavoro (immagine intera meno OX, OY).
"""
import json
import numpy as np
from PIL import Image
from base import *
import taglia
from occhi import stacca_occhi, PERNI_OCCHI

SCENA = os.path.join(QUI, "scena")
ORDINE = ["ombra", "gamba_l", "coda", "braccio_l", "corpo", "braccio_v", "testa", "occhio_s", "occhio_d", "gamba_v"]
RIDUCI = {"ombra": 4}                 # l'ombra e' una macchia liscia: basta un quarto della misura, Rive la ingrandisce


def tutti(veli=None):
    """(originale, fondale, pezzi) con gli occhi staccati dalla testa. `veli`: vedi occhi.stacca_occhi."""
    a, B, pz = taglia.costruisci()
    rt, at, occhi = stacca_occhi(a, pz["testa"][0], pz["testa"][1], B, veli)
    pz["testa"] = (rt, at)
    pz.update(occhi)
    return a, B, pz


def perni():
    P = dict(taglia.PERNI); P.update(PERNI_OCCHI)
    return P


if __name__ == "__main__":
    veli = {}
    a, B, pz = tutti(veli)
    pieno_d, dentro_d = veli.pop("_diag")
    ys, xs = np.where(pieno_d & ~dentro_d)
    print("vuoti tra ciglia e contorno tolti dal velo: %d px, x %d..%d, y %d..%d (immagine)" % (
        len(ys), xs.min() + OX, xs.max() + OX, ys.min() + OY, ys.max() + OY) if len(ys) else "nessun vuoto tolto dal velo")
    os.makedirs(SCENA, exist_ok=True)
    np.savez_compressed(f"{TMP}/studio/tutti.npz", **{k + "_rgb": v[0].astype(np.uint8) for k, v in pz.items()},
                        **{k + "_a": np.round(v[1] * 255).astype(np.uint8) for k, v in pz.items()})
    P = perni()
    dati = {"ritaglio": list(RIT), "pezzi": {}}
    peso = 0
    for nome in ORDINE + sorted(veli):
        rgb, alfa = pz[nome] if nome in pz else veli[nome]
        ys, xs = np.where(alfa > 0.004)
        x0, x1 = max(0, xs.min() - 2), min(LARG, xs.max() + 3)
        y0, y1 = max(0, ys.min() - 2), min(ALT, ys.max() + 3)
        k = RIDUCI.get(nome, 1)
        if k > 1:
            x0, y0 = x0 // k * k, y0 // k * k
            x1, y1 = -(-x1 // k) * k, -(-y1 // k) * k
        rgb = taglia.sbava(rgb, alfa, 8)
        im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.round(alfa * 255)]).astype(np.uint8)[y0:y1, x0:x1], "RGBA")
        if k > 1:
            im = im.resize((im.width // k, im.height // k), Image.LANCZOS)
        f = os.path.join(SCENA, nome + ".webp")
        im.save(f, lossless=True, exact=True, quality=100, method=6)
        peso += os.path.getsize(f)
        px, py = P.get(nome, ((x0 + x1) / 2 + OX, (y0 + y1) / 2 + OY))
        dati["pezzi"][nome] = {"file": nome + ".webp", "cx": float(x0 + x1) / 2, "cy": float(y0 + y1) / 2, "larg": int(x1 - x0),
                               "alt": int(y1 - y0), "scala": k, "perno": [float(px - OX), float(py - OY)]}
        print("%-10s %4dx%-4d  centro (%.1f, %.1f)  %6.1f kB" % (nome, x1 - x0, y1 - y0, (x0 + x1) / 2, (y0 + y1) / 2,
                                                                  os.path.getsize(f) / 1024))
    json.dump(dati, open(os.path.join(SCENA, "pezzi.json"), "w"), indent=1)
    print("totale immagini: %.0f kB" % (peso / 1024))
