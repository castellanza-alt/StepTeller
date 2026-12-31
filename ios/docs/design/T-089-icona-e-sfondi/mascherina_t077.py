"""Mascherina e cappuccio di Slo (T-077), disegnati come forme sulla superficie della testa: un ellissoide girato di 19 gradi, su cui gli occhi
di Slo cadono a +-34 gradi. Tutto in px di Slo. Ogni funzione restituisce l'interno di un SVG."""
import numpy as np

C, A_, B_, GIRO = (521.0, 380.0), 352.0, 329.0, 19.0
INK, FILO = "#0d0d0d", 10.5
rad = np.radians


def su(u, v, r=1.0):
    """Dal volto allo schermo: u gradi dall'asse del viso (positivi verso il lato lontano), v gradi sopra gli occhi."""
    u, v = np.asarray(u, float), np.asarray(v, float); return np.stack([C[0] + A_ * r * np.cos(rad(v)) * np.sin(rad(u + GIRO)), C[1] - B_ * r * np.sin(rad(v))], -1)


def morbida(p, n=16, chiusa=True):
    """Catmull-Rom per punti dati."""
    p = np.asarray(p, float); q = np.vstack([p[-1:], p, p[:2]]) if chiusa else np.vstack([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]]); o = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = q[i - 1:i + 3]
        o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + ([] if chiusa else [p[-1:]]))


def d(p, chiusa=True):
    return "M" + "L".join("%.1f %.1f" % tuple(q) for q in p) + ("Z" if chiusa else "")


def filo(p, w=FILO, col=INK, chiusa=False, **k):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round" %s/>' % (d(p, chiusa), col, w, " ".join('%s="%s"' % (a.replace("_", "-"), b) for a, b in k.items()))


SFOCA = "".join('<filter id="s%d" x="-60%%" y="-60%%" width="220%%" height="220%%"><feGaussianBlur stdDeviation="%d"/></filter>' % (k, k) for k in (4, 7, 12, 20, 30))


# --- mascherina ------------------------------------------------------------------------------------------------------------------------
TINTE_M = dict(viola=("#6a35b8", "#8d57dc", "#3f1c7c", "#ffc62b", "#d98a10"), blu=("#1f5fd0", "#4c8cf0", "#123a8c", "#ffc62b", "#d98a10"), oro=("#ffc21f", "#ffe07a", "#d98a10", "#e5231b", "#a3130d"), rossa=("#e5231b", "#ff5a48", "#a3130d", "#ffc62b", "#d98a10"))


def piuma(base, punta, piega, largo, col, col_s, chiaro):
    """Una piuma morbida: costa curva, la punta che ricade, un paio di tagli sul bordo."""
    a, b = np.array(base, float), np.array(punta, float); t = np.linspace(0, 1, 60)[:, None]; nor = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a)); c = a * (1 - t) + b * t + nor * piega * t ** 2.2 - nor * piega * .55 * np.sin(np.pi * t)
    tg = np.gradient(c, axis=0); tg /= np.hypot(*tg.T)[:, None]; nn = np.stack([-tg[:, 1], tg[:, 0]], 1); w = largo / 2 * np.sin(np.pi * np.clip(t ** 1.2 * .895 + .08, 0, 1)) ** .75
    taglio = lambda q, k: 1 - k * np.exp(-((t - q) / .022) ** 2) * (t > q - .05); u, v = c + nn * w * taglio(.60, .42) * taglio(.80, .30), c - nn * w * taglio(.48, .38) * taglio(.72, .34); o = np.vstack([u, c[-1:] + tg[-1:] * largo * .16, v[::-1]])
    r = '<path d="%s" fill="%s"/>' % (d(o), col) + '<path d="%s" fill="%s" opacity=".6"/>' % (d(np.vstack([c, v[::-1]])), col_s) + '<path d="%s" fill="%s" opacity=".5"/>' % (d(np.vstack([c[14:46] + nn[14:46] * w[14:46] * .42, (c[14:46] + nn[14:46] * w[14:46] * .72)[::-1]])), chiaro)
    return filo(o, FILO * 1.8, chiusa=True) + r + filo(c[:50], 4.5, INK, opacity=.6)




def PIUME(b0):
    # basse e all'indietro: sopra la testa arriva la punta del fumetto, e non deve toccarle
    return "".join(piuma(b0 + np.array((6, 8)), b0 + np.array(q), k, w, *c) for q, k, w, c in (
        ((-146, -14), 40, 62, ("#17a79a", "#0b6d66", "#7fe0d4")), ((-58, -112), 36, 60, ("#e5231b", "#a3130d", "#ff9a8a")), ((-122, -72), 44, 70, ("#ffc62b", "#d98a10", "#fff0b0"))))


def mascherina(tinta="viola", alto=38.0, cala=13.0, r=1.035, piume=True):
    base, chiaro, scuro, bordo, bordo_s = TINTE_M[tinta]; LAR = 53.0
    vc = lambda u: alto - cala * (np.abs(u) / LAR) ** 2                      # il mezzo della maschera: scende verso le tempie, dove il nastro la tira
    m = lambda q: su(np.array([a for a, _ in q]), np.array([vc(a) + b for a, b in q]), r)
    # punte alte come ali, sotto quasi dritta, un arco per il naso
    ala = [(0, 7.0), (7, 8.4), (16, 11.4), (27, 13.2), (37, 14.4), (47, 17.0), (56, 21.5), (64, 28)], [(64, 28), (61.5, 18), (57, 8), (50, -1.5), (41, -8.2), (30, -11.6), (19, -11.6), (11, -9.2), (5.5, -4.6), (0, -2.6)]
    su_, giu = [m(morbida(q, 12, False)) for q in ala]; altra = [m(morbida([(-a, b) for a, b in q], 12, False)) for q in ala]
    fuori = np.vstack([su_, giu[1:], altra[1][::-1][1:], altra[0][::-1][1:-1]])
    def buco(s):                                           # a mandorla, con l'angolo di fuori in su
        p = morbida([(11.5, -1.6), (16, 2.8), (23, 5.4), (31, 6.6), (41, 9.6)], 10, False), morbida([(41, 9.6), (38, 3.6), (32.5, -1.6), (25, -4.6), (17.5, -4.6), (11.5, -1.6)], 10, False); return m([(s * a, b) for a, b in np.vstack([p[0], p[1]])])
    buchi = [buco(-1), buco(1)]; tutto = d(fuori) + "".join(d(b[::-1]) for b in buchi)
    def nastro(u0, u1, v0, v1, largo=3.5):
        u = np.linspace(u0, u1, 40); v = np.linspace(0, 1, 40) ** 1.15 * (v1 - v0) + v0; return np.vstack([su(u, v + largo / 2, 1.004), su(u, v - largo / 2, 1.004)[::-1]])
    vic, lon = nastro(-50, -109, vc(50) + 9, 15), nastro(50, 71, vc(50) + 9, 27)
    o = ['<defs>%s<clipPath id="dentro"><path clip-rule="evenodd" d="%s"/></clipPath><clipPath id="testa"><ellipse cx="%f" cy="%f" rx="%f" ry="%f"/></clipPath>'
         '<linearGradient id="gm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (SFOCA, tutto, C[0], C[1], A_ - 9, B_ - 9, chiaro, base, scuro)]
    o.append('<g clip-path="url(#testa)"><path d="%s" transform="translate(-5 15)" fill="#7a5a45" fill-rule="evenodd" opacity=".50" filter="url(#s7)"/></g>' % tutto)   # l'ombra sulla fronte
    for e in (vic, lon):
        o.append('<g clip-path="url(#testa)">' + '<path d="%s" transform="translate(-2 9)" fill="#7a5a45" opacity=".35" filter="url(#s4)"/>' % d(e) + filo(e, FILO * 1.4, chiusa=True) + '<path d="%s" fill="%s"/></g>' % (d(e), "#e5231b"))
    if piume:                                              # dalla punta vicina, piegate all'indietro
        b0 = m([(-47, 14)])[0]
        o.append(PIUME(b0))
    o.append(filo(fuori, FILO * 2, chiusa=True)); o.append('<path d="%s" fill="url(#gm)" fill-rule="evenodd"/>' % tutto)
    o.append('<g clip-path="url(#dentro)">' + filo(fuori, 30, scuro, True, opacity=.45) + filo(fuori, 19, bordo, True) + filo(fuori, 19, bordo_s, True, opacity=.0) + "".join(filo(b, 19, bordo, True) for b in buchi))
    for q, z in (([(-46, 14.5), (-36, 11), (-24, 9.6), (-12, 7.2), (-12, 5.4), (-24, 7.8), (-36, 9.0), (-46, 11.6)], .45), ([(12, 6.6), (24, 9.6), (36, 11), (45, 14), (45, 11.6), (36, 9.2), (24, 8), (12, 5)], .38)):
        o.append('<path d="%s" fill="#fff" opacity="%s"/>' % (d(morbida(m(q))), z))
    o.append("</g>" + "".join(filo(b, FILO * .72, chiusa=True) for b in buchi))
    g = m([(0, 3.4)])[0]; o.append('<path d="M%.1f %.1fl17 21l-17 21l-17 -21Z" fill="%s" stroke="%s" stroke-width="7" stroke-linejoin="round"/>' % (g[0], g[1] - 21, "#e5231b" if tinta != "rossa" else "#fffdf6", INK))      # la pietra in mezzo
    return "".join(o)


# --- cappuccio --------------------------------------------------------------------------------------------------------------------------
LANA = dict(avena=("#eadcc3", "#f8efdd", "#bfa684", "#fffaf0", "#d9cdb8"), panna=("#f6eee0", "#fffaf0", "#cbb79a", "#ffffff", "#ddd2c0"), grigia=("#cfd3dc", "#e6e9ef", "#969db0", "#fffdf6", "#d5d3d6"))
CORNO, CORNO_C, CORNO_S = "#c98a3c", "#eebb6a", "#8a5317"


def spessore(a):
    """Quanto la lana sporge dalla testa, per angolo sullo schermo (0 = destra, 90 = in alto): piena sopra e dietro, a zero dove entra nella sciarpa."""
    return np.interp(np.mod(a + 90, 360) - 90, [-90, -62, -38, -10, 30, 90, 150, 180, 205, 222, 240, 270], [1.0, 1.0, 1.02, 1.045, 1.06, 1.075, 1.075, 1.07, 1.05, 1.02, 1.0, 1.0])


def sagoma(a0, a1, n=160, piu=0.0):
    a = np.linspace(a0, a1, n); r = spessore(a) + piu; return np.stack([C[0] + A_ * r * np.cos(rad(a)), C[1] - B_ * r * np.sin(rad(a))], 1)


# il bordo attorno al viso: davanti sulla fronte e dal lato vicino, dietro alla guancia dal lato lontano (li' ciglia e contorno gli stanno sopra)
BORDO = [(71, 15), (63, 24), (50, 31.5), (32, 36.5), (12, 38.5), (-10, 38), (-32, 34), (-52, 26), (-67, 13), (-76, -3), (-81, -19), (-82, -33), (-74, -48)]
BORDO_L = [(63, 26), (70, 15), (73, 2), (74, -12), (75, -26), (74, -38)]


def ricci(p, passo, r0):
    """Il bordo di lana a riccioli: cerchi accostati lungo la linea, piu' stretti dove la testa gira."""
    g = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; o, s, k = [], passo * .3, 0
    while s < g[-1]:
        q = np.array([np.interp(s, g, p[:, 0]), np.interp(s, g, p[:, 1])]); lon = np.clip((q[0] - C[0]) / A_, -1, 1); sc = .62 + .38 * np.sqrt(1 - lon ** 2) if q[0] > C[0] else .80 + .20 * np.sqrt(1 - lon ** 2)
        o.append((q, r0 * sc * (1 + .10 * (-1) ** k))); s += passo * sc; k += 1
    return o


def corno(p, w0, w1, tacche=10):
    """Corno di montone: p sono i punti del mezzo, dall'attacco alla punta; largo w0, finisce in w1. Anelli curvi, luce sul lato di fuori."""
    c = morbida(p, 24, False); g = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; q = np.linspace(0, g[-1], 200); c = np.stack([np.interp(q, g, c[:, 0]), np.interp(q, g, c[:, 1])], 1); t = np.linspace(0, 1, 200)
    tg = np.gradient(c, axis=0); tg /= np.hypot(*tg.T)[:, None]; nn = np.stack([-tg[:, 1], tg[:, 0]], 1); gira = np.sign(np.cross(tg[40], tg[90])); w = (w1 + (w0 - w1) * (1 - t) ** .85)[:, None] / 2; E_ = -nn * gira
    fuori, dentro = c + E_ * w, c - E_ * w; o = np.vstack([fuori, c[-1:] + tg[-1:] * w1 * .45, dentro[::-1]]); r = filo(o, FILO * 2, chiusa=True) + '<path d="%s" fill="%s"/>' % (d(o), CORNO)
    r += '<path d="%s" fill="%s" opacity=".85"/>' % (d(np.vstack([dentro, (c - E_ * w * .30)[::-1]])), CORNO_S) + '<path d="%s" fill="%s"/>' % (d(np.vstack([(c + E_ * w * .74)[4:165], (c + E_ * w * .36)[4:165][::-1]])), CORNO_C)
    for z in np.linspace(.10, .84, tacche) ** .92:        # gli anelli
        k = int(z * 199); e = np.linspace(-1, 1, 9)[:, None]; r += filo(c[k] + E_[k] * w[k] * e + tg[k] * (1 - e ** 2) * w[k] * .34, 5.2, INK, opacity=.78)
    return r


def orecchio(base, punta, largo, giu, col, col_s, dentro="#f2a39a", dentro_s="#cf7770"):
    """Orecchio a foglia che ricade: attacco tondo e stretto, l'interno rosa verso chi guarda."""
    a, b = np.array(base, float), np.array(punta, float); t = np.linspace(0, 1, 60)[:, None]; nor = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a)); nor = nor * np.sign(nor[1]); c = a * (1 - t) + b * t - nor * giu * np.sin(np.pi * t)
    tg = np.gradient(c, axis=0); tg /= np.hypot(*tg.T)[:, None]; nn = np.stack([-tg[:, 1], tg[:, 0]], 1); f = largo * .5 * np.sin(np.pi * (t * .93 + .055)) ** .72 * (1 - .10 * t)
    o = morbida(np.vstack([c + nn * f, c[-1:] + tg[-1:] * largo * .06, (c - nn * f)[::-1], c[:1] - tg[:1] * largo * .10])[::3], 4); s = slice(9, 52); g = np.sin(np.pi * np.linspace(.04, .97, 43))[:, None] ** .6 * largo
    i = np.vstack([c[s] + nn[s] * g * .29 + nor * largo * .05, (c[s] - nn[s] * g * .25 + nor * largo * .05)[::-1]])
    return filo(o, FILO * 2, chiusa=True) + '<path d="%s" fill="%s"/>' % (d(o), col) + '<path d="%s" fill="%s"/>' % (d(i), dentro) + '<path d="%s" fill="%s" opacity=".65"/>' % (d(np.vstack([c[s] - nn[s] * g * .02 + nor * largo * .03, i[43:]])), dentro_s)


VICINO, LONTANO = ((214, 262), (66, 336)), ((838, 214), (950, 262))
CORNO_V = [(446, 88), (412, 32), (346, 8), (278, 34), (246, 100), (270, 164), (326, 172), (346, 128), (322, 106)]
CORNO_L = [(658, 74), (680, 24), (728, 2), (778, 24), (802, 76), (784, 126), (744, 130), (730, 98), (748, 82)]


def fiocchi(rr, ric):
    o = "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (q[0], q[1], r + FILO, INK) for q, r in rr) + "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (q[0], q[1], r, ric) for q, r in rr)
    for k, (q, r) in enumerate(rr):                         # un ricciolo dentro ogni fiocco
        t = np.linspace(0, 1, 26); a = rad(200 + 60 * (k % 3) + 400 * t); R = r * (.70 - .48 * t); o += filo(np.stack([q[0] + R * np.cos(a), q[1] - R * np.sin(a) + r * .06], 1), 5.0, "#c9a468")
    return o


def nuvolette(bordo, passo=60, r0=36):
    """Il bordo come le nuvole a spirale dei decori: volute grandi e poche, e fuori un nastro rosso col filo d'oro."""
    n = np.gradient(bordo, axis=0); n /= np.hypot(*n.T)[:, None]; no = np.stack([n[:, 1], -n[:, 0]], 1); no *= np.sign(((bordo - np.array([C[0] + 60, C[1] + 60])) * no).sum(1))[:, None]
    lon = np.clip((bordo[:, :1] - C[0]) / A_, 0, 1); q = (bordo + no * (43 - 14 * lon))[:-24]; o = [filo(q, 21 + FILO * 2), filo(q, 21, "#e0281d"), filo(q, 5.5, "#ffc62b")]
    rr = ricci(bordo, passo, r0); o.append("".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (c[0], c[1], r + FILO, INK) for c, r in rr) + "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fffaf0"/>' % (c[0], c[1], r) for c, r in rr))
    for k, (c, r) in enumerate(rr):
        t = np.linspace(0, 1, 60); a = rad(200 + 560 * t); R = r * (.82 - .70 * t); o.append(filo(np.stack([c[0] + R * np.cos(a), c[1] - R * np.sin(a)], 1), 6.0, "#c9a468"))
    return "".join(o)


def cappuccio(lana="avena", parti=("davanti",), nuvole=True):
    """Pezzi: dietro (interno, riccioli e orecchio dal lato lontano), davanti (lana, corna, riccioli), orecchio (quello vicino, che dondola)."""
    col, chiaro, scuro, ric, ric_s = LANA[lana]; o = ['<defs>%s</defs>' % SFOCA]; bordo = morbida(su(*np.array(BORDO, float).T, 1.0), 14, False); A0, A1 = -44, 232
    if "dietro" in parti:
        o.append(orecchio(*LONTANO, 68, 6, col, scuro)); arco = sagoma(A0, A1, 260)
        o.append(filo(arco, FILO * 2) + '<path d="%s" fill="%s"/>' % (d(arco), scuro)); o.append(fiocchi(ricci(morbida(su(*np.array(BORDO_L, float).T, 1.055), 14, False)[::-1], 47, 33), ric))
    if "davanti" in parti:
        sag = sagoma(16, A1, 240); lana_ = np.vstack([sag, bordo[::-1]])
        o.append('<defs><clipPath id="lana"><path d="%s"/></clipPath><radialGradient id="gl" gradientUnits="userSpaceOnUse" cx="600" cy="60" r="560"><stop offset="0" stop-color="%s"/><stop offset=".45" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient></defs>' % (d(lana_), chiaro, col, scuro))
        o.append(filo(sag, FILO * 2) + '<path d="%s" fill="url(#gl)"/><g clip-path="url(#lana)">' % d(lana_))
        for v in np.arange(-52, 88, 9.5):                  # la maglia: file di V, che si stringono dove la testa gira
            for u in np.arange(-120, 80, 11):
                if abs(u + GIRO) <= 74 and v < 70 and np.cos(rad(v)) * np.cos(rad(u + GIRO)) > .16:
                    o.append(filo(su([u - 4.6, u, u + 4.6], [v + 5.2, v, v + 5.2], 1.055), 5.0, scuro, opacity=.62))
        o.append(filo(sag, 46, scuro, opacity=.55, filter="url(#s12)"))
        for p, w in ((CORNO_V, 66), (CORNO_L, 54)):          # l'ombra delle corna sulla lana
            o.append(filo(morbida(p, 12, False) + (-4, 16), w, "#6b4a2a", opacity=.38, filter="url(#s7)"))
        o.append("</g>" + corno(CORNO_L, 58, 8, 9) + corno(CORNO_V, 72, 9, 10))
        o.append(fiocchi([((478, 66), 19), ((424, 122), 19), ((459, 99), 23)], ric) + fiocchi([((626, 66), 16), ((684, 98), 16), ((653, 87), 19)], ric))      # la lana all'attacco
        rr = ricci(bordo, 47, 31); o.append('<g opacity=".40" filter="url(#s7)">' + "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#7a5a45"/>' % (q[0] + (6 if q[0] < 500 else -4), q[1] + 12, r) for q, r in rr) + "</g>" + (nuvolette(bordo) if nuvole else fiocchi(rr, ric)))
    if "orecchio" in parti:
        o.append(orecchio(*VICINO, 86, -12, col, scuro))
    return "".join(o)


_b0 = su(-47, 38.0 - 13.0 * (47 / 53.0) ** 2 + 14, 1.035)      # la punta vicina della mascherina: da li' escono le piume
PERNO_P = (float(_b0[0]) + 6, float(_b0[1]) + 8)


def SOLO_PIUME():
    return "<defs>%s</defs>" % SFOCA + PIUME(_b0)
