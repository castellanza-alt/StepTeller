"""Slo nelle tre luci del primo avvio (giorno, sera, notte), per la scena Rive.

Le immagini di Slo sono dipinte con la luce del giorno. Di sera e di notte non basta scurirle: la parte in luce prende
il colore della luce del momento (oro al tramonto, azzurro di luna), le ombre vanno verso il colore del cielo, il nero
del contorno resta nero, e sui bordi rivolti in alto a sinistra passa un filo di luce calda.
La notte e' a parte (NOTTE): i colori di Slo restano i suoi. Le stesse tinte del mondo (mondo.py, LUCI).
Scrive in <cartella> ogni pezzo in WebP a meta' della misura dell'ottavo giro (basta e avanza per il telefono),
nelle tre luci, e pezzi.json con centri, perni e scala.

Uso: python luci_slo.py <volto> <cartella>
"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image
import slo as SL

RIDUCI = 0.5
LUCI = {"sera": ("A86A86", 0.38, "FFE7CC", "FFC98A", 0.35)}
# notte: Slo tiene i suoi colori (pelle chiara, pancia crema, guance e guscio rossi). In luce si abbassa appena; la
# parte girata via dalla luna va in ombra fredda; sul bordo di tutta la figura verso la luna (in alto a destra) corre
# un filo chiaro, su quello verso la casa (a sinistra) un filo caldo piu' debole.
NOTTE = dict(luce="DAD6DC", ombra="868DC0", luna="EEF5FF", casa="FFC870", f_luna=1.0, f_casa=0.40)


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def premolt_resize(a, f):
    a = a.astype(np.float32) / 255.0
    pm = a.copy()
    pm[..., :3] *= pm[..., 3:4]
    h, w = a.shape[:2]
    r = cv2.resize(pm, (max(1, round(w * f)), max(1, round(h * f))), interpolation=cv2.INTER_AREA)
    al = np.clip(r[..., 3:4], 0, 1)
    r[..., :3] = np.where(al > 1e-4, r[..., :3] / np.maximum(al, 1e-4), 0)
    r[..., 3:4] = al
    return np.clip(r, 0, 1)


def illumina(a, luce):
    """a: RGBA 0..1 non premoltiplicato."""
    ombra, q, chiaro, calda, forza = luce
    c = a[..., :3]
    L = c.max(2, keepdims=True)                       # valore: l'inchiostro resta inchiostro
    inch = np.clip((0.35 - L) / 0.25, 0, 1)
    luce_c = c * rgb(chiaro)
    tinta = c * (1 - q) + rgb(ombra) * q * (0.35 + 0.65 * c)
    peso = np.clip((L - 0.35) / 0.6, 0, 1) ** 1.2      # chiaro -> luce del momento, scuro -> ombra colorata
    out = tinta * (1 - peso) + luce_c * peso
    # filo di luce calda sui bordi in alto a sinistra
    al = a[..., 3]
    gx = cv2.Sobel(al, cv2.CV_32F, 1, 0, ksize=5)
    gy = cv2.Sobel(al, cv2.CV_32F, 0, 1, ksize=5)
    verso = np.clip((gx + gy) / (np.hypot(gx, gy) + 1e-4) / 1.414, 0, 1)   # il bordo guarda in alto a sinistra
    dentro = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (0, 0), 1.0)
    orlo = cv2.GaussianBlur((np.hypot(gx, gy) > 0.05).astype(np.float32) * verso, (0, 0), 3.0) * dentro
    orlo = np.clip(orlo * 1.6, 0, 1)[..., None] * forza * (1 - inch)
    out = 1 - (1 - out) * (1 - rgb(calda) * orlo)        # schiarisce come uno "screen"
    out = out * (1 - inch) + c * inch * 0.9
    return np.concatenate([np.clip(out, 0, 1), a[..., 3:4]], 2)


def forma(sorgenti, passo=2):
    """Luce di notte sulla figura intera, in coordinate dell'immagine di William ridotte di `passo`: quanto ogni punto
    e' girato via dalla luna (0..1) e i due fili sui bordi della sagoma. E' la stessa per tutti i pezzi, quindi tra un
    pezzo e l'altro non cambia tono."""
    W, H = 1300 // passo, 1500 // passo
    sag = np.zeros((H, W), np.float32)
    for n in ("gamba_l", "coda", "braccio_l", "corpo", "braccio_v", "gamba_v", "testa"):
        f, p = sorgenti[n]
        a = np.asarray(Image.open(f).convert("RGBA"))[..., 3].astype(np.float32) / 255
        k = p.get("scala", 1) / passo
        a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        x0, y0 = int(round(p["cx"] / passo - a.shape[1] / 2)), int(round(p["cy"] / passo - a.shape[0] / 2))
        sx, sy = max(0, -x0), max(0, -y0)
        a = a[sy:, sx:]
        x0, y0 = x0 + sx, y0 + sy
        a = a[:H - y0, :W - x0]
        sag[y0:y0 + a.shape[0], x0:x0 + a.shape[1]] = np.maximum(sag[y0:y0 + a.shape[0], x0:x0 + a.shape[1]], a)

    def verso(sigma, lx, ly):
        g = cv2.GaussianBlur(sag, (0, 0), sigma)
        gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(g, cv2.CV_32F, 0, 1) / 8
        return -(gx * lx + gy * ly) * sigma * 2.5066                # +1 sul bordo rivolto alla luce, -1 su quello opposto
    via = np.clip(0.30 - verso(80 / passo, 0.64, -0.77) * 1.1, 0, 1)
    dist = cv2.distanceTransform((sag > 0.5).astype(np.uint8), cv2.DIST_L2, 5) * passo
    filo = np.clip((dist - 9) / 5, 0, 1) * np.clip((44 - dist) / 14, 0, 1)      # appena dentro il contorno nero
    luna = filo * np.clip(verso(14 / passo, 0.64, -0.77) * 2.2 - 0.15, 0, 1)
    casa = filo * np.clip(verso(14 / passo, -0.95, -0.3) * 1.6 - 0.25, 0, 1)
    return dict(passo=passo, via=via, luna=cv2.GaussianBlur(luna, (0, 0), 1.5), casa=cv2.GaussianBlur(casa, (0, 0), 1.5))


def illumina_notte(a, cx, cy, scala, fo):
    """a: RGBA 0..1 di un pezzo centrato in (cx, cy), `scala` pixel di William per pixel del pezzo."""
    h, w = a.shape[:2]
    X, Y = np.meshgrid((cx + (np.arange(w) - w / 2 + .5) * scala) / fo["passo"], (cy + (np.arange(h) - h / 2 + .5) * scala) / fo["passo"])
    pr = lambda m: cv2.remap(m, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]
    c = a[..., :3]
    L = c.max(2, keepdims=True)
    inch = np.clip((0.35 - L) / 0.25, 0, 1)
    via = pr(fo["via"])
    out = c * (rgb(NOTTE["luce"]) * (1 - via) + rgb(NOTTE["ombra"]) * via)
    grigio = out.mean(2, keepdims=True)
    out = np.clip(grigio + (out - grigio) * (1 + 0.2 * (1 - via)), 0, 1)      # in luce i colori suoi restano vivi
    for m, col, f in (("luna", "luna", "f_luna"), ("casa", "casa", "f_casa")):
        q = pr(fo[m]) * NOTTE[f] * (1 - inch)
        out = out * (1 - q) + (1 - (1 - out) * (1 - rgb(NOTTE[col]) * 0.9)) * q
    out = out * (1 - inch) + c * inch * 0.95
    return np.concatenate([np.clip(out, 0, 1), a[..., 3:4]], 2)


def salva(arr, path):
    Image.fromarray((np.clip(arr, 0, 1) * 255 + 0.5).astype(np.uint8)).save(path, "WEBP", quality=90, method=6, exact=True)


def fai(volto, dest):
    os.makedirs(dest, exist_ok=True)
    pz = json.load(open(os.path.join(SL.SCENA, "pezzi.json")))["pezzi"]
    vo = json.load(open(os.path.join(volto, "volto.json")))
    out = {}
    sorgenti = {n: (os.path.join(SL.SCENA, p["file"]), p) for n, p in pz.items() if n not in ("testa", "buio_s", "buio_d")}
    for n, p in vo.items():
        sorgenti["testa" if n == "testa_nb" else n] = (os.path.join(volto, p["file"]), p)
    fo = forma(sorgenti)
    for n, (f, p) in sorgenti.items():
        a = np.asarray(Image.open(f).convert("RGBA"))
        sc_file = p.get("scala", 1)
        f_rid = RIDUCI / sc_file if sc_file > 1 else RIDUCI
        if n == "ombra":
            f_rid = 1.0 / sc_file * 0 + 1.0              # l'ombra e' gia' piccola e morbida
        r = premolt_resize(a, f_rid)
        salva(r, os.path.join(dest, n + ".webp"))
        if n != "ombra":
            for l, luce in LUCI.items():
                salva(illumina(r, luce), os.path.join(dest, "%s_%s.webp" % (n, l)))
            salva(illumina_notte(r, p["cx"], p["cy"], sc_file / f_rid if sc_file > 1 else 1 / f_rid, fo),
                  os.path.join(dest, n + "_notte.webp"))
        info = {"cx": p["cx"], "cy": p["cy"], "scala": sc_file / f_rid if sc_file > 1 else 1 / f_rid}
        if n in pz:
            info["perno"] = pz[n]["perno"]
        out[n] = info
    out["testa"]["perno"] = pz["testa"]["perno"]
    json.dump(out, open(os.path.join(dest, "pezzi.json"), "w"), indent=1)
    return out


if __name__ == "__main__":
    print(len(fai(sys.argv[1], sys.argv[2])), "pezzi")
