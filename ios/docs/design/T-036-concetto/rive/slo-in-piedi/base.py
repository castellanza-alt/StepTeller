"""Slo in piedi (T-036, ottavo giro): strumenti comuni per tagliare e ridipingere l'immagine di William.

Tutte le coordinate scritte a mano sono in pixel dell'immagine intera (1188x2576); le matrici lavorano
sul ritaglio RIT. Dipendenze: numpy, pillow, scipy, opencv (ambiente in /Volumes/SSD/Temp/NEAT/t036-rive2/venv).
"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

QUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(QUI, "../../../riferimenti/slo-tartaruga-in-piedi-william.jpg"))
TMP = "/Volumes/SSD/Temp/NEAT/t036-rive2"
RIT = (120, 640, 1100, 2000)          # x0, y0, x1, y1 del ritaglio di lavoro
OX, OY = RIT[0], RIT[1]
LARG, ALT = RIT[2] - RIT[0], RIT[3] - RIT[1]
SOGLIA = 120                          # valore (max RGB) sotto cui un pixel e' inchiostro
MEZZO = 0.5                           # il centro del pixel x sta a x + 0,5: serve a chi disegna su una tela ingrandita


def carica():
    im = Image.open(SRC).convert("RGB").crop(RIT)
    return np.asarray(im).astype(np.float32)


def valore(a):
    return a.max(2)


def loc(p):
    """Punto immagine -> punto nel ritaglio."""
    return (p[0] - OX, p[1] - OY)


def poligono(punti, larg=LARG, alt=ALT, k=4):
    """Maschera 0..1 con bordo morbido di un poligono dato in coordinate immagine (centri dei pixel: vedi
    pittura.maschera_tratto per il mezzo pixel)."""
    im = Image.new("L", (larg * k, alt * k), 0)
    ImageDraw.Draw(im).polygon([((x - OX + MEZZO) * k, (y - OY + MEZZO) * k) for x, y in punti], fill=255)
    return np.asarray(im.resize((larg, alt), Image.BOX)).astype(np.float32) / 255.0


def linea(punti, spess=1):
    """Maschera booleana di una spezzata (coordinate immagine), usata come barriera."""
    im = Image.new("L", (LARG, ALT), 0)
    ImageDraw.Draw(im).line([loc(p) for p in punti], fill=255, width=spess)
    return np.asarray(im) > 0


def catmull(punti, passo=1.0, chiusa=False):
    """Curva morbida per i punti dati (Catmull-Rom centripeta semplice), campionata circa ogni `passo` px."""
    P = np.asarray(punti, dtype=np.float64)
    if chiusa:
        P = np.vstack([P[-1], P, P[0], P[1]])
    else:
        P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(2, int(np.hypot(*(p2 - p1)) / passo))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                          + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2][None] if not chiusa else P[1][None])
    return np.vstack(out)


def salva(a, nome, cartella="studio"):
    """Salva una matrice (RGB o RGBA, 0..255) come PNG nella cartella temporanea."""
    os.makedirs(os.path.join(TMP, cartella), exist_ok=True)
    p = os.path.join(TMP, cartella, nome)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
    return p


def ingrandisci(a, box, k=3, passo=20, nome=None, segni=None):
    """Ritaglio ingrandito con griglia numerata (box in coordinate immagine). `segni`: lista di (punti, colore)."""
    x0, y0, x1, y1 = box
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGB")
    c = im.crop((x0 - OX, y0 - OY, x1 - OX, y1 - OY)).resize(((x1 - x0) * k, (y1 - y0) * k), Image.LANCZOS)
    d = ImageDraw.Draw(c)
    for x in range((x0 // passo + 1) * passo, x1, passo):
        d.line([((x - x0) * k, 0), ((x - x0) * k, c.height)], fill=(0, 140, 255) if x % 100 == 0 else (150, 210, 255))
        d.text(((x - x0) * k + 2, 2), str(x), fill=(0, 60, 200))
    for y in range((y0 // passo + 1) * passo, y1, passo):
        d.line([(0, (y - y0) * k), (c.width, (y - y0) * k)], fill=(0, 140, 255) if y % 100 == 0 else (150, 210, 255))
        d.text((2, (y - y0) * k + 2), str(y), fill=(0, 60, 200))
    for punti, colore in (segni or []):
        d.line([((x - x0) * k, (y - y0) * k) for x, y in punti], fill=colore, width=2)
    if nome:
        os.makedirs(os.path.join(TMP, "studio"), exist_ok=True)
        c.save(os.path.join(TMP, "studio", nome))
    return c
