"""Immagini piu' leggere in memoria (T-037, terzo giro).

Aperta, un'immagine occupa larghezza x altezza x 4 byte, anche dove e' trasparente o tutta di un colore. Qui ogni
immagine grande si taglia in quadretti: quelli vuoti si buttano, quelli lisci (prato, carta, ombre morbide) si tengono
a meta' o a un quarto della misura, gli altri restano interi; i pezzi si impacchettano in un foglio piu' piccolo e
una rete di vertici li rimette al loro posto. I quadretti vicini hanno i vertici in comune e portano con se' un
bordo di pixel dei vicini: nessuna giuntura.
"""
import hashlib, os, pickle
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

BORDO = 4                   # pixel dei vicini attorno a ogni pezzo: meno, e la compressione sporca le giunture
LIVELLI = (4, 2, 1)         # riduzioni provate, dalla piu' leggera


def _premoltiplica(a):
    a = a.astype(np.float32)
    a[..., :3] *= a[..., 3:] / 255.0
    return a


def _riduci(p, k):
    h, w = p.shape[:2]
    return p.reshape(h // k, k, w // k, k, 4).mean((1, 3))


def _ingrandisci(r, k):
    """Come fa lo schermo: bilineare, coi centri dei pixel allineati."""
    if k == 1:
        return r
    h, w = r.shape[:2]
    y = np.clip((np.arange(h * k) + 0.5) / k - 0.5, 0, h - 1)
    x = np.clip((np.arange(w * k) + 0.5) / k - 0.5, 0, w - 1)
    y0, x0 = np.floor(y).astype(int), np.floor(x).astype(int)
    y1, x1 = np.minimum(y0 + 1, h - 1), np.minimum(x0 + 1, w - 1)
    fy, fx = (y - y0)[:, None, None], (x - x0)[None, :, None]
    su = r[y0][:, x0] * (1 - fx) + r[y0][:, x1] * fx
    giu = r[y1][:, x0] * (1 - fx) + r[y1][:, x1] * fx
    return su * (1 - fy) + giu * fy


def _rettangoli(m):
    """Copre i quadretti veri di `m` con rettangoli, i piu' grandi prima."""
    m = m.copy()
    out = []
    while m.any():
        best = (0,)
        H, W = m.shape
        alt = np.zeros(W, int)
        for j in range(H):
            alt = np.where(m[j], alt + 1, 0)
            for i in range(W):
                if not alt[i]:
                    continue
                h = alt[i]
                for i2 in range(i, W):
                    if not alt[i2]:
                        break
                    h = min(h, alt[i2])
                    a = h * (i2 - i + 1)
                    if a > best[0]:
                        best = (a, i, j - h + 1, i2 - i + 1, h)
        _, x, y, w, h = best
        m[y:y + h, x:x + w] = False
        out.append((x, y, w, h))
    return out


def _impacchetta(dim):
    """Posti dei rettangoli `dim` [(w, h)] in un foglio: scaffali, provando piu' larghezze."""
    ordine = sorted(range(len(dim)), key=lambda i: (-dim[i][1], -dim[i][0]))
    best = None
    for L in range(max(w for w, _ in dim), max(w for w, _ in dim) + 1000, 48):
        pos, scaff, y = {}, [], 0
        for i in ordine:
            w, h = dim[i]
            for s in scaff:                              # scaffali con dentro pile: (x, y, larghezza, altezza liberi)
                if w <= s[2] and h <= s[3]:
                    pos[i] = (s[0], s[1])
                    if s[3] - h > 0:
                        scaff.append([s[0], s[1] + h, w, s[3] - h])
                    s[0] += w
                    s[2] -= w
                    break
            else:
                pos[i] = (0, y)
                scaff.append([w, y, L - w, h])
                y += h
            scaff.sort(key=lambda s: s[2] * s[3])
        larg = max(pos[i][0] + dim[i][0] for i in pos)
        if best is None or larg * y < best[0]:
            best = (larg * y, larg, y, pos)
    return best[1:]


def fai(im, T=64, medio=1.6, massimo=9.0):
    """`im` PIL RGBA -> (foglio PIL, vertici [(x, y, u, v)] in pixel dell'immagine, triangoli [indici]). T = lato del quadretto, pixel.

    Un quadretto si riduce solo se, rimesso grande, differisce in media di meno di `medio` (99 pixel su 100) e mai piu'
    di `massimo` livelli su 255."""
    a = np.asarray(im.convert("RGBA"))
    h0, w0 = a.shape[:2]
    H, W = -(-h0 // T) * T, -(-w0 // T) * T
    p = np.zeros((H, W, 4), np.float32)
    p[:h0, :w0] = _premoltiplica(a)
    ny, nx = H // T, W // T
    liv = np.full((ny, nx), 1)
    rid = {k: _riduci(p, k) for k in LIVELLI}
    fatto = np.zeros((ny, nx), bool)
    for k in LIVELLI:
        d = np.abs(_ingrandisci(rid[k], k) - p).max(-1)
        for j in range(ny):
            for i in range(nx):
                q = d[j * T:(j + 1) * T, i * T:(i + 1) * T]
                if not fatto[j, i] and (k == 1 or (np.percentile(q, 99) <= medio and q.max() <= massimo)):
                    liv[j, i], fatto[j, i] = k, True
    vuoto = p[..., 3].reshape(ny, T, nx, T).max((1, 3)) <= 2
    liv[vuoto] = 0
    pezzi = [(k, r) for k in LIVELLI for r in _rettangoli(liv == k)]
    dim = [(r[2] * T // k + 2 * BORDO, r[3] * T // k + 2 * BORDO) for k, r in pezzi]     # sempre pari
    fw, fh, pos = _impacchetta(dim)
    foglio = np.zeros((fh, fw, 4), np.float32)
    vert, tri = [], []
    for n, (k, (x, y, w, h)) in enumerate(pezzi):
        t = T // k
        fx, fy = pos[n]
        src = np.pad(rid[k], ((BORDO, BORDO), (BORDO, BORDO), (0, 0)), mode="edge")
        foglio[fy:fy + dim[n][1], fx:fx + dim[n][0]] = src[y * t:(y + h) * t + 2 * BORDO, x * t:(x + w) * t + 2 * BORDO]
        b = len(vert)
        for j in range(h + 1):
            for i in range(w + 1):
                vert.append(((x + i) * T, (y + j) * T, (fx + BORDO + i * t) / fw, (fy + BORDO + j * t) / fh))
        for j in range(h):
            for i in range(w):
                q = b + j * (w + 1) + i
                tri += [q, q + 1, q + w + 2, q, q + w + 2, q + w + 1]
    al = foglio[..., 3:]
    rgb = np.where(al > 0, foglio[..., :3] * 255.0 / np.maximum(al, 1e-3), 0)
    out = np.clip(np.concatenate([rgb, al], -1) + 0.5, 0, 255).astype(np.uint8)
    # il colore sotto il trasparente e' quello del pezzo piu' vicino: niente nero che sbava nella compressione
    i = distance_transform_edt(out[..., 3] == 0, return_distances=False, return_indices=True)
    out[..., :3] = out[i[0], i[1], :3]
    return Image.fromarray(out), vert, tri


def pronto(im, T, cartella):
    """Come fai(), ma ricorda i fogli gia' fatti (la chiave e' il contenuto dell'immagine e di questo file)."""
    k = hashlib.sha1(open(__file__, "rb").read() + im.tobytes() + repr((im.size, T)).encode()).hexdigest()
    p = os.path.join(cartella, k + ".pickle")
    if os.path.exists(p):
        return pickle.load(open(p, "rb"))
    os.makedirs(cartella, exist_ok=True)
    out = fai(im, T)
    pickle.dump(out, open(p, "wb"))
    return out
