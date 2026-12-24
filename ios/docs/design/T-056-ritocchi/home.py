"""T-056: la parte alta della Home, com'e' oggi e tre varianti (A, B, C), sulla schermata vera coi numeri di William.
python home.py        -> t056/T-056-home.png (da mandare in chat)   |   python home.py casi -> t056/T-056-home-casi.png (controllo: 365 giorni, tedesco, tre luci, 0/3/12 Jolly)
Usa solo i pezzi gia' fatti: citta' e Slo di T-046, comandi di T-042. La fiamma e' disegnata qui, a tracciato."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(QUI, "../" + d) for d in ("T-046-citta", "T-041-mondo", "T-042-interfaccia")]
import cv2, numpy as np
import citta as C, interfaccia as I, video as V, figura_citta as FC, fumetto as F, schermate as S
OUT = "/Volumes/SSD/Temp/NEAT/t056/"; I.L = OUT + "lavoro/"
U, W, H, INK = 3, 1179, 2556, F.INK
META = 10000


# --- i pezzi nuovi ----------------------------------------------------------------------------------------------------
def fiamma(accesa=True, sp=2.6):
    """In un riquadro 40 x 48, col piede in (20, 47)."""
    fuori = "M21,1 C22,10 35,14 36,28 C37,39 30,47 20,47 C10,47 3,39.500 4,29.500 C4.500,23 8.500,20 10,13.500 C12.500,15.500 13.700,17.500 14.200,20 C17.500,15.500 20.500,9 21,1 Z"
    dentro = "M20.500,21.500 C21.500,27 28.500,29.500 28.500,36.500 C28.500,41.500 25,44.500 20,44.500 C15,44.500 11.500,41.500 11.500,37 C11.500,33 14.500,31 15.500,27.800 C17.200,29 17.900,30 18.300,31.200 C19.600,28.700 20.300,25.500 20.500,21.500 Z"
    a, b = ("url(#fu)", "#FFC629") if accesa else ("#8E8A93", "#D9D5DE")
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"/><path d="%s" fill="%s"/>' % (fuori, a, INK, sp, dentro, b)


def carta(piena=True, sp=2.6):
    """La carta del Jolly di oggi, 24 x 34."""
    return '<rect width="24" height="34" rx="4" fill="%s" stroke="%s" stroke-width="%g"/><rect x="3" y="3" width="18" height="28" rx="2" fill="none" stroke="#fff" stroke-opacity=".6"/>%s' % (
        F.ROSSO if piena else "#6B6773", INK, sp, F.stella(12, 17, 7.6, F.GIALLO if piena else "#D9D5DE", 1.8))


def posto_vuoto():
    """Nessun Jolly: il posto della carta, scuro e trasparente, con la stella solo al tratto."""
    a = np.arange(10) * np.pi / 5 - np.pi / 2; r = np.where(np.arange(10) % 2, 3.9, 7.8); d = "M" + " L".join("%.2f,%.2f" % (12 + q * np.cos(z), 17 + q * np.sin(z)) for q, z in zip(r, a)) + " Z"
    return '<rect width="24" height="34" rx="4" fill="#0B1430" fill-opacity=".42" stroke="%s" stroke-width="4.8"/><rect width="24" height="34" rx="4" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="1.8"/><path d="%s" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="1.6" stroke-linejoin="round"/>' % (INK, d)


g = lambda s, x, y, r=0, k=1: '<g transform="translate(%g,%g) rotate(%g) scale(%g)">%s</g>' % (x, y, r, k, s)
ombra = lambda s, dx=2.5, dy=3.5: g('<g style="filter:brightness(0)">%s</g>' % s, dx, dy) + s


def alto_A(n, jolly, parole):
    """La targa di oggi: fiamma, numero, «giorni di fila» piu' piccolo sulla stessa riga. Accanto la carta col numero su un bollino."""
    t = " ".join(parole).upper(); c = 17; x1 = 45; x2 = x1 + F.largo(str(n), 29) + 7; w = x2 + F.largo(t, c) + 17; k = min(1, 212 / w)
    p = [(0, 3), (w, 0), (w - 5, 39), (-5, 41)]; s = F.schizzo(8, 6, 17, 3) + F.schizzo(w - 4, 36, 15, 4)
    s += F.poli(p, INK, 2.6, 'transform="translate(3,4)"') + F.poli(p, "url(#oro)", 0) + F.poli(p, "url(#rg)", 0) + F.poli(p, "none")
    s += g(fiamma(n > 0), 2, -9, 5, 1.04) + F.testo(x1, 32.5, n, 29, "#fff", 6.5) + F.testo(x2, 31, t, c, "#fff", 5)
    s = '<g transform="translate(20,72) rotate(-5) skewX(-7) scale(%g)">%s</g>' % (k, s); m = 11 if jolly < 10 else 13.5
    j = ombra(carta(jolly > 0)) + '<rect x="%g" y="21" width="%g" height="20" rx="10" fill="#fff" stroke="%s" stroke-width="2.4"/>' % (21 - m, 2 * m, INK) + F.testo(21, 36.6, jolly, 14.5, INK, 0, "middle")
    return s + g(j, 20 + w * k + 13, 72 - (w * k + 10) * .087 - 1, 7, 1.02)


def alto_B(n, jolly, parole):
    """Solo segni e numeri, sulla riga dei due tondi: niente targa e niente parole."""
    a = F.largo(str(n), 38); s = ombra(fiamma(n != 0), 2.2, 3.2) + F.testo(46.5, 43.5, n, 38, INK, 8) + F.testo(44, 40, n, 38, "#fff", 7.5)
    x = 44 + a + 20; s += g(ombra(carta(jolly > 0)), x, 7, 6) + F.testo(x + 33, 42.5, jolly, 29, INK, 7) + F.testo(x + 31, 39.500, jolly, 29, "#fff", 6.5)
    return '<g transform="translate(20,60) rotate(-4) skewX(-5)">%s</g>' % s


def alto_C(n, jolly, parole):
    """La fiamma grande col numero dentro, le parole su due righe, e tante cartine quanti sono i Jolly (oltre cinque: una carta e il numero)."""
    k = 1.58; c = min(27, 27 * 41 / max(1, F.largo(str(n), 27))); s = g(ombra(fiamma(n > 0, 2.2), 1.6, 2.4), 0, 0, 0, k) + F.testo(20 * k, 63, n, c, "#fff", 6.5, "middle")
    q = 17.5; s += "".join(F.testo(71 + 1.8, y + 2.5, t.upper(), q, INK, 5.5) + F.testo(71, y, t.upper(), q, "#fff", 5.5) for t, y in zip(parole, (41, 62) if len(parole) > 1 else (54,)))
    x = 71 + max(F.largo(t.upper(), q) for t in parole) + 15
    if not jolly:
        s += g(posto_vuoto(), x, 31, 5, .92)
    elif jolly <= 5:
        s += "".join(g(ombra(carta(), 1.6, 2.4), x + (17.5 if jolly < 4 else 14.5) * i, 31 - .8 * i, -5 + 5 * i, .92) for i in range(jolly))
    else:
        s += g(ombra(carta(), 1.6, 2.4), x, 31, 4, .92) + F.testo(x + 30, 60, jolly, 25, INK, 6.5) + F.testo(x + 28, 57.5, jolly, 25, "#fff", 6)
    return '<g transform="translate(18,52) rotate(-3)">%s</g>' % s


def alto_oggi(n, jolly, parole, riga="ANCORA ALL'INIZIO"):
    return F.titolo("%d GIORNI" % n, riga) + F.jolly(jolly)


VARIANTI = dict(OGGI=alto_oggi, A=alto_A, B=alto_B, C=alto_C)
DEFS = '<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="fu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0372B"/><stop offset="1" stop-color="#FF8A3C"/></linearGradient></defs></svg>'


def alto(chiave, luce, ora, n, jolly, parole=("giorni", "di fila"), **k):
    s = I.defs(luce) + DEFS + '<svg style="position:absolute;left:0;top:0" width="393" height="200" viewBox="0 0 393 200">%s</svg>' % (VARIANTI[chiave](n, jolly, parole, **k) + F.tondi() + F.stato(ora))
    return I.premolt(I.scatta(s, "alto-" + chiave, 393, 200, U)[:, :W])


def basso(luce, passi, nastro):
    h = round(I.BASSO * U) / U
    s = I.defs(luce) + '<svg style="position:absolute;left:0;top:0" width="393" height="%.6f" viewBox="0 %g 393 %.6f">%s</svg>' % (h, I.BASSO0, h, I.prato(luce) + I.strada(passi / META, luce) + I.numero(I.migliaia(passi), "su 10.000") + (F.nastro(24, 812, nastro, 12.5, rot=-1.5) if nastro else ""))
    return I.premolt(I.scatta(s, "basso", 393, int(np.ceil(h)), U)[:, :W])


def fondo(luce, passi):
    """Citta', neve e Slo con la sciarpa, ferma: come nel video approvato."""
    o = S.mondo_fermo(luce, passi / META, 393, 852, C.PIEDI); S.slo(o, luce, 112, C.PIEDI, FC.per_figura(FC.canali("fermo", 0))); return o


def home(base, chiave, luce, ora, n, jolly, passi, nastro, detto, parole=("giorni", "di fila"), **k):
    o = base.copy(); V.sopra(o, basso(luce, passi, nastro), 0, round(I.BASSO0 * U)); V.sopra(o, alto(chiave, luce, ora, n, jolly, parole, **k), 0, 0); V.sopra(o, I.fumetto(detto, luce, U, W), 0, round(340 * U)); return np.clip(o, 0, 1)


# --- i fogli --------------------------------------------------------------------------------------------------------------
CARTA = np.array([.925, .912, .885], np.float32)


def tondo(a, r):
    """Angoli tondi: restituisce l'immagine premoltiplicata con la maschera."""
    h, w = a.shape[:2]; m = np.zeros((h * 2, w * 2), np.uint8); q = round(r * 2)
    cv2.rectangle(m, (q, 0), (2 * w - q - 1, 2 * h), 255, -1); cv2.rectangle(m, (0, q), (2 * w, 2 * h - q - 1), 255, -1)
    for x, y in ((q, q), (2 * w - q - 1, q), (q, 2 * h - q - 1), (2 * w - q - 1, 2 * h - q - 1)):
        cv2.circle(m, (x, y), q, 255, -1)
    m = (cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.0)[..., None].astype(np.float32); return np.dstack([a[..., :3] * m, m])


def riduci(a, w):
    return cv2.resize(a, (w, round(a.shape[0] * w / a.shape[1])), interpolation=cv2.INTER_AREA)


def scritta(t, c, scala=1.0, col=INK):
    s = '<svg style="position:absolute;left:0;top:0" width="900" height="%d">%s</svg>' % (c * 1.5, F.testo(2, c * 1.12, t, c, col)); a = I.premolt(I.scatta(s, "scritta", 900, int(c * 1.5), scala)); r = np.where(a[..., 3].max(0) > 0)[0]; return a[:, :r[-1] + 3]


def salva(o, n):
    cv2.imwrite(OUT + n, (np.clip(o, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)); print(n, o.shape, flush=True)


INDIETRO = "<b>2.300</b> passi meno del solito.<br>Cammina <b>27</b> minuti e sei in pari."
SERA = "Dai, ti mancano <b>2.700</b> passi,<br>bastano <b>32</b> minuti."


def foglio():
    """Due per due, perche' in chat ogni telefono resti largo mezzo schermo. Sotto ognuno, di notte, il caso pieno: 22 giorni e 3 Jolly."""
    g0, n0 = fondo("giorno", 328), fondo("notte", 7300); w, m, t = 760, 44, 96; h = round(H * w / W); s0, st = 47, 143; hs = round(st * w / 393); cella = t + h + 18 + hs + 40
    o = np.zeros((m + 2 * cella, 3 * m + 2 * w, 3), np.float32) + CARTA
    for i, k in enumerate(VARIANTI):
        x, y = m + (i % 2) * (w + m), m // 2 + (i // 2) * cella; V.sopra(o, scritta(k, 66), x + 6, y - 4)
        a = home(g0, k, "giorno", "09:56", 2, 0, 328, "113 min all'obiettivo" if k == "OGGI" else "Ancora 113 minuti di camminata", INDIETRO); salva(a, "pezzi/home-%s.png" % k); V.sopra(o, tondo(riduci(a, w), 58), x, y + t)
        b = n0.copy(); V.sopra(b, alto(k, "notte", "21:12", 22, 3, **(dict(riga="QUASI A TRE QUARTI") if k == "OGGI" else {})), 0, 0); V.sopra(o, tondo(riduci(np.clip(b[s0 * U:(s0 + st) * U], 0, 1), w), 34), x, y + t + h + 18)
    salva(o, "T-056-home.png")


def casi():
    """Controllo, non per la chat: 365 giorni e 12 Jolly, tedesco, 1 giorno e 1 Jolly, serie a zero, 5 Jolly in giapponese; le tre luci. In fondo la sera, quando Slo dice gia' i minuti e la fascetta manca."""
    prove = (("giorno", 365, 12, ("giorni", "di fila")), ("sera", 365, 3, ("Tage", "in Folge")), ("notte", 1, 1, ("giorno", "di fila")), ("giorno", 0, 0, ("giorni", "di fila")), ("sera", 22, 5, ("days", "in a row")))
    fondi = {l: fondo(l, n) for l, n in (("giorno", 328), ("sera", 5200), ("notte", 7300))}; w, m, st = 590, 24, 150; hs = round(st * w / 393); r = []
    for luce, n, j, parole in prove:
        riga = []
        for k in "ABC":
            b = fondi[luce].copy(); V.sopra(b, alto(k, luce, "09:41", n, j, parole), 0, 0); riga.append(riduci(np.clip(b[:st * U], 0, 1), w))
        r.append(np.hstack([np.pad(q, ((m, 0), (m, 0), (0, 0)), constant_values=.9) for q in riga]))
    o = np.vstack(r); sera = [home(fondi["notte"], k, "notte", "20:40", 22, 3, 7300, "", SERA) for k in "ABC"]
    salva(np.vstack([o, np.hstack([np.pad(riduci(q, w), ((m, m), (m, 0), (0, 0)), constant_values=.9) for q in sera])]), "T-056-home-casi.png")


if __name__ == "__main__":
    foglio() if len(sys.argv) < 2 else globals()[sys.argv[1]]()
