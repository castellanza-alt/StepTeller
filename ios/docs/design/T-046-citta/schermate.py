"""T-046, pezzo B: le altre schermate con la citta' innevata e la sciarpa. Non ridisegna niente: monta i fermi di M4 (m4_*.py) sui piani consegnati nel pezzo A.
python schermate.py testate | widget | fermi [nomi]      Legge t046/consegna/piani, scrive t046/consegna/{Pagine,Sfondi} e t046/B/. Unita': punti, 3 pixel per punto."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo"), os.path.join(QUI, "../T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image
import figura_citta as FC, sciarpa as SC
import m4 as A, m4_feste as E, m4_pezzi as Z, m4_avvio as V, m4_widget as WI
T = "/Volumes/SSD/Temp/NEAT/t046/"; B = T + "B/"; P = 3
for d in ("", "giro/pagina", "pagine", "consegna"):
    os.makedirs(B + d, exist_ok=True)
A.OUT = B; E.OUT = Z.OUT = B; WI.OUT = T + "consegna/Sfondi/"; A.ui.LAVORO = B + "giro/pagina"             # niente si scrive piu' in t041
mappa = json.load(open(T + "consegna/Strada/mondo.json")); PIANI = T + "consegna/piani/"; _c = {}


def leggi(n):
    a = cv2.imread(PIANI + n + ".png", -1).astype(np.float32) / 255
    a = a if a.shape[2] == 4 else np.dstack([a, np.ones(a.shape[:2], np.float32)]); return np.dstack([a[..., 2::-1] * a[..., 3:], a[..., 3]])


def carica(luce):
    if _c.get("luce") != luce:
        _c.clear(); _c["luce"] = luce; _c.update({p["name"]: leggi("%s-%s" % (p["name"], luce)) for p in mappa["planes"]})
        _c["treno"], _c["acqua"], _c["luna"], _c["bagliore"] = leggi("treno-" + luce), leggi("acqua-%s-00" % luce), leggi("luna"), leggi("bagliore")
    return _c


def mondo(luce, t, w, h, piedi, z=1.06, sin=None, barra=47, treno=None, velo=True, luna=True, cam=None):
    """Come m4.mondo, ma ogni piano si riscala una volta sola dai file consegnati. sin = bordo sinistro in punti (0 o meno)."""
    pl = carica(luce); W, H = round(w * P), round(h * P); cam = mappa["road"] * t if cam is None else cam; tx = 112 - 112 * z if sin is None else sin
    ss = 2 if z < .8 else 1; o = np.zeros((H * ss, W * ss, 3), np.float32); cima = piedi - mappa["feet"] * z
    def su(a, x, y, op=1.0, da=None, fino=None):          # x, y nel mondo, y dal bordo alto dei piani
        k = z * ss; X, Y = (tx + x * z) * P * ss, (cima + y * z) * P * ss; m = np.float32([[k, 0, X + .5 * k - .5], [0, k, Y + .5 * k - .5]])
        if k < .75:                                      # molto rimpicciolito: prima si media, poi si posa
            r = max(1, round(1 / k)); a = cv2.blur(a, (r, r)) if r > 1 else a
        q = cv2.warpAffine(a, m, (W * ss, H * ss), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
        q = np.clip(q, 0, 1) * op
        if da is not None:
            i, j = [int(np.clip((tx + v * z) * P * ss, 0, W * ss)) for v in (da, fino)]; q[:, :i] = 0; q[:, j:] = 0
        o[:] = q[..., :3] + o * (1 - q[..., 3:])
    for p in mappa["planes"]:
        v = p["speed"]; s = cam * v
        if p["name"] == "case" and treno is not None:
            tr = mappa["train"]; su(pl["treno"], treno - s, tr["box"]["y"], 1, tr["from"] - s, tr["to"] - s)
        su(pl[p["name"]], -mappa["before"] * v - s, 0)
        if p["name"] == "cielo" and luce == "notte" and luna:
            su(pl["luna"], mappa["moon"]["x"], mappa["moon"]["y"])
        if p["name"] == "case":
            b = mappa["water"]["box"]; su(pl["acqua"], b["x"] - s, b["y"])
            for x, y in mappa["lamps"] if luce != "giorno" else ():
                su(pl["bagliore"], x - 60 - s, y - 60, .28)
    o = np.clip(cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA) if ss > 1 else o, 0, 1)
    if velo:
        y = np.arange(H)[:, None, None] / P; k = np.clip(1 - (y - barra) / 46, 0, 1) * .58; o = o * (1 - k) + np.array([.02, .07, .2]) * k
    return o.astype(np.float32)


def slo(b, luce, x, piedi, pose, k=1.0):
    """Slo con la sciarpa. Nelle feste il capo e' quello del salto in cielo, altrove quello di quando sta ferma."""
    alta = pose.get(("occhi", "felice"), 0) > .5; capo = SC.capo("esulta", 22) if alta else SC.capo("fermo", 0)
    A.sopra(b, FC.SloCitta(A.D + "slo/oggi", .1375 * 1.06 * k * P, luce, ss=2).rendi(pose, b.shape[1], b.shape[0], round(x * P), round(piedi * P), capo))


# --- i fermi di M4 con la citta', le parole di oggi e la strada piccola com'e' nell'app (T-045: niente simboli in mezzo) ----------
import interfaccia as I, video as VI, m4_pagine as G, m4_widget_fermi as WF, fumetto as F
_mondo = mondo


def mondo_fermo(luce, t, w, h, piedi, z=1.06, sin=None, **k):
    """Nei widget il posto e' quello dei fondali veri; a schermo intero cadono i fiocchi dell'app, dietro a Slo."""
    k.pop("treno", None)
    if w in (158, 338):
        n = min(TRATTI, key=lambda q: abs(int(q) / 100 - t)); return _mondo(luce, t, w, h, piedi, z, sin, cam=TRATTI[n][w > 200], **k)
    o = _mondo(luce, t, w, h, piedi, z, sin, **k)
    if h > 600:
        VI.cam, VI.U, VI.W, VI.H = lambda _: mappa["road"] * t, P, o.shape[1], o.shape[0]; VI.fiocchi(o, 41.3, luce)
    return o


PAROLE = (("arrivo alle tappe e alla bandierina", "arrivo fino all'obiettivo"), ("Ieri la bandierina era lontana", "Ieri l'obiettivo era lontano"), ("La prima tappa è a 1.750 passi", "L'obiettivo di oggi è a 7.000 passi"))
_png, _nastro = A.ui.png, F.nastro


def png(corpo, *a, **k):
    for x, y in PAROLE:
        corpo = corpo.replace(x, y)
    assert "andierin" not in corpo, corpo[max(0, corpo.index("andierin") - 80):][:160]
    return _png(corpo, *a, **k)


def nastro(x, y, t, *a, **k):
    return "" if t.startswith("UNA TAPPA") else _nastro(x, y, "IL TUO OBIETTIVO" if t.startswith("LA BANDIERINA") else t, *a, **k)


def strada_piccola(v, avanti, luce, testa, *_, **__):
    return '<g>%s</g>' % I.strada(avanti, luce).replace('<use href="#testina"', '<image href="file://%s" width="25" height="25"' % testa)


A.mondo, A.slo, A.ui.png, F.nastro, F.strada = mondo_fermo, slo, png, nastro, strada_piccola
OB = ("Obiettivo", "raggiunto!")
S = "su 10.000"


def fogli_widget():
    """Un foglio per luce: i cinque luoghi, piccolo e medio, coi numeri che li fanno comparire."""
    for luce in ("giorno", "sera", "notte"):
        b = WF.fondo(18 + 170 * 5, (.62, .70, .80), (.34, .38, .50)); b = np.concatenate([b, b[:, :190 * P]], 1)
        for i, (n, av, t) in enumerate((("1.200", .12, 0), ("3.800", .38, .25), ("5.120", .512, .5), ("7.510", .751, .75), ("10.240", 1, 1))):
            f = av >= 1; m = "Obiettivo raggiunto!" if f else {"1.200": "105 min all'obiettivo", "3.800": "73 min all'obiettivo", "5.120": "58 min all'obiettivo", "7.510": "30 min all'obiettivo"}[n]; y = 18 + 170 * i
            WF.incolla(b, G.piccolo(luce, n, "Obiettivo raggiunto!" if f else S, av, "", t), 24, y); WF.incolla(b, G.medio(luce, n, S, av, m, t), 204, y)
        A.salva(b, "widget-" + luce)


FERMI = {"storico-giorno": lambda n: Z.storico(n), "storico-sera": lambda n: Z.storico(n, "sera", ora="19:10"), "storico-notte": lambda n: Z.storico(n, "notte", ora="21:12"), "storico-SE": lambda n: Z.storico(n, tel="SE"), "storico-ProMax": lambda n: Z.storico(n, tel="PM"),
         "impostazioni-giorno": lambda n: Z.impostazioni(n), "impostazioni-sera": lambda n: Z.impostazioni(n, "sera", ora="19:10"), "impostazioni-notte": lambda n: Z.impostazioni(n, "notte", ora="21:12"),
         "festa-giorno": lambda n: E.festa(n, titolo=OB), "festa-sera": lambda n: E.festa(n, "sera", ora="19:10", titolo=OB), "festa-notte": lambda n: E.festa(n, "notte", ora="21:12", titolo=OB), "festa-SE": lambda n: E.festa(n, tel="SE", titolo=OB),
         "jolly-guadagnato": lambda n: E.jolly(n, "guadagnato"), "jolly-usato-notte": lambda n: E.jolly(n, "usato", "notte", ora="21:12", t=0), "jolly-usato": lambda n: E.jolly(n, "usato", ora="8:05", t=0),
         "avvio-0": lambda n: V.schermata(n, 0), "avvio-1-nome": lambda n: V.schermata(n, 1, nm=""), "avvio-3-strada": lambda n: V.schermata(n, 3), "avvio-5-obiettivo": lambda n: V.schermata(n, 5), "avvio-6-sera": lambda n: V.schermata(n, 6, luce="sera"),
         "avvio-7-notte": lambda n: V.schermata(n, 7, luce="notte"), "avvio-3-SE": lambda n: V.schermata(n, 3, tel="SE"), "widget": lambda n: fogli_widget()}


def testate():
    """Le sei testate di Storico e Impostazioni, larghe 440: stesse misure e stesso taglio di oggi, luogo scelto sulla strada nuova."""
    os.makedirs(T + "consegna/Pagine", exist_ok=True); tot = 0
    for luce in ("giorno", "sera", "notte"):
        for n, h, piedi, cam in TESTATE:
            b = mondo(luce, 0, 440, h, 4 + piedi, 1.06 if n == "storico" else 1.12, 0, velo=False, luna=False, cam=cam); i = Image.fromarray((b * 255 + .5).astype(np.uint8))
            i.save(B + "pagine/%s-%s.png" % (n, luce)); f = T + "consegna/Pagine/%s-%s.webp" % (n, luce); i.save(f, quality=84, method=6); tot += os.path.getsize(f); print(f, i.size, os.path.getsize(f), flush=True)
    print("in tutto", tot)


# posto di ogni fondale sulla strada (cam): (piccolo, medio). Casa, botteghe, ponte, piazza, parco.
TRATTI = {"0": (0, 0), "25": (400, 440), "50": (1190, 1130), "75": (1640, 1500), "100": (2050, 2060)}


def fondale(luce, n, medio):
    """Come m4_widget.fondale: stesse misure (170 e 364 x 170), stessa ombra dietro il numero, piedi alla stessa altezza."""
    k = 170 / 158; w = 364 if medio else 170; z, piedi, buio = (.87, 106, 80) if medio else (.47, 127, 62)
    b = mondo(luce, 0, w, 170, piedi * k, z * k, 0, velo=False, luna=False, cam=TRATTI[n][medio])
    y = np.arange(b.shape[0])[:, None, None] / P / k; q = np.clip(1 - y / buio, 0, 1) * .5
    return b * (1 - q) + np.array([.02, .07, .2]) * q


def widget(scrive=True):
    os.makedirs(WI.OUT, exist_ok=True); tot = 0; r = []
    for luce in ("giorno", "sera", "notte"):
        f = []
        for n in TRATTI:
            for m in (0, 1):
                i = Image.fromarray((np.clip(fondale(luce, n, m), 0, 1) * 255 + .5).astype(np.uint8)); f.append(np.asarray(i))
                if scrive:
                    q = WI.OUT + "%s-%s-%s.webp" % ("medio" if m else "piccolo", n, luce); i.save(q, quality=82, method=6); tot += os.path.getsize(q)
        r.append(np.hstack(f))
    a = Image.fromarray(np.vstack(r)); a.resize((a.width // 3, a.height // 3), Image.LANCZOS).save(B + "giro/fondali.png"); print("30 fondali, byte", tot)


TESTATE = (("storico", 266, 511, 1887), ("impostazioni", 142, 495, 760))

if __name__ == "__main__":
    if sys.argv[1] == "testate":
        testate()
    elif sys.argv[1] == "widget":
        widget("no" not in sys.argv)
    elif sys.argv[1] == "fermi":
        for n in sys.argv[2:] or FERMI:
            FERMI[n](n)
    elif sys.argv[1] == "prova":                          # python schermate.py prova <luce> <storico|impostazioni> cam...
        _, _, luce, n, *c = sys.argv; h, piedi = {a: (b_, d) for a, b_, d, _ in TESTATE}[n]
        Image.fromarray((np.vstack([mondo(luce, 0, 440, h, 4 + piedi, 1.12, 0, velo=False, luna=False, cam=float(x)) for x in c]) * 255).astype(np.uint8)).save(B + "giro/prova-%s.png" % n)
