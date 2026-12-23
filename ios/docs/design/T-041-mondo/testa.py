"""La testa nuova di Slo (T-041, M1): piu' larga che alta, cranio allungato all'indietro, mento piccolo, come nel video di William.

Occhi, ciglia, guance e bocca non si toccano: cambia solo la sagoma. La pittura della testa di oggi viene portata nella sagoma
nuova tirandola lungo i raggi (vicino al volto resta ferma, verso il bordo segue il contorno), e il contorno si ridisegna con lo
stesso spessore. Riscrive tutti i pezzi nelle tre luci. Uso: python testa.py <pezzi di T-040> <cartella>
"""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(QUI, "../T-037-primo-avvio/animato"), os.path.join(QUI, "../T-036-concetto/rive/slo-in-piedi")]
import numpy as np
import cv2
from PIL import Image
from scipy.interpolate import splprep, splev
import luci_slo as L

C = (560.0, 400.0)                       # centro dei raggi, in pixel dell'immagine di William
TRATTO = 12.5
# mezzeria del contorno, dalla nuca in senso orario
PUNTI = [(80, 356), (102, 252), (186, 162), (318, 103), (474, 82), (616, 98), (734, 152), (815, 238), (852, 332), (861, 412), (871, 488),
         (838, 566), (748, 634), (622, 676), (486, 682), (330, 656), (190, 588), (106, 482)]


def contorno(n=1600, punti=PUNTI):
    p = np.array(punti + punti[:1], float)
    tck, _ = splprep(p.T, s=60, per=True)
    return np.array(splev(np.linspace(0, 1, n, endpoint=False), tck)).T


def raggi(pt):
    """Distanza del bordo dal centro per ogni angolo (tabella di 2048 passi)."""
    d = pt - np.array(C)
    a, r = np.arctan2(d[:, 1], d[:, 0]) % (2 * np.pi), np.hypot(*d.T)
    o = np.argsort(a)
    return np.interp(np.linspace(0, 2 * np.pi, 2048, endpoint=False), a[o], r[o], period=2 * np.pi)


def testa(sorg, info):
    """Restituisce (RGBA 0..1, info) alla stessa finezza dell'originale."""
    a = np.asarray(Image.open(sorg).convert("RGBA")).astype(np.float32) / 255
    s = info["scala"]; h, w = a.shape[:2]
    ox, oy = info["cx"] - w * s / 2, info["cy"] - h * s / 2
    cs, _ = cv2.findContours((a[..., 3] > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    v = max(cs, key=len)[:, 0, :] * s + (ox, oy)
    v = v[~((v[:, 1] > 672) & (v[:, 0] > 340) & (v[:, 0] < 650))]        # via le due pieghe del collo
    rv = cv2.GaussianBlur(np.tile(raggi(v), 3)[None], (0, 0), 9)[0][2048:4096] - 17        # appena dentro il tratto vecchio
    nuovo = contorno(); rn = raggi(nuovo)
    x0, y0, x1, y1 = 60, 56, 896, 708
    W, H = round((x1 - x0) / s), round((y1 - y0) / s)
    X, Y = np.meshgrid(x0 + (np.arange(W) + .5) * s, y0 + (np.arange(H) + .5) * s)
    dx, dy = X - C[0], Y - C[1]
    th = (np.arctan2(dy, dx) % (2 * np.pi)) / (2 * np.pi) * 2048
    prendi = lambda t: np.interp(th, np.arange(2048), t, period=2048)
    r, Rn, Rv = np.hypot(dx, dy), prendi(rn), prendi(rv)
    t = np.clip(r / Rn, 0, 1); q = np.clip((t - .5) / .5, 0, 1); q = q * q * (3 - 2 * q)
    f = 1 + (Rv / Rn - 1) * q
    f = np.minimum(f, Rv / np.maximum(r, 1))
    mx, my = ((C[0] + dx * f - ox) / s - .5).astype(np.float32), ((C[1] + dy * f - oy) / s - .5).astype(np.float32)
    c = cv2.remap(a[..., :3], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    SS = 4
    P = np.round((nuovo - (x0, y0)) / s * SS * 16).astype(np.int32)[None]
    pieno, riga = np.zeros((H * SS, W * SS), np.uint8), np.zeros((H * SS, W * SS), np.uint8)
    cv2.fillPoly(pieno, P, 255, cv2.LINE_AA, 4)
    cv2.polylines(riga, P, True, 255, round(TRATTO / s * SS), cv2.LINE_AA, 4)
    rid = lambda m: cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
    pieno, riga = rid(pieno), rid(riga)[..., None]
    c = c * (1 - riga) + np.array([12, 11, 11], np.float32) / 255 * riga
    al = np.maximum(pieno, riga[..., 0])
    return np.dstack([np.clip(c, 0, 1), al]), {**info, "cx": x0 + W * s / 2, "cy": y0 + H * s / 2}


def fai(src, dest, nuova=True):
    os.makedirs(dest, exist_ok=True)
    pz = json.load(open(os.path.join(src, "pezzi.json")))
    im = {n: np.asarray(Image.open(os.path.join(src, n + ".webp")).convert("RGBA")).astype(np.float32) / 255 for n in pz}
    if nuova:
        im["testa"], pz["testa"] = testa(os.path.join(src, "testa.webp"), pz["testa"])
    for n in pz:
        L.salva(im[n], os.path.join(dest, n + ".webp"))
    fo = L.forma({n: (os.path.join(dest, n + ".webp"), pz[n]) for n in pz})
    for n, p in pz.items():
        L.salva(L.illumina(im[n], L.LUCI["sera"]), os.path.join(dest, n + "_sera.webp"))
        L.salva(L.illumina_notte(im[n], p["cx"], p["cy"], p["scala"], fo), os.path.join(dest, n + "_notte.webp"))
    json.dump(pz, open(os.path.join(dest, "pezzi.json"), "w"), indent=1)


if __name__ == "__main__":
    fai(sys.argv[1], os.path.join(sys.argv[2], "nuova"))
    fai(sys.argv[1], os.path.join(sys.argv[2], "oggi"), False)
