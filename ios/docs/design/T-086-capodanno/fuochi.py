"""T-086, i fuochi: come si muove ogni scintilla e quando scoppia ogni fuoco. Quello che c'e' qui e' quello che si vede nel video; per l'app le stesse formule sono scritte in ../T-086-capodanno.md e i numeri in fuochi/spettacolo.json.
python fuochi.py json                       scrive fuochi/spettacolo.json
python fuochi.py fermi                      fuochi/fermo-1..4.webp, per «Riduci movimento»
Unita': 393 di larghezza dello schermo. y dal bordo alto del mondo dipinto, come la luna in mondo.json. Angoli: 0 a destra, cresce verso il basso."""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__)); PEZZI = os.path.join(QUI, "fuochi")
SALE = .62                                                # secondi del razzo prima dello scoppio
K = 3.4                                                   # quanto in fretta le scintille perdono la spinta


def tartaruga():
    """Slo di profilo, in punti: x, y (raggio 1), pezzo, colore."""
    o = []; A = lambda n, c, *p: o.extend([round(float(x), 3), round(float(y), 3), n, c] for x, y in p)
    a = np.linspace(np.pi, 2 * np.pi, 13); A("tonda", "rosso", *zip(-.20 + .64 * np.cos(a), .20 + .66 * np.sin(a)))      # guscio
    A("tonda", "rosso", *[(x, .30) for x in np.linspace(-.80, .40, 9)])                                                # bordo
    a = np.arange(6) * np.pi / 3; A("tonda", "rosa", *zip(-.20 + .24 * np.cos(a), -.10 + .21 * np.sin(a)))                # una scaglia
    a = np.linspace(-2.75, 2.0, 11); A("tonda", "giallo", *zip(.76 + .31 * np.cos(a), -.10 + .31 * np.sin(a)))              # testa
    A("stella", "acqua", (.84, -.14)); A("tonda", "giallo", (.54, .20), (-.93, .40), (-1.04, .32))                         # occhio, collo, coda
    for x in (-.56, .14): A("tonda", "giallo", (x, .43), (x + .03, .56), (x + .15, .60), (x + .25, .54), (x + .26, .42))    # zampe
    return o


def stella():
    p = []; v = [((1 if i % 2 == 0 else .46) * np.cos(-np.pi / 2 + i * np.pi / 5), (1 if i % 2 == 0 else .46) * np.sin(-np.pi / 2 + i * np.pi / 5)) for i in range(10)]
    for i in range(10):
        p.append([round(v[i][0], 3), round(v[i][1], 3), "stella" if i % 2 == 0 else "tonda", "b" if i % 2 == 0 else "a"]); w = v[(i + 1) % 10]; p.append([round((v[i][0] + w[0]) / 2, 3), round((v[i][1] + w[1]) / 2, 3), "tonda", "a"])
    return p


# gruppi: pezzo, colore (a, b), quante, raggio, vita, caduta, giro del primo (in passi), scala
TIPI = {"peonia": dict(vita=1.80, gruppi=[["goccia", "a", 18, 86, 1.80, 24, .25, 1.0], ["goccia", "b", 9, 52, 1.55, 18, .75, .78], ["tonda", "b", 9, 30, 1.35, 14, .25, .9]]),
        "salice": dict(vita=2.60, gruppi=[["lunga", "a", 17, 78, 2.60, 60, .25, 1.0], ["tonda", "b", 9, 44, 2.00, 42, .5, 1.0], ["stella", "a", 5, 22, 1.50, 26, .2, .8]]),
        "stella": dict(vita=2.10, raggio=68, caduta=10, punti=stella()),
        "crepitio": dict(vita=1.70, raggio=78, quante=28, una=.62),
        "tartaruga": dict(vita=2.90, raggio=74, caduta=6, punti=tartaruga())}
# secondo dello scoppio, tipo, x, y, scala, colori
SCALETTA = [[.70, "peonia", 150, 142, 1.05, "rosa", "giallo"], [1.95, "peonia", 280, 178, .80, "acqua", "azzurro"], [2.85, "salice", 92, 142, .95, "giallo", "rosso"], [4.15, "stella", 226, 146, 1.05, "giallo", "rosso"],
            [5.15, "peonia", 338, 200, .72, "viola", "acqua"], [5.80, "crepitio", 134, 156, 1.00, "giallo", "rosa"], [6.90, "salice", 256, 130, .95, "viola", "giallo"], [8.00, "peonia", 84, 158, .86, "azzurro", "rosa"],
            [8.55, "peonia", 310, 166, .86, "rosso", "giallo"], [9.10, "crepitio", 198, 128, 1.05, "acqua", "giallo"], [9.75, "tartaruga", 192, 152, 1.50, "giallo", "rosso"]]
DURATA = 12.65
DOPO = dict(ogni=[2.0, 4.0], x=[70, 325], y=[130, 185], scala=[.70, .95], tipi=["peonia", "peonia", "salice", "stella", "crepitio"],
            colori=[["rosa", "giallo"], ["acqua", "azzurro"], ["giallo", "rosso"], ["viola", "acqua"], ["azzurro", "rosa"], ["rosso", "giallo"]])
FERMI = [["fermo-1", "peonia", .62, "rosa", "giallo", 72, 128, .60], ["fermo-2", "salice", 1.05, "giallo", "rosso", 322, 136, .60], ["fermo-3", "stella", .80, "acqua", "rosa", 232, 96, .45], ["fermo-4", "tartaruga", .95, "giallo", "rosso", 190, 180, 1.05]]
BASSO = dict(y0=100, quanto=.63, scala=.62)               # dove il cielo e' poco (SE, testo grandissimo): y = y0 + (y - 110) * quanto dall'alto dei segni, e tutto piu' piccolo

lim = lambda v: float(np.clip(v, 0, 1))
spinta = lambda t, L: (1 - np.exp(-K * t)) / (1 - np.exp(-K * L))
cade = lambda t: t - (1 - np.exp(-1.6 * t)) / 1.6


def scintille(tipo, t, a, b):
    """Le scintille di uno scoppio dopo t secondi: x, y dal centro, giro, scala, opacita', nome del pezzo."""
    d = TIPI[tipo]; o = []
    if tipo == "crepitio":
        for i in range(d["quante"]):
            r = d["raggio"] * ((i + .5) / d["quante"]) ** .5; g = i * 2.39996; q = i * 7 % d["quante"] / (d["quante"] - 1) * (d["vita"] - d["una"]); u = (t - q) / d["una"]
            if 0 <= u <= 1:
                o.append((r * np.cos(g), r * np.sin(g) + 6 * u, .5 * (u - .5) * (1 if i % 2 else -1), np.sin(np.pi * u) ** .7 * (1.45 if i % 3 else 1.), 1., "stella-" + (a if i % 3 else b)))
        return o
    def una(ux, uy, R, L, g, gira, n, s):                 # gira: guarda dove corre, ma sempre un po' in fuori, cosi' non si ribalta quando ricade
        if not 0 <= t <= L: return
        f = lambda t: (R * ux * spinta(t, L), R * uy * spinta(t, L) + g * cade(t)); x, y = f(t); x1, y1 = f(t + .01); u = t / L
        o.append((x, y, np.arctan2((y1 - y) / .01 + uy * g * 1.6, (x1 - x) / .01 + ux * g * 1.6) if gira else 0., s * (.4 + .6 * lim(t / .14)) * (1 - .7 * lim((u - .55) / .45)), 1 - lim((u - .72) / .28), n))
    if "punti" in d:
        for x, y, n, c in d["punti"]:
            una(x, y, d["raggio"], d["vita"], d["caduta"], False, n + "-" + dict(a=a, b=b).get(c, c), 1.)
        return o
    for n, c, N, R, L, g, f, s in d["gruppi"]:
        for i in range(N):
            w = (i + f) * 2 * np.pi / N - np.pi / 2; una(np.cos(w), np.sin(w), R * (1 if i % 2 == 0 or n != "goccia" else .80), L, g, n in ("goccia", "lunga"), n + "-" + (a if c == "a" else b), s)
    return o


def pezzi_al(t, scaletta=SCALETTA):
    """Tutto quello che c'e' nel cielo al secondo t, dal fondo in su: nome, x, y, giro, scala, opacita'."""
    dietro, o = [], []
    for T0, tipo, x, y, s, a, b in scaletta:
        q = t - T0
        if -SALE <= q < 0:                                # il razzo sale da dietro i monti e rallenta
            u = 1 + q / SALE; h = 1 - (1 - u) ** 2; pende = (x - 196) * .10; o.append(("scia", x - pende * (1 - h), y + (330 - y) * (1 - h), np.arctan2(-(330 - y), pende), .85, 1 - lim((u - .9) / .1)))
        if 0 <= q <= TIPI[tipo]["vita"]:
            l = lim(q / .12) * (1 - lim((q - .10) / 1.0)) ** 1.5
            if l > .003: dietro.append(("alone-" + a, x, y, 0., min(s, 1.1) * (.7 + .3 * lim(q / .25)), l))
            o += [(n, x + s * px, y + s * py, g, s * k, op) for px, py, g, k, op, n in scintille(tipo, q, a, b)]
            if q < .28 and tipo != "crepitio": o.append(("scoppio", x, y, .15, s * (.25 + .75 * lim(q / .10)), 1 - lim((q - .10) / .18)))
    return dietro + o


def basso(r, i=2):
    """La stessa riga della scaletta (o dei fermi, i=5) per gli schermi col cielo basso."""
    r = list(r); r[i + 1] = BASSO["y0"] + (r[i + 1] - 110) * BASSO["quanto"]; r[i + 2] *= BASSO["scala"]; return r


_m = {}


def pezzo(n):
    if n not in _m:
        a = np.asarray(Image.open(os.path.join(PEZZI, n + ".webp")).convert("RGBA"), np.float32) / 255; j = json.load(open(os.path.join(PEZZI, "pezzi.json")))[n]; _m[n] = (cv2.copyMakeBorder(np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]]), 2, 2, 2, 2, cv2.BORDER_CONSTANT), a.shape[1] / j["w"])
    return _m[n]


def disegna(o, cose, dove):
    """Mette i pezzi su o (premoltiplicato, con o senza alfa). dove(x, y) -> x, y in pixel, pixel per unita'."""
    H, W = o.shape[:2]
    for n, x, y, g, s, op in cose:
        a, kp = pezzo(n); X, Y, k = dove(x, y); q = s * k / kp
        if q < .02 or op < .004: continue
        r = np.hypot(*a.shape[:2]) * q / 2 + 2; x0, y0, x1, y1 = max(int(X - r), 0), max(int(Y - r), 0), min(int(X + r) + 1, W), min(int(Y + r) + 1, H)
        if x0 >= x1 or y0 >= y1: continue
        b = a
        if q < .5:                                        # rimpicciolito molto: prima a meta', se no sgrana
            f = max(q * 1.6, .1); b = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); q *= a.shape[1] / b.shape[1]
        c, d = q * np.cos(g), q * np.sin(g); h, w = b.shape[:2]; M = np.float64([[c, -d, X - x0 - c * w / 2 + d * h / 2], [d, c, Y - y0 - d * w / 2 - c * h / 2]]); p = cv2.warpAffine(b, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR) * op; z = o[y0:y1, x0:x1]; z[:] = p[..., :z.shape[2]] + z * (1 - p[..., 3:])
    return o


def fermi():
    for n, tipo, t, a, b, *_ in FERMI:
        kp, lato = 4, 300; o = np.zeros((lato * kp, lato * kp, 4), np.float32); disegna(o, [(m, x, y, g, k, 1. if op > 0 else 0) for x, y, g, k, op, m in scintille(tipo, t, a, b)], lambda x, y: ((x + lato / 2) * kp, (y + lato / 2) * kp, kp)); al = o[..., 3:]
        ys, xs = np.where(al[..., 0] > .01); m = min(int(abs(np.r_[ys, xs] - lato * kp / 2).max() + 4), lato * kp // 2); c = lato * kp // 2; o = o[c - m:c + m, c - m:c + m]; al = o[..., 3:]; im = Image.fromarray((np.dstack([np.where(al > 1e-4, o[..., :3] / np.maximum(al, 1e-4), 0), al]).clip(0, 1) * 255 + .5).astype(np.uint8)); im.save(os.path.join(PEZZI, n + ".webp"), "WEBP", quality=86, alpha_quality=92, method=6); print(n, im.size, 2 * m / kp, "unita'")


def scrivi_json():
    t = sorted(r[0] for r in SCALETTA); n = max(sum(1 for y in t if x <= y < x + 1) for x in t); assert n <= 2, "piu' di due scoppi in un secondo"
    j = dict(sale=SALE, spinta=K, durata=DURATA, scaletta=[dict(zip(("t", "tipo", "x", "y", "scala", "a", "b"), r)) for r in SCALETTA], tipi=TIPI, dopo=DOPO, basso=BASSO, fermi=[dict(zip(("file", "x", "y", "scala"), (r[0], *r[5:]))) for r in FERMI], pezzi=json.load(open(os.path.join(PEZZI, "pezzi.json"))))
    s = json.dumps(j, indent=1, ensure_ascii=False); import re; s = re.sub(r"\[\s+([^\[\]{}]*?)\s+\]", lambda m: "[" + re.sub(r"\s+", " ", m.group(1)) + "]", s); s = re.sub(r"\{\s+([^\[\]{}]*?)\s+\}", lambda m: "{" + re.sub(r"\s+", " ", m.group(1)) + "}", s); open(os.path.join(PEZZI, "spettacolo.json"), "w").write(s + "\n"); print("scoppi in un secondo, al massimo", n, "- pezzi insieme, al massimo", max(len(pezzi_al(x)) for x in np.arange(0, DURATA, .05)))


if __name__ == "__main__":
    {"json": scrivi_json, "fermi": fermi}[sys.argv[1]]()
