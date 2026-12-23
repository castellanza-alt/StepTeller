"""Il guscio (T-040, D3): il bottone scelto da William. Le misure stanno in `guscio.json`, le stesse della specifica:
qui si leggono e si disegnano, cosi' tabella e disegno non possono divergere.

svg(testo, stato, W, H, ...) disegna nella cornice W x H. x si moltiplica per W/larghezza, y per H/altezza della forma;
spessori, corpo e ciuffi NON si scalano. `p` e' la schiacciata: 0 riposo, 1 premuto, negativa = allungato.
"""
import json, os, itertools
QUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(QUI, "guscio.json")))
_n = itertools.count()


def _tratti(cmd, fx, fy):
    """[["M",x,y],["C",x1,y1,x2,y2,x,y],["L",x,y],["Z"]] -> path SVG."""
    return " ".join(c[0] + " ".join("%.2f" % (fx(v) if i % 2 == 0 else fy(v)) for i, v in enumerate(c[1:])) for c in cmd)


def ciuffo(x, y, s, col, giu=0):
    """Tre fili; `giu` li apre e li abbassa."""
    o = '<g transform="translate(%.2f,%.2f) scale(%.2f)">' % (x, y, s)
    for k, dx, h in ((-1, -5 - giu, -8 + giu), (0, .6, -12 + 1.4 * giu), (1, 6 + giu, -8 + giu)):
        o += '<path d="M%.2f,0 Q%.2f,%.2f %.2f,%.2f Q%.2f,%.2f %.2f,0 Z" fill="%s" stroke="#141414" stroke-width="1.5" stroke-linejoin="round"/>' % (
            k * 2.6 - 2, k * 2.6 - 1.6 + dx * .2, h * .6, k * 2.6 + dx, h, k * 2.6 + 1.6 + dx * .5, h * .4, k * 2.6 + 2, col)
    return o + "</g>"


def svg(testo, stato="riposo", W=345, H=96, x=0, y=0, luce="giorno", forma="alta", prato=True, corpo=None, righe=None, p=None, giu=0, campo=False, erba_s=1):
    """`giu`: quanto e' ancora sotto il prato (0..1, per l'entrata)."""
    F = D[forma]; C = D["colori"]; i = "k%d" % next(_n)
    sp = stato == "spento"
    p = (1 if stato == "premuto" else 0) if p is None else p
    sx, sy = W / F["larghezza"], H / F["altezza"]
    mx, y0 = F["larghezza"] / 2, F["terra"]
    a, b = 1 + p * F["premuto"]["largo"], 1 - p * F["premuto"]["basso"]
    fx = lambda v: (mx + (v - mx) * a) * sx
    fy = lambda v: (y0 + (v - y0) * b + giu * (y0 + 4)) * sy
    fo = lambda v: (v + giu * (y0 + 4)) * sy                         # l'orlo si allarga ma non si schiaccia
    c = C["spento" if sp else "acceso"]
    ink = c["contorno"]
    dom = _tratti(F["cupola"], fx, fy); orlo = _tratti(F["orlo"], fx, fo)
    o = '<svg style="position:absolute;left:%gpx;top:%gpx;overflow:visible" width="%g" height="%g"><defs>' % (x, y, W, H)
    o += '<radialGradient id="%sr" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate(%g,%g) scale(%g,%g)">' % (i, .36 * W, .12 * H, .72 * W, .92 * H)
    o += "".join('<stop offset="%g" stop-color="%s"/>' % (q, v) for q, v in c["cupola"]) + "</radialGradient>"
    o += '<linearGradient id="%so" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (i, *c["orlo"])
    o += '<radialGradient id="%sl"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>' % i
    o += '<clipPath id="%sd"><path d="%s"/></clipPath><clipPath id="%st"><rect x="-20" y="-60" width="%g" height="%g"/></clipPath></defs>' % (i, dom, i, W + 40, 60 + (y0 + 4) * sy)
    e = C["erba"][luce]
    if prato:
        s = F["ombra"]
        o += '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" opacity="%g"/>' % (fx(s[0]), s[1] * sy, s[2] * sx * a * (1 - giu), s[3], e["ombra"], e["ombra_alfa"])
    o += '<g clip-path="url(#%st)">' % i if giu else "<g>"
    if not prato:                                                     # senza prato: il fondo nero degli altri bottoni
        o += '<path d="%s" fill="%s" transform="translate(0,3)" stroke="%s" stroke-width="%g"/>' % (orlo, ink, ink, F["spessori"]["orlo"]) if p < .5 else ""
    o += '<path d="%s" fill="url(#%sr)"/><g clip-path="url(#%sd)">' % (dom, i, i)
    for z in F["zone"]:
        o += '<path d="%s" fill="%s" opacity="%g"/>' % (_tratti(z["punti"], fx, fy), z["colore"], z["alfa"] * (.5 if sp else 1))
    if not sp:
        l = F["luce"]
        o += '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="url(#%sl)" transform="rotate(-3 %g %g)"/>' % (fx(l[0]), fy(l[1]), l[2] * sx, l[3] * sy, i, fx(l[0]), fy(l[1]))
    for r in F["scaglie"]:
        o += '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round" stroke-linecap="round"/>' % (_tratti(r, fx, fy), c["scaglie"], F["spessori"]["scaglie"])
    o += '</g><path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (dom, ink, F["spessori"]["cupola"])
    o += '<path d="%s" fill="url(#%so)" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (orlo, i, ink, F["spessori"]["orlo"])
    for r in F["tacche"]:
        o += '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>' % (_tratti(r, fx, fo), c["tacche"], F["spessori"]["tacche"])
    t = F["testo"]
    X, Y, L, A = t["x"] * sx, fy(t["y"] + t["alto"] / 2), t["largo"] * sx, t["alto"] * sy * b
    if campo:
        o += '<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="#00A0FF" stroke-width="1.2" stroke-dasharray="4 3"/>' % (X, Y - A / 2, L, A)
    if testo:
        rr = righe or [testo]; q = corpo or t["corpo"]; il = q * 1.09
        for k, r in enumerate(rr):
            yy = Y + q * .355 + (k - (len(rr) - 1) / 2) * il
            st = 'x="%g" text-anchor="middle" font-family="NeatTondo" font-weight="800" font-size="%g"' % (X + L / 2, q)
            if not sp:
                o += '<text y="%g" %s fill="#5A0000" fill-opacity=".55">%s</text>' % (yy + 1.4, st, r)
            o += '<text y="%g" %s fill="%s">%s</text>' % (yy, st, c["testo"], r)
    o += "</g>"
    if prato:
        for cx, cy, s in F["ciuffi"]:
            o += ciuffo(cx * sx, cy * sy, s * erba_s, e["filo"], 3 * max(p, 0))
    return o + "</svg>"
