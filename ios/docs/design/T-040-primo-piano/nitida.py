"""Il volto di Slo a grandezza vera (T-040): lo stesso disegno di William, ingrandito senza sfocare i contorni.

Ingrandendo e basta, ogni bordo nero diventa largo 8-9 pixel. Qui il disegno si divide in inchiostro, chiari e guance: i
confini si ricalcolano come curve (linea di livello dell'immagine ingrandita e lisciata) e tornano netti, i colori sotto
restano i suoi. Nessuna forma nuova: ogni confine passa dove passa nell'immagine.
"""
import cv2
import numpy as np

S = 3                                      # sovracampionamento per i bordi


def liscia(x, m, sig):
    """Sfoca x (h,w,c) usando solo i pixel di m: i colori non sbavano oltre i confini."""
    m = m.astype(np.float32)
    n = cv2.GaussianBlur(x * m[..., None], (0, 0), sig)
    d = cv2.GaussianBlur(m, (0, 0), sig)
    return n, d


def riempi(x, m, sig):
    """Il colore di uno strato, liscio dentro m e allungato fuori (serve sotto il bordo antialias)."""
    out = np.zeros_like(x)
    fatto = np.zeros(m.shape, bool)
    for s in (sig, sig * 2.5, sig * 6, sig * 20, sig * 80):
        n, d = liscia(x, m, s)
        qui = ~fatto & (d > 0.02)
        out[qui] = (n / np.maximum(d, 1e-6)[..., None])[qui]
        fatto |= qui
    return out


def livello(f, soglia, k, sig, segno=1.0):
    """Maschera antialias del confine f = soglia, ricalcolato sull'immagine ingrandita k volte."""
    h, w = f.shape
    W, H = int(round(w * k)), int(round(h * k))
    g = cv2.GaussianBlur(f.astype(np.float32), (0, 0), sig)
    g = cv2.resize(g, (W * S, H * S), interpolation=cv2.INTER_CUBIC)
    m = ((g - soglia) * segno > 0).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), S * 0.9)            # l'orlo resta morbido quanto un bordo disegnato: circa 2 pixel
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)


def su(x, k, wh):
    return cv2.resize(x, wh, interpolation=cv2.INTER_CUBIC)


def mezzi_toni(v, nero, alto):
    """I puntini grigi dentro l'inchiostro (il riflesso piccolo dell'occhio) non arrivano mai al chiaro pieno: di ognuno
    si tiene il cuore, cosi' resta grigio e non diventa bianco."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((v > nero).astype(np.uint8), connectivity=8)
    m = np.zeros(v.shape, bool)
    for i in range(1, n):
        q = lab == i
        if st[i, cv2.CC_STAT_AREA] > 12 and v[q].max() < alto:
            m |= q & (v > v[q].max() - 14)
    return m


def nitida(rgba, k, nero=112, sig=0.8, guance=True, morbida=None):
    """rgba float32 0..255 (h,w,4) -> uint8 (h*k,w*k,4)."""
    rgb, al = rgba[..., :3].astype(np.float32), rgba[..., 3].astype(np.float32)
    v = rgb.max(2)
    dentro = al > 200
    # fuori dal pezzo il colore continua quello del bordo, se no la linea di livello si piega
    pieno = np.where(dentro[..., None], rgb, riempi(rgb, dentro, 1.2))
    v = pieno.max(2)
    r, g, b = pieno[..., 0], pieno[..., 1], pieno[..., 2]
    rosso = r - (g + b) / 2                              # guance (e guscio): circa 130; pelle: meno di 20
    ink = livello(v, nero, k, sig, -1)
    H, W = ink.shape
    scuro = v < nero - 45
    rosa = (rosso > 95) & (v > 190)
    if guance:
        chiaro = (v > nero + 85) & (rosso < 40)
        grigi = mezzi_toni(v, nero, nero + 60)
    else:                                    # guscio, pancia: tutto quello che sta a due pixel dall'inchiostro resta com'e'
        lontano = cv2.dilate((v < nero).astype(np.uint8), np.ones((5, 5), np.uint8)) == 0
        chiaro = lontano | (v > 238)
        grigi = mezzi_toni(v, nero, nero + 60)
    c_scuro = su(riempi(pieno, scuro, 0.9), k, (W, H))
    c_chiaro = riempi(pieno, chiaro, 1.4 if guance else 0.9)
    if grigi.any():
        vic = cv2.dilate(grigi.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        c_chiaro[vic] = riempi(pieno, grigi, 1.4)[vic]
    c_chiaro = su(c_chiaro, k, (W, H))
    out = c_chiaro
    if guance and rosa.sum() > 200:
        mr = livello(rosso, 66, k, 2.6)
        c_rosa = su(riempi(pieno, rosa, 1.6), k, (W, H))
        out = out * (1 - mr[..., None]) + c_rosa * mr[..., None]
    out = out * (1 - ink[..., None]) + c_scuro * ink[..., None]
    # dove il disegno sfuma (righe marroni della pancia, tratti che finiscono in punta) due strati non bastano: li' resta
    # l'ingrandimento semplice. Lo si vede rimpicciolendo il risultato e confrontandolo con l'originale
    giu = cv2.resize(out, (rgb.shape[1], rgb.shape[0]), interpolation=cv2.INTER_AREA)
    d = np.abs(cv2.GaussianBlur(giu - pieno, (0, 0), 1.6)).max(2)
    d[al < 100] = 0
    m = cv2.GaussianBlur(cv2.dilate((d > 13).astype(np.float32), np.ones((5, 5), np.uint8)), (0, 0), 1.5)
    m = np.clip(su(m, k, (W, H)), 0, 1)[..., None]
    out = out * (1 - m) + su(pieno, k, (W, H)) * m
    a = livello(al, 128, k, sig) * 255 if (al < 250).any() else np.full((H, W), 255.0)
    if morbida:                              # riquadro in cui i pezzi si uniscono sfumando: ingrandimento semplice, anche nel bordo
        x0, y0, x1, y1 = morbida
        m = np.zeros(al.shape, np.float32)
        m[y0:y1, x0:x1] = 1
        m = np.clip(su(cv2.GaussianBlur(m, (0, 0), 4), k, (W, H)), 0, 1)
        out = out * (1 - m[..., None]) + su(rgb, k, (W, H)) * m[..., None]
        a = a * (1 - m) + su(al, k, (W, H)) * m
    return np.clip(np.dstack([out, a]), 0, 255).astype(np.uint8)
