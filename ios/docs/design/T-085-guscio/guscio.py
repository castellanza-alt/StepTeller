"""Il guscio posato di Slo (T-085), disegnato a mano come forme: due pezzi rigidi, uno dietro e uno davanti alla testa vera di Slo.
L'arco del bordo e' appena piu' largo della testa: quando le sta sopra la cima, davanti o dietro e' uguale, ed e' li' che si cambia ordine.
Unita': px dell'immagine di Slo (0,1375 punti), terra a y = 1280. python guscio.py <uscita> : scrive i pezzi nelle tre luci e pezzi.json"""
import json, os, sys
sys.dont_write_bytecode = True
S_ = "/Volumes/SSD/Temp/NEAT/t077/sorgenti/ios/docs/design/"
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), S_ + "T-037-primo-avvio/animato", S_ + "T-036-concetto/rive/slo-in-piedi"]
import numpy as np
import cv2
from PIL import Image

INK = np.array([13, 13, 13], np.float32) / 255
K = 2.0                                                   # px d'immagine per px di Slo mentre si disegna
X0, Y0, X1, Y1 = -140, 540, 1120, 1340                    # la tela
W, H = int((X1 - X0) * K), int((Y1 - Y0) * K)
TESTA_D, TESTA_R = (0.0, 552.0), 4.0                      # dove sta la testa quando dorme, rispetto a quando e' in piedi, e quanto e' piegata
CX, CY, RX, RY, NE = 600.0, 1215.0, 392.0, 356.0, 2.4     # l'apertura: un arco un poco squadrato, piu' largo della testa
BORDO = 56.0                                              # larghezza del bordo crema
col = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); PX, PY = XX / K + X0, YY / K + Y0


def morbida(p, n=24, chiusa=False):
    p = np.asarray(p, float); q = np.vstack([p[-1:], p, p[:2]]) if chiusa else np.vstack([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]]); o = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = q[i - 1:i + 3]
        o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + ([] if chiusa else [p[-1:]]))


def _q(p):
    return np.round((np.asarray(p, float) - (X0, Y0)) * K * 16).astype(np.int32)


def pieno(p):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [_q(p)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255


def linea(p, w, chiusa=False):
    m = np.zeros((H, W), np.uint8); cv2.polylines(m, [_q(p)], chiusa, 255, max(1, int(round(w * K))), cv2.LINE_AA, 4); return m.astype(np.float32) / 255


sfoca = lambda m, s: cv2.GaussianBlur(m, (0, 0), s * K)
passa = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1)
liscio = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(passa(a, b, x))


def sopra(o, c, m):
    """c: colore o immagine; m: maschera. o: RGBA non premoltiplicato con alfa a parte."""
    m = m[..., None]; a = o[..., 3:]; na = m + a * (1 - m); o[..., :3] = np.where(na > 1e-5, (c * m + o[..., :3] * a * (1 - m)) / np.maximum(na, 1e-5), 0); o[..., 3:] = na


def arco(dr, a0=0, a1=180, n=160):
    """L'arco del bordo, allargato di dr."""
    t = np.radians(np.linspace(a1, a0, n)); c, s = np.cos(t), np.sin(t); return np.stack([CX + (RX + dr) * np.sign(c) * np.abs(c) ** (2 / NE), CY - (RY + dr) * np.abs(s) ** (2 / NE)], 1)


# --- profili
CUPOLA = morbida([(-84, 1140), (-80, 1030), (-40, 890), (56, 756), (206, 660), (396, 610), (590, 602), (772, 640), (916, 730), (1010, 862), (1052, 1010), (1062, 1150)])
# bordo: fuori (confine col rosso) e dentro (l'apertura)
FUORI = np.vstack([morbida([(-84, 1140), (-44, 1180), (14, 1196), (76, 1182), (122, 1150), (150, 1114), arco(BORDO, 20, 166)[0]])[:-1], arco(BORDO, 20, 166), morbida([arco(BORDO, 20, 158)[-1], (1050, 1090), (1062, 1150)])[1:]])
DENTRO = np.vstack([morbida([(-84, 1146), (-79, 1206), (-34, 1250), (44, 1272), (124, 1276), (180, 1262), (206, 1226)])[:-1], arco(0)])
PIEDE_D = morbida([(CX + RX, CY), (994, 1246), (1016, 1266), (1044, 1258), (1062, 1220), (1062, 1150)])
# scaglie: vertici e lati, il disegno del guscio che porta sulla schiena
A, B, C, D, E_, F = (420, 832), (366, 744), (456, 668), (650, 664), (762, 730), (764, 826)
G, Hh, J, Kk, M_ = (190, 784), (76, 936), (-18, 974), (6, 1194), (896, 806)
SCAGLIE = [[A, B, C, D, E_, F], [C, (424, 604)], [D, (684, 614)], [B, G, (142, 690)], [G, Hh, (176, 1062)], [Hh, J, (-76, 944)], [J, Kk], [E_, M_, (950, 766)], [M_, (908, 912)], [(986, 1010), (1050, 996)]]


def rosso():
    m = np.clip(pieno(np.vstack([CUPOLA, FUORI[::-1]])), 0, 1); return m


def davanti():
    o = np.zeros((H, W, 4), np.float32); red = rosso(); ln = np.zeros((H, W), np.float32)
    for s in SCAGLIE:
        ln = np.maximum(ln, linea(morbida(s, 10) if len(s) == 2 else np.asarray(s, float), 7.5))
    # celle: distanza dai lati, poi smusso con la luce da in alto a sinistra
    dentro = ((red > .5) & (ln < .5) & (linea(FUORI, 10) < .5) & (linea(CUPOLA, 10) < .5)).astype(np.uint8); n, lab = cv2.connectedComponents(dentro, connectivity=4)
    dist = cv2.distanceTransform(dentro, cv2.DIST_L2, 5) / K; ds = sfoca(dist, 3.5); gx, gy = cv2.Sobel(ds, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(ds, cv2.CV_32F, 0, 1) / 8
    nn = np.hypot(gx, gy) + 1e-3; verso = (gx * -.62 + gy * -.78) / nn                 # +1: lato della scaglia rivolto alla luce
    base = np.zeros((H, W, 3), np.float32) + col("DE2320")
    for i in range(1, n):
        c = lab == i
        if c.sum() < 300:
            continue
        mx = dist[c].max(); u = np.clip(dist / mx, 0, 1); q = liscio(.05, .8, u)[..., None]; v = col("C21C1E") * (1 - q) + col("EC2724") * q; base = np.where(c[..., None], v, base)
    smusso = liscio(3, 9, dist) * (1 - liscio(14, 30, dist)); chiaro = sfoca(smusso * np.clip(-verso, 0, 1), 3.0) * .60; scuro = sfoca((1 - liscio(4, 30, dist)) * np.clip(verso, 0, 1), 4) * .42
    base = 1 - (1 - base) * (1 - col("FF8A7C") * chiaro[..., None]); base = base * (1 - scuro[..., None] * (1 - col("8A1418")))
    # volume della cupola: luce in alto a sinistra, ombra in basso e lungo il bordo
    r = np.hypot((PX - 330) / 760, (PY - 700) / 620); buio = liscio(.35, 1.05, r); base = base * (1 - .42 * buio[..., None] * (1 - col("70101A")))
    lucido = np.exp(-(((PX - 285) * .92 + (PY - 700) * .38) / 95) ** 2 - ((-(PX - 285) * .38 + (PY - 700) * .92) / 30) ** 2); base = 1 - (1 - base) * (1 - .30 * lucido[..., None])
    vic = sfoca(pieno(np.vstack([FUORI, DENTRO[::-1]])), 15); base = base * (1 - .38 * np.clip(vic * 1.7, 0, 1)[..., None])
    sopra(o, base, red); sopra(o, col("2B0B0C"), ln * red)
    # bordo crema
    bo = pieno(np.vstack([FUORI, PIEDE_D[::-1], DENTRO[::-1]])); lf, ld = linea(FUORI, 2), linea(np.vstack([DENTRO, PIEDE_D]), 2)
    df, dd = [cv2.distanceTransform((l < .5).astype(np.uint8), cv2.DIST_L2, 5) / K for l in (lf, ld)]; t = df / np.maximum(df + dd, 1e-3)
    c = col("EAD9A2") * np.ones((H, W, 1), np.float32); hi = np.exp(-((t - .30) / .17) ** 2)[..., None]; c = c * (1 - .85 * hi) + col("FFF7DC") * .85 * hi; sh = liscio(.52, 1.0, t)[..., None]; c = c * (1 - .72 * sh) + col("AE8E57") * .72 * sh
    bb = liscio(1090, 1272, PY)[..., None] * .30; c = c * (1 - bb) + col("9A7C4C") * bb
    # tacche del bordo
    tac = np.zeros((H, W), np.float32)
    for g in (158, 136, 113, 90, 67, 44, 22):
        a = np.radians(g); w = np.linspace(4, BORDO - 4, 12); p = np.stack([arco(q, g, g, 1)[0] for q in w]) + np.stack([5 * np.sin(np.pi * w / BORDO) * np.sin(a), 0 * w], 1); tac = np.maximum(tac, linea(p, 4.2))
    for p in ([(-26, 1190), (-42, 1240)], [(58, 1192), (56, 1270)]):
        tac = np.maximum(tac, linea(p, 4.2))
    c = c * (1 - .16 * sfoca(tac, 7)[..., None] * 2)
    sopra(o, c, bo); sopra(o, col("6B5231"), tac * bo * .9)
    for p, w in ((FUORI, 9.5), (np.vstack([DENTRO, PIEDE_D]), 10.5), (CUPOLA, 10.5), ([(-84, 1132), (-84, 1150)], 10.5)):
        sopra(o, INK, linea(p, w))
    return o


def interno():
    """Il buio caldo dentro il guscio: una copia sta ferma e una segue il guscio, cosi' quando si alza non si vede lo sfondo."""
    o = np.zeros((H, W, 4), np.float32); ap = pieno(np.vstack([arco(24), [(CX + RX + 24, 1240), (CX - RX - 24, 1240)]])); g = liscio(860, 1240, PY)[..., None]
    sopra(o, col("2A1513") * (1 - g) + col("4A2A20") * g, ap); return o


def labbro():
    """Il davanti della pancia, per terra: ci poggia il mento."""
    o = np.zeros((H, W, 4), np.float32)
    la = morbida([(170, 1226), (360, 1206), (600, 1202), (840, 1206), (1014, 1222), (1018, 1256), (900, 1280), (600, 1292), (290, 1284), (164, 1262)], chiusa=True); m = pieno(la)
    v = liscio(1200, 1292, PY)[..., None]; c = col("F6E9C6") * (1 - v) + col("CDB07C") * v; sopra(o, c, m)
    for p in ([(440, 1204), (428, 1290)], [(760, 1204), (772, 1288)], [(276, 1214), (258, 1282)], [(916, 1212), (932, 1276)]):
        sopra(o, col("6B5231"), linea(p, 4.2) * m)
    sopra(o, INK, linea(la, 10.5, True)); return o


ROSSO_S, BIANCO_S = ("E5231B", "B3140F"), ("FFFDF6", "D8D3CC")


def tubo(o, p, w, strisce, frangia=0, luce=.30):
    """La sciarpa lungo una linea: strisce di traverso, ombra sul lato basso, contorno. strisce: [(da, a)] bianche, in px lungo la linea."""
    p = np.asarray(p, float); g = np.gradient(p, axis=0); g /= np.hypot(*g.T)[:, None]; n = np.stack([-g[:, 1], g[:, 0]], 1); n *= np.sign(n[:, 1].mean() + 1e-9); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); w = np.interp(s, np.linspace(0, s[-1], len(w)), w)[:, None] / 2
    su, giu = p - n * w, p + n * w; tutto = np.vstack([su, giu[::-1]]); m = pieno(tutto); sotto = pieno(np.vstack([p + n * w * luce, giu[::-1]])); c = np.zeros((H, W, 3), np.float32) + col(ROSSO_S[0]); c = np.where(sfoca(sotto, .7)[..., None] > .5, col(ROSSO_S[1]), c)
    for a, b in strisce:
        i = (s >= a) & (s <= b); z = pieno(np.vstack([su[i], giu[i][::-1]]))[..., None]; t = sfoca(sotto, .7)[..., None]; c = c * (1 - z) + (col(BIANCO_S[0]) * (1 - t) + col(BIANCO_S[1]) * t) * z
    sopra(o, INK, linea(tutto, 19, True)); sopra(o, c, m)
    if frangia:                                          # in fondo alla linea: sette fili corti
        e, d = p[-1], g[-1]; k = frangia; q = np.linspace(-1, 1, k + 1)
        for i in range(k):
            a, b = e + n[-1] * w[-1] * q[i], e + n[-1] * w[-1] * q[i + 1]; f = pieno(np.array([a - d * 3, b - d * 3, b + d * 26, (a + b) / 2 + d * 34, a + d * 26])); sopra(o, INK, linea(np.array([a - d * 3, b - d * 3, b + d * 26, (a + b) / 2 + d * 34, a + d * 26]), 12, True) * (1 - m)); sopra(o, col(ROSSO_S[0] if q[i] < .2 else ROSSO_S[1]), f)
        for i in range(1, k):
            a = e + n[-1] * w[-1] * q[i]; sopra(o, INK, linea([a + d * 2, a + d * 26], 5))
    return o


def cuscino():
    """La sciarpa arrotolata attorno al collo, vista da davanti quando il mento e' a terra: riempie i due angoli bassi dell'apertura."""
    p = morbida([(330, 1040), (262, 1100), (264, 1180), (344, 1234), (470, 1250), (600, 1254), (740, 1250), (868, 1234), (942, 1182), (940, 1104), (856, 1046)]); L = np.hypot(*np.diff(p, axis=0).T).sum()
    return tubo(np.zeros((H, W, 4), np.float32), p, [70, 86, 90, 82, 78, 82, 90, 86, 70], [(a, a + 34) for a in np.arange(38, L, 92)])


GIU = 600.0                                               # i pezzi del viso si disegnano 600 px piu' in basso, dove c'e' la tela


def sbadiglio():
    """La bocca dello sbadiglio, in px della testa in piedi (piu' GIU): tonda, piu' alta che larga, coi due angoli della bocca di oggi."""
    o = np.zeros((H, W, 4), np.float32); b = morbida([(592, 536), (606, 506), (652, 490), (700, 502), (720, 534), (716, 590), (694, 634), (658, 650), (620, 636), (596, 592)], chiusa=True) + (0, GIU); m = pieno(b); v = liscio(490, 640, PY - GIU)[..., None]
    sopra(o, col("3E0B10") * (1 - v) + col("74161D") * v, m); l = morbida([(604, 640), (614, 604), (656, 590), (698, 602), (708, 640), (660, 676)], chiusa=True) + (0, GIU); sopra(o, col("D4606A"), pieno(l) * m); sopra(o, col("E98A8E"), sfoca(pieno(morbida([(636, 612), (658, 604), (680, 612), (658, 618)], chiusa=True) + (0, GIU)), 4) * m * .8)
    sopra(o, INK, linea(b, 11, True))
    return o


def ciuffetto(o, a, b, piega, w=13):
    """Un ciglio come quelli dell'occhio aperto: largo all'attacco, a punta in fondo, un poco curvo."""
    a, b = np.array(a, float) + (0, GIU), np.array(b, float) + (0, GIU); t = np.linspace(0, 1, 24)[:, None]; n = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a)); c = a * (1 - t) + b * t + n * piega * np.sin(np.pi * t); l = w / 2 * (1 - t) ** .8 + .8
    sopra(o, INK, pieno(np.vstack([c + n * l, (c - n * l)[::-1]])))


def ciglia(grosse=1.):
    """Le ciglia di quando dorme: due per occhio come da sveglia, ma scendono sulla guancia. Quelle sottili di oggi, a grandezza di Home, spariscono."""
    o = np.zeros((H, W, 4), np.float32)
    for a, b, p, w in (((340, 428), (300, 462), 9, 16), ((376, 438), (346, 484), 8, 16), ((858, 430), (881, 460), -6, 14), ((834, 438), (852, 480), -6, 14)):
        ciuffetto(o, a, b, p, w * grosse)
    return o


def petto():
    """Quello che si vede di lei sotto il guscio: pancia e fianchi, quasi tutto dietro testa e sciarpa. Sta ferma a terra, il guscio le si alza sopra."""
    o = np.zeros((H, W, 4), np.float32); b = morbida([(96, 1010), (560, 930), (960, 980), (1036, 1080), (1030, 1190), (966, 1246), (780, 1266), (480, 1270), (190, 1262), (10, 1250), (-46, 1190), (-6, 1090)], chiusa=True); m = pieno(b); v = liscio(1040, 1262, PY)[..., None]
    sopra(o, col("CFC5BB") * (1 - v) + col("A2958B") * v, m); p = morbida([(300, 1186), (470, 1164), (640, 1158), (820, 1168), (930, 1202), (820, 1310), (380, 1310)], chiusa=True); q = pieno(p) * m; sopra(o, col("EADBB4") * (1 - v) + col("BFA270") * v, q); sopra(o, INK, linea(p, 8, True) * m)
    sopra(o, INK, linea(b, 10.5, True)); return o


def capo():
    """Il capo della sciarpa, steso per terra davanti al guscio."""
    o = tubo(np.zeros((H, W, 4), np.float32), morbida([(318, 1262), (244, 1284), (166, 1298), (86, 1293)]), [56, 60, 64, 66], [(76, 106), (150, 172), (218, 246)], 4)
    o[..., 3] *= 1 - ((cuscino()[..., 3] > .5) & (PX > 214)); return o                 # esce da sotto il giro della sciarpa


def ombra_arco():
    """L'ombra del bordo sul viso: sta col guscio, ritagliata sull'apertura. E' l'arco spostato in basso a sinistra, percio' e' piu' larga in alto a destra, dove la testa entra nel buio: si capisce che continua dentro."""
    o = np.zeros((H, W, 4), np.float32); ap = pieno(np.vstack([arco(6), [(CX + RX + 6, 1262), (CX - RX - 6, 1262)]])); t = 0
    for dx, dy, s, f in ((0, 14, 15, .60), (-34, 26, 26, .46), (-78, 44, 42, .52)):
        q = np.vstack([arco(0), [(CX + RX, 1500), (CX - RX, 1500)]]) + (dx, dy); m = np.clip(sfoca(1 - pieno(q), s) * 1.1, 0, 1) * (np.clip((PX - 470) / 330, 0, 1) if dx else 1); t = 1 - (1 - t) * (1 - m * f)
    o[..., :3] = col("2A1720"); o[..., 3] = t * ap * (1 - liscio(1040, 1250, PY)); return o


def sagoma_apertura():
    """Il ritaglio della testa: tutto cio' che sta sotto la meta' del bordo."""
    return np.vstack([arco(BORDO / 2), [(CX + RX + BORDO / 2, 1500), (CX - RX - BORDO / 2, 1500)]])


# --- luci: le stesse funzioni dei pezzi di Slo
def forma_da(sag, passo):
    """Come luci_slo.forma, da una sagoma gia' pronta."""
    def verso(s, lx, ly):
        g = cv2.GaussianBlur(sag, (0, 0), s); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(g, cv2.CV_32F, 0, 1) / 8; return -(gx * lx + gy * ly) * s * 2.5066
    via = np.clip(.30 - verso(80 / passo, .64, -.77) * 1.1, 0, 1); dist = cv2.distanceTransform((sag > .5).astype(np.uint8), cv2.DIST_L2, 5) * passo; filo = np.clip((dist - 9) / 5, 0, 1) * np.clip((44 - dist) / 14, 0, 1)
    luna = filo * np.clip(verso(14 / passo, .64, -.77) * 2.2 - .15, 0, 1); casa = filo * np.clip(verso(14 / passo, -.95, -.3) * 1.6 - .25, 0, 1)
    return dict(passo=passo, via=via, luna=cv2.GaussianBlur(luna, (0, 0), 1.5), casa=cv2.GaussianBlur(casa, (0, 0), 1.5))


def luci(a, fo):
    import luci_slo as L
    if fo is None:                                       # la sciarpa: le tinte di quella di oggi (sciarpa.TINTE)
        return {l: np.concatenate([a[..., :3] * np.array(t, np.float32), a[..., 3:]], 2) for l, t in dict(giorno=(1, 1, 1), sera=(1, .90, .82), notte=(.81, .80, .87)).items()}
    return dict(giorno=a, sera=L.illumina(a, L.LUCI["sera"]), notte=L.illumina_notte(a, (X0 + X1) / 2 - X0, (Y0 + Y1) / 2 - Y0, 1 / K, fo))


def riduci(a, f):
    p = a.copy(); p[..., :3] *= p[..., 3:]; r = cv2.resize(p, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); al = r[..., 3:]; return np.concatenate([np.where(al > 1e-4, r[..., :3] / np.maximum(al, 1e-4), 0), al], 2).clip(0, 1)


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); pz = {"davanti": davanti(), "interno": interno(), "labbro": labbro(), "ombra_arco": ombra_arco(), "cuscino": cuscino(), "capo": capo(), "petto": petto(), "sbadiglio": sbadiglio(), "ciglia": ciglia()}; import cappuccio; pz["cappuccio"] = cappuccio.pezzo()
    sag = np.zeros((H, W), np.float32); sag = np.maximum(pz["davanti"][..., 3], np.maximum(pz["labbro"][..., 3], pz["interno"][..., 3])); fo = forma_da(cv2.resize(sag, (W // 4, H // 4), interpolation=cv2.INTER_AREA), 4 / K); info = {}
    for n, a in pz.items():
        for l, b in ({"giorno": a, "sera": a, "notte": a} if n == "ombra_arco" else luci(a, None if n in ("cuscino", "capo", "sbadiglio", "ciglia") else fo)).items():
            Image.fromarray((riduci(b, .9) * 255 + .5).astype(np.uint8)).save(os.path.join(out, "guscio_%s%s.png" % (n, "" if l == "giorno" else "_" + l)))
        info["guscio_" + n] = dict(cx=(X0 + X1) / 2, cy=(Y0 + Y1) / 2, scala=1 / (K * .9))
    json.dump(info, open(os.path.join(out, "pezzi.json"), "w"), indent=1); print(info)
