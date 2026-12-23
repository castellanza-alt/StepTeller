"""Le tre proposte di bottone (T-040): cartello, guscio, bandiera. SVG disegnati a mano, un po' storti, nello stile del mondo.

svg(tipo, testo, stato, larg, luce) -> (svg, altezza sopra la riga dell'erba). Stati: riposo, premuto, spento.
Ogni forma sta «piantata»: la riga y = 0 del disegno e' l'erba sotto la strada.
"""
INK = "#141414"
FILI = [(0, 0), (1, .6), (.35, .2), (.8, .9), (.1, .5), (.62, .12)]


def erba(x, y, s=1.0, giu=0):
    """Un ciuffo di tre fili come quelli del mondo; `giu` lo apre e lo abbassa (il bottone lo schiaccia)."""
    g = giu
    fili = ((-1, -5 - g, -8 + g), (0, .6, -12 + g * 1.4), (1, 6 + g, -8 + g))
    return '<g transform="translate(%.1f,%.1f) scale(%.2f)">' % (x, y, s) + "".join(
        '<path d="M%.1f,0 Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,0 Z" fill="#7DB04A" stroke="%s" stroke-width="1.5" stroke-linejoin="round"/>'
        % (k * 2.6 - 2, k * 2.6 - 1.6 + dx * .2, h * .6, k * 2.6 + dx, h, k * 2.6 + 1.6 + dx * .5, h * .4, k * 2.6 + 2, INK) for k, dx, h in fili) + "</g>"


def testo(t, x, y, col, corpo=21, ombra=None, alfa=1):
    st = 'font-family="NeatSF" font-weight="800" font-size="%g" text-anchor="middle"' % corpo
    o = '<text x="%.1f" y="%.1f" %s fill="%s">%s</text>' % (x, y + 1.4, st, ombra, t) if ombra else ""
    return '<g opacity="%g">%s<text x="%.1f" y="%.1f" %s fill="%s">%s</text></g>' % (alfa, o, x, y, st, col, t)


def cartello(t, stato, L):
    giu = {"riposo": 0, "premuto": 9, "spento": 0}[stato]
    rot = {"riposo": -1.2, "premuto": 1.0, "spento": -1.2}[stato]
    sp = stato == "spento"
    c1, c2, c3 = ("#E9BE86", "#D49A5C", "#B87A40") if not sp else ("#DDD3C0", "#CDC1AB", "#B9AC95")
    pal = "#A86E3A" if not sp else "#A99C88"
    alto, h = -84 + giu, 58
    punta = L - 4
    asse = "M8,%d C60,%d 180,%d %d,%d L%d,%d L%d,%d C200,%d 80,%d 7,%d C3,%d 11,%d 5,%d C10,%d 4,%d 8,%d Z" % (
        alto + 3, alto - 1, alto + 3, L - 40, alto, punta, alto + h / 2 + 1, L - 41, alto + h,
        alto + h - 2, alto + h + 2, alto + h - 1, alto + h - 14, alto + h - 20, alto + 36, alto + 26, alto + 16, alto + 3)
    ven = "".join('<path d="M%d,%.1f q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>'
                  % (x, alto + y, w / 2, k, w, 1, c3) for x, y, w, k in
                  ((16, 14, 44, -4), (22, 46, 60, 4), (L - 116, 12, 52, 4), (L - 128, 48, 62, -4), (12, 30, 22, 5), (L - 74, 30, 14, 3)))
    nodo = '<ellipse cx="42" cy="%.1f" rx="6" ry="3.6" fill="none" stroke="%s" stroke-width="1.6" opacity=".6"/>' % (alto + 34, c3)
    pali = "".join('<path d="M%d,%.1f l.8,%.1f h15 l-.6,%.1f z" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>'
                   '<path d="M%d,%.1f v%.1f" stroke="#fff" stroke-width="3" opacity=".22"/>'
                   % (x, alto - 9, 4 - alto + 9, -(4 - alto + 9), pal, INK, x + 4.5, alto + h + 6, max(2, -alto - h - 8)) for x in (62, L - 104))
    chiodi = "".join('<circle cx="%d" cy="%.1f" r="2.7" fill="#5b4a3a" stroke="%s" stroke-width="1.2"/>' % (x, alto + y, INK)
                     for x in (70, L - 96) for y in (9, h - 9))
    rosso = "" if sp else '<path d="M%d,%d L%d,%d L%d,%d Z" fill="url(#rc)"/>' % (L - 40, alto, punta, alto + h / 2 + 1, L - 41, alto + h)
    out = pali + '<g transform="rotate(%g %d %d)">' % (rot, L / 2, alto + h / 2)
    if stato != "premuto":
        out += '<path d="%s" fill="%s" transform="translate(0,5)" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (asse, c3 if not sp else "#9d917d", INK)
    out += '<path d="%s" fill="url(#%s)" />' % (asse, "ls" if sp else "l") + rosso
    out += '<path d="M14,%.1f C80,%.1f 180,%.1f %d,%.1f" stroke="#fff" stroke-width="3.4" stroke-linecap="round" fill="none" opacity=".45"/>' % (alto + 6, alto + 3, alto + 6, L - 60, alto + 4.5)
    out += ven + nodo + chiodi + '<path d="%s" fill="none" stroke="%s" stroke-width="2.8" stroke-linejoin="round"/>' % (asse, INK)
    out += testo(t, (L - 24) / 2 + 2, alto + h / 2 + 8, INK, 22, "rgba(255,240,210,.75)", .45 if sp else 1) + "</g>"
    out += erba(60, 3, 1.15, giu * .4) + erba(74, 4, .95, giu * .3) + erba(L - 106, 4, 1, giu * .4) + erba(L - 90, 3, 1.15, giu * .3)
    return out


def guscio(t, stato, L):
    p = stato == "premuto"
    sp = stato == "spento"
    H = 88 if not p else 70                       # premuto: si accuccia e si allarga
    a, b = (10, L - 10) if not p else (4, L - 4)
    m = (a + b) / 2
    y0 = -12
    dom = "M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z" % (a + 6, y0, a + 4, y0 - H * .62, a + 58, -H - 9, m - 6, -H - 10, b - 50, -H - 9, b - 3, y0 - H * .58, b - 6, y0)
    orlo = "M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z" % (
        a, y0 - 5, a + 60, y0 - 12, b - 70, y0 - 10, b, y0 - 5, b + 5, y0 + 2, b + 3, y0 + 11, b - 7, y0 + 11,
        b - 80, y0 + 15, a + 70, y0 + 14, a + 8, y0 + 11, a - 3, y0 + 11, a - 5, y0 + 1, a, y0 - 5)
    kx = (b - a) / 325.0
    X = lambda x: a + (x - 10) * kx
    Y = lambda y: y0 + (y + 12) * (H + 0.0) / 80
    # scaglie: solo ai lati e lungo il bordo alto, il centro resta libero per la scritta
    def P(*q):
        return "M" + " L".join("%.1f,%.1f" % (X(x), Y(y)) for x, y in q)
    righe = [P((62, -80), (74, -62), (60, -40), (72, -18)), P((60, -40), (17, -42)), P((74, -62), (112, -74), (118, -90)),
             P((112, -74), (222, -75), (229, -90)), P((222, -75), (266, -62), (281, -80)), P((266, -62), (281, -40), (269, -18)), P((281, -40), (326, -42))]
    c = "gs" if sp else "g"
    out = '<ellipse cx="%g" cy="4" rx="%g" ry="7" fill="#3c4a1c" opacity=".22"/>' % (m, (b - a) / 2 + 4)
    out += '<clipPath id="dom%s"><path d="%s"/></clipPath><path d="%s" fill="url(#%s)"/>' % (stato, dom, dom, c)
    out += '<g clip-path="url(#dom%s)">' % stato
    out += '<path d="%s" fill="#000" opacity=".13"/>' % P((10, -10), (10, -42), (60, -40), (72, -10))
    out += '<path d="%s" fill="#fff" opacity=".13"/>' % P((62, -96), (62, -80), (74, -62), (112, -74), (118, -96))
    out += '<path d="%s" fill="#000" opacity=".15"/>' % P((340, -10), (340, -42), (281, -40), (269, -10))
    out += '<ellipse cx="%g" cy="%g" rx="62" ry="9" fill="url(#lu)" transform="rotate(-3 %g %g)"/>' % (X(112), Y(-80), X(112), Y(-80)) if not sp else ""
    out += "".join('<path d="%s" fill="none" stroke="%s" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"/>' % (r, INK if not sp else "#6d6458") for r in righe) + '</g>'
    out += '<path d="%s" fill="none" stroke="%s" stroke-width="2.9" stroke-linejoin="round"/>' % (dom, INK)
    out += '<path d="%s" fill="url(#%s)" stroke="%s" stroke-width="2.7" stroke-linejoin="round"/>' % (orlo, "cs" if sp else "c", INK)
    out += "".join('<path d="M%.1f,%.1f q%g,8 %g,19" stroke="#7a5a2c" stroke-width="1.7" fill="none" stroke-linecap="round" opacity=".8"/>' % (X(x), y0 - 8, k, k * 1.3)
                   for x, k in ((52, -3), (104, -2), (160, 0), (214, 1), (268, 3)))
    out += testo(t, m, Y(-37) + 2, "#FFF8EC", 23, "rgba(90,0,0,.55)", .75 if sp else 1)
    g = 3 if p else 0
    return out + erba(a + 14, 8, 1.1, g) + erba(a + 26, 9, .85, g) + erba(b - 22, 9, 1.1, g) + erba(b - 90, 9, .9, g)


def bandiera(t, stato, L):
    p = stato == "premuto"
    sp = stato == "spento"
    ky = {"riposo": 1, "premuto": -.75, "spento": .15}[stato]     # l'onda: a riposo morbida, premuta si gonfia dall'altra parte
    x0, x1 = 21, L - 6
    alto, h = -98, 62
    w = x1 - x0
    on = 7 * ky
    pi = (3 if p else 0)
    su = "M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g" % (x0, alto, x0 + w * .16, alto - on, x0 + w * .3, alto - on, x0 + w * .5, alto + 1,
                                                          x0 + w * .68, alto + on, x0 + w * .82, alto + on * 1.1, x1 - pi, alto - on * .3)
    giu = "L%g,%g L%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z" % (x1 - 17 - pi, alto + h / 2, x1 + 1 - pi, alto + h - on * .4, x0 + w * .82, alto + h + on * 1.2, x0 + w * .68, alto + h + on,
                                                          x0 + w * .5, alto + h + 1, x0 + w * .3, alto + h - on, x0 + w * .16, alto + h - on, x0, alto + h)
    st = su + " " + giu
    rot = {"riposo": 0, "premuto": -2.2, "spento": 0}[stato]
    out = '<ellipse cx="22" cy="5" rx="20" ry="5" fill="#3c4a1c" opacity=".22"/><g transform="rotate(%g 13 0)">' % rot
    if not p:
        out += '<path d="%s" transform="translate(2,5)" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (st, "#8E0F0B" if not sp else "#83796c", INK)
    out += '<clipPath id="ban%s"><path d="%s"/></clipPath><path d="%s" fill="url(#%s)"/><g clip-path="url(#ban%s)">' % (stato, st, st, "gs" if sp else "b", stato)
    for cx, col, op in ((.27, "#fff", .20 if not p else .0), (.74, "#000", .20 if not p else .06), (.06, "#000", .22), (.5, "#fff", .0 if not p else .16)):
        out += '<ellipse cx="%g" cy="%g" rx="%g" ry="60" fill="%s" opacity="%g" filter="url(#sf)"/>' % (x0 + w * cx, alto + h / 2, w * .07, col, op)
    out += '</g><path d="%s" fill="none" stroke="%s" stroke-width="2.9" stroke-linejoin="round"/>' % (st, INK)
    out += '<path d="M%g,%g V%g" stroke="%s" stroke-width="2" stroke-dasharray="5 4" opacity=".55"/>' % (x0 + 9, alto + 6, alto + h - 5, "#5a0906")
    # asta
    out += '<path d="M7,%g L8,2 h11 L20,%g Z" fill="url(#as)" stroke="%s" stroke-width="2.7" stroke-linejoin="round"/>' % (alto - 10, alto - 10, INK)
    out += '<circle cx="13.5" cy="%g" r="9" fill="url(#%s)" stroke="%s" stroke-width="2.7"/><ellipse cx="10.6" cy="%g" rx="3" ry="2.2" fill="#fff" opacity=".7"/>' % (alto - 16, "gs" if sp else "pa", INK, alto - 19.5)
    out += testo(t, x0 + (w - 8) / 2, alto + h / 2 + 8, "#FFF8EC", 23, "rgba(90,0,0,.55)", .75 if sp else 1) + "</g>"
    return out + '<path d="M-3,6 q1,-9 9,-8 q4,-5 9,-1 q9,-1 11,9 z" fill="#E9DFC9" stroke="%s" stroke-width="2.2" stroke-linejoin="round"/>' % INK + erba(34, 6, 1) + erba(-4, 7, .9)


DEFS = """<defs>
<linearGradient id="l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C993"/><stop offset=".55" stop-color="#DFA96C"/><stop offset="1" stop-color="#C98B4E"/></linearGradient>
<linearGradient id="ls" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6DDCB"/><stop offset="1" stop-color="#CBBFA9"/></linearGradient>
<linearGradient id="rc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0453B"/><stop offset="1" stop-color="#B9130D"/></linearGradient>
<radialGradient id="g" cx=".36" cy=".15" r=".95"><stop offset="0" stop-color="#FF5A4E"/><stop offset=".45" stop-color="#E5231B"/><stop offset="1" stop-color="#A50F0A"/></radialGradient>
<linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B8A79B"/><stop offset="1" stop-color="#94857A"/></linearGradient>
<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBEBC6"/><stop offset="1" stop-color="#DDBE84"/></linearGradient>
<linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EDE6D8"/><stop offset="1" stop-color="#CFC5B2"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EE342B"/><stop offset="1" stop-color="#C4150F"/></linearGradient>
<linearGradient id="as" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFDF6"/><stop offset=".55" stop-color="#F1E8D6"/><stop offset="1" stop-color="#C9BBA0"/></linearGradient>
<radialGradient id="pa" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FF6A5E"/><stop offset="1" stop-color="#B5150F"/></radialGradient>
<radialGradient id="lu"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<filter id="sf" x="-1" width="3"><feGaussianBlur stdDeviation="11 0"/></filter></defs>"""
TIPI = {1: cartello, 2: guscio, 3: bandiera}


def svg(tipo, testo_, stato="riposo", L=345, sinistra=24, erba_y=0):
    return '<svg style="position:absolute;left:%gpx;top:%gpx;overflow:visible" width="%g" height="1">%s%s</svg>' % (sinistra, erba_y, L, DEFS, TIPI[tipo](testo_, stato, L))
