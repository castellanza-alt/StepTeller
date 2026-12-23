"""T-044: riporta i ritagli del mondo di oggi (T-041, M3) ai quattro inchiostri della stampa.
python inchiostri.py [nomi]     Legge /Volumes/SSD/Temp/NEAT/t041/m3/*.png, scrive /Volumes/SSD/Temp/NEAT/t044/pezzi/*.png. 3 pixel per punto."""
import json, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
M, OUT = "/Volumes/SSD/Temp/NEAT/t041/m3/", "/Volumes/SSD/Temp/NEAT/t044/pezzi/"; S = 3
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
NERO, BLU, MEDIO, CREMA, ROSSO, GIALLO, SABBIA, SCURO = map(hexa, ("090707", "0A2C43", "1D5171", "FAE8C9", "E61B10", "F4C53A", "DDC49A", "A3120B"))
# nome: (file, largo in punti, riquadro in frazioni, specchio, spessore della linea in pixel, tono)
PEZZI = {
    "monte": ("2-monte", 900, None, 0, 0, "monte"),
    "colline": ("3a-citta", 820, None, 0, 3, "bosco"),
    "casa": ("4a-casa", 330, None, 0, 3, ""),
    "ferrovia": ("4b-ferrovia", 330, None, 0, 3, ""),
    "ponte": ("4c-ponte-intero", 560, None, 0, 4, ""),
    "tempio": ("4d-tempio", 400, None, 0, 4, ""),
    "arrivo": ("4e-arrivo", 330, None, 0, 3, ""),
    "treno": ("7-treno", 430, None, 0, 3, ""),
    "acero": ("6-fronde", 520, (.56, 0, 1, .48), 0, 3, ""),
}


def passa(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def punti(h, w, passo=9.0, ang=45):
    """Il retino: 0 al centro del punto, 1 al bordo della cella."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); t = np.deg2rad(ang); u, v = (x * np.cos(t) + y * np.sin(t)) / passo, (-x * np.sin(t) + y * np.cos(t)) / passo
    return np.hypot(u - np.round(u), v - np.round(v)) * 2


def mezzo(d, tono):
    """Copertura del retino per un tono 0..1, coi bordi morbidi di un pixel."""
    return np.clip((1.5 * np.sqrt(tono) - d) * 4.5 + .5, 0, 1) * (tono > .02)


def mappe(rgb):
    """Che cosa c'e' in ogni pixel del disegno di oggi: luce (L), nero della linea (n) e i colori, da 0 a 1."""
    q = cv2.bilateralFilter(rgb.astype(np.float32), 9, .16, 5); q = cv2.bilateralFilter(q, 9, .12, 5)
    r, g, b = q[..., 0], q[..., 1], q[..., 2]; mx, mn = q.max(2), q.min(2); L = .3 * r + .59 * g + .11 * b; sat = (mx - mn) / np.maximum(mx, .05)
    rosso = passa(r - np.maximum(g, b), .22, .30) * passa(r / np.maximum(g, .02), 1.55, 1.8)
    rosa = passa(r - g, .10, .16) * passa(L, .55, .62) * (1 - rosso)
    verde = passa(g - r, .02, .06) * passa(g - b, .02, .07); azz = passa(b - r, .06, .12) * (1 - verde)
    giallo = passa(r - b, .45, .55) * passa(g - b, .30, .40) * passa(L, .68, .74) * (1 - rosso) * (1 - verde)
    legno = passa(r - b, .10, .16) * passa(sat, .28, .36) * (1 - rosso) * (1 - verde) * (1 - giallo) * (1 - rosa)
    return dict(L=L, rosso=rosso, rosa=rosa, verde=verde, azz=azz, giallo=giallo, legno=legno, n=1 - passa(rgb.max(2), .17, .27))


def stampa(rgb, al, linea=3, tono="", passo=9.0):
    """rgb non premoltiplicato, 0..1. Ogni pixel prende un inchiostro; le vie di mezzo diventano puntini."""
    h, w = al.shape; d = punti(h, w, passo); m = mappe(rgb); L, rosso, rosa, verde, azz, giallo, legno = (m[k] for k in ("L", "rosso", "rosa", "verde", "azz", "giallo", "legno"))
    mix = lambda a, c, m: a * (1 - m[..., None]) + c * m[..., None]
    piatto = lambda c: np.broadcast_to(c, (h, w, 3)).astype(np.float32)
    # neutri (muri, pietra, tetti): blu notte in ombra, sabbia, crema in luce
    o = mix(piatto(BLU), piatto(SABBIA), passa(L, .36, .40)); o = mix(o, piatto(CREMA), passa(L, .60, .64))
    o = mix(o, piatto(BLU), mezzo(d, .30 * passa(L, .36, .40) * (1 - passa(L, .50, .60))))
    # verde: masse blu notte, foglie blu medio, luce crema
    if tono == "bosco":
        v = mix(piatto(BLU), piatto(MEDIO), passa(L, .30, .33)); v = mix(v, piatto(MEDIO), mezzo(d, .34 * passa(L, .23, .30)))
    else:
        v = mix(piatto(BLU), piatto(MEDIO), passa(L, .27, .31)); v = mix(v, piatto(SABBIA), passa(L, .42, .45)); v = mix(v, piatto(CREMA), passa(L, .56, .60))
        v = mix(v, piatto(BLU), mezzo(d, .22 * passa(L, .42, .45) * (1 - passa(L, .56, .60))))
    o = mix(o, v, verde)
    z = mix(piatto(BLU), piatto(MEDIO), passa(L, .20, .26)); z = mix(z, piatto(CREMA), passa(L, .56, .62)); o = mix(o, z, azz)
    k = mix(piatto(BLU), piatto(SABBIA), passa(L, .30, .34)); k = mix(k, piatto(CREMA), passa(L, .52, .57)); k = mix(k, piatto(BLU), mezzo(d, .38 * passa(L, .30, .34) * (1 - passa(L, .42, .50)))); o = mix(o, k, legno)
    p = mix(piatto(CREMA), piatto(ROSSO), passa(-L, -.80, -.77)); p = mix(p, piatto(CREMA), mezzo(d, .35 * passa(L, .70, .74))); o = mix(o, p, rosa)
    o = mix(o, mix(piatto(SCURO), piatto(ROSSO), passa(L, .22, .27)), rosso); o = mix(o, piatto(GIALLO), giallo)
    # la linea: il nero di prima, ingrossato
    n = m["n"]
    if linea:
        n = cv2.dilate(n, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (linea, linea))); n = cv2.GaussianBlur(n, (0, 0), .7)
    if tono != "bosco":
        o = mix(o, piatto(NERO), passa(n, .35, .65))
    return o


def monte(rgb, al):
    """Il monte: neve crema, fianchi blu notte, rigati di blu medio; il fondo sfuma a puntini nella foschia crema."""
    h, w = al.shape; d = punti(h, w, 10); L = cv2.GaussianBlur((.3 * rgb[..., 0] + .59 * rgb[..., 1] + .11 * rgb[..., 2]).astype(np.float32), (0, 0), 1.2)
    mix = lambda a, c, m: a * (1 - m[..., None]) + c * m[..., None]; pi = lambda c: np.broadcast_to(c, (h, w, 3)).astype(np.float32)
    o = mix(pi(BLU), pi(MEDIO), passa(L, .385, .40)); o = mix(o, pi(CREMA), passa(L, .60, .64))
    y = np.arange(h)[:, None] / h; o = mix(o, pi(MEDIO), mezzo(d, np.broadcast_to(.5 * passa(y, .55, 1.0), (h, w)).astype(np.float32)) * (1 - passa(L, .55, .6)))
    return o


def orlo(al, px):
    """Il contorno grosso attorno al pezzo."""
    return cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * px + 1,) * 2)), (0, 0), .7)


def carica(n):
    """Il ritaglio di oggi, alla misura giusta: rgb non premoltiplicato e trasparenza."""
    f, largo, riq, sp, linea, tono = PEZZI[n]
    a = cv2.imread(M + f + ".png", -1).astype(np.float32) / 255
    if riq:
        H, W = a.shape[:2]; a = a[int(riq[1] * H):int(riq[3] * H), int(riq[0] * W):int(riq[2] * W)]; w = round(largo * S * (riq[2] - riq[0]))
    else:
        w = round(largo * S)
    a[:max(0, int(np.argmax(a[..., 3].max(1) > .5)) - 3)] = 0
    c, al = a[..., 2::-1] * a[..., 3:], a[..., 3]; dim = (w, round(a.shape[0] * w / a.shape[1])); it = cv2.INTER_AREA if w < a.shape[1] else cv2.INTER_CUBIC
    c, al = np.clip(cv2.resize(c, dim, interpolation=it), 0, 1), np.clip(cv2.resize(al, dim, interpolation=it), 0, 1)
    ys, xs = np.where(al > .5); m = 12; y0 = max(0, ys.min() - m); c, al = c[y0:ys.max() + 1], al[y0:ys.max() + 1]
    if n == "ponte":                                     # i due alberi al bordo, tagliati dritti: si chiudono a cupola
        h, w = al.shape; x = np.arange(w) / w; u = np.clip(np.maximum((x - .925) / .075, (.13 - x) / .13), 0, 1)
        t = (1 - np.sqrt(1 - u ** 2)) * np.where(x > .5, .50, 1.0) * h + (u > 0) * 5 * np.abs(np.sin(x * w / 13)) + np.where(x > .5, .10, .03) * h * (u > 0); al = al * (np.arange(h)[:, None] > t[None])
    if tono not in ("monte", "bosco"):
        c, al = (np.pad(q, ((m, 0), (m, m)) + ((0, 0),) * (q.ndim - 2)) for q in (c, al))
    return np.clip(c / np.maximum(al[..., None], 1e-3), 0, 1), passa(al, .35, .65)


def taglia(n, al):
    """Il viadotto e' una mattonella: via il contorno ai due capi, se no fra una campata e l'altra resta un filo."""
    if n == "ferrovia": al = al.copy(); al[:, :20] = 0; al[:, -20:] = 0
    return al


def fai(n):
    (rgb, al), (_, _, _, sp, linea, tono) = carica(n), PEZZI[n]
    o = monte(rgb, al) if tono == "monte" else stampa(rgb, al, linea, tono)
    px = 5 if tono in ("monte", "bosco") else 4
    fuori = orlo(al, px); o = o * al[..., None] + NERO * (1 - al[..., None]); al = taglia(n, np.maximum(al, fuori))
    if sp:
        o, al = o[:, ::-1], al[:, ::-1]
    cv2.imwrite(OUT + n + ".png", (np.dstack([np.clip(o[..., ::-1], 0, 1), al]) * 255 + .5).astype(np.uint8)); print(n, o.shape[1] / S, o.shape[0] / S, flush=True)


if __name__ == "__main__":
    for n in sys.argv[1:] or PEZZI:
        fai(n)
    m = {}
    for n in PEZZI:
        h, w = cv2.imread(OUT + n + ".png", -1).shape[:2]; m[n] = [round(w / S, 2), round(h / S, 2)]
    open(OUT + "misure.js", "w").write("const MIS = " + json.dumps(m) + ";\n")
