"""L'icona con la Slo dell'app (T-089): python icona.py
Tre livelli da 1024: slo.png (Slo senza niente addosso, col guscio), addosso.png (adesso la sciarpa), linee.svg (le linee di velocita').
Lo sfondo blu e' in icon.json. A ogni festa si cambiano solo addosso.png e lo sfondo: vedi `icona_feste.py`.
Slo nasce dai pezzi originali di T-040 (3 volte piu' grandi di quelli dell'app); guscio e sciarpa sono disegnati qui, col contorno piu' grosso."""
import json, os, sys
sys.dont_write_bytecode = True
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d as gf

D = "/Volumes/SSD/Temp/NEAT/t040/slo/"; T = "/Volumes/SSD/Temp/NEAT/t089/icona/"
P = json.load(open(D + "pezzi.json")); Q = 3; N = 1024 * Q                          # si disegna al triplo e si riduce alla fine
K, UX, UY = 1.0, -72., -40.                                                       # da px di Slo a px dell'icona
INK = np.array([13, 13, 15], np.float32) / 255
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
rampa = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
TESTA, FILO, FINE = 27., 21., 13.                                                    # contorno della testa, del corpo e del guscio, righe interne: px dell'icona


def vuota(): return np.zeros((N, N, 4), np.float32)
def pt(p): return (np.asarray(p, float) - (UX, UY)) * K                               # px di Slo -> px dell'icona


def leggi(n):
    from PIL import Image
    a = np.asarray(Image.open(D + n + ".webp").convert("RGBA"), np.float32) / 255; a = a.copy(); a[..., :3] *= a[..., 3:]; return a


def pezzo(n, grossa=0., ing=1., righe=True, dx=0):
    """Un pezzo di Slo sulla tela, alfa premoltiplicata; `grossa`: di quanti px dell'icona crescono le righe nere."""
    a = leggi(n); q = P[n]; k = q["scala"] * K * Q * ing; cx, cy = (pt((q["cx"], q["cy"])) + (dx, 0)) * Q
    M = np.array([[k, 0, cx - k * a.shape[1] / 2], [0, k, cy - k * a.shape[0] / 2]]); z = cv2.warpAffine(a, M, (N, N), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    z = np.clip(z, 0, 1)
    if grossa:
        r = int(round(grossa * Q)); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); al = cv2.dilate(z[..., 3], e); c = z[..., :3] + (1 - z[..., 3:]); c = cv2.erode(c, e) if grossa < 9 else c
        ink = np.clip((.30 - c.max(2)) / .16, 0, 1)[..., None] * righe; base = z[..., :3] + INK * (al[..., None] - z[..., 3:]).clip(0); z = np.dstack([base * (1 - ink) + INK * ink * al[..., None], al])
    return z


def sopra(o, z): o[:] = z + o * (1 - z[..., 3:]); return o


def forma(p, liscia=0):
    m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(p) * Q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), liscia * Q) if liscia else m


def riga(p, w, chiusa=False):
    m = np.zeros((N, N), np.uint8); cv2.polylines(m, [np.round(np.asarray(p) * Q * 16).astype(np.int32)], chiusa, 255, max(1, round(w * Q)), cv2.LINE_AA, 4); return m.astype(np.float32) / 255


def dipingi(o, m, c): m = m[..., None]; o[..., :3] = o[..., :3] * (1 - m) + np.asarray(c, np.float32) * m; o[..., 3:] = o[..., 3:] * (1 - m) + m; return o


def spline(p, n=24, chiusa=False):
    p = np.asarray(p, float); q = np.vstack([p[-1:], p, p[:2]]) if chiusa else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]; t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.concatenate(o + ([] if chiusa else [q[-2:-1]]))


def giro_testa():
    """Il contorno della testa, chiuso sotto e lisciato: punti in px dell'icona."""
    a = leggi("testa")[..., 3]; a = (a > .5).astype(np.uint8); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (91, 91)); a = cv2.morphologyEx(np.pad(a, 100), cv2.MORPH_OPEN, e)
    c = max(cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(float) - 100; h = a.shape[0] - 200
    basso = c[:, 1] > .80 * h; g = cv2.convexHull(c.astype(np.float32))[:, 0]       # sotto, l'elastico: niente gobbe del collo
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(g[np.r_[0:len(g), 0]], axis=0).T))]; f = np.linspace(0, s[-1], 1400, endpoint=False); G = np.stack([np.interp(f, s, np.r_[g[:, i], g[0, i]]) for i in (0, 1)], 1)
    for i in (0, 1): G[:, i] = gf(G[:, i], 16, mode="wrap")
    q = P["testa"]; return pt((G - (a.shape[1] / 2 - 100, h / 2)) * q["scala"] + (q["cx"], q["cy"]))


def testa():
    G = giro_testa(); m = forma(G); t = pezzo("testa"); L = t[..., :3].max(2); c = t[..., :3] / np.maximum(t[..., 3:], 1e-3)
    buio = ((L < .72) & (c[..., 0] - c[..., 2] < .25)) | (t[..., 3] < .99); buio = cv2.dilate(buio.astype(np.uint8), np.ones((3 * Q * 3, 3 * Q * 3), np.uint8))      # la pelle senza il filo di oggi, stirata fino al nuovo
    r = 4; s = cv2.resize(c, (N // r, N // r), interpolation=cv2.INTER_AREA); b = cv2.resize(buio, (N // r, N // r), interpolation=cv2.INTER_NEAREST); w = cv2.dilate(cv2.resize(m, (N // r, N // r)), np.ones((15, 15))) > 0
    f = cv2.inpaint((np.clip(s, 0, 1) * 255).astype(np.uint8), ((b > 0) & w).astype(np.uint8), 5, cv2.INPAINT_TELEA).astype(np.float32) / 255; f = cv2.resize(cv2.GaussianBlur(f, (0, 0), 1.6), (N, N), interpolation=cv2.INTER_CUBIC)
    k = cv2.GaussianBlur((buio > 0).astype(np.float32), (0, 0), 2 * Q)[..., None]; c = c * (1 - k) + f * k; y, x = np.mgrid[0:N, 0:N].astype(np.float32) / Q
    giu = cv2.GaussianBlur(m, (0, 0), 26 * Q); c = c * (1 - .16 * np.clip(1 - giu, 0, 1) ** .8 * rampa(y, 330, 620))[..., None]  # un poco d'ombra verso il mento
    o = np.dstack([np.clip(c, 0, 1) * m[..., None], m]); return dipingi(o, riga(G, TESTA, True), INK), G


# il guscio: il labbro crema segue quello di oggi, la cupola rossa cresce verso sinistra. Punti in px dell'icona.
LABBRO_D = [(452, 590), (428, 650), (404, 716), (390, 786), (384, 860), (388, 936), (384, 1010), (376, 1090)]
LABBRO_S = [(366, 590), (344, 650), (322, 720), (308, 792), (302, 864), (304, 938), (300, 1010), (292, 1090)]
CUPOLA = [(350, 570), (270, 590), (190, 634), (120, 698), (68, 778), (38, 866), (32, 950), (42, 1030), (66, 1100)]
PIASTRE = [[(46, 842), (108, 872), (126, 966), (84, 1026), (34, 1024)], [(108, 872), (184, 764), (326, 738)], [(184, 764), (150, 672)], [(126, 966), (100, 1040), (130, 1110)], [(126, 966), (152, 1012), (304, 1030)]]


def guscio(o):
    cu = np.r_[spline(CUPOLA), spline(LABBRO_S)[::-1]]; la = np.r_[spline(LABBRO_S), spline(LABBRO_D)[::-1]]; m = forma(cu); y, x = np.mgrid[0:N, 0:N].astype(np.float32) / Q
    c = np.empty((N, N, 3), np.float32); c[:] = hexa("E8281F"); d = np.hypot((x - 225) / 225, (y - 850) / 310); c = c * (1 - .42 * rampa(d, .55, 1.25) ** 1.3)[..., None]
    dentro = 1 - np.maximum.reduce([riga(spline(q) if len(q) > 3 else q, FINE) for q in PIASTRE]); solco = cv2.GaussianBlur(1 - dentro, (0, 0), 9 * Q); c = c * (1 - .16 * np.clip(solco * 2.2, 0, 1))[..., None]
    luce = forma(spline([(148, 836), (202, 780), (286, 764), (282, 792), (214, 812), (172, 862)], chiusa=True), 5) * .55 + forma(spline([(172, 700), (222, 652), (296, 622), (290, 646), (226, 678), (184, 724)], chiusa=True), 5) * .45; c = c + (hexa("FF8A72") - c) * luce[..., None]
    dipingi(o, np.maximum(m, riga(cu, FILO, True)), INK); k = (m * dentro)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + np.clip(c, 0, 1) * k
    m = forma(la); a, b = spline(LABBRO_S), spline(LABBRO_D); xs, xd = np.interp(y[:, 0], a[:, 1], a[:, 0]), np.interp(y[:, 0], b[:, 1], b[:, 0]); u = (x - xs[:, None]) / np.maximum(xd - xs, 1)[:, None]
    c = hexa("FBEBC4") * (1 - rampa(u, .35, 1.0))[..., None] + hexa("D9B878") * rampa(u, .35, 1.0)[..., None]; dipingi(o, riga(la, FILO, True), INK); k = (m * (1 - riga(la, FILO, True)))[..., None]; o[..., :3] = o[..., :3] * (1 - k) + c * k; o[..., 3] = np.maximum(o[..., 3], m)
    for y0 in (712, 826, 940):                                                  # le tacche del labbro
        i = np.interp([y0, y0 + 8], a[:, 1], a[:, 0]); j = np.interp([y0, y0 + 8], b[:, 1], b[:, 0]); dipingi(o, riga([(i[0] + 8, y0 + 6), ((i[0] + j[0]) / 2, y0 + 11), (j[0] - 8, y0)], 8) * .8, hexa("7A5B28"))
    return o


def corpo():
    """Il busto senza il suo guscio: lo copre quello nuovo."""
    return pezzo("corpo", 5)


SCIARPA_U = 5


def sciarpa(G):
    """La fascia a righe: gira sotto il mento e sparisce dietro la testa, che ne copre il bordo alto."""
    u = np.linspace(0, 1, 81); x = 268 + (892 - 268) * u; su = 632 + 80 * np.sin(np.pi * u ** .92) ** .8 - 14 * u; h = 126 * np.sin(np.pi * (.05 + .90 * u)) ** .34; A = np.stack([x, su - 60], 1); B = np.stack([x + 16 * (.5 - u) * np.abs(2 * u - 1) ** 3, su + h], 1)
    p = np.r_[A, B[::-1]]; o = vuota(); dipingi(o, np.maximum(forma(p), riga(p, FILO, True)), INK); m = forma(p) * (1 - riga(p, FILO, True)); f = lambda R, q: np.stack([np.interp(q, u, R[:, 0]), np.interp(q, u, R[:, 1])], 1); g = lambda q: (1 - np.cos(np.pi * np.clip(q, 0, 1))) / 2 * .5 + np.clip(q, 0, 1) * .5
    c = np.empty((N, N, 3), np.float32); c[:] = hexa("E5231B"); n = 6; passo = 1 / n
    for i in range(n):
        a = (i + .5) * passo - passo * .22; q = np.linspace(a, a + passo * .44, 9); k = forma(np.r_[f(A, g(q + .015)), f(B, g(q - .015))[::-1]])[..., None]; c = c * (1 - k) + hexa("FFFDF6") * k
    ombra = np.clip(cv2.GaussianBlur(forma(G + (0, 34)), (0, 0), 5 * Q), 0, 1); c = c * (1 - .24 * ombra)[..., None]; o[..., :3] = o[..., :3] * (1 - m[..., None]) + c * m[..., None]
    via = 1 - np.clip(forma(G) + riga(G, TESTA, True), 0, 1); return o * via[..., None]


LINEE = [((0, 372), (452, 26), (0, 486)), ((70, 196), (352, 14), (132, 176)), ((0, 640), (104, 486), (0, 716)), ((806, 122), (1024, -14), (1024, 84))]

CIGLIA_D = [(((932, 356), (944, 384)), (954, 352), (968, 328)), (((944, 400), (950, 428)), (966, 400), (980, 380))]      # corte: 42 px d'aria dal bordo, che iOS arrotonda


def salva(o, n):
    o = cv2.resize(o, (1024, 1024), interpolation=cv2.INTER_AREA); c = o[..., :3] / np.maximum(o[..., 3:], 1e-4); from PIL import Image
    im = Image.fromarray((np.clip(np.dstack([c, o[..., 3]]), 0, 1) * 255 + .5).astype(np.uint8)); im.save(T + n + ".png", optimize=True); return im


def chiaro(o):
    """Per le versioni colorata e trasparente, che tengono solo la luminosita': il rosso sale, cosi' guscio e sciarpa si staccano dal fondo."""
    r = np.clip((o[..., 0] - o[..., 2]) * 1.7 - .25, 0, 1)[..., None]; z = o.copy(); L = o[..., :1]; z[..., :3] = o[..., :3] * (1 - r) + L * hexa("E0B4AC") * r; return z


def tutto():
    os.makedirs(T, exist_ok=True); t, G = testa(); o = vuota(); sopra(o, pezzo("braccio_l", 5)); sopra(o, corpo()); guscio(o); sopra(o, pezzo("braccio_v", 5)); sopra(o, t)
    sopra(o, pezzo("bocca_aperta", 2.5, 1.22)); sopra(o, pezzo("occhio_s", 3.5, 1, False)); sopra(o, pezzo("occhio_d", 3.5, 1, False, -4)); dipingi(o, riga(G, TESTA, True), INK)
    dipingi(o, forma([(902, 350), (934, 350), (938, 396), (912, 394)]), INK)
    for a, b, c in CIGLIA_D: dipingi(o, forma(np.r_[spline([a[0], b, c]), spline([a[1], (b[0] + 4, b[1] + 17), c])[::-1]]), INK)      # le ciglia di destra escono dal contorno, come nell'app
    h = sciarpa(G); salva(o, "slo"); salva(h, "addosso"); salva(chiaro(o), "slo-mono"); salva(chiaro(h), "addosso-mono")
    d = "".join('<path d="M%s Z" fill="#FFF1DA"/>' % " L".join("%d,%d" % q for q in p) for p in LINEE); open(T + "linee.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">%s</svg>' % d)


def consegna():
    """I livelli in App/AppIcon.icon, e icona.webp per l'introduzione: la stessa icona chiara, quadrata, 152 px come oggi."""
    import shutil
    from PIL import Image
    ios = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")); A = ios + "/App/AppIcon.icon/"
    for n in ("slo.png", "slo-mono.png", "addosso.png", "addosso-mono.png", "linee.svg"): shutil.copy(T + n, A + "Assets/" + n)
    d = json.load(open(A + "icon.json")); s, l = d["groups"]; due = lambda n: [{"value": n + ".png"}, {"appearance": "tinted", "value": n + "-mono.png"}]
    s["layers"] = [{"name": n, "glass": False, "image-name-specializations": due(n)} for n in ("addosso", "slo")]
    f = [c / 255 for c in BLU[0]], [c / 255 for c in BLU[1]]; d["fill-specializations"][0]["value"]["linear-gradient"] = ["srgb:%.5f,%.5f,%.5f,1.00000" % tuple(c) for c in f]
    json.dump(d, open(A + "icon.json", "w"), indent=1); y = np.linspace(0, 1, 1024)[:, None, None]; g = np.array(BLU[0]) * (1 - y) + np.array(BLU[1]) * y; i = Image.fromarray(np.repeat(g, 1024, 1).round().astype(np.uint8)).convert("RGBA")
    o = vuota(); [dipingi(o, forma(p), hexa("FFF1DA")) for p in LINEE]; o = cv2.resize(o, (1024, 1024), interpolation=cv2.INTER_AREA); i.alpha_composite(Image.fromarray((np.dstack([o[..., :3] / np.maximum(o[..., 3:], 1e-4), o[..., 3]]).clip(0, 1) * 255).astype(np.uint8)))
    for n in ("slo", "addosso"): i.alpha_composite(Image.open(T + n + ".png"))
    i.convert("RGB").save(T + "quadrata.png"); i.convert("RGB").resize((152, 152), Image.LANCZOS).save(ios + "/Shared/Mondo/icona.webp", quality=88, method=6)


BLU = ((12, 70, 214), (5, 28, 110))
if __name__ == "__main__":
    tutto(); consegna()
