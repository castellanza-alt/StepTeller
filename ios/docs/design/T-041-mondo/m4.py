"""T-041 M4: il resto dell'app nel mondo illustrato. python m4.py [nomi]   Scrive /Volumes/SSD/Temp/NEAT/t041/m4/*.png, 3 pixel per punto.
Usa i pezzi della Home (fumetto.py) e i piani della strada (strada.py): nessuna immagine nuova."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image
import comandi as ui, fumetto as F, strada as M3
from figura import Figura
from fermo import carica, sopra, D
from stati import FELICE, PARLA
P, W, H = 3, 393, 852
OUT = "/Volumes/SSD/Temp/NEAT/t041/m4/"
TESTA = "/Volumes/SSD/Temp/NEAT/t042/giro/testina.png"
INK, CARTA, ROSSO = F.INK, F.CARTA, F.ROSSO
ESULTA = {**FELICE, ("braccio_l", "rot"): -95, ("braccio_v", "rot"): 78}
SORRIDE = {("bocca", "forma"): 0.0, ("occhio_s", "x"): 3, ("occhio_d", "x"): 3}
CSS = F.CSS + """
.k{background:%s;border:2.6px solid %s;border-radius:14px;box-shadow:0 4px 0 %s;left:16px;width:361px}.k.n{background:linear-gradient(#EFE4CF,#DCCDB1)}
.r{font-family:R;white-space:nowrap}.a{font-family:AN;white-space:nowrap;font-weight:400}""" % (CARTA, INK, INK)

DEFS = ('<linearGradient id="oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFDB57"/><stop offset="1" stop-color="#FFB01F"/></linearGradient>'
        '<linearGradient id="arancio" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF8A3C"/><stop offset="1" stop-color="#FFB52E"/></linearGradient>'
        '<linearGradient id="rosso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0372B"/><stop offset="1" stop-color="#CF1C14"/></linearGradient>')


def defs(luce):
    return DEFS + F.retino("rn", "#A9ACB8", 84, -80) + F.retino("rg", "#F08A12", 40, 0, 4, forza=.42) + F.retino("rp", F.LUCI[luce]["punti"], 130, 722, 6, forza=.30) + F.retino("rr", "#9E0F0A", 62, 0, 4.6, forza=.40) + F.retino("rb", "#D9D6CE", 90, 340, 5, forza=.35)


def svg(luce, c, w=W, h=H):
    return '<svg style="left:0;top:0" width="%g" height="%g"><defs>%s</defs>%s</svg>' % (w, h, defs(luce), c)


# --- il pulsante unico ------------------------------------------------------------------------------------------------
def pulsante(y, t, x=24, w=345, h=58, stato="", corpo=27, seme=21, macchie=True):
    """Una targa a quattro angoli storti, come il titolo della Home: rossa, bordo d'inchiostro, ombra dura sotto. stato: '', premuto, spento, carta."""
    giu = 5 if stato == "premuto" else 0
    p = [(5, 6), (w + 2, 0), (w - 11, h - 3), (-4, h + 1)]; t = t.upper(); s = ""
    c = min(corpo, corpo * (w - 48) / F.largo(t, corpo))
    if macchie and stato != "spento":
        s += F.schizzo(8, h - 6, 17, seme) + F.schizzo(w - 9, 8, 18, seme + 3)
    if stato != "spento":
        s += F.poli(p, INK, 3, 'transform="translate(0,6)"')
    if stato == "spento":
        s += F.poli(p, "#C9C4BB", 3) + F.testo(w / 2, h / 2 + c * .4, t, c, "#6B6660", 0, "middle")
    elif stato == "carta":
        s += F.poli(p, CARTA, 3) + F.testo(w / 2, h / 2 + c * .4, t, c, INK, 0, "middle")
    else:
        s += '<g transform="translate(0,%g)">' % giu + F.poli(p, "url(#rosso)" if not giu else "#B5160F", 0) + F.poli(p, "url(#rr)", 0) + F.poli(p, "none", 3.2)
        s += '<path d="M12,8.5 L%g,6" stroke="#fff" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"/>' % (w * .34)
        s += F.testo(w / 2, h / 2 + c * .4, t, c, "#fff", 6.5, "middle") + "</g>"
    return '<g transform="translate(%g,%g)">%s</g>' % (x, y, s)


def tondo(x, y, segno):
    s = F.schizzo(x, y + 1, 24, 11) + '<circle cx="%g" cy="%g" r="22" fill="%s"/><circle cx="%g" cy="%g" r="22" fill="#fff" stroke="%s" stroke-width="3"/>' % (x + 2, y + 3.5, INK, x, y, INK)
    return s + '<path d="%s" transform="translate(%g,%g)" fill="none" stroke="%s" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>' % ({"indietro": "M4,-8 L-4,0 L4,8", "meno": "M-8,0 H8", "piu": "M-8,0 H8 M0,-8 V8"}[segno], x, y, INK)


# --- il mondo -----------------------------------------------------------------------------------------------------------
_p = {}


def mondo(luce, t, w, h, piedi, z=1.06, sin=None, barra=47, treno=300, velo=True, luna=True):
    """La strada alla posizione t, ingrandita z, coi piedi di Slo a `piedi`; sin = bordo sinistro, in punti (0 o meno)."""
    if (luce, treno) not in _p:
        _p.clear(); _p[luce, treno] = M3.piani(luce, treno=treno)
    pl = _p[luce, treno]; pl["luna"] = luna and luce == "notte" and piedi - 475 * z > 60
    a = M3.scena(pl, t)[..., :3]; tx = 112 - 112 * z if sin is None else sin
    b = cv2.warpAffine(a, np.float32([[z, 0, tx * P], [0, z, (piedi - 601 * z) * P]]), (round(w * P), round(h * P)), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    b = np.clip(b, 0, 1)
    if velo:
        y = np.arange(b.shape[0])[:, None, None] / P; k = np.clip(1 - (y - barra) / 46, 0, 1) * .58
        b = b * (1 - k) + np.array([.02, .07, .2]) * k
    return b.astype(np.float32)


def slo(b, luce, x, piedi, pose, k=1.0):
    sopra(b, Figura(D + "slo/oggi", .1375 * 1.06 * k * P, luce, ss=2).rendi(pose, b.shape[1], b.shape[0], round(x * P), round(piedi * P)))


def strato(b, corpo, w=W, h=H):
    ui.CSS = ui.CSS if ".k{" in ui.CSS else ui.CSS + CSS
    ui.png(corpo, OUT + "giro/u.png", P, w, h); sopra(b, carica(OUT + "giro/u.png")[:round(h * P), :round(w * P)])


def salva(b, n):
    Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT + n + ".png"); print(n, flush=True)


def casa_bar(luce, w=W):
    return '<rect x="%g" y="%g" width="139" height="5" rx="2.5" fill="%s"/>' % (w / 2 - 69.5, H - 13, "#fff" if luce == "notte" else INK)


def raggi(cx, cy, luce, n=22, forza=.30):
    """Le linee d'azione dietro Slo."""
    g = np.random.default_rng(4); s = '<radialGradient id="rg0" gradientUnits="userSpaceOnUse" cx="%g" cy="%g" r="430"><stop offset=".2" stop-color="%s" stop-opacity="0"/><stop offset=".5" stop-color="%s" stop-opacity="%g"/><stop offset="1" stop-color="%s" stop-opacity="%g"/></radialGradient>' % (cx, cy, *(("#fff",) * 2), forza, "#fff", forza)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False) + g.uniform(-.05, .05, n); d = "".join("M%.0f,%.0f L%.0f,%.0f L%.0f,%.0f Z " % (cx, cy, cx + 900 * np.cos(q), cy + 900 * np.sin(q), cx + 900 * np.cos(q + v), cy + 900 * np.sin(q + v)) for q, v in zip(a, g.uniform(.07, .16, n)))
    return "<defs>%s</defs><path d='%s' fill='url(#rg0)'/>" % (s, d)


def prato(luce, y, h=H, w=W):
    """Il pannello della Home, col bordo a sinistra alla quota y (a destra 28 piu' su)."""
    q = F.LUCI[luce]; e = w + 5
    s = '<path d="M-5,%g L%g,%g V%g H-5 Z" fill="%s"/>' % (y, e, y - 28, h + 8, q["prato"])
    k = y + 87; s += "".join('<path d="M-5,%g C60,%g 120,%g 190,%g C270,%g 330,%g %g,%g V%g H-5 Z" fill="%s"/>' % (k, k - 32, k - 20, k - 10, k, k - 46, e, k - 40, h + 8, c) for c in (q["colle"], "url(#rp)"))
    for a, d in ((250, 25), (362, 30), (18, 74), (226, 52)):
        s += '<path d="M%g,%g l-3,-7 M%g,%g v-9 M%g,%g l4,-7" stroke="%s" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>' % (a, y + d, a + 2, y + d, a + 4, y + d, q["punti"])
    return s + '<path d="M-5,%g L%g,%g" stroke="%s" stroke-width="13"/><path d="M-5,%g L%g,%g" stroke="#fff" stroke-width="7"/>' % (y - 4, e, y - 32, INK, y - 4, e, y - 32)


def grido(righe, y, corpo, sotto=None, seme=5):
    """Il titolo della festa: scritte grandi e storte, bianche col bordo, e sotto la targa rossa."""
    s = ""
    for i, t in enumerate(righe):
        t = t.upper(); c = min(corpo, corpo * 350 / F.largo(t, corpo)); w = F.largo(t, c); x = (W - w) / 2 - 4 + (i * 10 - 5 if len(righe) > 1 else 0); b = y + i * corpo * 1.06
        s += F.testo(x + 3, b + 6, t, c, INK, 15) + F.testo(x, b, t, c, "url(#oro)" if i == 0 else "#fff", 13) + F.testo(x, b, t, c, "url(#oro2)" if i == 0 else "url(#rn2)")
    if sotto:
        t = sotto.upper(); c = 21; w = F.largo(t, c) + 34; x = (W - w) / 2; b = y + (len(righe) - 1) * corpo * 1.06 + 21
        p = [(0, 2), (w, 0), (w - 6, 35), (-5, 37)]
        s += '<g transform="translate(%g,%g)">%s</g>' % (x, b, F.poli(p, INK, 2.6, 'transform="translate(3,4)"') + F.poli(p, F.ROSSO_S, 2.8) + F.testo(w / 2 - 2, 26.5, t, c, "#fff", 0, "middle"))
    d = "<defs>%s%s</defs>" % (F.retino("rn2", "#A9ACB8", corpo * 1.06, y + corpo * .12, 4.6), F.retino("oro2", "#F08A12", corpo, y - corpo * .95, 4.6, forza=.42))
    return d + '<g transform="rotate(-4 196 %g) skewX(-5) translate(%g,0)">%s</g>' % (y, y * .0875, s)


def carta_jolly(x, y, k, rot, fiocco=False):
    s = '<rect x="4" y="6" width="96" height="136" rx="13" fill="%s"/><rect width="96" height="136" rx="13" fill="url(#rosso)" stroke="%s" stroke-width="5"/><rect x="9" y="9" width="78" height="118" rx="7" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2.6"/>' % (INK, INK)
    s += F.stella(48, 70, 34, F.GIALLO, 5) + '<path d="M36,57 L45,54" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
    if fiocco:                                           # il Jolly in regalo: nastro e fiocco
        s += '<path d="M-2,28 H98" stroke="%s" stroke-width="18"/><path d="M-1,28 H97" stroke="#fff" stroke-width="12"/>' % INK
        for v in (-1, 1):
            s += '<path d="M48,28 C%g,-14 %g,-10 %g,16 C%g,34 %g,32 48,28 Z" fill="#fff" stroke="%s" stroke-width="4.4" stroke-linejoin="round"/>' % (48 + v * 18, 48 + v * 54, 48 + v * 44, 48 + v * 40, 48 + v * 20, INK)
        s += '<circle cx="48" cy="26" r="9" fill="#fff" stroke="%s" stroke-width="4.4"/>' % INK
    return '<g transform="translate(%g,%g) rotate(%g) scale(%g)">%s</g>' % (x, y, rot, k, s)


def festa(nome, luce, ora, passi="10.240", ob="su 10.000", sotto="23 giorni di fila"):
    b = mondo(luce, 1, W, H, 640, 1.2, -58, luna=False)
    c = raggi(160, 470, luce) + F.coriandoli(8)
    strato(b, svg(luce, c + F.bandiera(252, 652, 236, 126, 84, sp=3.6)))
    slo(b, luce, 146, 640, ESULTA, 1.3)
    c = prato(luce, 684) + F.numero(passi, ob) + pulsante(762, "Evviva!") + grido(["Bandierina", "presa!"], 166, 74, sotto) + F.stato(ora) + casa_bar(luce)
    strato(b, svg(luce, c)); salva(b, nome)


def carta_festa(nome, luce, ora, titolo, corpo, righe, pose, t, allegra=True, fiocco=False):
    """Le tre feste dei Jolly: stesso disegno, la carta al posto della bandiera e una didascalia al posto del numero."""
    b = mondo(luce, t, W, H, 566, 1.2, -40, luna=False)
    c = raggi(188, 400, luce) + F.coriandoli(12) if allegra else ""
    strato(b, svg(luce, c + carta_jolly(236, 318, 1.14, 9, fiocco)))
    slo(b, luce, 140, 566, pose, 1.18)
    s = svg(luce, prato(luce, 610) + pulsante(762, "Grazie, Slo!") + grido(titolo, 150 if len(titolo) > 1 else 176, corpo) + F.stato(ora) + casa_bar(luce))
    k = '<div class="k%s" style="top:632px;left:24px;width:345px;padding:13px 16px 15px;font:800 18px/1.28 R;color:%s;text-align:center;border-radius:4px;transform:rotate(-1deg)">' % (" n" if luce == "notte" else "", INK)
    k += "<br>".join(r if i == 0 else '<span style="font-weight:650;font-size:16.5px">%s</span>' % r for i, r in enumerate(righe)).replace("<b>", '<b style="font-weight:900;color:%s">' % ("#A8120C" if luce == "notte" else F.ROSSO_S)) + "</div>"
    strato(b, s + k); salva(b, nome)


def pulsanti():
    """La forma unica nei suoi stati."""
    b = np.zeros((H * P, W * P, 3), np.float32) + M3.MO.hexa(F.LUCI["giorno"]["prato"][1:]).astype(np.float32); b[H * P // 2:] = M3.MO.hexa(F.LUCI["notte"]["prato"][1:])
    s = ""
    for i, (t, st) in enumerate((("Evviva!", ""), ("Evviva!", "premuto"), ("Avanti", "spento"), ("No, grazie", "carta"))):
        s += pulsante(34 + i * 96, t, stato=st)
    for i, (t, st) in enumerate((("Conosciamoci", ""), ("Partiamo da 10.000", ""), ("Benachrichtigungen erlauben", ""))):
        s += pulsante(460 + i * 96, t, stato=st)
    q = [(3, 3), (345, 0), (337, 76), (-1, 78)]
    s += '<g transform="translate(24,748)">%s</g>' % (F.poli(q, INK, 3, 'transform="translate(0,6)"') + F.poli(q, F.ROSSO_S, 3.2) + F.testo(171, 50, "Va bene così", 30, "#fff", 0, "middle", 'style="font-family:R;font-weight:800"'))
    strato(b, svg("giorno", s)); salva(b, "1-pulsante")


FERMI = {
    "1-pulsante": pulsanti,
    "2-festa-obiettivo-giorno": lambda: festa("2-festa-obiettivo-giorno", "giorno", "17:20"),
    "2-festa-obiettivo-notte": lambda: festa("2-festa-obiettivo-notte", "notte", "21:48"),
    "3-jolly-guadagnato": lambda: carta_festa("3-jolly-guadagnato", "giorno", "17:21", ["Un Jolly", "per te!"], 74, ["<b>15 giorni</b> di fila, e questo è il premio.", "Se salti un giorno, salva la serie.", "Ora ne hai <b>4</b>."], ESULTA, 1),
    "3-jolly-usato": lambda: carta_festa("3-jolly-usato", "giorno", "8:05", ["Ci ha pensato", "un Jolly."], 58, ["Ieri la bandierina era lontana,<br>ma la serie di <b>22 giorni</b> è salva.", "Te ne restano <b>2</b>."], PARLA, 0, False),
    "3-jolly-regalo": lambda: carta_festa("3-jolly-regalo", "notte", "19:30", ["Un regalo", "per te!"], 74, ["È Natale: questo Jolly te lo offro io.", "Vale come gli altri.", "Ora ne hai <b>4</b>."], ESULTA, 1, True, True),
}

if __name__ == "__main__":
    try:
        import m4_pagine; FERMI.update(m4_pagine.FERMI)
    except ImportError:
        pass
    ui.LAVORO = OUT + "giro/pagina"
    for n, f in FERMI.items():
        if len(sys.argv) < 2 or any(n.startswith(q) for q in sys.argv[1:]):
            f()
