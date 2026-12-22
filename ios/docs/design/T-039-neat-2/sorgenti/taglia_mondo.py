"""Dagli strati grezzi (mondo_home.py) ai file per l'app: ritaglia, toglie i puntini, aggiunge l'ombra a terra agli
oggetti, divide in pezzi larghi al massimo 2048 px, scrive WebP e mondo.json.

Uso: python taglia_mondo.py <cartella dei grezzi> <uscita>
"""
import json, math, os, sys
from concurrent.futures import ProcessPoolExecutor
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import label

G, OUT = sys.argv[1:3]
LUCI = [l for l in ("giorno", "sera", "notte") if os.path.exists(os.path.join(G, l, "grezzi.json"))]
PX, Y_P = 2, 626.0                    # riga dei piedi nei grezzi: in mondo.json le y sono misurate da qui (su = negativo)
MAX = 2048
OMBRA = {"panchina": (44, 7, 105), "fontana": (54, 13, 135), "ponte": (70, 6, 116), "asta": (18, 6, 88), "sasso": (28, 9, 92),
         "gagliardetto_rosso": (10, 4, 92), "gagliardetto_bianco": (10, 4, 92), "casa": (56, 12, 150)}
SCURA = {"giorno": (96, 104, 62), "sera": (92, 66, 66), "notte": (10, 14, 40)}
PIENI = ("primo_piano", "strada_giorni")


def pulisci(a, soglia=42):
    """Via i trattini neri sperduti (Freestyle ne lascia qualcuno dentro le chiome)."""
    nero = (a[..., 3] > 60) & (a[..., :3].max(-1) < 90)
    lab, n = label(nero, np.ones((3, 3)))
    q = np.bincount(lab.ravel())
    q[0] = 10 ** 9
    m = (q[lab] < soglia) & nero
    # solo dentro il disegno, non sul bordo
    dentro = cv2.erode((a[..., 3] > 250).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    m = cv2.dilate((m & dentro).astype(np.uint8), np.ones((5, 5), np.uint8))
    if m.any():
        a[..., :3] = cv2.inpaint(a[..., :3].copy(), m, 4, cv2.INPAINT_TELEA)
    return a


def sotto_trasparente(a):
    """Colore del bordo anche sotto il trasparente: niente aloni quando iOS ridimensiona."""
    k = a[..., 3] > 0
    if k.all() or not k.any():
        return a
    from scipy.ndimage import distance_transform_edt
    i = distance_transform_edt(~k, return_distances=False, return_indices=True)
    a[..., :3] = a[..., :3][i[0], i[1]]
    return a


def uno(q):
    l, n, s = q
    a = np.asarray(Image.open(os.path.join(G, l, s["file"])).convert("RGBA")).copy()
    if n not in ("jolly", "regalo"):
        a = pulisci(a, 10 ** 6 if False else 42)
    im = Image.fromarray(a)
    if n in OMBRA:
        rx, ry, prof = OMBRA[n]
        t = Image.new("L", (im.width, im.height), 0)
        cx = (0 - s["x"] + 5) * PX
        cy = (640 - prof * math.sin(math.radians(24)) - s["y"]) * PX
        ImageDraw.Draw(t).ellipse((cx - rx * PX, cy - ry * PX, cx + rx * PX, cy + ry * PX), fill=105)
        o = Image.new("RGBA", im.size, SCURA[l] + (0,))
        o.putalpha(t.filter(ImageFilter.GaussianBlur(7)))
        o.alpha_composite(im)
        im = o
    x0 = y0 = 0
    if n not in PIENI:
        bb = im.getchannel("A").point(lambda v: 255 if v > 3 else 0).getbbox()
        bb = (max(0, bb[0] - 2), max(0, bb[1] - 2), min(im.width, bb[2] + 2), min(im.height, bb[3] + 2))
        im, x0, y0 = im.crop(bb), bb[0], bb[1]
    elif n == "primo_piano":
        bb = im.getchannel("A").getbbox()
        y0 = max(0, bb[1] - 2)
        im = im.crop((0, y0, im.width, im.height))
    fondo = None
    if n in PIENI:                                # colore del prato davanti: sotto l'immagine lo riempie il codice
        b = np.asarray(im)[-6:-2, :, :3].reshape(-1, 3)
        fondo = "#%02X%02X%02X" % tuple(int(v) for v in np.median(b, 0))
    im = Image.fromarray(sotto_trasparente(np.asarray(im).copy()))
    k = math.ceil(im.width / MAX)
    lar = math.ceil(im.width / k / 2) * 2
    pezzi = []
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    for i in range(k):
        c = im.crop((i * lar, 0, min(im.width, (i + 1) * lar), im.height))
        f = "%s/%s%s.webp" % (l, n, "_%d" % (i + 1) if k > 1 else "")
        c.save(os.path.join(OUT, f), "WEBP", quality=93, method=6, exact=True)
        pezzi.append(dict(file=f, x=round(s["x"] + (x0 + i * lar) / PX, 2), w=c.width / PX))
    return l, n, dict(y=round(s["y"] + y0 / PX - Y_P, 2), h=im.height / PX, parallasse=s["f"], pezzi=pezzi), fondo, im.width * im.height * 4


if __name__ == "__main__":
    grezzi = {l: json.load(open(os.path.join(G, l, "grezzi.json"))) for l in LUCI}
    L = [(l, n, s) for l in LUCI for n, s in grezzi[l]["strati"].items()]
    J = {
        "unita": "punti su uno schermo largo 393; tutto si moltiplica per k = larghezza/393. Immagini a 2 px per punto.",
        "assi": "x = 0 bordo sinistro dello schermo con Slo a casa; y = 0 linea dei piedi, negativo in su. x, y = angolo in alto a sinistra.",
        "larghezza_totale": 2306, "x_da": -140, "x_a": 2166, "scorrimento": [-60, 1632],
        "slo_schermo_x": 131, "strada_lunga": 1572, "casa_x": 58,
        "tappe": {"3": [524, 917, 1310], "2": [655, 1179]},
        "oggetti_tappe": {"3": ["panchina", "fontana", "ponte"], "2": ["panchina", "fontana"]},
        "oggetto_dx": 115, "gagliardetto_dx": 50, "bandierina_x": 1778,
        "piedi_y": 0, "bordo_strada_davanti_y": 14, "bordo_strada_dietro_y": round(14 - 72 * math.sin(math.radians(24)), 1),
        "ordine": ["colline_lontane", "colline_vicine", "primo_piano", "pale", "oggetti tappe", "gagliardetti", "asta", "bandiera", "fiori", "orme", "Slo"],
        "prato_sotto": {}, "luci": {}, "perni": {}}
    mem = {l: 0 for l in LUCI}
    with ProcessPoolExecutor(8) as ex:
        for l, n, d, fondo, m in ex.map(uno, L):
            if n == "luna" or n not in J["luci"].get(l, {}):
                J["luci"].setdefault(l, {})[n] = d
            if n in ("primo_piano",):
                J["prato_sotto"][l] = fondo
            if n not in ("jolly", "regalo", "casa", "sasso", "strada_giorni"):
                mem[l] += m
    mx, my = grezzi[LUCI[0]]["mulino"]
    J["mulino"] = {"x": mx, "y": round(my - Y_P, 1), "nota": "le pale girano attorno a questo punto: 1 giro in 14 s"}
    for n in grezzi[LUCI[0]]["strati"]:
        if n.startswith("fiori"):
            d = J["luci"][LUCI[0]][n]
            J["perni"][n] = [round(d["pezzi"][0]["x"] + d["pezzi"][0]["w"] / 2, 1), round(d["y"] + d["h"], 1)]
    J["memoria_MB"] = {l: round(v / 1e6, 1) for l, v in mem.items()}
    json.dump(J, open(os.path.join(OUT, "mondo.json"), "w"), indent=1, ensure_ascii=False)
    print(J["memoria_MB"], J["prato_sotto"], "disco KB", sum(os.path.getsize(os.path.join(OUT, l, f)) for l in LUCI for f in os.listdir(os.path.join(OUT, l))) // 1024)
