"""I comandi della Home a fumetto (T-042): etichette, biglietto del Jolly, numero retinato, nastri e la strada delle tappe.
Tutto in punti su 393 x 852. Le scritte sono testo vero (Anton, il carattere dell'app). Le funzioni restituiscono pezzi di SVG."""
import base64, os
import numpy as np
from PIL import ImageFont
QUI = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.normpath(os.path.join(QUI, "../../../App/Fonts/Anton-Regular.ttf"))
FONT = os.path.dirname(ANTON) + "/"
# dopo Anton, il carattere della lingua: le cifre restano sempre di Anton
ALTRI = dict(ja=("JA", "DelaGothicOne-NEAT.ttf"), ko=("KO", "BlackHanSans-NEAT.ttf"))
LINGUA = "it"
INK, CARTA, ROSSO, ROSSO_S, GIALLO = "#141414", "#FFFEF9", "#E5231B", "#C81B14", "#FFC629"
CSS = "@font-face{font-family:AN;src:url('file://%s')} svg text{font-family:AN,JA,KO} " % ANTON + "".join("@font-face{font-family:%s;src:url('file://%s%s')} " % (n, FONT, f) for n, f in ALTRI.values())
LUCI = {"giorno": dict(prato="#7DBE66", colle="#5FA355", punti="#3E7F42", strada="#FFF3DA"),
        "sera": dict(prato="#9BA05C", colle="#7A834E", punti="#535C3A", strada="#FFE9C9"),
        "notte": dict(prato="#2B4470", colle="#20345C", punti="#15244A", strada="#C9D1EA")}


def largo(s, c):
    a = ImageFont.truetype(ANTON, 200); b = ImageFont.truetype(FONT + ALTRI[LINGUA][1], 200) if LINGUA in ALTRI else a
    return sum((b if ord(z) > 0x2E7F else a).getlength(z) for z in s) * c / 200


def testo(x, y, s, c, col="#fff", bordo=0, ancora="start", altro="", bc=INK):
    if LINGUA in ALTRI:                                # ideogrammi: bordo piu' sottile; sotto i 20 punti il carattere di sistema, che non si impasta
        bordo = min(bordo, c * .16)
        if c < 20:
            altro += ' style="font-family:AN,\'Hiragino Sans\',\'Apple SD Gothic Neo\';font-weight:800"'
    b = 'stroke="%s" stroke-width="%g" stroke-linejoin="round" paint-order="stroke"' % (bc, bordo) if bordo else ""
    return '<text x="%g" y="%g" font-size="%g" fill="%s" text-anchor="%s" %s %s>%s</text>' % (x, y, c, col, ancora, b, altro, s)


def poli(p, col, sp=2.6, altro=""):
    return '<path d="M%s Z" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round" %s/>' % (" L".join("%.1f,%.1f" % tuple(q) for q in p), col, INK, sp, altro)


def schizzo(x, y, r, seme, col=INK):
    """Una macchia d'inchiostro con qualche goccia."""
    g = np.random.default_rng(seme); n = 26; a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    ra = r * (.62 + .16 * g.random(n)); ra[g.choice(n, 7, False)] *= g.uniform(1.35, 1.95, 7)
    p = [(x + ra[i] * np.cos(a[i]), y + ra[i] * np.sin(a[i])) for i in range(n)]
    d = "M%.1f,%.1f " % tuple((np.array(p[-1]) + p[0]) / 2) + " ".join("Q%.1f,%.1f %.1f,%.1f" % (*p[i], *((np.array(p[i]) + p[(i + 1) % n]) / 2)) for i in range(n))
    s = '<path d="%s" fill="%s"/>' % (d, col)
    for _ in range(7):
        t, q = g.uniform(0, 6.28), r * g.uniform(1.15, 1.65); s += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x + q * np.cos(t), y + q * np.sin(t), r * g.uniform(.03, .09), col)
    return s


def retino(nome, col, h, y0, passo=4.6, giu=True, forza=.5):
    """Puntini che crescono verso il basso: il retino dei fumetti, come motivo di riempimento."""
    s = ""; righe = int(h / passo * 2) + 2
    for r in range(righe):
        t = r / righe; ra = passo * forza * max(0, (t - .38) / .62) ** .8
        if ra > .15:
            for k in (0, 1):
                s += '<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % ((k + (r % 2) / 2) * passo, r * passo / 2, ra, col)
    return '<pattern id="%s" width="%g" height="%g" y="%g" patternUnits="userSpaceOnUse">%s</pattern>' % (nome, passo, h + 4, y0, s)


def titolo(giorni, capitolo, seme=3):
    c1, c2 = 29, 14; w1, w2 = largo(giorni, c1) + 56, largo(capitolo, c2) + 26
    s = schizzo(8, 6, 17, seme) + schizzo(max(w1, w2) - 6, 44, 16, seme + 1)
    o = 'transform="translate(3,4)"'
    a = [(0, 3), (w1, 0), (w1 - 5, 39), (-5, 41)]; b = [(-1, 38), (w2 + 4, 36), (w2 - 1, 61), (-7, 63)]
    s += poli(a, INK, 2.6, o) + poli(b, INK, 2.6, o) + poli(b, ROSSO_S) + poli(a, "url(#oro)", 0) + poli(a, "url(#rg)", 0) + poli(a, "none")
    s += '<path d="M13,8 V37" stroke="%s" stroke-width="5.4" stroke-linecap="round"/><path d="M13,8 V36" stroke="#FFF3DA" stroke-width="2" stroke-linecap="round"/>' % INK
    s += poli([(14, 9), (32, 13), (27, 18), (32, 24), (14, 24)], ROSSO, 2.2)
    s += testo(41, 32.5, giorni, c1, "#fff", 6.5) + testo(9, 55, capitolo, c2, "#fff", 0, altro='letter-spacing=".35"')
    return '<g transform="translate(20,70) rotate(-5) skewX(-7)">%s</g>' % s


def jolly(n):
    t = "%s %d" % (JOLLY, n); c = 18.5; w = largo(t, c) + 50; pieno = n > 0
    d = "M4,0 H%g L%g,8 L%g,14 L%g,20 L%g,30 H2 L6,22 L0,15 L6,8 Z" % (w, w - 5, w, w - 5, w - 1)
    s = '<path d="%s" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round" transform="translate(2.5,3.5)"/>' % (d, INK, INK)
    s += '<path d="%s" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (d, "url(#arancio)" if pieno else "#8E8A93", INK)
    s += '<g transform="translate(12,-4) rotate(4)"><rect width="24" height="34" rx="4" fill="%s" stroke="%s" stroke-width="2.6"/><rect x="3" y="3" width="18" height="28" rx="2" fill="none" stroke="#fff" stroke-opacity=".6"/>%s</g>' % (ROSSO if pieno else "#6B6773", INK, stella(12, 17, 7.6, GIALLO if pieno else "#D9D5DE", 1.8))
    s += testo(43, 22, t, c, "#fff", 5)
    return '<g transform="translate(23,146) rotate(-4)">%s</g>' % s


def stella(x, y, r, col=GIALLO, sp=2.0):
    a = np.arange(10) * np.pi / 5 - np.pi / 2; q = np.where(np.arange(10) % 2, r * .5, r)
    return poli(np.stack([x + q * np.cos(a), y + q * np.sin(a)], 1), col, sp)


def tondi():
    s = schizzo(303, 83, 24, 11) + schizzo(355, 79, 24, 14)
    for x, y in ((303, 82), (355, 78)):
        s += '<circle cx="%g" cy="%g" r="22" fill="%s"/><circle cx="%g" cy="%g" r="22" fill="#fff" stroke="%s" stroke-width="3"/>' % (x + 2, y + 3.5, INK, x, y, INK)
    s += '<g fill="%s"><rect x="293" y="83" width="4.6" height="8" rx="1"/><rect x="299" y="76" width="4.6" height="15" rx="1"/><rect x="305" y="71" width="4.6" height="20" rx="1"/><rect x="311" y="79" width="4.6" height="12" rx="1"/></g>' % INK
    return s + '<g stroke="%s" stroke-width="2.4" stroke-linecap="round" fill="#fff"><path d="M344,70 H366 M344,78 H366 M344,86 H366"/><circle cx="360" cy="70" r="3"/><circle cx="350" cy="78" r="3"/><circle cx="357" cy="86" r="3"/></g>' % INK


def nastro(x, y, t, c=14.5, col=CARTA, tc=INK, rot=-3, coda=10):
    w = largo(t, c) + 24; h = c * 1.55
    s = ""
    for x0, v in ((0, -1), (w, 1)):                    # le code piegate dietro
        s += poli([(x0 - v * 9, 5), (x0 + v * coda, 5), (x0 + v * (coda - 5), 5 + h / 2), (x0 + v * coda, 5 + h), (x0 - v * 9, 5 + h)], "#D9D0BF" if col == CARTA else "#8E100B", 2.2)
    s += poli([(0, 0), (w, 0), (w, h), (0, h)], col, 2.4) + testo(w / 2, h * .78, t, c, tc, 0, "middle")
    return '<g transform="translate(%g,%g) rotate(%g)">%s</g>' % (x, y, rot, s)


PASSI, JOLLY = "PASSI", "JOLLY"


def numero(passi, obiettivo):
    c = min(80, 80 * 200 / largo(passi, 80)); w = largo(passi, c); al = 'letter-spacing="1"'
    s = testo(3, 5, passi, c, INK, 10, altro=al) + testo(0, 0, passi, c, "#fff", 9, altro=al) + testo(0, 0, passi, c, "url(#rn)", altro=al)
    x = w + 14; cp = min(27, 27 * (393 - 22 - 16 - x) / largo(PASSI, 27))
    s += testo(x + 2, -31, PASSI, cp, INK, 7) + testo(x, -34, PASSI, cp, "#fff", 6.5)
    return '<g transform="translate(22,735) rotate(-4) skewX(-6)">%s</g>' % s + nastro(22 + x + 7, 735 - (x + 40) * .07 - 24, obiettivo, 14.5, rot=-4)


def pannello(luce):
    q = LUCI[luce]
    s = '<path d="M-5,679 L398,651 V860 H-5 Z" fill="%s"/>' % q["prato"]
    s += '<path d="M-5,762 C60,730 120,742 190,752 C270,762 330,716 398,722 V860 H-5 Z" fill="%s"/><path d="M-5,762 C60,730 120,742 190,752 C270,762 330,716 398,722 V860 H-5 Z" fill="url(#rp)"/>' % q["colle"]
    for x, y in ((250, 700), (285, 716), (18, 752), (374, 690), (226, 730)):       # ciuffi d'erba
        s += '<path d="M%g,%g l-3,-7 M%g,%g v-9 M%g,%g l4,-7" stroke="%s" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>' % (x, y, x + 2, y, x + 4, y, q["punti"])
    return s + '<path d="M-5,675 L398,647" stroke="%s" stroke-width="13"/><path d="M-5,675 L398,647" stroke="#fff" stroke-width="7"/>' % INK


# --- la strada -------------------------------------------------------------------------------------------------------
TRACCIA = {"A": [(26, 790), (70, 798), (120, 794), (172, 782), (222, 788), (270, 808), (322, 816), (362, 800), (354, 774), (306, 766), (264, 754), (268, 734), (310, 726), (362, 722)],
           "B": [(28, 790), (68, 798), (112, 788), (154, 776), (198, 786), (240, 800), (282, 792), (320, 772), (358, 764)]}


def curva(p, n=900):
    from scipy.interpolate import splprep, splev
    t, _ = splprep(np.array(p, float).T, s=0); q = np.array(splev(np.linspace(0, 1, 4000), t)).T
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); u = np.linspace(0, L[-1], n)
    return np.stack([np.interp(u, L, q[:, 0]), np.interp(u, L, q[:, 1])], 1), L[-1]


def posto(n, spento):
    """I cinque luoghi, in un riquadro 40 x 40 col piede in (20, 39)."""
    R, G, C, B, L = (ROSSO, "#59657C", "#FFF3DA", "#8A5A34", "#7FC4F2") if not spento else ("#BFB9B4", "#8F9097", "#E9E5DE", "#A39C95", "#D5D9DE")
    P = lambda d, c, s=2: '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (d, c, INK, s)
    if n == 0:
        return P("M7,20 H33 V39 H7 Z", C) + P("M2,21 L10,7 H30 L38,21 Z", G) + P("M12,26 H20 V39 H12 Z", B, 1.6) + P("M24,25 H30 V31 H24 Z", GIALLO if not spento else C, 1.6) + '<path d="M13,12 L10,18 M20,11 V18 M27,12 L30,18" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    if n == 1:
        return P("M3,36 H37 V39 H3 Z", G, 1.6) + P("M8,10 Q8,5 13,5 H27 Q32,5 32,10 V35 H8 Z", C) + P("M8,24 H32 V35 H8 Z", R) + P("M11,10 H19 V20 H11 Z", L, 1.6) + P("M21,10 H29 V20 H21 Z", L, 1.6) + '<circle cx="13" cy="29.5" r="2.2" fill="%s" stroke="%s" stroke-width="1.2"/><circle cx="27" cy="29.5" r="2.2" fill="%s" stroke="%s" stroke-width="1.2"/>' % (GIALLO if not spento else C, INK, GIALLO if not spento else C, INK)
    if n == 2:
        return P("M1,35 Q20,12 39,35 L33,39 Q20,24 7,39 Z", R) + '<g stroke="%s" stroke-width="5.2" stroke-linecap="round" fill="none"><path d="M4,24 Q20,5 36,24"/><path d="M4,34 V21 M13,26 V15 M20,23 V13 M27,26 V15 M36,34 V21"/></g><g stroke="%s" stroke-width="2.2" stroke-linecap="round" fill="none"><path d="M4,24 Q20,5 36,24"/><path d="M4,34 V21 M13,26 V15 M20,23 V13 M27,26 V15 M36,34 V21"/></g>' % (INK, R)
    if n == 3:
        return P("M9,27 H31 V39 H9 Z", R) + P("M16,30 H24 V39 H16 Z", C, 1.6) + P("M2,28 Q10,24 12,18 H28 Q30,24 38,28 Z", G) + P("M13,12 H27 V19 H13 Z", R, 1.8) + P("M6,14 Q14,10 20,3 Q26,10 34,14 Z", G) + '<path d="M20,4 V-3" stroke="%s" stroke-width="4"/><path d="M20,3 V-2" stroke="%s" stroke-width="1.6"/>' % (INK, GIALLO)
    return bandiera(9, 39, 40, 25, 17, spento)


def bandiera(x, y, h, w, hs, spento=False, sp=2.2, fase=0):
    """Bandiera a scacchi: asta alta h, stoffa w x hs."""
    R, C = (ROSSO, "#FFF3DA") if not spento else ("#A9A3A0", "#ECE8E1"); s = ""
    f = lambda u, v: (x + u * w, y - h + 2 + v * hs + np.sin(u * 5.2 + fase) * hs * .13)
    for i in range(5):
        for j in range(3):
            q = [f(i / 5, j / 3), f((i + .5) / 5, j / 3), f((i + 1) / 5, j / 3), f((i + 1) / 5, (j + 1) / 3), f((i + .5) / 5, (j + 1) / 3), f(i / 5, (j + 1) / 3)]
            s += '<path d="M%s Z" fill="%s" stroke="%s" stroke-width=".4"/>' % (" L".join("%.1f,%.1f" % a for a in q), (R, C)[(i + j) % 2], (R, C)[(i + j) % 2])
    u = np.linspace(0, 1, 16); s += '<path d="M%s Z" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (" L".join("%.1f,%.1f" % a for a in [f(q, 0) for q in u] + [f(q, 1) for q in u[::-1]]), INK, sp)
    return '<path d="M%g,%g V%g" stroke="%s" stroke-width="%g" stroke-linecap="round"/><path d="M%g,%g V%g" stroke="#F3D9A4" stroke-width="%g" stroke-linecap="round"/>' % (x, y, y - h, INK, sp * 2.6, x, y, y - h, sp * .9) + s


def testina(slo_png):
    return "data:image/png;base64," + base64.b64encode(open(slo_png, "rb").read()).decode()


def tappe(obiettivo):
    """Sempre tre tappe, a un quarto, meta' e tre quarti, qualunque sia l'obiettivo (D-064)."""
    return [(0, 0), (1, .25), (2, .5), (3, .75), (4, 1)]


def dove(avanti):
    """La riga rossa sotto i giorni: quanta strada e' fatta (T-042-testi.md)."""
    for f, t in ((.01, "Si parte"), (.15, "Ancora all'inizio"), (.25, "Quasi a un quarto"), (.40, "Un quarto è fatto"), (.50, "Quasi a metà"), (.65, "Metà è fatta"), (.75, "Quasi a tre quarti"), (.90, "Tre quarti fatti"), (1, "Quasi finito")):
        if avanti < f:
            return t.upper()
    return "BANDIERINA PRESA"


def strada(v, avanti, luce, slo_png, posti=((0, 0), (1, .25), (2, .5), (3, .75), (4, 1))):
    p, L = curva(TRACCIA[v]); n = len(p); q = LUCI[luce]; i1 = max(1, int(avanti * (n - 1)))
    d = lambda a: "M" + " L".join("%.1f,%.1f" % tuple(z) for z in a)
    g = {"A": 15.0, "B": 17.0}[v]; k = {"A": .80, "B": .98}[v]
    s = '<path d="%s" fill="none" stroke="#C9D1EA" stroke-width="%g" stroke-linecap="round"/>' % (d(p), g + 9) if luce == "notte" else ""
    s += '<path d="%s" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="%g" stroke-linecap="round" transform="translate(0,4)"/>' % (d(p), g + 5)
    s += '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/><path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>' % (d(p), INK, g + 5, d(p), q["strada"], g)
    s += '<path d="%s" fill="none" stroke="%s" stroke-opacity=".38" stroke-width="1.8" stroke-dasharray="6 7"/>' % (d(p[i1:]), INK)
    if avanti > .002:
        s += '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>' % (d(p[:i1]), ROSSO, g)
        c, lato = 12.0, 1                                 # le orme di Slo: tre dita e il piede
        while c < avanti * L - 13:
            j = int(c / L * (n - 1)); t = p[min(j + 4, n - 1)] - p[max(j - 4, 0)]; a = np.degrees(np.arctan2(t[1], t[0]))
            s += '<g transform="translate(%.1f,%.1f) rotate(%.0f) translate(0,%.1f)" fill="#fff"><ellipse rx="2.5" ry="1.9"/><circle cx="3.3" cy="-1.7" r=".95"/><circle cx="3.9" cy="0" r=".95"/><circle cx="3.3" cy="1.7" r=".95"/></g>' % (*p[j], a, 3.4 * lato)
            c += 8.5; lato = -lato
    for m, f in sorted(posti, key=lambda q: p[int(q[1] * (n - 1))][1]):
        x, y = p[int(f * (n - 1))]; preso = avanti >= f - 1e-6; kk = k * (1.22 if m == 4 else 1)
        if m == 4:
            s += '<g transform="translate(%.1f,%.1f) scale(%g)">%s</g>' % (x - 9 * kk, y - 39 * kk, kk, posto(4, False))       # la meta si vede sempre
            if preso:
                s += stella(x, y, 9, GIALLO, 1.9)
        else:
            s += '<g transform="translate(%.1f,%.1f) scale(%g)">%s</g>' % (x - 20 * kk, y - 39 * kk - g / 2 + 1, kk, posto(m, not preso))
            s += stella(x, y, 7.4, GIALLO, 1.9) if preso and avanti > .002 else '<circle cx="%.1f" cy="%.1f" r="4.4" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, y, INK)
    x, y = p[min(i1, int(.925 * (n - 1))) if avanti > .002 else 0]       # alla bandierina si ferma accanto all'asta
    if v == "B" or avanti < 1:                           # dove sei: la testa di Slo in un tondo bianco
        r = 13.5; x += 0 if avanti > .002 else 4
        s += '<circle cx="%.1f" cy="%.1f" r="%g" fill="%s"/><circle cx="%.1f" cy="%.1f" r="%g" fill="#fff" stroke="%s" stroke-width="2.8"/>' % (x + 1.5, y + 3, r, INK, x, y, r, INK)
        s += '<image href="%s" x="%.1f" y="%.1f" width="25" height="25"/>' % (testina(slo_png), x - 12.7, y - 12.8)
    return s


def nuvola_esclamazione(cx, cy, w, h, t, c, punta):
    """Il fumetto spigoloso: solo per le esclamazioni."""
    n = 26; a = np.linspace(0, 2 * np.pi, n, endpoint=False) + .06; g = np.random.default_rng(5); r = np.where(np.arange(n) % 2, 1.0, 1.24 + .16 * g.random(n))
    p = np.stack([cx + w / 2 * r * np.cos(a), cy + h / 2 * r * np.sin(a)], 1)
    j = int(np.argmin(np.hypot(*(p - punta).T) + (np.arange(n) % 2) * 99)); p[j] = punta
    return poli(p + (3, 5), INK, 3) + poli(p, CARTA, 0) + poli(p, "url(#rb)", 0) + poli(p, "none", 3) + testo(cx, cy + c * .37, t, c, ROSSO_S, 0, "middle", 'transform="rotate(-4 %g %g)"' % (cx, cy))


def zeta(x, y):
    s = ""
    for dx, dy, c, r in ((0, 0, 17, -8), (17, -20, 24, 6), (41, -46, 33, -7)):
        s += '<g transform="translate(%g,%g) rotate(%g)">%s</g>' % (x + dx, y + dy, r, testo(0, 0, "Z", c, "#fff", 5.5))
    return s


def coriandoli(seme=8):
    g = np.random.default_rng(seme); s = ""
    for _ in range(34):
        x, y = g.uniform(8, 386), g.uniform(190, 600)
        if 60 < x < 250 and y > 330:
            continue
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="1.2" transform="rotate(%.0f %.1f %.1f)"/>' % (x, y, g.uniform(8, 13), g.uniform(5, 8), [ROSSO, GIALLO, "#fff", "#3FA9F5"][g.integers(4)], INK, g.uniform(0, 180), x, y)
    return s


def stato(ora):
    s = '<text x="50" y="35" font-size="17" font-weight="600" fill="#fff" style="font-family:T">%s</text>' % ora
    return s + '<g transform="translate(300,22)"><g fill="#fff"><rect y="8" width="3" height="4" rx="1"/><rect x="5" y="6" width="3" height="6" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" width="3" height="12" rx="1"/><rect x="42" width="24" height="12" rx="4"/><circle cx="30" cy="10.6" r="1.6"/></g><g fill="none" stroke="#fff" stroke-width="2.2"><path d="M23.5,4.4 a10,10 0 0 1 13,0"/><path d="M26,7.6 a6,6 0 0 1 8,0"/></g></g>'


def schermata(luce, ora, giorni, capitolo, n_jolly, passi, obiettivo, avanti, versione, slo_png, nastro2, sopra="", dietro=""):
    q = LUCI[luce]
    defs = '<linearGradient id="oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFDB57"/><stop offset="1" stop-color="#FFB01F"/></linearGradient><linearGradient id="arancio" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF8A3C"/><stop offset="1" stop-color="#FFB52E"/></linearGradient>'
    defs += retino("rn", "#A9ACB8", 84, -80) + retino("rg", "#F08A12", 40, 0, 4, forza=.42) + retino("rp", q["punti"], 130, 722, 6, forza=.30) + retino("rb", "#D9D6CE", 90, 340, 5, forza=.35)
    s = '<svg style="left:0;top:0" width="393" height="852" viewBox="0 0 393 852"><defs>%s</defs>' % defs
    s += dietro + pannello(luce) + strada(versione, avanti, luce, slo_png) + nastro2 + numero(passi, obiettivo)
    s += titolo(giorni, capitolo) + jolly(n_jolly) + tondi() + stato(ora) + sopra
    s += '<rect x="127" y="842" width="139" height="5" rx="2.5" fill="%s" opacity=".8"/></svg>' % ("#fff" if luce == "notte" else INK)
    return s
