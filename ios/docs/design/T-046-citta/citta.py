"""La strada di citta' (T-046) per il primo video: piani di oggi, pezzi nuovi, neve su strati suoi.
python citta.py fermi [giorno|notte] -> t046/giro/scena-<luce>.jpg. Unita': punti dello schermo da 393, come T-041; qui S pixel per punto gia' alla misura del video."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo")]
import cv2, numpy as np
import strada as M
import piani as MO
import neve as N
T = "/Volumes/SSD/Temp/NEAT/t046/"; W, H = 1178, 2556
U = W / 393; Z = 1.06; S = U * Z                          # pixel finali per punto del mondo: ogni pezzo si riscala una volta sola
PIEDI, RIGA = 631, 601                                    # piedi di Slo: sullo schermo, sul mondo
Y0 = RIGA - PIEDI / Z; Y1 = 660                           # dal bordo alto dello schermo a sotto il bordo del pannello
X0 = 112 - 112 / Z; CORSA = 700                           # bordo sinistro dello schermo a camera 0; fin dove va la camera
VEL = M.VEL; TERRA = M.TERRA
leggi = lambda n, c="pezzi/": cv2.imread(T + c + n + ".png", -1).astype(np.float32) / 255
hexa = MO.hexa


def tela(v):
    return np.zeros((round((Y1 - Y0) * S), round(W + CORSA * VEL[v] * S) + 4, 4), np.float32)


def posa(t, p, x, y):
    x, y = round((x - X0) * S), round((y - Y0) * S); h, w = p.shape[:2]; x0, x1, y0, y1 = max(x, 0), min(x + w, t.shape[1]), max(y, 0), min(y + h, t.shape[0])
    if x1 > x0 and y1 > y0:
        q = p[y0 - y:y1 - y, x0 - x:x1 - x]; z = t[y0:y1, x0:x1]; z[:] = q + z * (1 - q[..., 3:])


def misura(a, w):
    """Da un disegno intero alla misura finale: BGRA pieno -> RGB premoltiplicato, A."""
    h = round(a.shape[0] * w / a.shape[1]); c = a[..., 2::-1] * a[..., 3:]; it = cv2.INTER_AREA if w < a.shape[1] else cv2.INTER_CUBIC
    return np.dstack([np.clip(cv2.resize(c, (w, h), interpolation=it), 0, 1), np.clip(cv2.resize(a[..., 3], (w, h), interpolation=it), 0, 1)])


def tinge(p, luce, aria=0):
    if luce == "giorno":
        return p
    al = p[..., 3:]; rgb = np.clip(p[..., :3] / np.maximum(al, 1e-3), 0, 1); return np.dstack([M.tinta(rgb, luce, aria) * al, al]).astype(np.float32)


def edificio(n, scala, luce, accese=1.0, seme=1, specchio=False):
    """Pezzo del kit a misura, con le finestre accese di sera e di notte. Rende anche gli appoggi della neve, in punti dal suo angolo."""
    a = leggi(n); d = json.load(open(T + "pezzi/%s.json" % n)); k = scala * S; p = misura(a, round(a.shape[1] * k)); z = tinge(p, luce); f = M.FORZA[luce]
    if f:
        g = np.random.default_rng(seme); E = np.zeros(p.shape[:2] + (3,), np.float32); m = np.zeros(p.shape[:2], np.float32)
        for i, (x0, y0, x1, y1) in enumerate(d["luci"]):
            if i < 3 or g.random() < accese:
                m[round(y0 * k):round(y1 * k), round(x0 * k):round(x1 * k)] = 1
        L = p[..., :3].max(2); m *= np.clip((L - .16) / .10, 0, 1); vetro = np.clip((p[..., 2] - p[..., 0]) / .06, 0, 1) * np.clip((.62 - L) / .1, 0, 1)
        acceso = p[..., :3] * np.array([1.12, .95, .62]) + np.array([.16, .10, .02]); acceso = acceso * (1 - vetro[..., None]) + M.CALDO * (.82 + .5 * L[..., None]) * vetro[..., None]
        kk = (m * f)[..., None]; c = z[..., :3] * (1 - kk) + np.clip(acceso, 0, 1) * kk; E = M.CALDO * (m * (.35 + .65 * vetro))[..., None]
        b = round(34 * S / 3); c = cv2.copyMakeBorder(c, b, b, b, b, cv2.BORDER_CONSTANT); E = cv2.copyMakeBorder(E, b, b, b, b, cv2.BORDER_CONSTANT); al = cv2.copyMakeBorder(z[..., 3], b, b, b, b, cv2.BORDER_CONSTANT)
        al_ = MO.alone(E, .30 * f * f); z = np.dstack([c + al_ * (1 - .55 * np.pad(m, b)[..., None]), al]); marg = b / S
    else:
        marg = 0
    lista = d["neve"]; w = d["w"]
    if specchio:
        z = z[:, ::-1]; lista = [[r[0], w - r[2], w - r[1]] + r[3:] for r in lista]
    return z, marg, [[r[0]] + [v * scala for v in r[1:]] for r in lista], d["w"] * scala, d["h"] * scala


def posa_neve(t, lista, x, y, seme, senza=()):
    X, Y = (x - X0) * S, (y - Y0) * S
    for i, (k, a, b, c, *r) in enumerate(lista):
        if k in senza:
            continue
        s = seme * 100 + i; a, b, c = X + a * S, X + b * S, Y + c * S
        if k == "tegole":
            N.falda(t, a, b, c, r[0] * S, S, s, svasa=r[1] * S, copre=.50)
        elif k == "tetto":
            N.falda(t, a, b, c, r[0] * S, S, s, svasa=3 * S, copre=.55)
        elif k == "tenda":
            N.falda(t, a, b, c - .5 * S, r[0] * S, S, s, svasa=7 * S, copre=.30, passo=10, su=1.4, resti=False)
        elif k == "bordo":
            N.cappuccio(t, a, b, c, 2.2 * S, S, s, scende=.8)
        elif k in ("davanzale", "ringhiera"):
            N.cappuccio(t, a - .5 * S, b + .5 * S, c + .4 * S, (3.0 if k == "davanzale" else 1.9) * S, S, s, scende=.45, passo=7)
        elif k == "comignolo":
            N.cappuccio(t, a - S, b + S, c, 4.4 * S, S, s, scende=.6)


def viadotto(luce, lungo, piloni):
    """Il viadotto di oggi senza casetta, siepi e pali di legno: l'impalcato si ripete fra due staffe, i piloni scendono fino a terra."""
    v = cv2.imread(M.M + "4b-ferrovia.png", -1).astype(np.float32) / 255; k = 350 / 1260; a, b = 372, 864      # un tratto fra due staffe, senza pali
    c = v[500:706, a:b]; n = int(np.ceil(lungo / k / (b - a))) + 1; o = np.zeros((1192 - 500, n * (b - a), 4), np.float32); o[:206] = np.concatenate([c] * n, 1)
    q = v[655:1192, 112:298].copy(); f = v[800:893, 112:298].copy(); f[:, :25] = 0; f[:, 155:] = 0; q[145:] = 0      # capitello, poi il fusto a tratti
    for y in range(145, 537, 93):
        z = f[:537 - y]; q[y:y + len(z)] = z
    for x in piloni:
        x = round(x / k); g = o[155:, x:x + 186]; al = q[:g.shape[0], :g.shape[1], 3:]; g[..., :3] = g[..., :3] * (1 - al) + q[:g.shape[0], :g.shape[1], :3] * al; g[..., 3:] = np.maximum(g[..., 3:], al)
    o = o[:, :round(lungo / k)]; return tinge(misura(o, round(lungo * S)), luce)


# dal fondo verso chi guarda, sul piano delle case
CASA = (30, .225); VIA = (236, 386, [92, 234]); BASSE = [("bottega-frutta", 360, .182), ("bottega-fiori", 486, .182)]
PALAZZI = [("palazzo-cotto", 612, .212), ("palazzo-salvia", 755, .212), ("palazzo-rosa", 954, .212)]
ALBERO = (246, .20); LAMPIONI = [(253, .205), (594, .205), (948, .205)]
BINARI, LUNGO_TRENO = M.BINARI, 440


def cespuglio():
    """La siepe di oggi, senza il ciuffo d'erba tagliato a destra: l'angolo basso e' quello di sinistra, a specchio."""
    M.S = S; q = M.ritaglio("4a-casa", 420, .040, .692, .243, .870, "giorno").copy(); h, w = q.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); k = np.clip((x / w - .775) / .04, 0, 1) * np.clip((y / h - .70) / .05, 0, 1); q = q * (1 - k[..., None]) + q[:, ::-1] * k[..., None]
    a = (q[..., 3] > .4).astype(np.uint8); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); a = cv2.dilate(cv2.morphologyEx(np.pad(a, ((0, 20), (0, 0)), mode="edge"), cv2.MORPH_OPEN, e), np.ones((3, 3), np.uint8))[:h]      # via gli steli isolati
    return (q * cv2.GaussianBlur(a.astype(np.float32), (0, 0), .7)[..., None]).astype(np.float32)


def lampione():
    """Il lampione col vetro chiaro e pulito: di quel che c'era dentro resta solo l'inchiostro. Senza la striscia di marciapiede sotto."""
    a = leggi("lampione")[:884]; m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(33, 95), (155, 95), (134, 185), (51, 185)])], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .6)[..., None]
    L = a[..., :3].max(2, keepdims=True); ink = np.clip((.66 - L) / .30, 0, 1) * a[..., 3:]; y = np.linspace(0, 1, a.shape[0])[:, None, None]; vetro = np.array([.95, .97, .95]) - np.clip((y - .11) / .1, 0, 1) * np.array([.10, .05, .02]); c = vetro * (1 - ink) + a[..., :3] * ink
    return np.dstack([a[..., :3] * (1 - m) + c * m, a[..., 3:] * (1 - m) + m]).astype(np.float32)


def pezzi_case(luce):
    """Il piano delle case in due: dietro il treno (niente) e davanti, piu' la neve. Il treno passa sotto a tutto e finisce dietro i palazzi."""
    t, n = tela("case"), tela("case")
    for i, (nome, x, k) in enumerate(BASSE):
        p, m, l, w, h = edificio(nome, k, luce, seme=3 + i); posa(t, p, x - m, TERRA + 1 - h - m); posa_neve(n, l, x, TERRA + 1 - h, 3 + i, ("bordo",))
    x, lungo, pil = VIA; v = viadotto(luce, lungo, pil); posa(t, v, x, TERRA + 1 - v.shape[0] / S)
    y = TERRA + 1 - v.shape[0] / S; copri = v[..., 3]; X, Y = round((x - X0) * S), round((y - Y0) * S); g = n[Y:Y + v.shape[0], X:X + v.shape[1]]; g *= (1 - copri[:g.shape[0], :g.shape[1], None])
    N.cappuccio(n, (x - X0) * S, (x + lungo - X0) * S, (y + 1.3 - Y0) * S, 2.3 * S, S, 41, scende=.5, passo=8); N.cappuccio(n, (x - X0) * S, (x + lungo - X0) * S, (y + 20.6 - Y0) * S, 1.9 * S, S, 42, scende=.9, passo=7)
    # davanti al viadotto: tutto cio' che copre anche la sua neve
    def davanti(p, x, y, l=None, seme=0):
        X, Y = round((x - X0) * S), round((y - Y0) * S); x0, y0 = max(X, 0), max(Y, 0); g = n[y0:Y + p.shape[0], x0:X + p.shape[1]]; g *= (1 - np.clip(p[y0 - Y:y0 - Y + g.shape[0], x0 - X:x0 - X + g.shape[1], 3:], 0, 1)); posa(t, p, x, y)
    q0 = cespuglio()
    def siepe(x, k, j):
        d = (round(q0.shape[1] * k), round(q0.shape[0] * k)); q = cv2.resize(q0, d, interpolation=cv2.INTER_AREA) if k != 1 else q0; y = TERRA + 2 - q.shape[0] / S; davanti(tinge(q, luce), x, y)
        N.chioma(n, np.dstack([np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1), q[..., 3]]), round((x - X0) * S), round((y - Y0) * S), S, 60 + j, .30, .70)
    for j, (x, k) in enumerate(((306, .92), (236, .86), (270, .78))):       # la siepe fra casa e viadotto: niente vuoti scuri
        siepe(x, k, 10 + j)
    a = leggi("albero"); a = a[:1008]; x, k = ALBERO; p = misura(a, round(a.shape[1] * k * S)); y = TERRA + 1 - p.shape[0] / S; davanti(tinge(p, luce), x, y); N.chioma(n, np.dstack([p[..., :3] / np.maximum(p[..., 3:], 1e-3), p[..., 3]]), round((x - X0) * S), round((y - Y0) * S), S, 5, .26, .62)
    p, m, l, w, h = edificio("casa-gialla", CASA[1], luce, .6, 2, specchio=True); davanti(p, CASA[0] - m, TERRA + 1 - h - m); posa_neve(n, l, CASA[0], TERRA + 1 - h, 11)
    for i, (nome, x, k) in enumerate(PALAZZI):
        p, m, l, w, h = edificio(nome, k, luce, .55, 20 + i); davanti(p, x - m, TERRA + 1 - h - m); posa_neve(n, l, x, TERRA + 1 - h, 20 + i)
    for j, (x, k) in enumerate(((-34, 1.0), (455, .60), (1150, 1.0))):
        siepe(x, k, j)
    for j, (x, k) in enumerate(LAMPIONI):
        a = lampione(); p = misura(a, round(a.shape[1] * k * S)); z = tinge(p, luce); y = TERRA + 1 - p.shape[0] / S
        if M.FORZA[luce]:
            f = M.FORZA[luce]; h_, w_ = p.shape[:2]; b = round(60 * S); e = np.zeros((h_ + 2 * b, w_ + 2 * b, 3), np.float32); cy, cx = b + round(.128 * h_), b + w_ // 2; g = np.zeros(e.shape[:2], np.float32)
            v = np.array([(-.225, .062), (.225, .062), (.135, .178), (-.135, .178)]) * (w_, h_) + (b + w_ / 2, b); cv2.fillPoly(g, [np.round(v).astype(np.int32)], 1.0, cv2.LINE_AA); g = cv2.GaussianBlur(g, (0, 0), .4 * S)
            z = np.pad(z, ((b, b), (b, b), (0, 0))); L = np.pad(p[..., :3].max(2), b); inch = np.clip((L - .12) / .2, 0, 1) * np.pad(p[..., 3], b) + (1 - np.pad(p[..., 3], b)); g *= inch; e = M.CALDO * g[..., None]
            al = cv2.GaussianBlur(e, (0, 0), 5 * S) * 1.1 + cv2.GaussianBlur(e, (0, 0), 14 * S) * 1.6; z = np.dstack([z[..., :3] * (1 - g[..., None] * f) + np.array([1., .90, .62]) * g[..., None] * f + al * f * (1 - g[..., None]), np.maximum(z[..., 3], g * f)]); x_, y_ = x - b / S, y - b / S
        else:
            x_, y_ = x, y
        davanti(z.astype(np.float32), x_, y_); X, Y = (x - X0) * S, (y - Y0) * S; w_ = p.shape[1]; h_ = p.shape[0]
        N.falda(n, X + .36 * w_, X + .64 * w_, Y + .030 * h_, .030 * h_, S, 70 + j, svasa=.17 * w_, copre=.75, passo=6, su=1.6, resti=False)
    g = np.random.default_rng(8); x = -20                 # mucchi ai piedi dei muri
    while x < 1100:
        w = g.uniform(22, 58); N.cappuccio(n, (x - X0) * S, (x + w - X0) * S, (TERRA + 1.6 - Y0) * S, g.uniform(3.4, 6.4) * S, S, int(x * 7) + 900, scende=.12, passo=14); x += w + g.uniform(10, 60)
    return t, n


def piani(luce="giorno"):
    M.S = S; P, NV = {n: tela(n) for n in VEL}, {}
    c = cv2.imread(M.M + "grezzi/1-cielo.jpg")[..., ::-1].astype(np.float32) / 255; t = P["cielo"]; w = round((393 + (2107 + 160) * .1) * S); c = cv2.resize(c, (w, w), interpolation=cv2.INTER_AREA)
    c = np.concatenate([c, c[::-1]]); x, y = round((X0 + 10) * S), round((Y0 + 20) * S); c = c[y:y + t.shape[0], x:x + t.shape[1]]
    if luce == "giorno":
        t[..., :3] = c
    else:
        MO.H, MO.K, MO.LUNA = t.shape[0], S * 393 / 720, (-9999, 0); z = MO.cielo(c, luce).astype(np.float32); t[..., :3] = z if luce == "sera" else MO.stelle(z, np.clip((c.min(2) - .12) / .75, 0, 1))
    t[..., 3] = 1
    a = leggi("monti"); a[:200] = 0; posa(P["monte"], tinge(misura(a, round(846 * S)), luce, 1), -20, 48)
    a = M.pezzo("3a-citta", 700, luce=luce, aria=.55); y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32) / S; cresta = 70 + 34 * np.clip((x - 652) / 48, 0, 1) ** 2
    a = a * np.where(x < 652, 1, np.clip((y - cresta) * S, 0, 1))[..., None].astype(np.float32); posa(P["citta"], a[:, ::-1], -700, 160); posa(P["citta"], a, 0, 160)
    b = M.accorda(M.pezzo("3b-citta", 700, luce=luce, aria=.55), a); r = np.clip(np.arange(b.shape[1]) / (36 * S), 0, 1)[None, :, None]; posa(P["citta"], b * r, 650, 145)
    for v, y in (("monte", 395), ("citta", 478)):
        t = P[v]; j = round((y - Y0) * S); t[j:] = cv2.GaussianBlur(t[j - 40:j].mean(0, keepdims=True), (0, 0), 90, borderType=cv2.BORDER_REPLICATE); n = 90; k = np.linspace(0, 1, n)[:, None, None]; t[j - n:j] = t[j - n:j] * (1 - k) + t[j:j + 1] * k
    # neve sui tetti della citta' lontana: i colmi arancioni diventano bianchi
    d = M.pezzo("3a-citta", 700); d = d * np.where(np.mgrid[0:d.shape[0], 0:d.shape[1]][1] / S < 652, 1, np.clip((np.mgrid[0:d.shape[0], 0:d.shape[1]][0] / S - cresta) * S, 0, 1))[..., None]; t = tela("citta")
    e = M.accorda(M.pezzo("3b-citta", 700), a if luce == "giorno" else d.astype(np.float32)); posa(t, d.astype(np.float32), 0, 160); posa(t, (e * r).astype(np.float32), 650, 145); q = t[..., :3]; ar = np.clip((q[..., 0] - q[..., 2] - .22) / .15, 0, 1) * np.clip((q[..., 0] - .55) / .15, 0, 1)
    k = np.clip(cv2.GaussianBlur(cv2.dilate(ar, np.ones((3, 5), np.uint8)), (0, 0), .8) * 1.25, 0, 1); g = cv2.resize(np.random.default_rng(3).random((60, 150)).astype(np.float32), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_CUBIC); k *= np.clip((g - .22) / .1, 0, 1); NV["citta"] = np.dstack([np.repeat(k[..., None], 3, 2) * N.BIANCO, k]).astype(np.float32)
    P["case"], NV["case"] = pezzi_case(luce)
    a = M.pezzo("5a-strada", 1320, luce=luce); y = TERRA - M.ALTO5 * a.shape[0] / S; posa(P["strada"], a[:, ::-1], -1320, y); posa(P["strada"], a, 0, y)
    NV["strada"] = t = tela("strada"); g = np.random.default_rng(12); x = -30
    while x < 1090:                                       # sul ciglio, a tratti: il selciato resta libero per i piedi
        w = g.uniform(50, 130); N.cappuccio(t, (x - X0) * S, (x + w - X0) * S, (615.4 - Y0) * S, g.uniform(4.2, 6.2) * S, S, int(x * 3) + 977, scende=.75, passo=13); x += w + g.uniform(6, 34)
    if luce != "giorno":
        NV = {n: tinge(q, luce, .55 if n == "citta" else 0) for n, q in NV.items()}
    P["treno"] = M.pezzo("7-treno", LUNGO_TRENO, luce=luce); return P, NV


def scena(P, NV, cam, treno=None, con_neve=True, luna=False):
    """Lo sfondo a una posizione della camera: ogni piano a pixel interi, mai riscalato."""
    h = P["cielo"].shape[0]; o = np.zeros((h, W, 3), np.float32)
    for n, v in VEL.items():
        x = round(cam * v * S)
        if n == "case" and treno is not None:             # sotto le case: esce da dietro casa, sparisce dietro i palazzi
            t = P["treno"]; X = round((treno - X0) * S) - x; Y = round((BINARI - .605 * t.shape[0] / S - Y0) * S); lim = round((PALAZZI[0][1] + 20 - X0) * S) - x; x0, x1 = max(X, 0, round((CASA[0] + 20 - X0) * S) - x), min(X + t.shape[1], W, lim)
            if x1 > x0:
                q = t[:, x0 - X:x1 - X]; g = o[Y:Y + t.shape[0], x0:x1]; g[:] = q[..., :3] + g * (1 - q[..., 3:])
        for q in (P[n], NV.get(n) if con_neve else None):
            if q is not None:
                q = q[:, x:x + W]; o = q[..., :3] + o * (1 - q[..., 3:])
        if n == "cielo" and luna:
            b = M.S; M.S = S; y, x_ = np.mgrid[0:h, 0:W]; lx, ly = (M.LUNA[0] - X0) * S, (M.LUNA[1] - Y0) * S; d = np.hypot(x_ - lx, y - ly); m = np.clip(18 * S - d, 0, 1)[..., None]; o = o + np.exp(-(d / (60 * S)) ** 1.3)[..., None] * np.array([.35, .42, .55]) * .8
            pieno = hexa("FFF6DC") - np.clip((np.hypot(x_ - lx - 5.7 * S, y - ly + 4 * S) - 12.7 * S) / (20 * S), 0, 1)[..., None] * np.array([.10, .10, .06]); o = np.clip(o * (1 - m) + pieno * m, 0, 1).astype(np.float32); M.S = b
    return np.clip(o, 0, 1)


if __name__ == "__main__":
    for luce in sys.argv[2:] or ["giorno"]:
        P, NV = piani(luce); r = [scena(P, NV, c, 300 + c * .4, luna=luce == "notte") for c in (0, 230, 460, 690)]; o = np.hstack(r); print(luce, o.shape)
        cv2.imwrite(T + "giro/scena-%s.jpg" % luce, (cv2.resize(o, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)[250:, :, ::-1] * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
