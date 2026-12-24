"""La neve posata (T-046): strato a parte, trasparente, sopra i pezzi. Cappucci d'inchiostro sugli appoggi, chiazze sulle chiome.
Tutto in pixel finali; `S` pixel per punto. Senza questo strato i pezzi restano interi: la citta' senza neve serve per la primavera. All'app va gia' stesa sui piani."""
import numpy as np
import cv2
BIANCO, OMBRA, INK = np.array([.99, .995, 1.0], np.float32), np.array([.70, .82, .95], np.float32), np.array([.08, .08, .08], np.float32)


def liscio(n, passo, g, a=0.0, b=1.0):
    """Una linea casuale morbida lunga n, un nodo ogni `passo` pixel."""
    k = max(4, int(n / passo) + 3); v = g.uniform(a, b, k); x = np.linspace(0, k - 1.001, n); i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); return v[i] * (1 - f) + v[np.minimum(i + 1, k - 1)] * f


def macchia(o, p, S, contorno=.75, ombra=2.2):
    """Una forma di neve: bianca, azzurra in basso, col suo filo d'inchiostro."""
    p = np.asarray(p, np.float32); x0, y0 = np.floor(p.min(0) - 6).astype(int); x1, y1 = np.ceil(p.max(0) + 7).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, o.shape[1]), min(y1, o.shape[0])
    if x1 <= x0 + 2 or y1 <= y0 + 2:
        return
    q = np.round((p - (x0, y0)) * 16).astype(np.int32); m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); l = np.zeros_like(m)
    cv2.polylines(l, [q], True, 255, max(1, round(contorno * S)), cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; l = l.astype(np.float32) / 255
    d = max(1, round(ombra * S)); su = np.vstack([m[d:], np.zeros((min(d, len(m)), m.shape[1]), np.float32)])[:len(m)]; c = BIANCO * su[..., None] + OMBRA * (1 - su[..., None])
    c = c * (1 - l[..., None]) + INK * l[..., None]; a = np.maximum(m, l)[..., None]; t = o[y0:y1, x0:x1]; t[..., :3] = t[..., :3] * (1 - a) + c * a; t[..., 3:] = t[..., 3:] * (1 - a) + a


def cappuccio(o, x0, x1, y, alto, S, seme, scende=.6, passo=9):
    """Neve su un bordo orizzontale: gonfia sopra, qualche lembo che scende sotto."""
    g = np.random.default_rng(seme); n = max(8, int((x1 - x0) / 2)); u = np.linspace(0, 1, n); x = x0 + (x1 - x0) * u; capo = np.clip(np.minimum(u, 1 - u) * (x1 - x0) / (alto * 1.1), 0, 1) ** .5
    su = y - alto * capo * liscio(n, passo * S / 2, g, .62, 1.0); giu = y + alto * scende * capo * liscio(n, passo * .55 * S / 2, g, -.25, 1.0) ** 2 * 1.3
    macchia(o, np.concatenate([np.stack([x, su], 1), np.stack([x, giu], 1)[::-1]]), S, ombra=min(2.2, alto / S * .45))


def cresta(o, p, alto, S, seme, scende=.7, passo=9):
    """Neve lungo una linea qualunque (la schiena di un ponte, la gobba di un sasso): p in pixel, da sinistra a destra."""
    p = np.asarray(p, np.float32); l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); g = np.random.default_rng(seme); n = max(10, int(l[-1] / 2)); u = np.linspace(0, 1, n); q = np.stack([np.interp(u * l[-1], l, p[:, i]) for i in (0, 1)], 1); b = max(3, int(n / 24)) | 1
    q[:, 1] = cv2.GaussianBlur(np.pad(q[:, 1], b, mode="edge")[None], (2 * b + 1, 1), b / 2)[0, b:-b]; capo = np.clip(np.minimum(u, 1 - u) * l[-1] / (alto * 1.4), 0, 1) ** .5
    su = q[:, 1] - alto * capo * liscio(n, passo * S / 2, g, .6, 1.0); giu = q[:, 1] + alto * scende * capo * liscio(n, passo * .7 * S / 2, g, -.1, 1.0) ** 2 * 1.4
    macchia(o, np.concatenate([np.stack([q[:, 0], su], 1), np.stack([q[:, 0], giu], 1)[::-1]]), S, ombra=min(2.2, alto / S * .45))


def falda(o, x0, x1, y0, h, S, seme, svasa=0.0, copre=.46, passo=15, su=2.0, resti=False):
    """Neve su una falda: parte dal colmo e finisce a lembi; `svasa` di quanto i fianchi si aprono in basso."""
    g = np.random.default_rng(seme); n = max(12, int((x1 - x0) / 2)); u = np.linspace(0, 1, n); k = copre * (.55 + .75 * liscio(n, passo * S / 2, g) ** 1.4) * h; f = k / h
    x = x0 + (x1 - x0) * u; giro = (u - .5) * 2; top = np.stack([x, y0 - su * S * liscio(n, 11 * S / 2, g, .55, 1.0) * np.clip(np.minimum(u, 1 - u) * n / 5, .3, 1)], 1)
    bas = np.stack([x + giro * svasa * f, y0 + k], 1); macchia(o, np.concatenate([top, bas[::-1]]), S)
    for _ in range(int((x1 - x0) / S / 90) if resti else 0):              # qualche chiazza rimasta piu' in basso
        a = g.uniform(.1, .9); b = g.uniform(.72, .9); w = g.uniform(4, 7) * S; t = np.linspace(0, 2 * np.pi, 18, endpoint=False); r = 1 + .25 * np.sin(3 * t + g.uniform(0, 6))
        macchia(o, np.stack([x0 + (x1 - x0) * a + (a - .5) * 2 * svasa * b + w * r * np.cos(t), y0 + h * b + w * .30 * r * np.sin(t)], 1), S, ombra=1.0)


def chioma(o, rgba, x, y, S, seme, quanto=.5, fin=.72, ciuffo=15):
    """Neve sulla chioma: un cuscino in cima a ogni ciuffo rivolto in alto. rgba non premoltiplicato, alla misura finale."""
    c, al = rgba[..., :3], rgba[..., 3]; h, w = al.shape; g = np.random.default_rng(seme); v = cv2.cvtColor(np.clip(c, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV); verde = ((v[..., 0] > 48) & (v[..., 0] < 160) & (al > .9)).astype(np.float32)
    L = cv2.GaussianBlur(v[..., 2] * verde, (0, 0), 1.6 * S) / np.maximum(cv2.GaussianBlur(verde, (0, 0), 1.6 * S), .2); d = round(3.2 * S)
    sale = L - np.vstack([np.zeros((d, w), np.float32), L[:-d]])      # piu' chiaro di cio' che sta sopra: e' il ciglio di un ciuffo
    q = np.pad(al, ((d, 0), (0, 0)))[:h]; orlo = np.clip(al - q, 0, 1) * 1.2      # e il ciglio della chioma intera
    yy = np.mgrid[0:h, 0:w][0] / h; r = cv2.resize(g.random((max(3, int(h / S / ciuffo)), max(3, int(w / S / ciuffo * .7)))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    z = np.maximum(sale * 1.5 + .16 * (L - .45), orlo) + .22 * (r - .55) - .30 * np.clip(yy / fin, 0, 2) ** 3; m = z * (al > .6); k = verde * (yy < fin) > 0; m = (z > np.quantile(z[k], 1 - quanto)) & (al > .5)
    e = lambda t: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, round(t * S) | 1),) * 2); m = cv2.morphologyEx(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, e(1.6)), cv2.MORPH_OPEN, e(1.8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (st[lab, 4] > 14 * S * S) & (m > 0)
    m = np.clip((cv2.GaussianBlur(m.astype(np.float32), (0, 0), .6 * S) - .40) / .20, 0, 1) * np.clip(al, 0, 1); d = max(1, round(1.3 * S)); su = np.vstack([m[d:], np.zeros((d, w), np.float32)]); k = BIANCO * su[..., None] + OMBRA * (1 - su[..., None])
    nero = (1 - np.clip((v[..., 2] - .08) / .14, 0, 1)) * (al > .5); k = k * (1 - nero[..., None] * .45) + INK * nero[..., None] * .45       # il disegno delle foglie resta
    x0, y0 = max(0, -x), max(0, -y); t = o[max(0, y):y + h, max(0, x):x + w]; m, k = m[y0:y0 + t.shape[0], x0:x0 + t.shape[1], None], k[y0:y0 + t.shape[0], x0:x0 + t.shape[1]]; t[..., :3] = t[..., :3] * (1 - m) + k * m; t[..., 3:] = t[..., 3:] * (1 - m) + m
