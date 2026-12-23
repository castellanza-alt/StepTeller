"""L'interfaccia della Home com'e' nell'app dopo T-045, riscritta in SVG dalle misure di ComicPieces/ComicPlaces/DayStrip (punti su 393 x 852).
Serve solo al video di prova: nell'app non cambia niente. `fogli()` fa in una volta le strisce basse di tutti i fotogrammi."""
import os, subprocess, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(QUI, "../T-042-interfaccia")]
import cv2, numpy as np
import fumetto as F
L = "/Volumes/SSD/Temp/NEAT/t046/lavoro/"; TESTINA = "/Volumes/SSD/Temp/NEAT/t042/giro/testina.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = F.CSS + "@font-face{font-family:T;src:url('file:///System/Library/Fonts/SFNS.ttf');font-weight:100 1000}@font-face{font-family:NT;src:url('file:///System/Library/Fonts/SFNSRounded.ttf');font-weight:100 1000}*{margin:0;padding:0;box-sizing:border-box}body{background:transparent}"
BASSO0, BASSO = 628, 226                                 # la striscia bassa: da y 628, alta 226


def scatta(html, nome, w, h, scala):
    """html -> PNG trasparente con Chrome senza finestra. La cartella di lavoro e' una sola e resta."""
    os.makedirs(L, exist_ok=True); f, o = L + nome + ".html", L + nome + ".png"; open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s</style>%s' % (CSS, html)); prima = os.path.getmtime(o) if os.path.exists(o) else 0
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--no-first-run", "--user-data-dir=" + L + "chrome", "--default-background-color=00000000",
                          "--force-device-scale-factor=%.8f" % scala, "--window-size=%d,%d" % (w, h), "--virtual-time-budget=3000", "--screenshot=" + o, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        p.wait(90)
    except subprocess.TimeoutExpired:
        p.kill(); p.wait()
    assert os.path.exists(o) and os.path.getmtime(o) > prima, o
    return cv2.imread(o, -1)


# --- la strada del giorno: i punti di DayLine ------------------------------------------------------------------------
def _linea():
    p = np.array([(28, 784), (68, 792), (112, 782), (154, 770), (198, 780), (240, 794), (282, 786), (320, 766), (358, 758)], float); g = np.hypot(*np.diff(p, axis=0).T); n = len(p); m = np.zeros_like(p)
    m[0], m[-1] = (p[1] - p[0]) / g[0], (p[-1] - p[-2]) / g[-1]
    for i in range(1, n - 1):
        a, b = g[i - 1], g[i]; m[i] = ((p[i] - p[i - 1]) / a * b + (p[i + 1] - p[i]) / b * a) / (a + b)
    f = []
    for i in range(n - 1):
        for s in np.arange(60) / 60:
            f.append((2 * s**3 - 3 * s * s + 1) * p[i] + (s**3 - 2 * s * s + s) * g[i] * m[i] + (3 * s * s - 2 * s**3) * p[i + 1] + (s**3 - s * s) * g[i] * m[i + 1])
    f = np.array(f + [p[-1]]); at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(f, axis=0).T))]); u = np.linspace(0, at[-1], 241)
    return np.stack([np.interp(u, at, f[:, 0]), np.interp(u, at, f[:, 1])], 1), at[-1]


PUNTI, LUNGA = _linea(); LARGA = 17
punto = lambda f: np.array([np.interp(np.clip(f, 0, 1) * 240, np.arange(241), PUNTI[:, k]) for k in (0, 1)])
giro = lambda f: np.arctan2(*(punto(f + .01) - punto(f - .01))[::-1])
d_ = lambda a: "M" + " L".join("%.2f,%.2f" % tuple(z) for z in a)


def letto():
    P = lambda d, c, s=2: '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round" stroke-linecap="round"/>' % (d, c, F.INK, s)
    return P("M4,13 H8.5 V39 H4 Z", "#8A5A34") + P("M8.5,29 H33 V35 H8.5 Z", "#FFF3DA") + P("M9.5,29 Q8.5,22.5 13,22.5 H17 Q21.5,22.5 20.5,29 Z", "#fff", 1.8) + P("M18.5,35 V29 Q18.5,24 23.5,24 H33 V35 Z", F.ROSSO) + P("M33,21 H37.5 V39 H33 Z", "#8A5A34")


def strada(v, luce, bob=0.0, orme=None):
    q = F.LUCI[luce]; tr = lambda a, c, w, x="": '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round" %s/>' % (d_(a), c, w, x)
    s = tr(PUNTI, "#C9D1EA", LARGA + 9) if luce == "notte" else ""
    s += tr(PUNTI, "#000", LARGA + 5, 'stroke-opacity=".22" transform="translate(0,4)"') + tr(PUNTI, F.INK, LARGA + 5) + tr(PUNTI, q["strada"], LARGA)
    s += '<path d="%s" fill="none" stroke="%s" stroke-opacity=".38" stroke-width="1.8" stroke-dasharray="6 7"/>' % (d_(PUNTI), F.INK)
    if v > .002:
        i = int(v * 240); s += tr(np.concatenate([PUNTI[:i + 1], [punto(v)]]), F.ROSSO, LARGA)
        for k, at in enumerate(np.arange(12, LUNGA - 13, 8.5)):
            op = np.clip((v * LUNGA - 13 - at) / 1.6, 0, 1)      # 0,12 s, come nell'app
            if op > 0:
                f = at / LUNGA; p = punto(f); s += '<g transform="translate(%.2f,%.2f) rotate(%.1f) translate(0,%.1f)" fill="#fff" opacity="%.2f"><ellipse rx="2.5" ry="1.9"/><circle cx="3.3" cy="-1.7" r=".95"/><circle cx="3.9" cy="0" r=".95"/><circle cx="3.3" cy="1.7" r=".95"/></g>' % (*p, np.degrees(giro(f)), 3.4 * (1 - 2 * (k % 2)), op)
    for f in (.25, .5, .75):
        p, a = punto(f), giro(f); n = np.array([-np.sin(a), np.cos(a)]) * LARGA / 2; s += tr(np.array([p + n, p - n]), F.INK, 2.4)
    e = punto(1); k = .98 * 1.22; s += '<g transform="translate(%.2f,%.2f) scale(%g)">%s</g>' % (*e, k, F.bandiera(0, 0, 40, 25, 17))
    a = punto(0); s += '<g transform="translate(%.2f,%.2f) scale(.98) translate(-20,-39)">%s</g>' % (a[0], a[1] - LARGA / 2 + 1, letto())
    x, y = punto(min(v, .925)); x += 0 if v > .002 else 4; y -= bob
    return s + '<circle cx="%.2f" cy="%.2f" r="13.5" fill="%s"/><circle cx="%.2f" cy="%.2f" r="13.5" fill="#fff" stroke="%s" stroke-width="2.8"/><use href="#testina" x="%.2f" y="%.2f"/>' % (x + 1.5, y + 3, F.INK, x, y, F.INK, x - 12.7, y - 12.8)


def prato(luce):
    q = F.LUCI[luce]; colle = "M-5,756 Q48,727 100,734 Q145,739 190,746 Q262,755 325,722 Q362,709 398,716 V870 H-5 Z"
    s = '<path d="M-5,673 L398,645 V870 H-5 Z" fill="%s"/><path d="%s" fill="%s"/><path d="%s" fill="url(#rp)"/>' % (q["prato"], colle, q["colle"], colle)
    for x, y in ((250, 694), (285, 710), (18, 746), (374, 684), (226, 724)):
        s += '<path d="M%g,%g l-3,-7 M%g,%g v-9 M%g,%g l4,-7" stroke="%s" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>' % (x, y, x + 2, y, x + 4, y, q["punti"])
    return s + '<path d="M-10,669 L403,641" stroke="%s" stroke-width="13"/><path d="M-10,669 L403,641" stroke="#fff" stroke-width="7"/>' % F.INK


def numero(t, meta):
    c = min(80, 80 * 200 / F.largo(t, 80)); w = F.largo(t, c); al = 'letter-spacing="1"'; x = w + 14; cp = min(27, 27 * (393 - 22 - 16 - x) / F.largo("PASSI", 27))
    s = F.testo(3, 5, t, c, F.INK, 10, altro=al) + F.testo(0, 0, t, c, "#fff", 9, altro=al) + F.testo(0, 0, t, c, "url(#rn)", altro=al) + F.testo(x + 2, -31, "PASSI", cp, F.INK, 7) + F.testo(x, -34, "PASSI", cp, "#fff", 6.5)
    return '<g transform="translate(22,729) rotate(-4) skewX(-6)">%s</g>' % s + F.nastro(22 + x + 7, 729 - (x + 40) * .07 - 24, meta, 14.5, rot=-4)


def defs(luce):
    return '<svg width="0" height="0" style="position:absolute"><defs>%s<image id="testina" href="%s" width="25" height="25"/><linearGradient id="oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFDB57"/><stop offset="1" stop-color="#FFB01F"/></linearGradient><linearGradient id="arancio" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF8A3C"/><stop offset="1" stop-color="#FFB52E"/></linearGradient></defs></svg>' % (
        F.retino("rn", "#A9ACB8", 84, -80) + F.retino("rg", "#F08A12", 40, 0, 4, forza=.42) + F.retino("rp", F.LUCI[luce]["punti"], 150, 716, 6, forza=.30), F.testina(TESTINA))


migliaia = lambda n: "{:,}".format(n).replace(",", ".")


def fogli(stati, luce, u, W, prefisso="b"):
    """stati: (passi, posizione, minuti, bob) -> una striscia bassa per stato, premoltiplicata, alla misura del video. A gruppi di 20 per foglio."""
    fuori = []; h = round(BASSO * u) / u
    for g in range(0, len(stati), 20):
        S = stati[g:g + 20]; s = defs(luce)
        for i, (n, v, m, b) in enumerate(S):
            s += '<svg style="position:absolute;left:0;top:%.6fpx" width="393" height="%.6f" viewBox="0 %g 393 %.6f">%s%s%s%s</svg>' % (i * h, h, BASSO0, h, prato(luce), strada(v, luce, b), numero(migliaia(n), "su 10.000"), F.nastro(24, 812, "%d min all'obiettivo" % m if m else "Obiettivo raggiunto!", 12.5, rot=-1.5))
        a = scatta(s, "%s%02d" % (prefisso, g // 20), 393, int(np.ceil(h * len(S))) + 2, u); H = round(h * u)
        fuori += [premolt(a[i * H:(i + 1) * H, :W]) for i in range(len(S))]
    return fuori


def premolt(a):
    a = a.astype(np.float32) / 255; return np.dstack([a[..., 2::-1] * a[..., 3:], a[..., 3]])


def alto(luce, ora, giorni, riga, jolly, u, W):
    """Titolo, Jolly, tondi, ora: alto 200 punti."""
    s = defs(luce) + '<svg style="position:absolute;left:0;top:0" width="393" height="200" viewBox="0 0 393 200">%s</svg>' % (F.titolo(giorni, riga) + F.jolly(jolly) + F.tondi() + F.stato(ora))
    return premolt(scatta(s, "alto", 393, 200, u)[:, :W])


def fumetto(html, luce, u, W):
    """Il fumetto della Home: carta, coda verso Slo, SF Rounded 20 bold. Alto da y 340 a 460; il fondo della carta a 425."""
    c = ("#FFFEF9", "#FFF8EA", "#F6ECD8", "#C81B14") if luce != "notte" else ("#EFE4CF", "#E6D9C0", "#DCCDB1", "#A8120C")
    testo = html.replace("<b>", '<b style="color:%s">' % c[3])
    s = """<div id=f style="position:absolute;left:16px;bottom:35px;font:700 20px/24px NT;color:#141414;padding:13px 18px 14px;max-width:361px;white-space:nowrap">%s</div>
<script>document.fonts.ready.then(()=>{let e=document.getElementById('f'),w=e.offsetWidth,h=e.offsetHeight,x=16,y=85-h,r=22.75,l=1.25,t=106,b=85-2;
let X0=x+l,Y0=y+l,X1=x+w-l,Y1=85-l;let p=`M${X0+r},${Y0} H${X1-r} A${r},${r} 0 0 1 ${X1},${Y0+r} V${Y1-r} A${r},${r} 0 0 1 ${X1-r},${Y1} H${t+27} C${t+20-0},${b+9} ${t+12},${b+15} ${t+2},${b+18} C${t+4},${b+14} ${t+6},${b+8} ${t+1},${Y1} H${X0+r} A${r},${r} 0 0 1 ${X0},${Y1-r} V${Y0+r} A${r},${r} 0 0 1 ${X0+r},${Y0} Z`;
document.body.insertAdjacentHTML('afterbegin',`<svg style="position:absolute;left:0;top:0;filter:drop-shadow(0 4px 0 rgba(0,0,0,.12)) drop-shadow(0 8px 9px rgba(60,35,10,.16))" width="393" height="120"><defs><radialGradient id="ca" cx=".3" cy=".2" r="1.1"><stop offset="0" stop-color="%s"/><stop offset=".6" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient></defs><path d="${p}" fill="url(#ca)" stroke="#141414" stroke-width="2.5" stroke-linejoin="round"/></svg>`)})</script>""" % (testo, *c[:3])
    return premolt(scatta('<div style="position:relative;width:393px;height:120px">%s</div>' % s, "fumetto", 393, 120, u)[:, :W])


if __name__ == "__main__":
    u, W = 1178 / 393, 1178; H = 2556
    for luce, n in (("giorno", 2512), ("notte", 2512)):
        o = np.zeros((H, W, 3), np.float32) + ((.2, .5, .85) if luce == "giorno" else (.06, .10, .25)); su = lambda a, y: o.__setitem__(slice(y, y + a.shape[0]), a[:H - y, :, :3] + o[y:y + a.shape[0]] * (1 - a[:H - y, :, 3:]))
        su(fogli([(n, n / 1e4, 75, 0)], luce, u, W, "prova")[0], round(BASSO0 * u)); su(alto(luce, "09:41", "22 GIORNI", "UN QUARTO È FATTO", 3, u, W), 0); su(fumetto("<b>Un quarto è fatto!</b> Avanti così.", luce, u, W), round(340 * u))
        cv2.imwrite("/Volumes/SSD/Temp/NEAT/t046/giro/ui-%s.png" % luce, (np.clip(o, 0, 1)[..., ::-1] * 255).astype(np.uint8))
