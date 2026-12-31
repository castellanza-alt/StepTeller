"""Il corpo (guscio, bordo, pancia) completo: ridipinge quello che testa, braccio vicino e gamba vicina nascondono.

Le curve qui sotto sono gli assi delle righe nere, misurati sull'immagine (coordinate dell'immagine intera).
"""
import numpy as np
from scipy import ndimage as ndi
from base import *
from pittura import *
from regioni import regioni, pezzi_rifiniti as pezzi, PEZZI

G = ndi.gaussian_filter

# bordo destro della fascia color sabbia: in alto sparisce sotto la testa, in mezzo e' il contorno del braccio,
# in basso il contorno della gamba
RB = [(522, 1226), (510, 1240), (500, 1254), (492, 1268), (486, 1280), (478, 1293), (472.5, 1305), (464.5, 1320), (456, 1335),
      (444, 1350), (434, 1365), (424.5, 1380), (415.5, 1395), (408, 1410), (403.5, 1425), (399, 1440), (396, 1455),
      (394, 1470), (393.5, 1485), (394, 1500), (396, 1515), (398.5, 1530), (400.9, 1545), (400.35, 1560), (399.9, 1575),
      (399, 1590), (397, 1605), (394.5, 1620), (390.5, 1635), (385, 1650), (378.5, 1665), (372.5, 1680), (368.5, 1695),
      (367.5, 1710), (368.5, 1725), (371, 1740), (373, 1755), (376, 1770), (380, 1781)]
# bordo sinistro del piastrone: dal nodo sotto l'ascella scende sotto il braccio, riappare sotto la mano, poi sotto la gamba
PL_ALTO = [(580.5, 1380), (568.5, 1395), (561.5, 1410), (556.5, 1425), (551, 1440), (546, 1451)]
# (sotto la mano la riga riemerge in diagonale, x 455 a y 1630, piega a x 452 verso y 1645 e torna a destra: misurata
# riga per riga; il tratto nascosto arriva li' con la stessa pendenza, altrimenti all'attacco resta uno scalino)
PL_BEZ = [(546, 1451), (522, 1516), (470.3, 1580), (455.3, 1630)]
PL_BASSO = [(455.3, 1630), (454.0, 1634), (452.6, 1638), (451.9, 1643), (451.9, 1648), (452.3, 1653), (453.3, 1658),
            (454.3, 1661.5), (455.5, 1665), (457, 1690), (459, 1720), (462, 1750), (466, 1778), (469, 1794)]
# fondo del corpo: riga del guscio che arriva dalla coda, passa sotto la gamba, riga della pancia tra le gambe
BO = [(325, 1742.5), (340, 1757.5), (355, 1767), (370, 1776), (385, 1783), (405, 1789), (430, 1793), (470, 1795),
      (510, 1795), (550, 1794), (580, 1792), (595, 1791.5), (610, 1791)]
# guscio sotto la testa: contorno esterno e confine tra rosso e fascia
# (fino a x 360 e' la riga che si vede, misurata; oltre prosegue sotto la testa con la stessa piega, che si
# addolcisce: a testa inclinata e' il primo tratto nascosto quello che esce, e deve continuare la riga senza scalino)
GUSCIO_SU = [(313.5, 1273), (323, 1265), (334, 1257), (347.5, 1248.3), (355.4, 1243.6), (362, 1240.1), (372, 1235.2),
             (390, 1227.2), (412, 1219.2), (438, 1211.6), (465, 1205.5)]
CONFINE_SU = [(404.5, 1312), (408, 1305), (411.5, 1297), (414.5, 1289), (418, 1281), (422, 1272), (427, 1262), (433, 1250),
              (441, 1238), (451, 1226), (462, 1214), (470, 1204)]
# spalla lontana: triangolino di fascia (bordo destro) e fianco del petto (riga A), che salgono sotto la testa
TRI_DX = [(836, 1346), (833.5, 1338), (830, 1330), (825.5, 1322), (820.5, 1314), (816, 1306), (811, 1296), (805, 1284),
          (798, 1270), (790, 1256)]
TRI_SX = [(776, 1317), (786, 1323), (797, 1330), (807.5, 1338), (817.5, 1346)]
A_SU = [(794, 1346), (789.5, 1338), (785, 1330), (780, 1322), (776, 1314), (771.5, 1306), (767, 1298), (762, 1290),
        (757, 1282), (752, 1274)]
# cuciture sottili delle piastre che finivano contro braccio e gamba: proseguono fino al bordo del piastrone
# (la 2 e' misurata sull'immagine fino all'artiglio, x 598: li' sale di un paio di pixel, e sotto la mano prosegue cosi')
CUCITURA2 = [(640, 1588.4), (634, 1588.15), (630, 1587.85), (626, 1587.3), (622, 1586.7), (618, 1586.15), (614, 1585.7),
             (610, 1585.15), (606, 1584.25), (602, 1583.7), (598, 1583.2), (585, 1582.0), (570, 1581.0), (540, 1579.7),
             (505, 1578.7), (480, 1578.1), (466, 1578)]
CUCITURA3 = [(600, 1730.5), (580, 1733.5), (565, 1736), (540, 1740.5), (510, 1745), (485, 1748), (461, 1749.5)]
# tratti (in y) dove il bordo della fascia e' il contorno di braccio e gamba. Il primo finisce dove il braccio si stacca
# dalla fascia (y 1552): piu' giu' la riga e' del corpo e si vede, e li' la riga nascosta deve coincidere con quella
CONDIVISA = [(1338, 1552), (1703, 1800)]
SPESS = {"rb": 11.2, "pl": 8.3, "bo": 10.4, "gus": 10.5, "conf": 10.5, "tdx": 9.5, "asu": 9.5, "tsx": 8.5}


def bezier(p, n=200):
    p = np.asarray(p, float)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]


def curva_pl():
    return np.vstack([catmull(PL_ALTO, 1.0), bezier(PL_BEZ, 260)[1:], catmull(PL_BASSO, 1.0)[1:]])


def scosta(c, tratti, quanto=2.0, rampa=22.0):
    """Sposta la curva verso destra (rispetto al verso di percorrenza in giu') nei tratti [y0, y1] dati, con rampe."""
    c = np.asarray(c, float).copy()
    t = np.gradient(c, axis=0)
    n = np.stack([t[:, 1], -t[:, 0]], 1) / np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]
    w = np.zeros(len(c))
    for y0, y1 in tratti:
        w = np.maximum(w, np.clip((c[:, 1] - y0) / rampa, 0, 1) * np.clip((y1 - c[:, 1]) / rampa, 0, 1))
    return c + n * (quanto * w)[:, None]


def larghezza_lungo(c, Y, semi=13.0, passo=0.25):
    """Larghezza (al 50%) e scarto del centro della riga scura che passa per ogni punto della curva, misurati
    nell'immagine lungo la normale. NaN dove la riga non e' isolata (nodi, fusioni con altre righe)."""
    c = np.asarray(c, float)
    t = np.gradient(c, axis=0)
    n = np.stack([t[:, 1], -t[:, 0]], 1) / np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]
    ts = np.arange(-semi, semi + passo / 2, passo)
    larg = np.full(len(c), np.nan); cen = np.full(len(c), np.nan)
    for i, (p, nn) in enumerate(zip(c, n)):
        xs = p[0] + ts * nn[0] - OX; ys = p[1] + ts * nn[1] - OY
        v = ndi.map_coordinates(Y, [ys, xs], order=1, mode="nearest")
        j0 = int(np.argmin(np.where(np.abs(ts) <= 4, v, 1e9)))
        lati = []
        for verso in (-1, 1):
            tratto = v[j0::verso][:int(12 / passo)]
            chiaro = float(tratto.max()); liv = (v[j0] + chiaro) / 2
            if chiaro - v[j0] < 60:
                break
            j = j0
            while 0 < j < len(v) - 1 and v[j] < liv:
                j += verso
            jp = j - verso
            lati.append(ts[jp] + (liv - v[jp]) / (v[j] - v[jp]) * (ts[j] - ts[jp]))
        if len(lati) == 2:
            larg[i] = lati[1] - lati[0]; cen[i] = (lati[0] + lati[1]) / 2
    return larg, cen, n


def profilo_riga(c, Y, base, tolleranza=1.3, escludi=(), valido=None, scarto=1.2, mediana=41, liscia=8.0):
    """Curva corretta e spessore punto per punto di una riga, dall'immagine: dove la misura non e' buona (nodi)
    si interpola dai tratti vicini. Lo spessore torna gia' pronto per maschera_tratto.
    `escludi`: tratti (in y) dove la misura non vale perche' la riga e' fusa con un'altra che se ne sta staccando.
    `valido`: maschera (immagine) di dove la riga e' del corpo e si vede; fuori (sotto un pezzo davanti) la curva
    prosegue con lo scarto e lo spessore dell'ultimo tratto misurato."""
    larg, cen, n = larghezza_lungo(c, Y)
    c = np.asarray(c, float)
    ok = np.isfinite(larg) & (np.abs(larg - base) < tolleranza) & (np.abs(cen) < scarto)
    for y0, y1 in escludi:
        ok &= ~((c[:, 1] >= y0) & (c[:, 1] <= y1))
    if valido is not None:
        xi = np.clip(np.round(c[:, 0]).astype(int) - OX, 0, LARG - 1); yi = np.clip(np.round(c[:, 1]).astype(int) - OY, 0, ALT - 1)
        ok &= valido[yi, xi]
    i = np.arange(len(c))
    if ok.sum() < 10:
        return c, np.full(len(c), base)
    L = np.interp(i, i[ok], larg[ok]); C_ = np.interp(i, i[ok], cen[ok])
    L = ndi.gaussian_filter1d(ndi.median_filter(L, size=mediana, mode="nearest"), liscia, mode="nearest")
    C_ = ndi.gaussian_filter1d(ndi.median_filter(C_, size=mediana, mode="nearest"), liscia, mode="nearest")
    return c + n * C_[:, None], L - 0.2


def linee_sottili(V):
    """Righe sottili e scure rispetto all'intorno (cuciture, pieghe): non devono fare da fonte di colore."""
    med = ndi.median_filter(V, size=17)
    return ndi.binary_dilation((med - V) > 12, iterations=2)


def semi_regioni(lab):
    def r(p):
        return lab[p[1] - OY, p[0] - OX]
    return {"pelle": [r((600, 1345)), r((420, 1614)), r((425, 1655))], "piastrone": [r((618, 1565))],
            "fascia": [r((348, 1523))], "triangolo": [r((806, 1323))], "guscio": [r((317, 1305))]}


def cucitura(a, punti, x0, x1):
    """Misura colore e spessore di una cucitura nel tratto visibile [x0, x1] e restituisce (colore, spessore, forza)."""
    P = np.asarray(punti, float)
    cols, fond, larg = [], [], []
    for x in range(int(x0), int(x1)):
        yc = np.interp(x, P[::-1, 0], P[::-1, 1])
        col = a[int(yc) - 9 - OY:int(yc) + 10 - OY, x - OX]
        v = col.max(1)
        i = int(np.argmin(v))
        bg = (col[:3].mean(0) + col[-3:].mean(0)) / 2
        cols.append(col[i]); fond.append(bg)
        meta = (v.min() + bg.max()) / 2
        larg.append(int((v < meta).sum()))
    c, b = np.mean(cols, 0), np.mean(fond, 0)
    return c, float(np.mean(larg)), b


def dipingi_corpo(a, ink, et, lab, alfe, diag=None):
    """Restituisce (rgb, alfa, pulita, noto, buco): il corpo completo, la sua maschera morbida e il corpo senza
    le righe ridisegnate (serve a misurare l'inchiostro dei pezzi che gli stanno sopra)."""
    f = np.float32
    M = {n: et == i for i, n in enumerate(PEZZI)}
    V = valore(a)
    yy, xx = np.indices(et.shape); yy = yy + OY; xx = xx + OX
    copre = M["testa"] | M["braccio_v"] | M["gamba_v"]
    atop = np.maximum(np.maximum(alfe["testa"][0], alfe["braccio_v"][0]), alfe["gamba_v"][0])
    ink_top = copre & ink
    # --- geometria ---
    rb = catmull(RB, 1.0); pl = curva_pl(); bo = catmull(BO, 1.0)
    # il bordo della fascia: centro e spessore seguiti sull'immagine (e' la stessa riga che fa da contorno a braccio
    # e gamba), cosi' la riga che resta al corpo, quando quelli si spostano, e' larga quanto l'originale
    Yl = (a @ np.array([0.299, 0.587, 0.114], f)).astype(f)
    fine = int(np.argmin(np.abs(rb[:, 1] - 1765)))
    # tra y 1535 e 1572 il contorno del braccio si sta staccando dalla fascia: la riga misurata li' e' la somma delle due
    rb_c, sp_rb = profilo_riga(rb[:fine], Yl, SPESS["rb"], escludi=[(1535, 1572)])
    rb = np.vstack([rb_c, rb[fine:] + (rb_c[-1] - rb[fine - 1])])
    sp_rb = np.concatenate([sp_rb, np.full(len(rb) - fine, sp_rb[-1])])
    rb_n = scosta(rb, CONDIVISA)            # la riga del corpo sotto i contorni di braccio e gamba
    # il bordo del piastrone: in alto e' largo 9 px, sotto la mano 7,4 e spostato di mezzo pixel. Misurato nei due
    # tratti che si vedono e raccordato sotto il braccio, cosi' la riga ridisegnata si attacca alle due senza scalino
    pl, sp_pl = profilo_riga(pl, Yl, SPESS["pl"])
    gus = catmull(GUSCIO_SU, 1.0); conf = catmull(CONFINE_SU, 1.0)
    tdx = catmull(TRI_DX, 1.0); asu = catmull(A_SU, 1.0); tsx = catmull(TRI_SX, 1.0)
    # le righe che salgono sotto la testa: centro e spessore misurati nel tratto che si vede (lontano dal nodo col
    # contorno della testa, dove la misura e' falsata), e la parte nascosta li prosegue. Cosi', a testa inclinata,
    # la riga che esce da sotto non fa scalino con quella che si vedeva gia'. (Sul valore: il rosso e' scuro di luce.)
    vede = M["corpo"] & (ndi.distance_transform_edt(~(M["testa"] & ink)) > 7.0)
    Vf = V.astype(f)
    sp_su = {}
    gus, sp_su["gus"] = profilo_riga(gus, Vf, SPESS["gus"], 2.4, valido=vede, scarto=2.2, mediana=9, liscia=3.0)
    conf, sp_su["conf"] = profilo_riga(conf, Vf, SPESS["conf"], 1.6, valido=vede, scarto=2.2, mediana=9, liscia=3.0)
    tdx, sp_su["tdx"] = profilo_riga(tdx, Vf, SPESS["tdx"], 1.6, valido=vede, scarto=2.2, mediana=9, liscia=3.0)
    SIN, DES, SU, GIU = 0, 1200, 600, 2100
    L = lambda c: [tuple(p) for p in c]
    des_pl = poligono(L(pl) + [(DES, pl[-1][1]), (DES, pl[0][1])]) > 0.5
    sin_rb = poligono(L(rb) + [(SIN, rb[-1][1]), (SIN, rb[0][1])]) > 0.5
    sopra_bo = poligono(L(bo) + [(bo[-1][0], SU), (bo[0][0], SU)]) > 0.5
    tetto = L(gus) + [(520, 1200), (640, 1205), (740, 1222), (790, 1256)] + L(tdx[::-1])
    sotto_tetto = poligono(tetto + [(DES, 1346), (DES, GIU), (SIN, GIU), (SIN, 1273)]) > 0.5
    sin_conf = poligono(L(conf) + [(SIN, conf[-1][1]), (SIN, conf[0][1])]) > 0.5
    tri = poligono(L(asu) + L(tdx[::-1])) > 0.5
    # --- cosa del corpo e' certo e cosa va rifatto ---
    # da rifare: sotto i pezzi davanti (dove sono opachi) e a ridosso dei loro contorni neri, dove il colore del corpo
    # porta il grigio dell'antialias di quei contorni (resterebbe un'ombra della riga quando il pezzo si sposta)
    sottili = linee_sottili(V)
    # (distanze vere, non a passi di scacchiera: lungo un contorno in diagonale 8 passi sono meno di 6 px, e l'alone
    # che restava oltre faceva da fantasma del contorno quando il pezzo si sposta)
    d_top = ndi.distance_transform_edt(~ink_top)
    vicino4 = d_top <= 4.0
    vicino8 = d_top <= 8.0
    # nel vano tra due contorni vicini (tra due artigli) l'alone dei due si somma e arriva oltre gli 8 px
    vicino8 |= G(ink_top.astype(f), 5.0) > 0.04
    # righe sottili vere: quelle che proseguono lontano dai pezzi davanti. Una macchia scura tutta a ridosso di un
    # contorno (l'alone tra due artigli, per dire) non e' una riga: va rifatta come il resto
    ls, _ = ndi.label(sottili & ~ink)
    lontano = ~ndi.binary_dilation(ink_top, iterations=13)
    vere = np.isin(ls, np.unique(ls[lontano & (ls > 0)])) & (ls > 0)
    ignoto = (atop >= 0.9) | vicino4 | (vicino8 & ~ink & ~vere)
    ignoto |= ndi.binary_dilation(sottili & copre, iterations=5) & (atop > 0.02)
    ignoto |= (poligono([(419, 1664), (448, 1664), (448, 1677), (419, 1677)]) > 0.5)   # riga sottile in cima alla gamba
    presso_pz = lambda nome: ndi.distance_transform_edt(~M[nome]) <= 12.0      # (piu' larga della banda da rifare)
    zt = presso_pz("testa") & sotto_tetto & (yy > 1190)
    zg = presso_pz("gamba_v") & sopra_bo
    zb = presso_pz("braccio_v")
    buco = ignoto & (zt | zg | zb) & (M["corpo"] | copre)
    noto = (M["corpo"] | (copre & (atop < 0.9))) & ~ignoto
    pulito = (ndi.distance_transform_edt(~ink) >= 6.0) & ~sottili
    reg = semi_regioni(lab)
    rgb = a.copy()
    # --- materiali ---
    mat = np.zeros(et.shape, np.uint8)       # 1 pelle, 2 piastrone, 3 fascia, 4 guscio, 5 triangolo
    mat[buco] = 1
    mat[buco & des_pl] = 2
    mat[buco & sin_rb] = 3
    mat[buco & sin_rb & sin_conf] = 4
    mat[buco & tri] = 5
    fonti = {1: (np.isin(lab, reg["pelle"]) | (copre & (atop < 0.9))), 2: np.isin(lab, reg["piastrone"]),
             3: np.isin(lab, reg["fascia"]), 4: np.isin(lab, reg["guscio"]), 5: np.isin(lab, reg["triangolo"])}
    for cod in (1, 2, 3, 4, 5):
        armonico(rgb, mat == cod, fonti[cod] & noto & pulito)
    # --- particolari sottili (cuciture della fascia, pieghe) che arrivano fino ai pezzi davanti ---
    # Nella fascia a ridosso dei contorni il colore e' rifatto pulito, e cosi' le righe sottili del corpo finirebbero
    # mozze qualche pixel prima. Si prende il particolare (differenza dal fondo locale) appena fuori dalla fascia
    # e lo si prolunga dentro, dritto verso il contorno e per qualche pixel sotto.
    dtop = ndi.distance_transform_edt(~ink_top)
    med = np.stack([ndi.median_filter(a[..., c], size=17) for c in range(3)], 2)
    part = (a - med) * G(sottili.astype(f), 1.0)[..., None]
    nero = V < 70                                          # le righe nere vere (le cuciture sono piu' chiare)
    anello = M["corpo"] & ~buco & vere & (dtop > 4) & (dtop <= 9) & (ndi.distance_transform_edt(~nero) >= 4)
    if anello.any():
        dS, (iy, ix) = ndi.distance_transform_edt(~anello, return_indices=True)
        peso = np.clip((12.0 - dS) / 5.0, 0, 1).astype(f) * buco
        est = part[iy, ix] * peso[..., None]
        est = np.minimum(est, 0.0)                        # solo scurimenti (le righe), mai schiarite
        rgb = np.clip(rgb + est, 0, 255)
    # --- righe nere, solo dentro la zona rifatta ---
    # Dove il corpo e' nascosto la riga e' disegnata (quella della fascia spostata di 2 px sotto i contorni condivisi,
    # perche' a riposo non sporga); dove il corpo si vede, a ridosso dei pezzi davanti, l'inchiostro e' quello
    # dell'immagine misurato pixel per pixel, dentro la sagoma della riga vera: i raccordi dei nodi restano fuori.
    pulita = rgb.copy()

    def insieme(curva_rb):
        t = np.zeros(et.shape, f)
        for punti, nome in ((curva_rb, "rb"), (pl, "pl"), (bo, "bo"), (gus, "gus"), (conf, "conf"), (tdx, "tdx"),
                            (asu, "asu"), (tsx, "tsx")):
            t = np.maximum(t, maschera_tratto(punti, sp_rb if nome == "rb" else sp_pl if nome == "pl" else
                                              sp_su.get(nome, SPESS[nome])))
        return t

    tratti_n = insieme(rb_n); tratti_v = insieme(rb)
    den = ((pulita - CHINA) ** 2).sum(2)
    cop = np.clip(((pulita - a) * (pulita - CHINA)).sum(2) / np.maximum(den, 1.0), 0, 1)
    # (fino a 6 px dall'inchiostro del corpo: con 3, dove una riga del corpo esce da sotto un contorno, il suo fianco
    # restava mozzo lungo il confine tra i pezzi e a pezzo spostato si vedeva una scheggia chiara)
    presso = ndi.distance_transform_edt(~(M["corpo"] & ink)) <= 6.0
    visibile = M["corpo"] & buco
    nascosto = buco & ~M["corpo"]
    # sotto i pezzi davanti, appena fuori dalla sagoma del corpo: la meta' esterna delle righe di bordo
    zsfum = np.maximum(np.maximum(alfe["testa"][1], alfe["braccio_v"][1]), alfe["gamba_v"][1])
    orlo = copre & ~buco & ~((atop < 0.9) & (zsfum > 0.05)) & ndi.binary_dilation(buco, iterations=8)
    # sagoma entro cui vale l'inchiostro misurato: larga 1-2 px piu' della riga, ma a ridosso dei contorni dei pezzi
    # davanti (dove il grigio e' il loro bordo) stretta quanto la riga disegnata
    larga = np.clip(ndi.maximum_filter(tratti_v, size=3) * 2.5, 0, 1)
    wv = np.clip(ndi.distance_transform_edt(~ink_top) / 4.0 - 0.25, 0, 1).astype(f)
    sagoma = tratti_v + wv * (larga - tratti_v)
    china = np.zeros(et.shape, f)
    china[visibile] = np.where(presso, np.minimum(cop, sagoma), 0.0)[visibile]
    # sotto i pezzi: la riga spostata; accanto all'inchiostro visibile del corpo anche quella vera (li' sopra c'e'
    # comunque il nero del pezzo davanti), cosi' tra parte visibile e parte nascosta non resta una fessura
    # (peso morbido: 1 fino a 4 px dall'inchiostro visibile, 0 da 9 in poi; un bordo netto lascerebbe un filo chiaro)
    accanto = np.clip((9.0 - ndi.distance_transform_edt(~(M["corpo"] & ink))) / 5.0, 0, 1).astype(f)
    nasc = np.maximum(tratti_n, tratti_v * accanto)
    china[nascosto] = nasc[nascosto]
    china[orlo] = nasc[orlo]
    rgb[orlo] = CHINA
    # appena fuori dalla sagoma del corpo, dove una sua riga di contorno arriva contro il contorno di un pezzo davanti
    # (il guscio e il triangolo della spalla contro la testa): li' il bordo della riga non si puo' misurare (il grigio
    # e' anche dell'altro contorno) e la sola sagoma lo lasciava piu' stretto di un pixel, una tacca nel bordo quando
    # il pezzo davanti si sposta. Vale il tratto disegnato, che prosegue la riga misurata
    fuori_presso = M["fondo"] & presso & (d_top <= 6.0)
    china[fuori_presso] = (tratti_v * np.clip((6.0 - d_top) / 2.0, 0, 1))[fuori_presso]
    rgb[fuori_presso] = CHINA
    # i pixel sotto il bordo morbido di un pezzo davanti che nessuna regola qui sopra ha preso (fuori dalle zone
    # rifatte e fuori dall'orlo: il punto dove la riga del guscio entra sotto il contorno della testa). Li' la riga
    # prosegue piena come sotto il resto del pezzo; senza, l'alfa del corpo era quello della sola sagoma e nel nodo
    # restava un pixel mezzo trasparente (un puntino grigio in mezzo al nero, anche a riposo)
    resto = presso & (atop > 0.02) & ~(visibile | nascosto | orlo | fuori_presso)
    china[resto] = np.maximum(china, nasc)[resto]
    if diag is not None:
        diag["resto"] = resto & (nasc > 0.05)
    stendi(rgb, china, CHINA)
    # --- cuciture: stessa regola, col loro colore ---
    for punti, (x0, x1) in ((CUCITURA2, (606, 640)), (CUCITURA3, (570, 600))):
        col, larg, bg = cucitura(a, punti, x0, x1)
        c = catmull(punti, 1.0)
        m = maschera_tratto(c, larg + 0.2, morbido=1.1) * G(des_pl.astype(f), 1.0)     # la cucitura finisce al bordo del piastrone
        den = ((pulita - col) ** 2).sum(2)
        cc = np.clip(((pulita - a) * (pulita - col)).sum(2) / np.maximum(den, 1.0), 0, 1)
        mm = np.zeros(et.shape, f)
        # dove il corpo si vede vale l'inchiostro misurato; ma a ridosso dei contorni dei pezzi davanti quel grigio e'
        # il loro bordo (resterebbe una sbavatura quando il pezzo si sposta): li' vale la riga disegnata
        mis = np.minimum(cc, np.clip(ndi.maximum_filter(m, size=3) * 2.5, 0, 1))
        lontano_top = np.clip((dtop - 3.0) / 4.0, 0, 1).astype(f)
        mm[visibile] = (lontano_top * mis + (1 - lontano_top) * m)[visibile]
        mm[nascosto] = m[nascosto]
        stendi(rgb, mm * (1 - china), col)
    alfa = np.maximum(G((M["corpo"] | buco | noto).astype(f), 1.25), china)
    if diag is not None:
        diag.update(tratti_n=tratti_n, tratti_v=tratti_v, china=china, visibile=visibile, nascosto=nascosto, orlo=orlo,
                    accanto=accanto, cop=cop, sagoma=sagoma, presso=presso, mat=mat, ignoto=ignoto, atop=atop,
                    gus=gus, conf=conf, tdx=tdx, sp_gus=sp_su["gus"], sp_conf=sp_su["conf"], sp_tdx=sp_su["tdx"])
    return rgb, np.clip(alfa, 0, 1), pulita, noto, buco


if __name__ == "__main__":
    from maschere import davanti
    a = carica()
    ink, et, dist, spess = pezzi(a)
    _, _, lab, n = regioni(a)
    alfe = davanti(ink, et)
    rgb, alfa, pulita, noto, buco = dipingi_corpo(a, ink, et, lab, alfe)
    verde = np.array([150, 190, 150], np.float32)
    vis = rgb * alfa[..., None] + verde * (1 - alfa[..., None])
    salva(vis, "corpo-prova.png")
    from PIL import Image
    A = ingrandisci(vis, (340, 1280, 640, 1700), k=2, passo=20)
    B = ingrandisci(vis, (330, 1600, 640, 1840), k=2, passo=20)
    C = ingrandisci(vis, (280, 1180, 880, 1400), k=2, passo=20)
    fo = Image.new("RGB", (A.width + B.width + 10, max(A.height, B.height) + C.height + 10), (60, 60, 60))
    fo.paste(A, (0, 0)); fo.paste(B, (A.width + 10, 0)); fo.paste(C, (0, max(A.height, B.height) + 10))
    fo.save(f"{TMP}/studio/c1.png"); print(fo.size)
    for nome, pts, r in (("c2", CUCITURA2, (606, 640)), ("c3", CUCITURA3, (570, 600))):
        col, larg, bg = cucitura(a, pts, *r); print(nome, np.round(col), round(larg, 1), np.round(bg))
