"""Controllo automatico dei fotogrammi ripresi (filma.py scatta): cerca fondo che si vede dentro la figura.

Ogni fotogramma e' ripreso su bianco e su scuro: dove i due differiscono si vede il fondo. Dentro la sagoma di Slo
non deve succedere mai: un buco tra due pezzi, un taglio che si apre, un bordo semitrasparente lasciano passare il
fondo e qui risultano, anche se sono larghi un pixel. (Doppi contorni e righe che non combaciano non lasciano passare
il fondo: quelli si guardano a occhio, sui fogli ingranditi.)

Uso: python controlla.py buchi [nome ...]      elenco dei punti trovati e foglio ingrandito dei peggiori
     python controlla.py salti [nome ...]      scatti tra un fotogramma e il successivo (cambi di stato compresi)
     python controlla.py pose                  lo stesso controllo dei buchi sulle pose di prova (prova_rive.py scatta)
"""
import json
import sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from base import *
import filma

SCURO = np.array([14, 20, 48], np.float32)
SOGLIA_APERTO = 0.35       # sopra: fondo (o ombra a terra, che e' semitrasparente per disegno)
SOGLIA_VELO = 0.10         # sopra, lontano dal fondo vero: fondo che traspare dentro la figura
DENTRO = 3.0               # px dal fondo vero entro cui la trasparenza e' il normale bordo morbido della sagoma
GRANDE = 2500              # px: una zona aperta piu' piccola di cosi', chiusa dentro la figura, e' un buco
# nel passo scorrono a terra i segni del terreno, semitrasparenti per disegno (trasparenza 0,31): contano come fondo
APERTO = {"passo": 0.25, "passaggi": 0.25}


def _file(nome, fondo, k):
    if nome == "pose":
        return f"{TMP}/prove/pose-{fondo}/f{2 * k + 2:04d}.png"
    return filma.file(nome, fondo, k)


def trasparenza(nome, k):
    W = np.asarray(Image.open(_file(nome, "bianco", k)).convert("RGB"), np.float32)
    D = np.asarray(Image.open(_file(nome, "scuro", k)).convert("RGB"), np.float32)
    return np.clip(((W - D) / (255.0 - SCURO)).mean(2), 0, 1)


def esamina(arg):
    nome, k = arg
    T = trasparenza(nome, k)
    aperto = T > APERTO.get(nome, SOGLIA_APERTO)
    lab, n = ndi.label(aperto)
    area = ndi.sum(aperto, lab, np.arange(1, n + 1))
    fondo = np.isin(lab, np.where(area >= GRANDE)[0] + 1)
    dentro = (T > SOGLIA_VELO) & (ndi.distance_transform_edt(~fondo) > DENTRO)
    lab2, m = ndi.label(dentro, structure=np.ones((3, 3)))
    out = []
    if m:
        idx = np.arange(1, m + 1)
        ar = ndi.sum(dentro, lab2, idx); mx = ndi.maximum(T, lab2, idx); cm = ndi.center_of_mass(dentro, lab2, idx)
        for a, v, (cy, cx) in zip(ar, mx, cm):
            out.append((int(k), int(round(cx)), int(round(cy)), int(a), round(float(v), 2)))
    return out


def buchi(nomi):
    tutto = {}
    for nome in nomi:
        n = filma.SEQ[nome][1]
        with Pool(8) as p:
            ris = p.map(esamina, [(nome, k) for k in range(1, n + 1)], chunksize=8)
        trovati = [r for fr in ris for r in fr]
        tutto[nome] = trovati
        # raggruppa per posto (griglia di 24 px): quanti fotogrammi, il peggiore
        gruppi = {}
        for k, x, y, a, v in trovati:
            g = gruppi.setdefault((x // 24, y // 24), {"n": 0, "peggio": (0, 0, 0, 0, 0)})
            g["n"] += 1
            if a * v > g["peggio"][3] * g["peggio"][4]:
                g["peggio"] = (k, x, y, a, v)
        fot = len({r[0] for r in trovati})
        print("%-9s %4d fotogrammi, %4d con trasparenze interne, %d posti" % (nome, n, fot, len(gruppi)))
        for (gx, gy), g in sorted(gruppi.items(), key=lambda t: -t[1]["peggio"][3] * t[1]["peggio"][4])[:14]:
            k, x, y, a, v = g["peggio"]
            print("    attorno a (%4d,%4d): in %3d fotogrammi; peggiore il %4d: %3d px, trasparenza fino a %.2f" % (x, y, g["n"], k, a, v))
    json.dump(tutto, open(f"{TMP}/prove/buchi.json", "w"))
    return tutto


def pose():
    """Il controllo dei buchi posa per posa (le pose di prova di anima.POSE, scattate da prova_rive.py)."""
    import anima
    n = len(anima.POSE)
    with Pool(8) as p:
        ris = p.map(esamina, [("pose", k) for k in range(n)], chunksize=4)
    pulite = [k for k, r in enumerate(ris) if not r]
    print("pose senza trasparenze interne: %d su %d" % (len(pulite), n))
    for k, r in enumerate(ris):
        if r:
            print("  posa %3d %-60s %s" % (k, str(anima.POSE[k])[:60], "; ".join("(%d,%d) %d px fino a %.2f" % t[1:] for t in r)))
    return {"pose": [t for r in ris for t in r]}


def foglio_buchi(tutto, quanti=12, nome_file="buchi"):
    """I peggiori posti, ingranditi 5 volte, su bianco e su scuro."""
    scelti = []
    for nome, trovati in tutto.items():
        gruppi = {}
        for r in trovati:
            g = gruppi.setdefault((r[1] // 24, r[2] // 24), r)
            if r[3] * r[4] > g[3] * g[4]:
                gruppi[(r[1] // 24, r[2] // 24)] = r
        scelti += [(nome,) + r for r in gruppi.values()]
    scelti.sort(key=lambda r: -r[4] * r[5])
    scelti = scelti[:quanti]
    if not scelti:
        print("niente da mostrare")
        return
    tess = []
    for nome, k, x, y, a, v in scelti:
        for fondo in filma.FONDI:
            im = Image.open(_file(nome, fondo, k)).convert("RGB").crop((x - 36, y - 30, x + 36, y + 30)).resize((360, 300), Image.BICUBIC)
            ImageDraw.Draw(im).text((5, 3), "%s %d (%d,%d) %dpx %.2f" % (nome, k, x, y, a, v), fill=(230, 40, 160))
            tess.append(im)
    col = 4
    righe = -(-len(tess) // col)
    out = Image.new("RGB", (col * 366 + 6, righe * 306 + 6), (90, 90, 90))
    for i, im in enumerate(tess):
        out.paste(im, (6 + (i % col) * 366, 6 + (i // col) * 306))
    f = f"{TMP}/prove/{nome_file}.png"
    out.save(f)
    print(f, out.size)


def _piccolo(arg):
    nome, k = arg
    return np.asarray(Image.open(filma.file(nome, "bianco", k)).convert("L").resize((300, 390), Image.BILINEAR), np.float32)


def salti(nomi):
    """Differenza media tra fotogrammi consecutivi: uno scatto (un cambio di stato brusco) e' un picco isolato."""
    for nome in nomi:
        n = filma.SEQ[nome][1]
        with Pool(8) as p:
            im = p.map(_piccolo, [(nome, k) for k in range(1, n + 1)], chunksize=16)
        d = np.array([np.abs(im[i + 1] - im[i]).mean() for i in range(n - 1)])
        # picco: molto piu' dei vicini
        loc = ndi.median_filter(d, size=9, mode="nearest")
        picchi = np.argsort(-(d - loc))[:6]
        print("%-9s differenza media tra fotogrammi: mediana %.3f, massima %.3f (tra %d e %d)" % (
            nome, np.median(d), d.max(), int(np.argmax(d)) + 1, int(np.argmax(d)) + 2))
        print("    scarti maggiori dal profilo liscio:", ", ".join("%d->%d: %.3f (intorno %.3f)" % (i + 1, i + 2, d[i], loc[i]) for i in sorted(picchi)))


if __name__ == "__main__":
    cosa = sys.argv[1]
    nomi = sys.argv[2:] or ["respiro", "passo", "saluto", "esulta", "passaggi"]
    if cosa == "buchi":
        foglio_buchi(buchi(nomi))
    elif cosa == "pose":
        foglio_buchi(pose(), nome_file="buchi-pose")
    elif cosa == "salti":
        salti(nomi)
