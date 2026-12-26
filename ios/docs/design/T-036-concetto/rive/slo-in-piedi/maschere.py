"""Bordi dei pezzi che stanno davanti al corpo (testa, braccio vicino, gamba vicina).

Dove un pezzo finisce su un contorno nero il bordo e' netto. Dove finisce in piena pelle, senza riga (sotto il
mento e alla spalla vicina), sfuma: sotto la sfumatura pezzo e corpo portano gli stessi pixel dell'immagine,
cosi' a riposo il risultato e' l'originale e in movimento non c'e' un taglio da vedere.
"""
import numpy as np
from scipy import ndimage as ndi
from base import *
from regioni import PEZZI, BARRIERE

G = ndi.gaussian_filter

# linea del mento tra le due punte del contorno della testa (prolungata ai lati)
MENTO = [(500, 1306), (545, 1313), (580, 1318), (610, 1320), (640, 1321), (672, 1323), (712, 1322), (770, 1314)]
# piega chiara sopra la spalla vicina (ombra della testa sopra, braccio in luce sotto) e varco verso il petto
PIEGA = [(474, 1340), (500, 1338), (522, 1337), (545, 1336)]
VARCO = [(545, 1336), (541, 1365), (535, 1396), (538, 1412)]


TRATTO_GAMBA = [(420, 1665), (447, 1665), (447, 1677), (420, 1677)]


def davanti(ink, et):
    """Per testa, braccio vicino e gamba vicina: (sfumatura 0..1 della pelle del pezzo, peso 0..1 della zona sfumata).

    I contorni neri non sono qui: li misura taglia.py dai pixel dell'immagine.
    """
    M = {n: (et == i) for i, n in enumerate(PEZZI)}
    f = np.float32
    out = {}

    # --- testa: sfuma sotto il mento, tra le due punte ---
    m = M["testa"]
    mento = catmull(MENTO, 1.0)
    sotto = poligono([(x, y + 8) for x, y in mento] + [(770, 1420), (500, 1420)]) > 0.5
    w = G(poligono([(518, 1294), (754, 1294), (754, 1362), (518, 1362)]), 3.0)
    a = (1 - w) * G(m.astype(f), 1.0) + w * G((m & ~sotto).astype(f), 8.0)
    out["testa"] = (np.clip(a, 0, 1), w)

    # --- braccio vicino: porta con se' la piega sopra la spalla; verso il petto sfuma ---
    m = M["braccio_v"]
    banda = poligono(PIEGA + [(560, 1338), (548, 1330), (522, 1330), (500, 1331), (474, 1333)]) > 0.5
    ext = (m | banda).astype(f)
    wg = G(poligono([(514, 1314), (580, 1314), (572, 1420), (508, 1420)]), 5.0)
    wp = G(poligono([(476, 1321), (553, 1321), (553, 1347), (476, 1347)]), 2.0) * (1 - wg)
    a = (1 - wp - wg) * G(m.astype(f), 1.0) + wp * G(ext, 2.0) + wg * G(ext, 7.0)
    out["braccio_v"] = (np.clip(a, 0, 1), np.clip(wp + wg, 0, 1))

    # --- gamba vicina: contorno chiuso (in alto la riga si assottiglia per un tratto: resta com'e') ---
    # in cima, tra x 424 e 448, il suo contorno e' una riga chiara e sottile: li' vale la regola dei segni
    zg = G(poligono(TRATTO_GAMBA), 1.0)
    out["gamba_v"] = (np.clip(G(M["gamba_v"].astype(f), 1.0), 0, 1), zg)
    return out
