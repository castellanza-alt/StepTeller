"""Prova di posa senza Rive: compone i pezzi con spostamenti e rotazioni, per controllare giunture e zone ridipinte."""
import numpy as np
import cv2
from base import *

ORDINE = ["ombra", "coda", "gamba_l", "braccio_l", "corpo", "gamba_v", "braccio_v", "testa"]
MARG = 140                      # margine attorno al ritaglio, per i pezzi che escono


def componi(pezzi, pose=None, fondo=(255, 255, 255), ordine=ORDINE, perni=None):
    """pezzi: nome -> (rgb, alfa) sul ritaglio. pose: nome -> dict(rot=gradi orari, dx, dy, sx, sy). Restituisce RGB."""
    pose = pose or {}
    H, W = ALT + 2 * MARG, LARG + 2 * MARG
    out = np.empty((H, W, 3), np.float32); out[:] = fondo
    for n in ordine:
        if n not in pezzi:
            continue
        rgb, alfa = pezzi[n]
        pre = np.dstack([rgb * alfa[..., None], alfa]).astype(np.float32)
        tela = np.zeros((H, W, 4), np.float32)
        tela[MARG:MARG + ALT, MARG:MARG + LARG] = pre
        p = pose.get(n)
        if p:
            px, py = (perni or {}).get(n, (OX + LARG / 2, OY + ALT / 2))
            cx, cy = px - OX + MARG, py - OY + MARG
            t = np.radians(p.get("rot", 0.0)); sx, sy = p.get("sx", 1.0), p.get("sy", 1.0)
            c, s = np.cos(t), np.sin(t)
            A = np.array([[c * sx, -s * sy], [s * sx, c * sy]])
            b = np.array([cx + p.get("dx", 0.0), cy + p.get("dy", 0.0)]) - A @ np.array([cx, cy])
            tela = cv2.warpAffine(tela, np.hstack([A, b[:, None]]).astype(np.float64), (W, H), flags=cv2.INTER_CUBIC,
                                  borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        al = np.clip(tela[..., 3:4], 0, 1)
        out = tela[..., :3] + out * (1 - al)
    return np.clip(out, 0, 255)


def ritaglio(img, box, k=2):
    """Ritaglio di una posa composta (box in coordinate immagine), ingrandito k volte."""
    from PIL import Image
    x0, y0, x1, y1 = box
    c = Image.fromarray(img.astype(np.uint8)).crop((x0 - OX + MARG, y0 - OY + MARG, x1 - OX + MARG, y1 - OY + MARG))
    return c.resize((c.width * k, c.height * k), Image.LANCZOS)


def foglio(immagini, nome, colonne=3, fondo=(70, 70, 70)):
    """Affianca immagini PIL in una griglia e salva nello studio."""
    from PIL import Image
    w = max(i.width for i in immagini); h = max(i.height for i in immagini)
    righe = (len(immagini) + colonne - 1) // colonne
    f = Image.new("RGB", (colonne * (w + 8), righe * (h + 8)), fondo)
    for i, im in enumerate(immagini):
        f.paste(im, ((i % colonne) * (w + 8), (i // colonne) * (h + 8)))
    p = os.path.join(TMP, "studio", nome); f.save(p)
    return f.size
