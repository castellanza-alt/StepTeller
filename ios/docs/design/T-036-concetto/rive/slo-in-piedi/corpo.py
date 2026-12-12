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
      (394, 1470), (393.5, 1485), (394, 1500), (396, 1515), (398.5, 1530), (401, 1545), (401, 1560), (400, 1575),
      (399, 1590), (397, 1605), (394.5, 1620), (390.5, 1635), (385, 1650), (378.5, 1665), (372.5, 1680), (368.5, 1695),
      (367.5, 1710), (368.5, 1725), (371, 1740), (373, 1755), (376, 1770), (380, 1781)]
# bordo sinistro del piastrone: dal nodo sotto l'ascella scende sotto il braccio, riappare sotto la mano, poi sotto la gamba
PL_ALTO = [(580.5, 1380), (568.5, 1395), (561.5, 1410), (556.5, 1425), (551, 1440), (546, 1451)]
PL_BEZ = [(546, 1451), (522, 1516), (456, 1565), (453, 1632)]
PL_BASSO = [(453, 1635), (452.5, 1650), (455.5, 1665), (457, 1690), (459, 1720), (462, 1750), (466, 1778), (469, 1794)]
# fondo del corpo: riga del guscio che arriva dalla coda, passa sotto la gamba, riga della pancia tra le gambe
BO = [(325, 1742.5), (340, 1757.5), (355, 1767), (370, 1776), (385, 1783), (405, 1789), (430, 1793), (470, 1795),
      (510, 1795), (550, 1794), (580, 1792), (595, 1791.5), (610, 1791)]
# guscio sotto la testa: contorno esterno e confine tra rosso e fascia
GUSCIO_SU = [(313.5, 1273), (323, 1265), (334, 1257), (347.5, 1249), (358, 1241), (372, 1232), (390, 1222), (412, 1213),
             (438, 1206), (465, 1202)]
CONFINE_SU = [(404.5, 1312), (408, 1305), (411.5, 1297), (414.5, 1289), (418, 1281), (422, 1272), (427, 1262), (433, 1250),
              (441, 1238), (451, 1226), (462, 1214), (470, 1204)]
# spalla lontana: triangolino di fascia (bordo destro) e fianco del petto (riga A), che salgono sotto la testa
TRI_DX = [(836, 1346), (833.5, 1338), (830, 1330), (825.5, 1322), (820.5, 1314), (816, 1306), (811, 1296), (805, 1284),
          (798, 1270), (790, 1256)]
TRI_SX = [(776, 1317), (786, 1323), (797, 1330), (807.5, 1338), (817.5, 1346)]
A_SU = [(794, 1346), (789.5, 1338), (785, 1330), (780, 1322), (776, 1314), (771.5, 1306), (767, 1298), (762, 1290),
        (757, 1282), (752, 1274)]
# cuciture sottili delle piastre che finivano contro braccio e gamba: proseguono fino al bordo del piastrone
CUCITURA2 = [(640, 1588.5), (620, 1587.3), (600, 1586), (570, 1583.8), (540, 1581.5), (505, 1579.5), (480, 1578.3), (466, 1578)]
CUCITURA3 = [(600, 1730.5), (580, 1733.5), (565, 1736), (540, 1740.5), (510, 1745), (485, 1748), (461, 1749.5)]
CONDIVISA = [(1338, 1572), (1703, 1800)]      # tratti (in y) dove il bordo della fascia e' il contorno di braccio e gamba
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


def profilo_riga(c, Y, base, tolleranza=1.3):
    """Curva corretta e spessore punto per punto di una riga, dall'immagine: dove la misura non e' buona (nodi)
    si interpola dai tratti vicini. Lo spessore torna gia' pronto per maschera_tratto."""
    larg, cen, n = larghezza_lungo(c, Y)
    ok = np.isfinite(larg) & (np.abs(larg - base) < tolleranza) & (np.abs(cen) < 1.2)
    i = np.arange(len(c))
    if ok.sum() < 10:
        return np.asarray(c, float), np.full(len(c), base)
    L = np.interp(i, i[ok], larg[ok]); C_ = np.interp(i, i[ok], cen[ok])
    L = ndi.gaussian_filter1d(ndi.median_filter(L, size=41, mode="nearest"), 8, mode="nearest")
    C_ = ndi.gaussian_filter1d(ndi.median_filter(C_, size=41, mode="nearest"), 8, mode="nearest")
    return np.asarray(c, float) + n * C_[:, None], L - 0.2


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


def dipingi_corpo(a, ink, et, lab, alfe):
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
    rb_c, sp_rb = profilo_riga(rb[:fine], Yl, SPESS["rb"])
    rb = np.vstack([rb_c, rb[fine:] + (rb_c[-1] - rb[fine - 1])])
    sp_rb = np.concatenate([sp_rb, np.full(len(rb) - fine, sp_rb[-1])])
    rb_n = scosta(rb, CONDIVISA)            # la riga del corpo sotto i contorni di braccio e gamba
    gus = catmull(GUSCIO_SU, 1.0); conf = catmull(CONFINE_SU, 1.0)
    tdx = catmull(TRI_DX, 1.0); asu = catmull(A_SU, 1.0); tsx = catmull(TRI_SX, 1.0)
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
    vicino4 = ndi.binary_dilation(ink_top, iterations=4)
    vicino8 = ndi.binary_dilation(ink_top, iterations=8)
    # righe sottili vere: quelle che proseguono lontano dai pezzi davanti. Una macchia scura tutta a ridosso di un
    # contorno (l'alone tra due artigli, per dire) non e' una riga: va rifatta come il resto
    ls, _ = ndi.label(sottili & ~ink)
    lontano = ~ndi.binary_dilation(ink_top, iterations=13)
    vere = np.isin(ls, np.unique(ls[lontano & (ls > 0)])) & (ls > 0)
    ignoto = (atop >= 0.9) | vicino4 | (vicino8 & ~ink & ~vere)
    ignoto |= ndi.binary_dilation(sottili & copre, iterations=5) & (atop > 0.02)
    ignoto |= (poligono([(419, 1664), (448, 1664), (448, 1677), (419, 1677)]) > 0.5)   # riga sottile in cima alla gamba
    zt = ndi.binary_dilation(M["testa"], iterations=10) & sotto_tetto & (yy > 1190)
    zg = ndi.binary_dilation(M["gamba_v"], iterations=10) & sopra_bo
    zb = ndi.binary_dilation(M["braccio_v"], iterations=10)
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
            t = np.maximum(t, maschera_tratto(punti, sp_rb if nome == "rb" else SPESS[nome]))
        return t

    tratti_n = insieme(rb_n); tratti_v = insieme(rb)
    den = ((pulita - CHINA) ** 2).sum(2)
    cop = np.clip(((pulita - a) * (pulita - CHINA)).sum(2) / np.maximum(den, 1.0), 0, 1)
    presso = ndi.binary_dilation(M["corpo"] & ink, iterations=3)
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
    stendi(rgb, china, CHINA)
    # --- cuciture: stessa regola, col loro colore ---
    for punti, (x0, x1) in ((CUCITURA2, (606, 640)), (CUCITURA3, (570, 600))):
        col, larg, bg = cucitura(a, punti, x0, x1)
        col = col - (bg - col) * 0.15
        c = catmull(punti, 1.0)
        m = maschera_tratto(c, larg + 0.6, morbido=1.1)
        den = ((pulita - col) ** 2).sum(2)
        cc = np.clip(((pulita - a) * (pulita - col)).sum(2) / np.maximum(den, 1.0), 0, 1)
        mm = np.zeros(et.shape, f)
        mm[visibile] = np.minimum(cc, np.clip(ndi.maximum_filter(m, size=3) * 2.5, 0, 1))[visibile]
        mm[nascosto] = m[nascosto]
        stendi(rgb, mm * (1 - china), col)
    alfa = np.maximum(G((M["corpo"] | buco | noto).astype(f), 1.25), china)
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
