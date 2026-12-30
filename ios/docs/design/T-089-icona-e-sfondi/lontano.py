"""Lontano, a Parigi (T-089): la torre a parte, la riva di la' della Senna (`citta`), i tetti e la collina (`monte`). python lontano.py [luci]
La torre non sta piu' in un piano: e' un'immagine sua, lenta, di sera e di notte scura e spenta (D-087), che l'app scala dalla base perche' la punta resti subito sotto i segni in alto.
La riva e' bassa e aperta: le gambe della torre si vedono. Case, alberi, barche e collina sono i disegni di T-077 (`parigi.py`), rimpiccioliti."""
import re, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from fogli import rendi, accendi, sopra, scrivi, T, PF
import parigi as Q
from venezia import Foglio, INK, NEVE, NEVE_S, SOTTILE, FINE, neve, arco
C = "#3c5a86"; SC = .52                                                                # quanto sono piccole le case dell'altra riva
R, B, G = "#d8433b", "#2b4a86", "#22685a"
# la riva: ("c" casa, "r" palazzo d'angolo, "v" viale d'alberi), larghezza vera sullo schermo, disegno
FILA = [("c", 40, dict(piani=2, muro="crema", negozi=((2, None),))), ("c", 44, dict(piani=3, muro="avorio", hp=18.5, negozi=((1, G),))), ("r", 20, dict(piani=2, muro="burro", tinta=2)), ("v", 150, {}),
        ("r", 20, dict(piani=2, muro="rosa", tinta=1)), ("c", 42, dict(piani=2, muro="rosa", negozi=((4, "#eaa92f"),))), ("c", 38, dict(piani=2, muro="crema", negozi=((3, None),), comi=((.24, 3),))), ("v", 170, {}),
        ("c", 38, dict(piani=2, muro="burro", negozi=((0, R),), tondi=True, comi=((.86, 3),))), ("c", 44, dict(piani=3, muro="avorio", hp=18, negozi=((1, G),))), ("r", 20, dict(piani=2, muro="crema", tinta=0)), ("v", 180, {}),
        ("r", 20, dict(piani=2, muro="rosa", tinta=4)), ("c", 44, dict(piani=2, muro="crema", negozi=((0, R),), gatti=True)), ("c", 36, dict(piani=2, muro="burro", negozi=((1, G),))), ("v", 190, {}),
        ("c", 40, dict(piani=2, muro="avorio", negozi=((4, "#eaa92f"),), tondi=True)), ("c", 42, dict(piani=3, muro="miele", hp=18, negozi=((0, R),))), ("r", 20, dict(piani=2, muro="avorio", tinta=3)), ("v", 160, {}), ("c", 44, dict(piani=2, muro="rosa", negozi=((3, None),))), ("c", 40, dict(piani=2, muro="crema", negozi=((0, R),)))]
BARCHE = [(118, 470, 92, 1, "#2b4a86", "#f7efe0", False), (392, 462, 84, -1, "#7c2f38", "#f4e2c4", False), (566, 476, 104, 1, "#8a3340", "#fff4dc", True), (820, 466, 96, -1, "#22685a", "#f7efe0", False), (1180, 472, 96, 1, "#2b4a86", "#f4e2c4", False)]


def dentro(pezzi, x, y, k, filo=1.0):
    """Un disegno di T-077 rimpicciolito: i fili si ingrossano perche' non spariscano."""
    s = "".join(pezzi); s = re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%.2f"' % (float(m[1]) * filo), s); return '<g transform="translate(%.2f %.2f) scale(%.3f)">%s</g>' % (x, y, k, s)


def riva(larga=1413, basso=603, seme=21):
    f = Foglio(seme); x = -6.0; case, viali = [], []
    for tipo, w, k in FILA: (viali if tipo == "v" else case).append((x, w, tipo, k)); x += w
    assert x >= larga, x
    for x, w, tipo, k in viali:                                                       # alberi bassi, a palla, e fra loro i lampioni
        for q in np.arange(x + 11, x + w - 6, 19.0): Q.albero(f, q, Q.TERRA - 3, 19 + 2 * np.sin(q), 6.4)
    for x, w, tipo, k in case:
        z = Foglio(int(x) + 40); (Q.casa if tipo == "c" else Q.rotonda)(z, 0, w / SC, **k); y = Q.TERRA * (1 - SC); f.g.append(dentro(z.g, x, y, SC, 1.25)); f.l.append(dentro(z.l, x, y, SC))
    Q.acqua(f, 0, larga, basso, ("#6fbcc4", "#378c9e", "#1d5f76"), [(x, w, Q.MURI[k["muro"]][0]) for x, w, _, k in case]); n = len(f.g); Q.lungofiume(f, -4, larga + 4, [])
    f.g[n:] = [q for q in f.g[n:] if 'r="1.7" fill="none"' not in q]                  # senza gli anelli d'ormeggio: da qui sono un puntino solo, e sembra una macchia
    lampioni = np.arange(24, larga, 57.0)
    for q in lampioni: Q.lampione(f, q, Q.TERRA - 3, 19)
    Q.copri(f)
    for q in lampioni: f.luce("M%.2f %.2fl-.9 -5.2h5.2l-.9 5.2Z" % (q - 1.7, Q.TERRA - 22))
    for b in BARCHE: Q.chiatta(f, *b)
    return "".join(f.g), "".join(f.l)


def collina(f, dx):
    """La collina col mulino di legno (T-077), spostata verso la fine della strada: davanti alla torre non passa mai."""
    r = f.r; g = Foglio(4); l = []; g.p("M176 404C214 392 236 352 276 334C300 324 346 322 366 332C404 350 420 392 462 404Z", "#e8f1fa", .5, col=C); g.p("M206 398C232 386 250 356 282 340", w=2.4, col=NEVE_S)
    for x, y, w, h in ((222, 392, 15, 17), (239, 380, 14, 17), (255, 367, 14, 18), (271, 354, 13, 17), (356, 356, 14, 18), (372, 368, 14, 17), (388, 382, 15, 18), (404, 394, 15, 16), (246, 398, 16, 20), (264, 388, 15, 21), (281, 376, 15, 22), (298, 366, 14, 22), (315, 364, 14, 21), (332, 368, 14, 21), (349, 378, 15, 21), (366, 390, 15, 21), (384, 400, 15, 18), (280, 402, 15, 20), (298, 394, 15, 22), (316, 392, 15, 22), (334, 396, 15, 22), (352, 404, 15, 20)):
        l = [e for e in l if e[0] + 1.8 < x - .8 or e[0] > x + w + .8 or e[1] + 3.2 < y - h - 6 or e[1] > y]; g.rett(x, y - h, w, h, ("#f8ead2", "#f3d9bd", "#fbf2e2", "#efcfb8")[int(r.integers(4))], .42, col=C); g.p(Q.trapezio(x - .8, x + w + .8, y - h, x + 2.2, x + w - 2.2, y - h - 5), "#8fa6c6", .42, col=C); g.p("M%.1f %.1fH%.1f" % (x + 2, y - h - 5, x + w - 2), w=1.8, col=NEVE)
        for i in range(int((w - 2) / 4)):
            for j in range(2):
                q = (x + 2 + i * 4.2, y - h + 2.6 + j * 6.2); g.p("M%.1f %.1fh1.8v3.2h-1.8Z" % q, "#4f709c"); l.append(q) if r.random() < .4 else 0
    for x, y in ((300, 338), (346, 336), (354, 340), (290, 344)): g.g.append('<circle cx="%.1f" cy="%.1f" r="4.4" fill="#5f9a78" stroke="%s" stroke-width=".45"/>' % (x, y - 3, C)); neve(g, x - 3.8, x + 3.8, y - 5.2, 2.6, .3, 3)
    x, y = 322.0, 336.0; g.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x - 10, y, x - 6.6, y - 34, x + 6.6, x + 10, y), "#e3c08c", .55, col=C); g.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x + 4, y, x + 3, y - 34, x + 6.6, x + 10, y), "#c49a63", 0, opacity=.85)
    for k in range(-3, 4): g.p("M%.2f %.1fL%.2f %.1f" % (x + k * 2.7, y - 11, x + k * 1.9, y - 34), w=.36, col="#a97f4c")
    g.p("M%.1f %.1fL%.1f %.1fH%.1fL%.1f %.1fZ" % (x - 10.6, y, x - 9.4, y - 11, x + 9.4, x + 10.6, y), "#dcdfe4", .5, col=C)
    for u, v in ((-2.4, 25), (-2.6, 9.5)): g.p(arco(x + u + 1, y - v + 4, 3.4, 6.0, False), "#3d5b8a", .36, col=C); l.append((x + u, y - v))
    g.p("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ" % (x - 7.6, y - 34, x - 6, y - 45, x + 6, y - 45, x + 7.6, y - 34), "#8fa6c6", .55, col=C); neve(g, x - 6.4, x + 6.4, y - 38.0, 4.6, .3, 5); m = y - 35.0
    for a in (28, 118, 208, 298): g.g.append('<g transform="translate(%.1f %.1f) rotate(%d)">' % (x, m, a)); g.p("M0 0V-27", w=1.5, col=C); g.p("M.6 -7h5.4v-20H.6Z", "#fffaf0", .42, col=C); g.p("M.6 -12h5.4M.6 -17h5.4M.6 -22h5.4M3.3 -7v-20", w=.36, col=C); g.g.append("</g>")
    g.g.append('<circle cx="%.1f" cy="%.1f" r="2" fill="#ffc62b" stroke="%s" stroke-width=".5"/>' % (x, m, C)); t = '<g transform="translate(%.1f -14)">%s</g>'; f.g.append(t % (dx, "".join(g.g))); f.l.append(t % (dx, "".join('<path d="M%.1f %.1fh1.8v3.2h-1.8Z"/>' % q for q in l)))


def mongolfiera(f, x, y, R0=14.5):
    """La mongolfiera col cuore (T-077)."""
    s = "M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ" % (x - 3.4, y + R0 * 1.18, x - R0 * 1.5, y + R0 * .35, x - R0 * 1.12, y - R0, x, y - R0, x + R0 * 1.12, y - R0, x + R0 * 1.5, y + R0 * .35, x + 3.4, y + R0 * 1.18); f.p(s, "#fff6e6", .6, col=C); f.g.append('<clipPath id="mg"><path d="%s"/></clipPath><g clip-path="url(#mg)">' % s)
    for q in (-1, 1): f.p("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fL%.1f %.1fL%.1f %.1fZ" % (x + q * 2.2, y + R0 * 1.2, x + q * R0 * .86, y + R0 * .4, x + q * R0 * .80, y - R0 * .6, x + q * 1.6, y - R0 * 1.05, x + q * 30, y - R0 * 1.1, x + q * 30, y + R0 * 1.2), "#ee4a44", .4, col=C)
    f.g.append("</g>"); f.p(s, "none", .6, col=C); f.p("M%.1f %.1fc-1.4 -3.4 -6.0 -2.6 -5.6 1.0c.3 2.6 3.4 4.4 5.6 6.4c2.2 -2.0 5.3 -3.8 5.6 -6.4c.4 -3.6 -4.2 -4.4 -5.6 -1.0Z" % (x, y - 3.6), "#ee4a44", .42, col=C); f.p("M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f" % (x - 3.2, y + R0 * 1.18, x - 2.4, y + R0 * 1.58, x + 3.2, y + R0 * 1.18, x + 2.4, y + R0 * 1.58), w=.5, col=C); f.rett(x - 3, y + R0 * 1.56, 6, 4.4, "#b9774a", .5, col=C)


def fondo(larga=846.333, basso=500):
    """I tetti lontani ai due capi della strada; nel mezzo, dove passa la torre, solo giardini."""
    f = Foglio(9); r = f.r; largo = lambda x: 0 if 252 < x < 566 else 1
    def fila(y0, h0, h1, muri, tetti, passo, s):
        x = -8.0
        while x < larga + 8:
            w, h = r.uniform(*passo), r.uniform(h0, h1)
            if largo(x) and largo(x + w):
                f.rett(x, y0 - h, w, h + 14, muri[int(r.integers(len(muri)))], s, col=C); f.p(Q.trapezio(x - .3, x + w + .3, y0 - h, x + 1.6, x + w - 1.6, y0 - h - 5), tetti, s, col=C); f.p("M%.2f %.2fH%.2f" % (x + 1.8, y0 - h - 5, x + w - 1.8), w=1.5, col=NEVE); q = x + w * r.uniform(.2, .8); f.rett(q - 1.6, y0 - h - 8.4, 3.2, 3.6, "#e7cdb4", s, col=C)
                for k in range(int((w - 2) / 3.4)):
                    for j in range(int((h - 2) / 5.2)):
                        g = "M%.1f %.1fh1.4v2.6h-1.4Z" % (x + 1.6 + k * 3.4, y0 - h + 2.0 + j * 5.2); f.p(g, "#5a7aa6"); f.luce(g) if r.random() < .22 and y0 > 400 else 0
            x += w
    fila(386, 12, 34, ("#cfdcec", "#c4d4e8", "#d6dfeb"), "#a5bad6", (12, 24), .3); collina(f, 366); fila(404, 10, 24, ("#f3e6d2", "#efdcc4", "#e9dfd6", "#f6ead6"), "#93a9c8", (13, 26), .4); f.p("M0 402H%.1fV%.1fH0Z" % (larga, basso), "#dfeefa"); f.p("M0 402H%.1f" % larga, w=1.6, col=NEVE)
    for x in np.arange(250, 572, 8.6): f.g.append('<circle cx="%.1f" cy="398" r="5.6" fill="#5f9a78" stroke="%s" stroke-width=".45"/>' % (x, C)); neve(f, x - 4.8, x + 4.8, 395.0, 3.2, .3, 4)
    mongolfiera(f, 172, 262); return "".join(f.g), "".join(f.l)


ALTA, MEZZA = 292.0, 82.0                                                              # la torre: dalla base alla punta, e mezza larghezza dell'immagine, in punti


def torre():
    """La torre di T-077 ingrandita. Mai luci (D-087)."""
    k = ALTA / 188.5; return dentro([Q.torre(cx=0.0)[0]], MEZZA, ALTA + 4 - 404 * k, k, .86)


if __name__ == "__main__":
    luci = sys.argv[1:] or ["giorno"]; g, l = riva(); A, AL = rendi(g, "riva", 1413), rendi(l, "riva-l", 1413); g, l = fondo(); F, FL = rendi(g, "fondo", 846.333), rendi(l, "fondo-l", 846.333); W = rendi(torre(), "torre", MEZZA * 2)[:round((ALTA + 10) * 3)]
    for q in luci:
        scrivi(accendi(A, AL, q, .45, .10), "citta-" + q); z = accendi(F, FL, q, 1, .26, "A9D2F2"); z[1500:] = 0; scrivi(z, "monte-" + q); w = accendi(W, W * 0, q, .45, .05, "A9D2F2"); w[..., :3] *= dict(giorno=1, sera=.74, notte=.86)[q]; scrivi(w, "torre-" + q); print(q, flush=True)
