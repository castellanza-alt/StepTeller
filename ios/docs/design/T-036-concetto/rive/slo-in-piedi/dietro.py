"""I pezzi che stanno dietro al corpo (coda, gamba lontana, braccio lontano), completati nella parte nascosta.

Ogni pezzo tiene i suoi pixel dove a riposo si vede; sotto i pezzi che lo coprono (e a ridosso dei loro contorni
neri, dove il colore porta il grigio di quei contorni) la pelle e' ridipinta continuando colore e sfumatura, e i
contorni proseguono disegnati con lo spessore misurato sull'immagine. Il braccio lontano e' completo: la meta'
che l'immagine non mostra (contorno interno, terzo artiglio, spalla tonda) e' inventata, cosi' si puo' alzare.
Le curve sono gli assi dei contorni, in coordinate dell'immagine intera.
"""
import numpy as np
from scipy import ndimage as ndi
from base import *
from pittura import CHINA, armonico, maschera_tratto, affina
from regioni import PEZZI
from corpo import profilo_riga, linee_sottili

G = ndi.gaussian_filter
f = np.float32
ORDINE = ["coda", "gamba_l", "braccio_l", "corpo", "gamba_v", "braccio_v", "testa"]

# --- coda: i due contorni proseguono sotto il guscio e sotto la gamba vicina ---
CD_SU = [(204, 1739), (212.9, 1734.4), (225.1, 1731.1), (237.5, 1726.1), (248.3, 1719.6), (255.2, 1713.3), (260.8, 1707.7)]
CD_SU_EST = [(269, 1700), (280, 1691), (292, 1682), (303, 1674.5)]
CD_GIU = [(250, 1781.5), (270, 1787), (290, 1789.6), (310, 1789.7), (330, 1787.3), (345, 1784.4), (355, 1781.6), (362, 1779.4)]
CD_GIU_EST = [(370, 1776.7), (380, 1772.6), (392, 1767), (406, 1759.5)]     # prosegue con la pendenza che ha al nodo
CD_FORMA = [(250, 1716), (262, 1706), (303, 1674.5), (345, 1686), (388, 1714), (406, 1759.5), (392, 1767), (380, 1772.6),
            (370, 1776.7), (362, 1779.4), (340, 1785.5), (300, 1780), (270, 1750)]
# --- gamba lontana: coscia tonda sotto il corpo ---
GL_SIN = [(653.0, 1872), (653.0, 1855), (653.3, 1843), (653.8, 1834), (654.2, 1825), (654.2, 1819), (653.9, 1813),
          (653.6, 1810), (652.9, 1807), (652.0, 1804), (651.2, 1801), (650.4, 1798)]
# sotto la pancia il contorno prosegue con l'inclinazione che ha dove sparisce (0,3-0,4 px per px verso sinistra),
# poi gira attorno alla coscia
GL_EST = [(649.0, 1794.5), (647.6, 1790), (646.2, 1784), (645.3, 1777), (645.2, 1769), (646.5, 1760), (650, 1750),
          (656.5, 1740), (666, 1727), (682, 1711), (703, 1694), (728, 1677), (754, 1663), (778, 1654), (797, 1651),
          (811, 1655), (821, 1664), (827.5, 1676)]
GL_DES = [(831.4, 1690), (833.4, 1700), (834.8, 1710), (836.5, 1720), (837.2, 1735), (837.3, 1750), (836.8, 1765),
          (834.5, 1780), (831, 1794)]
# --- braccio lontano ---
# Il contorno esterno e' lo stesso tratto del bordo destro del colletto, che in S0 passa dal corpo al braccio.
# La spalla nascosta e' un cerchio col centro nel perno, tangente a quel tratto in S0: quando il braccio ruota il
# contorno scorre lungo se stesso sotto la punta del colletto, senza gradini.
BL_FUORI = [(836.8, 1349.9), (838.0, 1355), (839.6, 1360), (841.6, 1364.5), (843.7, 1368.7), (846.3, 1371.5), (849.5, 1375),
            (854.5, 1380.6), (860.1, 1387.1), (865.4, 1393.5), (870.2, 1400.2), (875.3, 1406.6), (879.9, 1413.3),
            (884.6, 1419.9), (893.5, 1435), (902, 1450), (909, 1465), (916, 1480), (920.5, 1495), (924.5, 1510),
            (927, 1525), (928, 1540), (928, 1553)]
BL_S0 = np.array(BL_FUORI[0])
BL_T0 = np.array([0.2785, 0.9604])                                      # verso del tratto in S0 (scende lungo il colletto)
BL_N0 = np.array([BL_T0[1], -BL_T0[0]])                                 # normale verso fuori
BL_R = 52.0                                                             # raggio della spalla tonda
BL_C = BL_S0 - BL_R * BL_N0                                             # centro della spalla = perno del braccio
BL_DIN = np.array([0.62, 0.78])                                         # verso del contorno interno in cima
BL_T2 = BL_C - BL_R * np.array([BL_DIN[1], -BL_DIN[0]])
BL_DENTRO = [(790, 1454), (805, 1477), (814, 1501), (817.5, 1526), (817, 1551), (814.5, 1574), (812.5, 1588)]
# bordo sotto della mano: prosegue quello vero (centro 1603.8-1604.3, spessore 7.4 misurati tra x 864 e 882)
BL_FONDO = [(814.5, 1599), (822, 1602.2), (834, 1603.4), (846, 1603.7), (858, 1603.8), (866, 1603.9), (874, 1604.3)]
BL_ARTIGLIO = [(813.5, 1604), (815, 1610), (818, 1616), (823, 1620.5), (829, 1621.5), (835, 1620), (839, 1615),
               (841, 1609), (841.5, 1604)]
PERNO_BL = (float(BL_C[0]), float(BL_C[1]))


def arco(c, r, a0, a1, passo=1.0):
    n = max(2, int(abs(a1 - a0) * r / passo))
    t = np.linspace(a0, a1, n)
    return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], 1)


def curve_braccio():
    """Assi dei contorni del braccio lontano: (spalla, interno e fondo inventati, artiglio)."""
    ang = lambda p: np.arctan2(p[1] - BL_C[1], p[0] - BL_C[0])
    a1, a2 = ang(BL_S0), ang(BL_T2)
    if a2 > a1:
        a2 -= 2 * np.pi                      # da S0, in senso antiorario (sopra, poi a sinistra), alla tangente interna
    spalla = arco(BL_C, BL_R, a2, a1)        # percorsa verso S0, cosi' prosegue nel contorno vero
    dritto = np.array([BL_T2 + BL_DIN * s for s in np.arange(0, 31, 6.0)])
    interno = catmull([tuple(p) for p in dritto] + BL_DENTRO + BL_FONDO, 1.0)
    return spalla, interno, catmull(BL_ARTIGLIO, 1.0)


def _completa(a, ink, et, grado, nome, forma_est, tratti_veri, tratti_finti, sottili, raggio=8, tinte=()):
    """Pezzo dietro completo. forma_est: maschera (0..1) della parte nascosta; tratti_veri: [(curva, spessore_base)]
    contorni che l'immagine mostra, da seguire e prolungare; tratti_finti: [(curva, spessore)] contorni inventati.
    Restituisce (rgb, alfa, pulita)."""
    k = PEZZI.index(nome)
    M = et == k
    sopra = grado > ORDINE.index(nome)
    ink_sopra = ink & sopra
    Yl = (a @ np.array([0.299, 0.587, 0.114], f)).astype(f)
    nasc = sopra & (forma_est > 0.02)
    vic4 = ndi.binary_dilation(ink_sopra, iterations=4)
    vic8 = ndi.binary_dilation(ink_sopra, iterations=raggio)
    rifare = nasc | (M & (vic4 | (vic8 & ~ink & ~sottili)))
    rgb = a.copy()
    fonte = M & ~rifare & (ndi.distance_transform_edt(~ink) >= 6.0) & ~sottili
    armonico(rgb, rifare, fonte)
    for maschera, colore in tinte:                              # zone nascoste con un colore proprio
        m = (G(maschera, 1.0) * nasc)[..., None]
        rgb = rgb * (1 - m) + np.asarray(colore, f) * m
    pulita = rgb.copy()
    tr = np.zeros(et.shape, f)
    for curva, base in tratti_veri:
        c, sp = profilo_riga(curva, Yl, base)
        tr = np.maximum(tr, maschera_tratto(c, sp))
    for curva, sp in tratti_finti:
        tr = np.maximum(tr, maschera_tratto(curva, sp))
    den = ((pulita - CHINA) ** 2).sum(2)
    cop = np.clip(((pulita - a) * (pulita - CHINA)).sum(2) / np.maximum(den, 1.0), 0, 1)
    presso = ndi.binary_dilation(M & ink, iterations=3)
    larga = np.clip(ndi.maximum_filter(tr, size=3) * 2.5, 0, 1)
    wv = np.clip(ndi.distance_transform_edt(~ink_sopra) / 4.0 - 0.25, 0, 1).astype(f)
    sagoma = tr + wv * (larga - tr)
    china = np.zeros(et.shape, f)
    vis = M & rifare
    china[vis] = np.where(presso, np.minimum(cop, sagoma), 0.0)[vis]
    # fuori dal pezzo (sotto i pezzi davanti e a ridosso dei loro bordi): il contorno disegnato, col suo bordo
    # morbido intero; lungo i contorni veri ci pensa poi la misura dell'inchiostro in taglia.matta
    china[~M] = tr[~M]
    pelle = G((M | nasc).astype(f), 1.25)
    pelle = np.where(sopra, np.minimum(pelle, G(np.maximum(forma_est, M.astype(f)), 1.0)), pelle)
    alfa = china + (1 - china) * pelle
    pre = china[..., None] * CHINA + ((1 - china) * pelle)[..., None] * rgb
    out = np.where((alfa > 1e-4)[..., None], pre / np.maximum(alfa, 1e-4)[..., None], rgb)
    return out.astype(f), np.clip(alfa, 0, 1).astype(f), pulita, pelle.astype(f), china


def completa(a, ink, et, lab=None):
    grado = np.full(et.shape, -1, np.int32)
    for i, n_ in enumerate(PEZZI):
        if n_ in ORDINE:
            grado[et == i] = ORDINE.index(n_)
    V = valore(a)
    sottili = linee_sottili(V)
    out = {}
    # coda
    su = catmull(CD_SU + CD_SU_EST, 1.0); giu = catmull(CD_GIU + CD_GIU_EST, 1.0)
    out["coda"] = _completa(a, ink, et, grado, "coda", poligono(CD_FORMA), [(su, 10.0), (giu, 10.2)], [], sottili)
    # gamba lontana
    gl = catmull(GL_SIN + GL_EST + GL_DES, 1.0)
    forma = poligono([tuple(p) for p in catmull([GL_SIN[-1]] + GL_EST + [GL_DES[0]], 3.0)] + [(831, 1795), (650.4, 1798)])
    out["gamba_l"] = _completa(a, ink, et, grado, "gamba_l", forma, [(gl, 10.0)], [], sottili)
    # braccio lontano
    spalla, interno, artiglio = curve_braccio()
    fuori = np.vstack([spalla, catmull(BL_FUORI, 1.0)[1:]])
    limite = [tuple(p) for p in catmull(BL_FUORI, 3.0)] + [(926, 1570), (912, 1596), (880, 1604.3)]
    forma = poligono([tuple(p) for p in spalla[::3]] + limite + [tuple(p) for p in interno[::-3]])
    art = poligono([tuple(p) for p in artiglio[::2]])
    forma = np.maximum(forma, art)
    # l'interno dell'artiglio inventato ha il bianco di quelli veri
    zona = a[1606 - OY:1618 - OY, 870 - OX:892 - OX].reshape(-1, 3)
    bianco = np.median(zona[zona.max(1) > 170], 0)
    out["braccio_l"] = _completa(a, ink, et, grado, "braccio_l", forma, [(fuori, 10.5)],
                                 [(interno, np.concatenate([np.full(len(interno) - 80, 10.0), np.linspace(10.0, 7.4, 50), np.full(30, 7.4)])),
                                  (artiglio, 9.5)], sottili, tinte=[(art, bianco)])
    return out


if __name__ == "__main__":
    from regioni import pezzi_rifiniti
    from posa import foglio
    a = carica()
    ink, et, dist, spess = pezzi_rifiniti(a)
    r = completa(a, ink, et)
    blu = np.array([90, 150, 255], f)
    ims = []
    for nome, box, k in (("coda", (180, 1640, 440, 1820), 3), ("gamba_l", (620, 1620, 870, 1920), 3),
                         ("braccio_l", (720, 1300, 950, 1650), 3)):
        rgb, al = r[nome][:2]
        ims.append(ingrandisci(rgb * al[..., None] + blu * (1 - al[..., None]), box, k=k, passo=20))
    print(foglio(ims, "dietro.png", colonne=3))
