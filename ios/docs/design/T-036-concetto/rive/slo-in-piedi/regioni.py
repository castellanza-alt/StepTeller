"""Primo passo: inchiostro, barriere sulle giunture aperte, regioni, e a quale pezzo va ogni pixel.

Regola dei contorni: la riga nera tra due pezzi va tutta al pezzo che sta sopra (ordine in PEZZI).
"""
import numpy as np
import cv2
from scipy import ndimage as ndi
from scipy.signal import medfilt
from base import *

# Dal piu' vicino a chi guarda al piu' lontano. Lo sfondo e' l'ultimo.
PEZZI = ["testa", "braccio_v", "gamba_v", "corpo", "braccio_l", "gamba_l", "coda", "fondo"]

# Giunture che nell'immagine non hanno contorno: una riga finta le chiude per separare le regioni.
BARRIERE = {
    "collo": [(512, 1314), (532, 1324), (560, 1331), (610, 1336), (660, 1337), (700, 1338), (734, 1337), (752, 1328)],
    "spalla": [(474, 1340), (500, 1338), (522, 1337), (545, 1336), (541, 1365), (535, 1396), (538, 1412)],
    "gamba": [(423, 1672), (445, 1672)],
}

# Un punto dentro ogni regione che non e' del corpo (tutto il resto, se non e' inchiostro, e' corpo).
SEMI = {
    "testa": [(600, 800)],
    "braccio_v": [(470, 1450), (577, 1589), (544, 1623), (497, 1640)],
    "braccio_l": [(882, 1490), (914, 1592), (878, 1611)],
    "gamba_v": [(470, 1780), (553, 1899), (508, 1908), (455, 1911)],
    "gamba_l": [(760, 1800), (835, 1859), (805, 1872), (762, 1880)],
    "coda": [(265, 1754)],
    "fondo": [(130, 650), (963, 973)],
}
G = ndi.gaussian_filter
SPESS_MAX = 14.0     # una riga di contorno non e' mai piu' spessa di cosi'


def regioni(a):
    ink = valore(a) < SOGLIA
    muro = ink.copy()
    for p in BARRIERE.values():
        muro |= linea(p, 2)
    lab, n = ndi.label(~muro)
    return ink, muro, lab, n


def pezzi(a):
    """Restituisce (ink, etichette) dove etichette[y,x] = indice in PEZZI del pezzo a cui va il pixel."""
    ink, muro, lab, n = regioni(a)
    et = np.full(lab.shape, -1, np.int16)
    corpo = PEZZI.index("corpo")
    et[lab > 0] = corpo
    for nome, semi in SEMI.items():
        for s in semi:
            r = lab[s[1] - OY, s[0] - OX]
            assert r > 0, (nome, s)
            et[lab == r] = PEZZI.index(nome)
    # la testa prende anche tutto cio' che racchiude (occhi, riflessi): le regioni dentro la sua sagoma piena
    testa = PEZZI.index("testa")
    vicino_testa = ndi.distance_transform_edt(et != testa) <= SPESS_MAX
    piena = ndi.binary_fill_holes((et == testa) | (ink & vicino_testa))
    for r in np.unique(lab[piena & (et == corpo)]):
        if r > 0 and piena[lab == r].all():
            et[lab == r] = testa
    # le barriere (non inchiostro) vanno al pezzo vicino che non e' la testa ne' un arto: restano -1 e si assegnano dopo
    # --- inchiostro: distanza da ogni pezzo e spessore locale della riga ---
    npz = len(PEZZI)
    dist = np.full((npz,) + et.shape, 1e9, np.float32)
    spess = np.zeros((npz,) + et.shape, np.float32)
    nonink = et >= 0
    for k in range(npz):
        R = et == k
        if not R.any():
            continue
        d, (iy, ix) = ndi.distance_transform_edt(~R, return_indices=True)
        d_altri = ndi.distance_transform_edt(~(nonink & ~R))
        tau = d + d_altri                      # ~ spessore della riga tra questo pezzo e il vicino
        # spessore visto da ogni pixel di bordo del pezzo = minimo di tau tra i pixel d'inchiostro a contatto
        vicino = ink & (d <= 1.5)
        t_bordo = np.full(et.shape, np.inf, np.float32)
        np.minimum.at(t_bordo, (iy[vicino], ix[vicino]), tau[vicino].astype(np.float32))
        # liscia lungo il contorno con una mediana, per togliere i valori strani agli incroci
        cont, _ = cv2.findContours(R.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        t_lisc = t_bordo.copy()
        for c in cont:
            c = c[:, 0, :]
            v = t_bordo[c[:, 1], c[:, 0]]
            ok = np.isfinite(v)
            if ok.sum() < 5:
                continue
            v = np.where(ok, v, np.interp(np.arange(len(v)), np.where(ok)[0], v[ok], period=len(v)))
            v = np.minimum(v, SPESS_MAX)
            m = 61 if len(v) > 122 else (len(v) // 4) * 2 + 1      # piu' lunga di un nodo, piu' corta di un tratto condiviso
            vv = medfilt(np.concatenate([v[-m:], v, v[:m]]), m)[m:-m] if m >= 3 else v
            t_lisc[c[:, 1], c[:, 0]] = vv
        t_lisc[~np.isfinite(t_lisc)] = SPESS_MAX
        dist[k] = d
        spess[k] = t_lisc[iy, ix]
    # ogni pixel d'inchiostro: il pezzo piu' in alto tra quelli di cui e' contorno; se nessuno, il piu' vicino
    da_dare = et < 0
    scelto = np.full(et.shape, -1, np.int16)
    fondo = PEZZI.index("fondo")
    for k in range(npz - 1):                   # lo sfondo non prende inchiostro
        cand = da_dare & (scelto < 0) & (dist[k] <= spess[k] + 0.75)
        scelto[cand] = k
    resto = da_dare & (scelto < 0)
    dd = dist.copy(); dd[fondo] = 1e9
    scelto[resto] = np.argmin(dd, 0)[resto]
    # ...ma nei nodi (dove una riga di un pezzo sotto si attacca al contorno di un pezzo davanti) il raccordo va al
    # pezzo sotto: il contorno del pezzo davanti resta di spessore costante e non si porta dietro uno sperone
    ds = dd[corpo:].copy()
    vicino_sotto = resto & (ds.min(0) <= SPESS_MAX + 2) & (scelto < corpo)
    scelto[vicino_sotto] = corpo + np.argmin(ds, 0)[vicino_sotto]
    et2 = et.copy()
    et2[da_dare] = scelto[da_dare]
    # dentro la sagoma piena della testa tutto e' testa
    et2[piena & (et2 != testa) & ~((et >= 0) & (et != testa))] = testa
    return ink, et2, dist, spess


def spessore_robusto(R, ink, nonink, finestra=121, perc=30):
    """Spessore del contorno nero attorno alla regione piena R, lisciato lungo il contorno con un percentile basso
    su una finestra lunga: i nodi (dove un'altra riga si attacca) non lo gonfiano. Restituisce (distanza da R,
    spessore visto da ogni pixel)."""
    d, (iy, ix) = ndi.distance_transform_edt(~R, return_indices=True)
    d_altri = ndi.distance_transform_edt(~(nonink & ~R))
    tau = d + d_altri
    vicino = ink & (d <= 1.5)
    tb = np.full(R.shape, np.inf, np.float32)
    np.minimum.at(tb, (iy[vicino], ix[vicino]), tau[vicino].astype(np.float32))
    tl = np.full(R.shape, SPESS_MAX, np.float32)
    cont, _ = cv2.findContours(R.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    for c in cont:
        c = c[:, 0, :]
        v = tb[c[:, 1], c[:, 0]]
        ok = np.isfinite(v)
        if ok.sum() < 5:
            continue
        v = np.where(ok, v, np.interp(np.arange(len(v)), np.where(ok)[0], v[ok], period=len(v)))
        v = np.minimum(v, SPESS_MAX)
        n = min(finestra, (len(v) // 2) * 2 - 1)
        tl[c[:, 1], c[:, 0]] = ndi.percentile_filter(v, perc, size=n, mode="wrap") if n >= 3 else v
    return d, tl[iy, ix]


# Nodi dove una riga del corpo si attacca al contorno di un pezzo davanti: l'inchiostro oltre lo spessore del
# contorno torna al corpo, cosi' il pezzo non si porta dietro il raccordo (uno sperone, quando si muove).
# (pezzo, riquadro, spessore[, prendi]): None = spessore misurato lungo il contorno; prendi = dentro il riquadro il
# pezzo prende anche l'inchiostro dei pezzi dietro che sta entro lo spessore (contorno di spessore costante).
RIFILI = [
    # (testa: lo spessore e' quello del suo contorno ai due lati del nodo, misurato; con la stima automatica restava
    # sul contorno una gobba di 1-2 px, che a testa inclinata sporgeva come uno sperone)
    ("testa", (348, 1226, 378, 1254), 11.5), ("testa", (403, 1268, 432, 1292), 12.2),
    ("testa", (801, 1296, 830, 1318), 11.75), ("testa", (765, 1309, 792, 1327), 11.9),
    ("braccio_v", (418, 1336, 468, 1388), None), ("braccio_v", (384, 1532, 434, 1606), None),
    ("braccio_v", (530, 1424, 562, 1482), None),
    # contorno dietro della gamba vicina, che per un tratto corre fuso con l'orlo della fascia: 11,5 px, quanto e'
    # largo dove corre da solo (sotto il nodo con la coda)
    # (sopra, dove il contorno della gamba arriva da solo, e' largo 9,5-10: li' 10,25, per non fare una spalla)
    ("gamba_v", (354, 1676, 398, 1738), 10.25, True), ("gamba_v", (354, 1738, 398, 1802), 11.5, True),
    ("gamba_v", (560, 1770, 594, 1808), None),
    ("gamba_v", (440, 1650, 472, 1669), 0.0),
]
# speroni sottili rimasti sul contorno: tolti con un'apertura (raggio in px) dentro la zona indicata
APERTURE = []
# raccordi scuri che la segmentazione lascia a un pezzo dietro ma sono del corpo: inchiostro del pezzo dentro il
# poligono -> corpo. (Punta del colletto: l'angolo tra i suoi due bordi, accanto all'attacco del braccio lontano.)
CESSIONI = [("braccio_l", "corpo", [(822, 1348), (832.3, 1352.5), (833.2, 1357.5), (834.0, 1361.5), (829, 1364), (822, 1360)])]


def pezzi_rifiniti(a):
    """Come pezzi(), con i nodi rifilati: nei riquadri di RIFILI il contorno del pezzo davanti tiene lo spessore
    che ha nei tratti semplici li' intorno (il 20o percentile dello spessore misurato), e l'inchiostro oltre
    torna al corpo. Il passaggio ai bordi del riquadro e' graduale."""
    ink, et, dist, spess = pezzi(a)
    yy, xx = np.indices(et.shape); yy += OY; xx += OX
    corpo = PEZZI.index("corpo")
    nonink = ~ink
    grezzo = {}
    fisso = np.zeros(et.shape, bool)          # dove lo spessore e' imposto: le scaglie restano al corpo
    for nome, (x0, y0, x1, y1), t, *resto in RIFILI:
        prendi = bool(resto and resto[0])
        k = PEZZI.index(nome)
        if t is None:
            if nome not in grezzo:
                R = (et == k) & nonink
                tau = dist[k] + ndi.distance_transform_edt(~(nonink & ~R))
                grezzo[nome] = np.where(ink & (dist[k] <= 1.5), tau, np.nan)
            g = grezzo[nome]
            m = np.isfinite(g) & (xx >= x0 - 15) & (xx < x1 + 15) & (yy >= y0 - 15) & (yy < y1 + 15)
            t = float(np.percentile(g[m], 20)) + 0.75 if m.sum() >= 8 else float(np.nanmedian(g)) + 0.75
        peso = G(((xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)).astype(np.float32), 4.0)
        lim = peso * t + (1 - peso) * (spess[k] + 0.75)
        m = (et == k) & ink & (dist[k] > lim) & (peso > 0.03)
        et[m] = corpo
        if prendi:
            m = (et > k) & ink & (dist[k] <= t) & (peso > 0.5)
            et[m] = k
            fisso |= peso > 0.5
    for nome, (x0, y0, x1, y1), r in APERTURE:
        k = PEZZI.index(nome)
        S = et == k
        g = np.hypot(*np.mgrid[-r:r + 1, -r:r + 1]) <= r + 0.3
        m = S & ~ndi.binary_opening(S, structure=g) & ink & (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        et[m] = corpo
    for nome, a_chi, punti in CESSIONI:
        m = (et == PEZZI.index(nome)) & ink & (poligono(punti) > 0.5)
        et[m] = PEZZI.index(a_chi)
    # nodi dove la riga di un pezzo si fonde col contorno di un pezzo piu' dietro: dentro il riquadro l'inchiostro
    # del pezzo dietro che sta nel tratto della riga va al pezzo davanti, cosi' la riga resta larga quanto e' altrove
    from corpo import BO, SPESS
    from pittura import maschera_tratto
    for (x0, y0, x1, y1), curva, sp, davanti, dietro in (((346, 1756, 373, 1792), BO, SPESS["bo"], "corpo", "coda"),):
        tr = maschera_tratto(catmull(curva, 1.0), sp) > 0.5
        box = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        et[box & ink & tr & (et == PEZZI.index(dietro))] = PEZZI.index(davanti)
    # scaglie: lungo un contorno condiviso resta a volte al corpo un filo d'inchiostro largo 1-2 px (lo spessore
    # stimato e' un po' meno di quello vero). Un filo cosi', attaccato al contorno di un pezzo davanti, e' suo.
    fondo = PEZZI.index("fondo")
    sotto_ink = ink & (et >= corpo) & (et != fondo)
    g = np.hypot(*np.mgrid[-3:4, -3:4]) <= 2.6
    filo = sotto_ink & ~ndi.binary_opening(sotto_ink, structure=g) & (valore(a) < 70) & ~fisso   # nero vero, non le cuciture
    for nome in ("testa", "braccio_v", "gamba_v"):
        k = PEZZI.index(nome)
        m = filo & ndi.binary_dilation(ink & (et == k), iterations=2)
        et[m] = k
        filo &= ~m
    return ink, et, dist, spess


if __name__ == "__main__":
    a = carica()
    ink, et, dist, spess = pezzi(a)
    col = np.array([[255, 120, 90], [90, 200, 255], [120, 230, 120], [245, 225, 150], [255, 120, 230],
                    [150, 150, 255], [255, 190, 80], [255, 255, 255]], np.float32)
    vis = col[et] * np.where(ink, 0.45, 1.0)[..., None]
    salva(vis, "pezzi.png")
    for nome, box in {"spalla": (380, 1240, 620, 1480), "collo": (480, 1270, 800, 1400), "spalla-dx": (760, 1270, 960, 1420),
                      "mano": (360, 1540, 640, 1720), "mano-dx": (780, 1500, 960, 1700), "coda": (180, 1620, 420, 1820),
                      "piede": (350, 1640, 620, 1960), "piede-dx": (620, 1660, 880, 1920), "testa-sx": (180, 1100, 480, 1340),
                      "testa-dx": (760, 880, 1020, 1320)}.items():
        ingrandisci(vis, box, k=4 if (box[2] - box[0]) <= 240 else 3, nome=f"p-{nome}.png")
    for k, nome in enumerate(PEZZI):
        print(nome, int((et == k).sum()))
