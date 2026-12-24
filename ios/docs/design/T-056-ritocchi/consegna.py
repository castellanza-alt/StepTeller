"""T-056, dopo la scelta (Home B, widget 2): i file da copiare e le prove per il Developer. Va lanciato col Python di t037-animato/venv.
python consegna.py file      -> t056/consegna/: Slo da vicino (2 webp), fiamma e carta (4 svg), tracciato della fiamma per la penna dell'app
python consegna.py prove     -> t056/T-056-prove-home.png e T-056-prove-widget.png (SE, testo grande, 365 e 12, giapponese e le altre lingue)
python consegna.py numeri    -> larghezze e posizioni citate nella specifica"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import cv2, numpy as np
import home as M, widget as W
from home import S, F, V, I, C, FC, INK, OUT, U, riduci, salva
from PIL import Image
import m4 as A, m4_pagine as G, sciarpa as SC
FUORI = OUT + "consegna/"
R = 3.4                                                  # pixel per punto a grandezza 1: basta al widget medio piu' alto (170 punti) a 3x
BOX = (60, 70, 224, 206)                                 # il pezzo del quadro 280 x 280 che si vede nei widget: x0, y0, x1, y1
POSE = {"vicino": A.PARLA, "vicino-festa": A.ESULTA}


def slo_vicino(posa, r=R):
    """Premoltiplicata, nel quadro 280 x 280 dell'app (piedi in 140, 256), poi ritagliata."""
    n = round(280 * r); capo = SC.capo("esulta", 22) if posa is A.ESULTA else SC.capo("fermo", 0)
    o = FC.SloCitta(A.D + "slo/oggi", .1375 * 1.06 * r, "giorno", ss=2).rendi(posa, n, n, round(140 * r), round(256 * r), capo)
    y = np.where(o[..., 3].max(1) > .02)[0]; x = np.where(o[..., 3].max(0) > .02)[0]; print("riquadro intero, punti:", [round(v / r, 1) for v in (x[0], y[0], x[-1], y[-1])])
    return o[round(BOX[1] * r):round(BOX[3] * r), round(BOX[0] * r):round(BOX[2] * r)]


# --- la fiamma nei soli comandi che la penna dell'app conosce (M L H V Q Z) ------------------------------------------------
def in_q(d, parti=3):
    z = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]; p = np.array(z[:2]); o = "M%g,%g" % tuple(p); peggio = 0
    for i in range(2, len(z), 6):
        b = [p] + [np.array(z[i + j:i + j + 2]) for j in (0, 2, 4)]; cub = lambda t: (1 - t) ** 3 * b[0] + 3 * (1 - t) ** 2 * t * b[1] + 3 * (1 - t) * t * t * b[2] + t ** 3 * b[3]
        der = lambda t: 3 * ((1 - t) ** 2 * (b[1] - b[0]) + 2 * (1 - t) * t * (b[2] - b[1]) + t * t * (b[3] - b[2]))
        for k in range(parti):
            t0, t1 = k / parti, (k + 1) / parti; a, e = cub(t0), cub(t1); h = (t1 - t0) / 3; c1, c2 = a + der(t0) * h, e - der(t1) * h; q = (3 * (c1 + c2) - a - e) / 4
            o += " Q%.2f,%.2f %.2f,%.2f" % (*q, *e)
            for s in np.linspace(0, 1, 21):
                peggio = max(peggio, np.linalg.norm(cub(t0 + s * (t1 - t0)) - ((1 - s) ** 2 * a + 2 * (1 - s) * s * q + s * s * e)))
        p = b[3]
    return o + " Z", peggio


def tracciati():
    return re.findall(r'<path d="([^"]+)"', M.fiamma())


def file():
    os.makedirs(FUORI + "Mondo/slo", exist_ok=True); os.makedirs(FUORI + "svg", exist_ok=True)
    for n, posa in POSE.items():
        a = slo_vicino(posa); m = a[..., 3:]; c = np.where(m > 1e-4, a[..., :3] / np.maximum(m, 1e-4), 0); z = (np.clip(np.dstack([c, m]), 0, 1) * 255 + .5).astype(np.uint8)
        f = FUORI + "Mondo/slo/%s_giorno.webp" % n; Image.fromarray(z, "RGBA").save(f, quality=90, method=6, alpha_quality=100); print(f, z.shape[1], "x", z.shape[0], os.path.getsize(f), "byte")
    capo = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%s">%s</svg>\n'
    sf = '<defs><linearGradient id="fu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0372B"/><stop offset="1" stop-color="#FF8A3C"/></linearGradient></defs>'
    for n, s in (("fiamma", capo % (44, 52, "-2 -2 44 52", sf + M.fiamma())), ("fiamma-spenta", capo % (44, 52, "-2 -2 44 52", M.fiamma(False))), ("jolly", capo % (28, 38, "-2 -2 28 38", M.carta())), ("jolly-finiti", capo % (28, 38, "-2 -2 28 38", M.carta(False)))):
        open(FUORI + "svg/%s.svg" % n, "w").write(s)
    righe = [in_q(d) for d in tracciati()]; open(FUORI + "fiamma.txt", "w").write("fuori\n%s\n\ndentro\n%s\n" % (righe[0][0], righe[1][0]))
    for n, (d, e) in zip(("fuori", "dentro"), righe):
        print(n, "scarto massimo %.3f punti" % e); print(d)


# --- prove --------------------------------------------------------------------------------------------------------------------
def segni_grandi(n, j):
    """Testo molto grande: gli stessi segni, dritti e piu' grandi, sempre senza targa."""
    n, j = str(n), str(j); a = F.largo(n, 44); x = 18 + 46 + 6 + a + 18; w = x + 28 + 8 + F.largo(j, 36) - 18; k = min(1, 255 / w)
    s = M.g(M.ombra(M.fiamma(n != "0"), 2, 3), 0, 0, 0, 1.15) + F.testo(54.5, 47.5, n, 44, INK, 8.5) + F.testo(52, 44, n, 44, "#fff", 8)
    x -= 18; s += M.g(M.ombra(M.carta(j != "0"), 2, 3), x, 9, 0, 1.15) + F.testo(x + 37.5, 45, j, 36, INK, 8) + F.testo(x + 35.5, 42, j, 36, "#fff", 7.5)
    return '<g transform="translate(18,60) scale(%g)">%s</g>' % (k, s), w * k


def striscia(luce, corpo, su=0, h=150, stato=True):
    s = I.defs(luce) + M.DEFS + '<svg style="position:absolute;left:0;top:0" width="393" height="%d" viewBox="0 %g 393 %d">%s</svg>' % (h, su, h, corpo + F.tondi() + (F.stato("09:56") if stato else ""))
    return I.premolt(I.scatta(s, "striscia", 393, h, U)[:, :1179])


def se(luce, n, j, passi, nastro, detto):
    """iPhone SE, 375 x 667: tutto per 375/393; il basso sale con lo schermo, i segni con la barra di stato da 20 punti."""
    h = round(667 * 393 / 375); base, top = h - 852 + 11, 20 * 393 / 375 - 59; piedi = base + 631
    o = S.mondo_fermo(luce, passi / 1e4, 393, h, piedi); S.slo(o, luce, 112, piedi, FC.per_figura(FC.canali("fermo", 0)))
    b = M.basso(luce, passi, nastro); y = round((I.BASSO0 + base) * U); q = np.zeros((o.shape[0] - y, o.shape[1], 4), np.float32); q[:min(len(q), len(b))] = b[:len(q)]; V.sopra(o, q, 0, y)
    V.sopra(o, I.premolt(I.scatta(I.defs(luce) + M.DEFS + '<svg style="position:absolute;left:0;top:0" width="393" height="150" viewBox="0 %g 393 150">%s</svg>' % (-top, M.alto_B(n, j, ()) + F.tondi()) + '<svg style="position:absolute;left:0;top:0" width="393" height="24"><text x="196.500" y="15" text-anchor="middle" font-size="12.5" fill="#fff" style="font-family:T;font-weight:600">09:56</text></svg>', "se", 393, 150, U)[:, :1179]), 0, 0)
    f = I.fumetto(detto, luce, U, 1179); V.sopra(o, f, 0, round((340 + base) * U)); return np.clip(o, 0, 1)


def pezzi_riga(x, y, pezzi, c, bordo=True):
    """La riga del widget a pezzi (testo, colore): prima tutti i bordi, poi tutte le lettere, cosi' dove non ci sono spazi nessun bordo copre la lettera di prima."""
    s = ["", ""]; px = x
    for t, col in pezzi:
        z = px + F.largo(t[:len(t) - len(t.lstrip())], c)      # l'SVG mangia lo spazio iniziale
        if bordo:
            s[0] += F.testo(z, y, t.strip(), c, INK, c * .30)
        s[1] += F.testo(z, y, t.strip(), c, col); px += F.largo(t, c)
    return s[0] + s[1]


GIALLO = "#FFC629"
LINGUE = {"it": "{2.300} meno del solito", "en": "{2,300} less than usual", "de": "{2.300} weniger als sonst", "fr": "{2 300} de moins que d'habitude", "es": "{2300} menos de lo habitual", "pt": "{2.300} a menos que o habitual", "ja": "いつもより{2,300}歩少ない", "ko": "평소보다 {2,300}걸음 적어요"}


def spezza(t, col="#fff", num=GIALLO):
    return [(q, num if i % 2 else col) for i, q in enumerate(re.split(r"[{}]", t)) if q]


def due(medio, passi, riga, lingua="it", scuro=False, parola="PASSI"):
    w = 338 if medio else 158; o = W.tela(medio, "#1B2C50" if scuro else "#1767DE"); F.LINGUA = lingua if lingua in F.ALTRI else "it"; t = re.sub(r"[{}]", "", riga)
    a, b, q = (274, 21, 192) if medio else (106, 15.5, 132); S.slo(o, "giorno", a, 213, A.PARLA, 1.05 if medio else .76)
    c = min(62, 62 * 144 / F.largo(passi, 62)) if medio else min(48, 48 * 128 / F.largo(passi, 48)); cr = min(b, b * q / F.largo(t, b)); x, y = (20, 82) if medio else (14, 47)
    s = F.testo(x + (2 if medio else 1.5), y + (4 if medio else 3), passi, c, INK, c * .13) + F.testo(x, y, passi, c, "#fff", c * .125) + (F.testo(x + F.largo(passi, c) + 9, y, parola, min(22, 22 * (219 - x - F.largo(passi, c) - 9) / F.largo(parola, 22)), "#fff", 5.5) if medio else "")
    s += pezzi_riga(21 if medio else 14, 118 if medio else 69, spezza(riga), cr); G.png(o, A.svg("giorno", s, w, 158), w, 158); F.LINGUA = "it"; return np.clip(o, 0, 1), cr


def prove():
    fermo = M.fondo("giorno", 328); notte = M.fondo("notte", 7300); r = []
    a = se("giorno", 2, 0, 328, "113 minuti di camminata all'obiettivo", M.INDIETRO); b = se("notte", 365, 12, 5200, "56 minuti di camminata all'obiettivo", "<b>800</b> passi più del solito.")
    p = M.home(fermo, "B", "giorno", "09:56", 2, 0, 328, "113 minuti di camminata all'obiettivo", M.INDIETRO)
    h = p.shape[0]; col = [np.pad(q, ((0, h - q.shape[0]), (0, 40), (0, 0)), constant_values=.9) for q in (p, a, b)]
    for luce, n, j in (("giorno", 2, 0), ("notte", 365, 12)):
        f = (fermo if luce == "giorno" else notte)[:150 * U].copy(); s, w = segni_grandi(n, j); V.sopra(f, striscia(luce, s), 0, 0); r.append(np.pad(np.clip(f, 0, 1), ((0, 40), (0, 0), (0, 0)), constant_values=.9)); print("testo grande", n, j, "largo %.0f" % w)
        f = (fermo if luce == "giorno" else notte)[:150 * U].copy(); V.sopra(f, striscia(luce, M.alto_B(n, j, ())), 0, 0); r.append(np.pad(np.clip(f, 0, 1), ((0, 40), (0, 0), (0, 0)), constant_values=.9))
    quarta = np.vstack(r)[:h]; quarta = np.pad(quarta, ((0, h - quarta.shape[0]), (0, 0), (0, 0)), constant_values=.9); o = np.hstack(col + [quarta]); salva(riduci(o, o.shape[1] // 3), "T-056-prove-home.png")
    r = []
    for l, t in LINGUE.items():
        n = "12.300" if l in ("it", "de") else "328"; w = {"ja": "歩", "ko": "걸음", "zh-Hans": "步", "de": "SCHRITTE", "en": "STEPS", "fr": "PAS", "es": "PASOS", "pt": "PASSOS"}.get(l, "PASSI"); s, c1 = due(False, n, t, l, l in ("de", "ja", "es"), w); m, c2 = due(True, n, t, l, l in ("de", "ja", "es"), w); print(l, "riga: piccolo %.1f, medio %.1f" % (c1, c2)); r.append(np.pad(np.hstack([s, np.ones((474, 24, 3), np.float32) * .9, m]), ((12, 12), (12, 12), (0, 0)), constant_values=.9))
    for medio in (False,):                                 # StandBy: niente fondo, Slo intera
        for posa, n, t in ((A.PARLA, "328", LINGUE["it"]), (A.ESULTA, "10.400", "Obiettivo raggiunto!")):
            o = W.tela(False, "#000000"); S.slo(o, "giorno", 106, 152, posa, .42); c = min(48, 48 * 128 / F.largo(n, 48)); cr = min(15.5, 15.5 * 132 / F.largo(re.sub("[{}]", "", t), 15.5))
            G.png(o, A.svg("giorno", F.testo(14, 47, n, c) + pezzi_riga(14, 69, spezza(t, num="#fff"), cr, False), 158, 158), 158, 158); r.append(np.pad(np.hstack([np.clip(o, 0, 1), np.ones((474, 24 + 338 * 3, 3), np.float32) * .9]), ((12, 12), (12, 12), (0, 0)), constant_values=.9))
    while len(r) % 3:
        r.append(np.ones_like(r[0]) * .9)
    o = np.vstack([np.hstack(r[i:i + 3]) for i in range(0, len(r), 3)]); salva(riduci(o, o.shape[1] // 2), "T-056-prove-widget.png")


def numeri():
    for n, j in ((2, 0), (22, 3), (365, 12), ("1.095", 24)):
        a = F.largo(str(n), 38); x = 44 + a + 20; tot = x + 31 + F.largo(str(j), 29); px, py = 12 * np.cos(np.radians(6)) - 17 * np.sin(np.radians(6)), 12 * np.sin(np.radians(6)) + 17 * np.cos(np.radians(6)); X, Y = x + px, 7 + py; X -= np.tan(np.radians(5)) * Y; c, s = np.cos(np.radians(4)), np.sin(np.radians(4))
        print("%s/%s: numero largo %.1f, carta x %.1f, fine %.1f (a schermo %.1f), centro della carta a schermo %.1f, %.1f" % (n, j, a, x, tot, 20 + tot * c, 20 + X * c + Y * s, 60 - X * s + Y * c))
    for t in ("Ancora 113 minuti di camminata", "113 minuti di camminata all'obiettivo", "Noch 113 Minuten Gehen bis zum Ziel"):
        print(t, "nastro a 12,5: %.0f + code; a 15: %.0f" % (F.largo(t, 12.5) + 24, F.largo(t, 15) + 24), "| SF heavy 15: %.0f" % W.largo_r(t, 15))


if __name__ == "__main__":
    for a in sys.argv[1:]:
        globals()[a]()
