"""La strada intera (M3): ritaglia le immagini di Canva, le mette a misura sui piani e disegna le cinque tappe.
python strada.py ritagli | tappe [luce]     Legge /Volumes/SSD/Temp/NEAT/t041/m3/grezzi, scrive in m3/. Unita': punti, 393 x 852."""
import os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from ritaglia import ritaglia
import piani as MO
M = "/Volumes/SSD/Temp/NEAT/t041/m3/"; S = 3.0; W, H = 1179, 2556
LUNGA, TERRA = 2260, 581.0
VEL = dict(cielo=.10, monte=.20, citta=.45, case=.80, strada=1.0)
CAM = lambda t: t * (LUNGA - 393)
# foglio.png: le immagini a cui Canva aveva tolto il fondo, rimesse sul magenta a grandezza originale (x, y, lato, alto)
FOGLIO = {"4a-casa": (0, 0, 1264, 1264), "4b-ferrovia": (1264, 0, 1264, 1264), "4e-arrivo": (2528, 0, 1264, 1264), "6-fronde": (0, 1271, 1264, 1264), "5b-strada": (1285, 1271, 1776, 896), "3b-citta": (1285, 2184, 1776, 896)}


def ritagli():
    fo = cv2.imread(M + "grezzi/foglio.png")
    for n in ("2-monte", "3a-citta", "4c-ponte", "4d-tempio", "5a-strada", "7-treno") + tuple(FOGLIO):
        if n in FOGLIO:
            x, y, w, h = FOGLIO[n]; im = fo[y + 2:y + h - 2, x + 2:x + w - 2]
        else:
            im = cv2.imread(M + "grezzi/%s.jpg" % n)
        o, _ = ritaglia(im)
        cv2.imwrite(M + n + ".png", (np.dstack([o[..., 2::-1], o[..., 3]]) * 255 + .5).astype(np.uint8))
        a = o[..., 3] > .5; print(n, a.shape, "alto %.3f basso %.3f sin %.3f des %.3f" % (np.where(a.any(1))[0][0] / a.shape[0], np.where(a.any(1))[0][-1] / a.shape[0], np.where(a.any(0))[0][0] / a.shape[1], np.where(a.any(0))[0][-1] / a.shape[1]))


# finestre e lanterne, in frazioni dell'immagine
LUCI = {"4a-casa": [(.566, .684, .708, .761), (.498, .448, .659, .510), (.332, .453, .407, .514)], "4b-ferrovia": [(.340, .799, .422, .856), (.520, .799, .586, .856)],
        "4c-ponte": [(.032, .524, .076, .563), (.139, .532, .166, .565), (.214, .551, .234, .581), (.044, .655, .074, .695)], "4d-tempio": [(.195, .675, .28, .74)], "4e-arrivo": [(.22, .59, .285, .645)]}
CALDO = np.array([1.0, .78, .40], np.float32)
FORZA = dict(giorno=0, sera=.75, notte=1)


def tinta(rgb, luce, aria=0):
    if luce == "giorno":
        return rgb
    c = MO.giu_notte(rgb, luce); v = MO.hexa({"sera": "F2A08C", "notte": "2C4378"}[luce])
    return (c * (1 - .3 * aria) + v * .3 * aria).astype(np.float32)


def pezzo(n, largo, specchio=False, luce="giorno", aria=0):
    """Un'immagine ritagliata, a misura, nella luce chiesta: premoltiplicata, con l'alone delle luci sommato."""
    a = cv2.imread(M + n + ".png", -1).astype(np.float32) / 255; w = round(largo * S)
    c, al = a[..., 2::-1] * a[..., 3:], a[..., 3]; d = (w, round(a.shape[0] * w / a.shape[1])); it = cv2.INTER_AREA if w < a.shape[1] else cv2.INTER_CUBIC
    c, al = np.clip(cv2.resize(c, d, interpolation=it), 0, 1), np.clip(cv2.resize(al, d, interpolation=it), 0, 1); rgb = np.clip(c / np.maximum(al[..., None], 1e-3), 0, 1)
    E = np.zeros_like(rgb); h, w = al.shape
    for x0, y0, x1, y1 in LUCI.get(n, []):
        q = rgb[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; L = q.max(2)
        if n in ("4d-tempio", "4e-arrivo"):
            m = np.clip((q[..., 0] - .7) / .2, 0, 1) * np.clip((q[..., 1] - .4) / .2, 0, 1)
        else:
            m = np.clip((L - .2) / .15, 0, 1) * np.maximum(np.clip((q[..., 2] - q[..., 0]) / .08, 0, 1), np.clip((q[..., 2] - .6) / .1, 0, 1))
        E[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = CALDO * m[..., None]
    if n.startswith("3"):                                # finestre in citta': buchi scuri chiusi dal muro bianco
        b = ((rgb.min(2) > .6)).astype(np.uint8); ch = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8))
        k, lab, st, _ = cv2.connectedComponentsWithStats(((ch > 0) & (rgb[..., 0] < .5)).astype(np.uint8), connectivity=4); r = np.random.default_rng(2)
        ok = np.array([0] + [int(8 <= q[4] <= 300 and q[2] < 28 and q[3] < 28 and q[4] > .35 * q[2] * q[3] and r.random() < .7) for q in st[1:]]); E = np.repeat(ok[lab][..., None], 3, 2).astype(np.float32) * CALDO
    f = FORZA[luce]; z = tinta(rgb, luce, aria) * al[..., None]
    if f:
        z = z * (1 - E.max(2, keepdims=True) * f) + E * f + MO.alone(E, .5 * f * f)
    o = np.dstack([z, al]).astype(np.float32)
    return o[:, ::-1] if specchio else o


def albero(luce):
    """Gli alberi a destra del tempio, uniti al loro specchio: contorno intero da due lati. Coprono il taglio della scena del ponte."""
    a = pezzo("4d-tempio", 540, luce="giorno"); h, w = a.shape[:2]
    a = a[:round(BASSO["4d-tempio"] * h), round(.832 * w):]; o = np.hstack([a[:, ::-1], a[:, 1:]])
    return np.dstack([tinta(np.clip(o[..., :3] / np.maximum(o[..., 3:], 1e-3), 0, 1), luce) * o[..., 3:], o[..., 3]]).astype(np.float32)


def posa(tela, p, x, y):
    x, y = round(x * S), round(y * S); h, w = p.shape[:2]
    x0, x1, y0, y1 = max(x, 0), min(x + w, tela.shape[1]), max(y, 0), min(y + h, tela.shape[0])
    if x1 > x0 and y1 > y0:
        q = p[y0 - y:y1 - y, x0 - x:x1 - x]; t = tela[y0:y1, x0:x1]; t[:] = q + t * (1 - q[..., 3:])


def piani(luce="giorno", treno=None):
    tela = lambda v: np.zeros((H, round((393 + CAM(1) * VEL[v]) * S) + 3, 4), np.float32)
    P = {n: tela(n) for n in VEL}
    c = cv2.imread(M + "grezzi/1-cielo.jpg")[..., ::-1].astype(np.float32) / 255; w = P["cielo"].shape[1]; t = P["cielo"]
    c = cv2.resize(c, (w, w), interpolation=cv2.INTER_AREA); c = np.concatenate([c, c[::-1]])[:H]
    if luce == "giorno":
        t[..., :3] = c
    else:
        MO.H, MO.K, MO.LUNA = H, 3 * 393 / 720, (590, 262); z = MO.cielo(c, luce).astype(np.float32)
        t[..., :3] = z if luce == "sera" else MO.stelle(z, np.clip((c.min(2) - .12) / .75, 0, 1))
    t[..., 3] = 1
    posa(P["monte"], pezzo("2-monte", P["monte"].shape[1] / S, luce=luce, aria=1), 0, 16)
    posa(P["citta"], pezzo("3a-citta", 650, luce=luce, aria=.55), 0, 172)
    b = pezzo("3b-citta", 650, luce=luce, aria=.55); r = np.clip(np.arange(b.shape[1]) / (36 * S), 0, 1)[None, :, None]; posa(P["citta"], b * r, 603, 158)
    for v, y in (("monte", 395), ("citta", 478)):       # sotto il piano resta pieno: lo coprono case e cespugli
        t = P[v]; j = round(y * S); t[j:round(TERRA * S)] = cv2.GaussianBlur(t[j - 40:j].mean(0, keepdims=True), (0, 0), 90, borderType=cv2.BORDER_REPLICATE)
        n = 90; k = np.linspace(0, 1, n)[:, None, None]; t[j - n:j] = t[j - n:j] * (1 - k) + t[j:j + 1] * k
    for n, largo, x, basso in SCENE:
        if n == "albero":
            q = albero(luce); posa(P["case"], q, x, TERRA + 1 - q.shape[0] / S)
        elif n == "treno":
            if treno is not None:
                q = pezzo("7-treno", 560, luce=luce); posa(P["case"], q, treno, BINARI - .605 * q.shape[0] / S)
        else:
            q = pezzo(n, largo, luce=luce); posa(P["case"], q, x, TERRA + 1 - basso * q.shape[0] / S)
    a = pezzo("5a-strada", 1320, luce=luce); y = TERRA - ALTO5 * a.shape[0] / S
    posa(P["strada"], a, 0, y); posa(P["strada"], a[:, ::-1], 1320, y)
    return P


BASSO = {"4a-casa": .86, "4b-ferrovia": .945, "4c-ponte": .916, "4d-tempio": .908, "4e-arrivo": .88}
ALTO5 = .612
BINARI = 397.0
# dal fondo verso chi guarda: nome, larghezza, x sul piano, quota della terra nell'immagine
SCENE = [("treno", 0, 0, 0), ("4b-ferrovia", 420, 365, BASSO["4b-ferrovia"]), ("4c-ponte", 500, 700, BASSO["4c-ponte"]), ("4d-tempio", 470, 1088, BASSO["4d-tempio"]), ("albero", 0, 618, 1),
         ("4a-casa", 420, -10, BASSO["4a-casa"]), ("4e-arrivo", 420, 1490, BASSO["4e-arrivo"])]


def scena(P, t):
    o = np.zeros((H, W, 4), np.float32)
    for n in VEL:
        x = round(CAM(t) * VEL[n] * S); q = P[n][:, x:x + W]; o = q + o * (1 - q[..., 3:])
    return o


if __name__ == "__main__":
    if sys.argv[1] == "ritagli":
        ritagli()
    else:
        from figura import Figura
        righe = []
        for luce in (sys.argv[2:] or ["giorno", "sera", "notte"]):
            P = piani(luce, treno=300); fig = Figura(M + "../slo/oggi", .1375 * S, luce, ss=2); r = []
            for t in (0, .25, .5, .75, 1):
                o = scena(P, t); b = o[..., :3].copy(); q = fig.rendi({}, W, H, round(112 * S), round(601 * S)); b = q[..., :3] + b * (1 - q[..., 3:])
                cv2.imwrite(M + "tappa-%d-%s.png" % (round(t * 4) + 1, luce), (np.clip(b[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8)); r.append(cv2.resize(b[:2100], (510, 908), interpolation=cv2.INTER_AREA))
            righe.append(np.hstack(r))
        cv2.imwrite(M + "M3-strada.png", (np.clip(np.vstack(righe)[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8))
