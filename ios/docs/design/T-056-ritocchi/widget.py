"""T-056: i widget piccolo e medio, com'e' oggi e due varianti (1, 2): solo Slo con la sciarpa, i passi e il confronto col solito, su tinta unita.
python widget.py       -> t056/T-056-widget.png (da mandare in chat)   |   python widget.py casi [due] -> t056/T-056-widget-casi-{piccolo,medio}.png (tutti gli stati, chiaro, scuro, trasparente, colorato, tedesco)
La schermata Home e' una vera del simulatore (t041/m4/app/widget-piccolo-sulla-home.png); sopra si incollano i widget, 158 e 338 x 158 punti."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI]
import cv2, numpy as np
from PIL import ImageFont
import home as M
from home import S, F, V, I, INK, OUT, riduci, tondo, scritta, salva
import m4 as A, m4_pagine as G, m4_widget_fermi as WF
A.OUT = OUT + "lavoro/"; os.makedirs(A.OUT + "giro/pagina", exist_ok=True); A.ui.LAVORO = A.OUT + "giro/pagina"; P = 3
hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
TELEFONO = "/Volumes/SSD/Temp/NEAT/t041/m4/app/widget-piccolo-sulla-home.png"


# stati: passi, (numero, resto della prima riga, seconda riga), festa
INDIETRO = ("328", ("2.300", "meno", "del solito"), 0); AVANTI = ("6.240", ("800", "più", "del solito"), 0); PARI = ("3.465", ("", "Come", "al solito"), 0)
FATTO = ("10.400", ("", "Obiettivo", "raggiunto!"), 1); VUOTO = ("", ("", "Apri", "NEAT"), 0); TEDESCO = ("12.345", ("2.300", "weniger", "als sonst"), 0)


def tela(medio, colore):
    w = 338 if medio else 158; return np.zeros((158 * P, w * P, 3), np.float32) + hx(colore)


def largo_r(t, c, peso=800):
    """Quanto e' larga una riga in SF Rounded."""
    f = ImageFont.truetype("/System/Library/Fonts/SFNSRounded.ttf", 100); f.set_variation_by_axes([peso if b"eight" in x["name"] else x["default"] for x in f.get_variation_axes()]); return f.getlength(t) * c / 100


def testo_r(x, y, pezzi, c, peso=800, ancora="start"):
    return '<text x="%g" y="%g" font-size="%g" text-anchor="%s" style="font-family:R;font-weight:%d">%s</text>' % (x, y, c, ancora, peso, "".join('<tspan fill="%s">%s</tspan>' % (k, t) for t, k in pezzi if t))


def uno(medio, stato, scuro=False, fondo=None, col=None):
    """1: carta chiara (blu notte col telefono scuro), numero nero grande, la riga in SF Rounded, Slo intera accanto."""
    n, (q, a, b), festa = stato; w = 338 if medio else 158; o = tela(medio, "#1B2C50" if scuro else "#FFF6E3") if fondo is None else fondo.copy()
    ink, rosso = ("#FFF3DA", "#FFC629") if scuro else (INK, "#C81B14")
    if fondo is not None:                                # trasparente o colorato: bianco, e al massimo una tinta
        ink, rosso = "#FFFFFF", col or "#FFFFFF"
    posa = A.ESULTA if festa else A.PARLA; grigia = fondo is not None
    def slo(x, y, k):
        WF_tinta(o, x, y, k, posa) if grigia else S.slo(o, "giorno", x, y, posa, k)
    if not n:
        slo(w / 2, 150, .56); s = '<text x="%g" y="33" text-anchor="middle" font-size="25" fill="%s" style="font-family:AN">APRI NEAT</text>' % (w / 2, ink)
    elif medio:
        slo(278, 148, .70); c = min(66, 66 * 155 / F.largo(n, 66)); x = 20 + F.largo(n, c) + 9
        s = '<text x="20" y="83" font-size="%g" fill="%s" style="font-family:AN">%s</text><text x="%g" y="83" font-size="23" fill="%s" style="font-family:AN">PASSI</text>' % (c, rosso if col else ink, n, x, ink)
        t = (q + " " if q else "") + a + " " + b; s += testo_r(21, 119, [(q + " " if q else "", rosso), (a + " " + b, ink)], min(19.5, 19.5 * 204 / largo_r(t, 19.5)))
    else:
        slo(121, 151, .50 if not festa else .47); c = min(50, 50 * 130 / F.largo(n, 50)); s = '<text x="14" y="57" font-size="%g" fill="%s" style="font-family:AN">%s</text>' % (c, rosso if col else ink, n)
        if q:
            s += testo_r(14.5, 84, [(q, rosso)], 17.5) + testo_r(14.5, 102, [(a, ink)], 15.5) + testo_r(14.5, 120, [(b, ink)], 15.5)
        else:
            s += testo_r(14.5, 84, [(a, ink)], 15.5) + testo_r(14.5, 102, [(b, ink)], 15.5)
    G.png(o, A.svg("giorno", s, w, 158), w, 158); return o


def due(medio, stato, scuro=False, fondo=None, col=None):
    """2: il blu del cielo (blu notte col telefono scuro), numero bianco col bordo come nella Home, la riga in Anton, Slo da vicino che esce dal bordo."""
    n, (q, a, b), festa = stato; w = 338 if medio else 158; o = tela(medio, "#1B2C50" if scuro else "#1767DE") if fondo is None else fondo.copy()
    giallo = "#FFC629" if fondo is None else "#FFFFFF"; posa = A.ESULTA if festa else A.PARLA; grigia = fondo is not None; bordo = 0 if grigia else 1
    def slo(x, y, k):
        WF_tinta(o, x, y, k, posa) if grigia else S.slo(o, "giorno", x, y, posa, k)
    riga = lambda x, y, c: "" if not (q or a) else (F.testo(x, y, q, c, giallo, bordo * c * .30) + F.testo(x + (F.largo(q + " ", c) if q else 0), y, a + " " + b, c, "#fff", bordo * c * .30))
    if not n:
        slo(w / 2, 214, .98); s = F.testo(w / 2, 34, "APRI NEAT", 25, "#fff", bordo * 6, "middle")
    elif medio:
        slo(*((270, 209, 1) if festa else (274, 213, 1.05))); c = min(62, 62 * 144 / F.largo(n, 62)); t = (q + " " if q else "") + a + " " + b; cr = min(21, 21 * 192 / F.largo(t, 21)); x = 20 + F.largo(n, c) + 9
        s = (F.testo(22, 86, n, c, INK, c * .13) + F.testo(20, 82, n, c, "#fff", c * .125) if bordo else F.testo(20, 82, n, c, col or "#fff")) + F.testo(x, 82, "PASSI", 22, "#fff", bordo * 5.5) + riga(21, 118, cr)
    else:
        slo(106, 213, .76); c = min(48, 48 * 128 / F.largo(n, 48)); cr = min(15.5, 15.5 * 132 / F.largo((q + " " if q else "") + a + " " + b, 15.5))
        s = (F.testo(15.5, 50, n, c, INK, c * .13) + F.testo(14, 47, n, c, "#fff", c * .125) if bordo else F.testo(14, 47, n, c, col or "#fff")) + riga(14, 69, cr)
    G.png(o, A.svg("giorno", s, w, 158), w, 158); return o


def WF_tinta(o, x, y, k, posa):
    """Slo grigia coi contorni, come la fa iOS nelle versioni trasparente e colorata."""
    t = np.zeros((*o.shape[:2], 3), np.float32); a = np.ones_like(t); S.slo(t, "giorno", x, y, posa, k); S.slo(a, "giorno", x, y, posa, k); m = np.clip(1 - (a - t), 0, 1).mean(2, keepdims=True)
    g = (t * [.2126, .7152, .0722]).sum(2, keepdims=True); o[:] = g + o * (1 - m)


def oggi(medio, stato, scuro=False):
    n = stato[0]; v = int(n.replace(".", "")) / 1e4; luce = "notte" if scuro else "giorno"; r = "%d min all'obiettivo" % round((1 - v) * 116.8)
    return G.medio(luce, n, "su 10.000", v, r, v) if medio else G.piccolo(luce, n, "su 10.000", v, "", v)


# --- la vera schermata Home -----------------------------------------------------------------------------------------------
def schermo():
    """La Home del simulatore, col posto del widget piccolo e della terza fila ripulito agli angoli. 1206 x 2622, 3 px per punto."""
    return cv2.imread(TELEFONO)[..., ::-1].astype(np.float32) / 255


PICCOLO, MEDIO, LATO = (635, 270), (80, 871), 492       # misurati sulla schermata: angolo in alto a sinistra e lato, in pixel


def forma(h, w, r=82, e=2.6):
    """L'angolo continuo di iOS, approssimato con una superellisse; bordo morbido."""
    k = 3; y, x = np.mgrid[0:h * k, 0:w * k].astype(np.float32); dx = np.maximum(np.maximum(r * k - x, x - (w * k - 1 - r * k)), 0) / (r * k); dy = np.maximum(np.maximum(r * k - y, y - (h * k - 1 - r * k)), 0) / (r * k)
    return cv2.resize(((dx ** e + dy ** e) <= 1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)[..., None]


def posa(b, a, dove, larga):
    x, y = dove; h = LATO; a = cv2.resize(np.clip(a, 0, 1).astype(np.float32), (larga, h), interpolation=cv2.INTER_CUBIC); m = forma(h, larga); z = b[y:y + h, x:x + larga]; z[:] = np.clip(a, 0, 1) * m + z * (1 - m)


_pulito = []


def pulisci():
    """Toglie il widget vecchio e le icone della terza fila: sotto resta lo sfondo, ricostruito dai bordi (si vede solo agli angoli)."""
    if not _pulito:
        u = (np.clip(schermo(), 0, 1) * 255).astype(np.uint8); m = np.zeros(u.shape[:2], np.uint8)
        for (x, y), w in ((PICCOLO, LATO), (MEDIO, 1049)):
            cv2.rectangle(m, (x - 7, y - 7), (x + w + 6, y + LATO + 6), 255, -1)
        _pulito.append(cv2.inpaint(u, m, 5, cv2.INPAINT_TELEA).astype(np.float32) / 255)
    return _pulito[0].copy()


def telefono(fun, stato, scuro):
    b = pulisci(); posa(b, fun(False, stato, scuro), PICCOLO, LATO); posa(b, fun(True, stato, scuro), MEDIO, 1049)
    s = '<svg style="position:absolute;left:0;top:0;filter:drop-shadow(0 0 2px rgba(0,0,0,.35))" width="402" height="30"><text x="%g" y="17" text-anchor="middle" font-size="12.2" fill="#fff" style="font-family:T;font-weight:500">NEAT</text></svg>' % ((MEDIO[0] + 1049 / 2) / 3)
    V.sopra(b, I.premolt(I.scatta(s, "neat", 402, 30, 3)), 0, MEDIO[1] + LATO + 6); return b[:1450]


def foglio():
    """Tre righe: oggi, 1, 2. A sinistra il caso di William col telefono chiaro, a destra «avanti» col telefono scuro."""
    w, m, t = 760, 44, 92; h = round(1450 * w / 1206); cella = t + h + 34; o = np.zeros((m + 3 * cella, 3 * m + 2 * w, 3), np.float32) + M.CARTA
    for i, (k, f) in enumerate((("OGGI", oggi), ("1", uno), ("2", due))):
        y = m // 2 + i * cella; V.sopra(o, scritta(k, 66), m + 6, y - 4)
        for j, (st, sc) in enumerate(((INDIETRO, False), (AVANTI, True))):
            V.sopra(o, tondo(riduci(telefono(f, st, sc), w), 50), m + j * (w + m), y + t)
    salva(o, "T-056-widget.png")


def casi(*quali):
    """Tutti gli stati, per il controllo: righe = varianti e versioni di iOS, colonne = indietro, avanti, in linea, obiettivo, nessun dato, tedesco con sei cifre."""
    stati = (INDIETRO, AVANTI, PARI, FATTO, VUOTO, TEDESCO); sf = cv2.GaussianBlur(schermo()[1450:1924, 100:1114], (0, 0), 14); r = []
    versioni = [dict(scuro=False), dict(scuro=True), dict(fondo=0, tipo="vetro"), dict(fondo=0, tipo="tinta", col="#FF9E4D")]
    for f in [globals()[q] for q in quali or ("uno", "due")]:
        for v in versioni:
            for medio in (False, True):
                fila = []
                for st in stati:
                    k = dict(v); tipo = k.pop("tipo", ""); w = (338 if medio else 158) * P
                    if tipo:
                        q = sf[:474, :w]; k["fondo"] = (q * .62 + .04 if tipo == "vetro" else q * .10 + np.array([.09, .09, .10])).astype(np.float32)
                    a = np.clip(f(medio, st, **k), 0, 1); mk = forma(a.shape[0], a.shape[1], 78); fila.append(np.pad(a * mk + M.CARTA * (1 - mk), ((12, 12), (12, 12), (0, 0)), constant_values=.9))
                r.append((medio, np.hstack(fila)))
    for medio in (False, True):
        a = np.vstack([q for z, q in r if z == medio]); salva(riduci(a, a.shape[1] // 2), "T-056-widget-casi-%s.png" % ("medio" if medio else "piccolo"))


if __name__ == "__main__":
    foglio() if len(sys.argv) < 2 else globals()[sys.argv[1]](*sys.argv[2:])
