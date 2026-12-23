"""La strada intera (M3): ritaglia le immagini di Canva, le mette a misura sui piani e disegna le cinque tappe.
python strada.py ritagli | tappe [luce]     Legge /Volumes/SSD/Temp/NEAT/t041/m3/grezzi, scrive in m3/. Unita': punti, 393 x 852."""
import os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from ritaglia import ritaglia
import piani as MO
M = "/Volumes/SSD/Temp/NEAT/t041/m3/"; S = 3.0; W, H = 1179, 2556
LUNGA, TERRA = 2500, 581.0             # la strada di un giorno: allungata da 2260 per far stare la casa intera prima del ponte
LUNA = (318, 126)                      # ferma sullo schermo: sta sopra la cima (y 164) in ogni tappa
VEL = dict(cielo=.10, monte=.20, citta=.45, case=.80, strada=1.0)
SOPRA, PRIMA, DOPO = 20, 100, 60         # i piani cominciano 20 sopra lo schermo; col dito si va 100 prima di casa e 60 dopo l'arrivo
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
        "4c-ponte-intero": [(.353, .524, .3805, .564), (.4235, .532, .442, .566), (.474, .551, .488, .582), (.360, .655, .3815, .697), (.295, .523, .316, .552), (.238, .632, .281, .70), (.284, .64, .309, .69)], "4d-tempio": [(.195, .675, .28, .74)], "4e-arrivo": [(.22, .59, .285, .645)]}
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
    a[:max(0, int(np.argmax(a[..., 3].max(1) > .5)) - 3)] = 0      # pixel sporchi sopra il disegno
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


def ritaglio(n, largo, x0, y0, x1, y1, luce):
    """Un pezzo solo di un'immagine: per esempio un cespuglio."""
    a = pezzo(n, largo, luce=luce); h, w = H0, W0 = a.shape[:2]
    a = a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)].copy(); h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); m = np.hypot((x / w - .5) / .515, np.minimum(0, y / h - .62) / .64) < 1
    g = a if luce == "giorno" else pezzo(n, largo)[int(y0 * H0):int(y1 * H0), int(x0 * W0):int(x1 * W0)]
    m &= ~((g[..., 0] > g[..., 1] * 1.02) & (g[..., 0] > .15) & (x > w * .55)); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))      # via il legno della casa
    a *= cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]
    return a


def accorda(b, a):
    """La seconda collina parte dal verde della prima e torna al suo in 260 punti: cosi' non si vede il gradino."""
    bosco = lambda q, v: np.median(q[v][:, :3], 0)
    y0, y1 = 200 * 3, 300 * 3; qa, qb = a[y0:y1, 600 * 3:690 * 3], b[y0:y1, 40 * 3:130 * 3]
    g = np.clip(bosco(qa, qa[..., 3] > .9) / np.maximum(bosco(qb, qb[..., 3] > .9), .01), .4, 2.5)
    k = np.clip(1 - np.arange(b.shape[1]) / (260 * S), 0, 1)[None, :, None]; k = k * k * (3 - 2 * k)
    scuro = np.clip((.62 - b[..., :3].max(2, keepdims=True)) / .15, 0, 1); b = b.copy()
    b[..., :3] = np.minimum(b[..., :3] * (1 + (g - 1) * k * scuro), b[..., 3:]); return b.astype(np.float32)


def luna(c):
    """Ferma, davanti al cielo e dietro il monte."""
    y, x = np.mgrid[0:c.shape[0], 0:c.shape[1]]; lx, ly = LUNA[0] * S, LUNA[1] * S; d = np.hypot(x - lx, y - ly); m = np.clip(18 * S - d, 0, 1)[..., None]
    c = c + np.exp(-(d / 180) ** 1.3)[..., None] * np.array([.35, .42, .55]) * .8
    pieno = MO.hexa("FFF6DC") - np.clip((np.hypot(x - lx - 17, y - ly + 12) - 38) / 60, 0, 1)[..., None] * np.array([.10, .10, .06])
    return np.clip(c * (1 - m) + pieno * m, 0, 1).astype(np.float32)


def posa(tela, p, x, y, v):
    """x sul piano (0 = bordo dello schermo alla partenza), y sullo schermo."""
    x, y = round((x + PRIMA * VEL[v]) * S), round((y + SOPRA) * S); h, w = p.shape[:2]
    x0, x1, y0, y1 = max(x, 0), min(x + w, tela.shape[1]), max(y, 0), min(y + h, tela.shape[0])
    if x1 > x0 and y1 > y0:
        q = p[y0 - y:y1 - y, x0 - x:x1 - x]; t = tela[y0:y1, x0:x1]; t[:] = q + t * (1 - q[..., 3:])


def piani(luce="giorno", treno=None):
    tela = lambda v: np.zeros((H + SOPRA * 3, round((393 + (CAM(1) + PRIMA + DOPO) * VEL[v]) * S) + 3, 4), np.float32)
    P = {n: tela(n) for n in VEL}
    c = cv2.imread(M + "grezzi/1-cielo.jpg")[..., ::-1].astype(np.float32) / 255; w = P["cielo"].shape[1]; t = P["cielo"]
    c = cv2.resize(c, (w, w), interpolation=cv2.INTER_AREA); c = np.concatenate([c, c[::-1]])[:t.shape[0]]
    if luce == "giorno":
        t[..., :3] = c
    else:
        MO.H, MO.K, MO.LUNA = t.shape[0], 3 * 393 / 720, (-9999, 0); z = MO.cielo(c, luce).astype(np.float32)
        t[..., :3] = z if luce == "sera" else MO.stelle(z, np.clip((c.min(2) - .12) / .75, 0, 1))
    t[..., 3] = 1
    posa(P["monte"], pezzo("2-monte", P["monte"].shape[1] / S, luce=luce, aria=1), -PRIMA * VEL["monte"], 35, "monte")
    a = pezzo("3a-citta", 700, luce=luce, aria=.55)
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32) / S; cresta = 70 + 34 * np.clip((x - 652) / 48, 0, 1) ** 2      # la collina di dietro scende, non finisce con un taglio dritto
    a = a * np.where(x < 652, 1, np.clip((y - cresta) * S, 0, 1))[..., None].astype(np.float32); del y, x, cresta
    posa(P["citta"], a[:, ::-1], -700, 160, "citta"); posa(P["citta"], a, 0, 160, "citta")
    b = accorda(pezzo("3b-citta", 700, luce=luce, aria=.55), a); r = np.clip(np.arange(b.shape[1]) / (36 * S), 0, 1)[None, :, None]; posa(P["citta"], b[:, ::-1], 1350, 145, "citta"); posa(P["citta"], b * r, 650, 145, "citta")
    for v, y in (("monte", 395), ("citta", 478)):       # sotto il piano resta pieno: lo coprono case e cespugli
        t = P[v]; j = round((y + SOPRA) * S); t[j:round((TERRA + SOPRA) * S)] = cv2.GaussianBlur(t[j - 40:j].mean(0, keepdims=True), (0, 0), 90, borderType=cv2.BORDER_REPLICATE)
        n = 90; k = np.linspace(0, 1, n)[:, None, None]; t[j - n:j] = t[j - n:j] * (1 - k) + t[j:j + 1] * k
    for n, largo, x, basso in SCENE:
        if n == "cespuglio":                             # quello tondo a sinistra della prima casa
            q = ritaglio("4a-casa", 420, .040, .692, .243, .870, luce); posa(P["case"], q, x, TERRA + 2 - q.shape[0] / S, "case")
        elif n == "treno":
            if treno is not None:
                q = pezzo("7-treno", 440, luce=luce); q = q[:, :max(1, round((TAGLIO - treno) * S))]; posa(P["case"], q, treno, BINARI - .605 * q.shape[0] / S, "case")
        else:
            q = pezzo(n, largo, luce=luce); q = q[:, :round((TAGLIO - x) * S)] if n == "4b-ferrovia" else q; posa(P["case"], q, x, TERRA + 1 - basso * q.shape[0] / S, "case")
    a = pezzo("5a-strada", 1320, luce=luce); y = TERRA - ALTO5 * a.shape[0] / S
    P["luna"] = luce == "notte"
    posa(P["strada"], a[:, ::-1], -1320, y, "strada"); posa(P["strada"], a, 0, y, "strada"); posa(P["strada"], a[:, ::-1], 1320, y, "strada")
    return P


BASSO = {"4a-casa": .86, "4b-ferrovia": .945, "4c-ponte": .916, "4d-tempio": .908, "4e-arrivo": .88}
ALTO5 = .612
BINARI, TAGLIO = 427.7, 688            # il viadotto e il treno finiscono qui, dietro la chioma piena dell'albero
# dal fondo verso chi guarda: nome, larghezza, x sul piano, quota della terra nell'immagine
SCENE = [("treno", 0, 0, 0), ("cespuglio", 0, -86, 1), ("4b-ferrovia", 350, 372, BASSO["4b-ferrovia"]), ("4c-ponte-intero", 672.6, 595, BASSO["4c-ponte"]), ("cespuglio", 0, 566, 1), ("4d-tempio", 470, 1180, BASSO["4d-tempio"]),
         ("4a-casa", 420, -10, BASSO["4a-casa"]), ("4e-arrivo", 420, 1611, BASSO["4e-arrivo"]), ("cespuglio", 0, 2070, 1), ("cespuglio", 0, 1996, 1)]


def scena(P, t):
    o = np.zeros((H, W, 4), np.float32)
    for n in VEL:
        x = round((CAM(t) + PRIMA) * VEL[n] * S); q = P[n][SOPRA * 3:, x:x + W]; o = q + o * (1 - q[..., 3:])
        if n == "cielo" and P.get("luna"):
            o[..., :3] = luna(o[..., :3])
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
