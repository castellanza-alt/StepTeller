"""Regia del primo avvio animato, tutte e sette le schermate (T-037, consegna B).

Come la regia della A (regia.py): tutto e' una funzione del fotogramma, a 60 al secondo. Qui pero' i canali non
vanno a un compositore Python ma diventano le animazioni della scena Rive (rive_avvio.py): una per schermata, tagliata
ai confini in TAGLI; ognuna comincia esattamente dove finisce la precedente, quindi la scena e' una sola, continua.

Le reazioni che l'app comanda (esulta, annuisce) non stanno qui dentro: sono animazioni a parte su un nodo che
avvolge Slo (reazioni()), lanciate dagli ingressi della macchina a stati; nel video le lancia la ripresa.
"""
import numpy as np
import slo as _slo                       # aggiunge la cartella del rig di T-036 al percorso
import anima
from anima import ease, curva, segue, gobba, battito
import camminata
from regia import respiro_lungo, sovrapponi, FPS, PT, Y_PIEDI, KB_H, KB_SU


def s(t):
    return int(round(t * FPS))


T = dict(
    # 1: entra camminando, saluta, guarda il campo e le lettere
    entra=(0.0, 3.4), ciao=3.7, tocca_campo=6.35, lettere=(6.8, 7.02, 7.24, 7.46, 7.68), invio=8.35,
    # 2: piacere, salto di gioia, la scelta
    s2=8.65, esulta=8.8, scelta=11.2, avanti=12.55,
    # 3: la strada scorre fino alla tappa e alla bandierina
    s3=12.8, scorre=(13.1, 17.1), note=(17.2, 18.1), capito=20.2,
    # 4: si avvicina curiosa
    s4=20.5, avvicina=(20.75, 23.1), nota4=22.6, vabene=24.6,
    # 5: piu' e meno
    s5=24.9, piu=26.6, meno=28.2, btn5=29.8,
    # 6: cala la sera, la finestra si accende
    s6=30.1, notifica=31.0, sera=(30.6, 33.8), finestra=33.1, avvisami=35.0,
    # 7: torna sulla strada, esulta e aspetta a sinistra, dov'e' anche nella Home (la corsa e' via(): parte con «avanti»)
    s7=35.3, torna=(35.4, 37.0), gioia=36.95,
    fine=39.7,
)
TAGLI = [0.0, T["s2"], T["s3"], T["s4"], T["s5"], T["s6"], T["s7"], T["fine"]]
REAZIONI = [(T["piu"] + 0.05, "esulta"), (T["meno"] + 0.05, "annuisce")]
D_SCORRE = 320.0
X_CASA = 131.0                                              # dove aspetta alla fine della 7: la stessa x della Home


def piano(N):
    """Dove sta Slo (x sullo schermo, riga dei piedi, scala), quanto scorre la strada, strada fatta dai piedi."""
    t = np.arange(N) / FPS
    a, b = T["scorre"]
    sc = D_SCORRE * ease((t - a) / (b - a), "io5")
    e0, e1 = T["entra"]
    xs = 40.0 + (158.0 - 40.0) * curva(t, [(e0, 0), (e1, 1, "out")])
    xs += (96.0 - 158.0) * ease((t - a) / (b - a), "io5")
    a4, b4 = T["avvicina"]
    k4 = curva(t, [(a4, 0), (b4, 1, "io")])
    xs += (178.0 - 96.0) * k4
    yp = Y_PIEDI + 24.0 * k4
    scala = 1.0 + 0.14 * k4
    k7 = curva(t, [(T["torna"][0], 0), (T["torna"][1], 1, "io")])     # va avanti, ma la strada scorre di piu'
    xs += (X_CASA - 178.0) * k7
    yp -= 24.0 * k7
    scala -= 0.14 * k7
    sc = sc + 70.0 * k7
    # strada fatta dai piedi rispetto al terreno (punti -> px dell'immagine): avanti + terreno che arretra; quando
    # viene verso di noi conta anche lo spostamento in giu' (sulla strada in prospettiva vale circa il doppio)
    dx = np.gradient(xs) + np.gradient(sc)
    dy = np.gradient(yp) * 2.0
    rel = np.hypot(dx, dy) / (PT * scala)
    return t, sc, xs, yp, scala, rel


def locomozione(rel, G_CORSA=300.0):
    """Passo (camminata.py) che diventa corsa a saltelli quando si va forte (G_CORSA: strada di un ciclo di corsa, px)."""
    N = len(rel)
    v = np.clip(rel, 0, None)
    r = ease((v - 6.5) / 2.4, "io")                         # 0 = passo, 1 = corsa (oltre ~ 7,6 px/fot)
    m = ease(v / 0.6, "io")
    Gc = camminata.G + (G_CORSA - camminata.G) * r
    fase = np.cumsum(v / Gc)
    due = 2 * np.pi * fase
    pw = camminata.passo(fase)
    Sc = 0.10
    cr = {}
    Ac = G_CORSA * Sc / 2.0
    for nome, sf in (("gamba_v", 0.0), ("gamba_l", 0.5)):
        u = (fase + sf + 0.29 - Sc / 2) % 1.0
        x, y, rr = anima._piede(u, A=Ac, S=Sc, H=16.0)
        cr[nome, "x"], cr[nome, "y"], cr[nome, "rot"] = np.clip(x, -40, 40), y, rr
    w = (fase + 0.29) * 2 % 1.0
    salto = np.sin(np.pi * np.clip((w - Sc) / (1 - Sc), 0, 1))
    urto = gobba(w, 0.0, 0.12) + gobba(w, 1.0, 0.12)
    cr["figura", "y"] = -58.0 * salto
    cr["figura", "sy"] = 1 - 0.028 * urto + 0.012 * salto
    cr["figura", "sx"] = 1 + 0.018 * urto - 0.006 * salto
    cr["busto", "y"] = 5.0 * urto
    cr["braccio_v", "rot"] = 16.0 + 12.0 * np.cos(due - 2 * np.pi * 0.08)
    cr["braccio_l", "rot"] = -7.0 - 9.0 * np.cos(due - 2 * np.pi * 0.1)
    cr["coda", "rot"] = 4.5 * np.sin(2 * due - 2 * np.pi * 0.3)
    cr["testa", "rot"] = 1.2 * np.sin(2 * due - 2 * np.pi * 0.15)
    cr["ombra", "sx"] = 1 - 0.12 * salto
    cr["ombra", "op"] = 1 - 0.25 * salto
    cr["figura", "rot"] = np.full(N, 4.5)
    out = {}
    for k in set(pw) | set(cr):
        b = 0.0 if k == ("figura", "rot") else anima.base(k)
        a1 = np.broadcast_to(pw.get(k, np.full(N, b)), (N,))
        a2 = np.broadcast_to(cr.get(k, np.full(N, b)), (N,))
        out[k] = b + m * ((1 - r) * (a1 - b) + r * (a2 - b))
    by = out["busto", "y"] + out.get(("figura", "y"), 0)
    out["testa", "y"] = np.clip(0.4 * (segue(by, 3.0, 0.55) - by), -2.4, 4.0)
    return out, m, r


def fermo_e_passo(base, loc, m):
    """Respiro da ferma e passo mescolati (m: 0 = ferma, 1 = in cammino)."""
    N = len(m)
    c = {}
    for k in set(base) | set(loc):
        b = 0.0 if k == ("figura", "rot") else anima.base(k)
        vb = base.get(k, np.full(N, b))
        vl = loc.get(k, np.full(N, b))
        c[k] = vb + m * (vl - vb)
    return c


def finestra(f, t0, d):
    return np.clip((f - s(t0)) / max(1, s(d)), 0, 1)


def regia():
    N = s(T["fine"]) + 1
    t, sc, xs, yp, scala, rel = piano(N)
    base = respiro_lungo(N)
    loc, m, r = locomozione(rel)
    c = fermo_e_passo(base, loc, m)
    sotto = {k: v.copy() for k, v in c.items()}              # solo respiro e passo: serve al percorso corto
    f = np.arange(N, dtype=float)
    occhi = np.ones(N)
    occhi = np.minimum(occhi, sovrapponi(c, anima.saluto(), s(T["ciao"]), 14, 18))
    es = anima.esulta()
    es.c["figura", "y"] = es.c["figura", "y"] * 1.5          # piu' alto della ottava, ma la testa resta sotto le scelte
    occhi = np.minimum(occhi, sovrapponi(c, es, s(T["esulta"]), 10, 16))
    occhi = np.minimum(occhi, sovrapponi(c, es, s(T["gioia"]), 10, 16))                    # 7: si parte!
    # saluto: il braccio resta all'orizzontale (oltre si taglia), la vita la danno il corpo e la mano che fa ciao
    ciao = s(T["ciao"])
    onda = np.sin(2 * np.pi * (f - ciao - 30) / 16.0) * curva(f, [(ciao + 26, 0), (ciao + 36, 1, "io"), (ciao + 92, 1),
                                                                  (ciao + 104, 0, "io")])
    sporge = curva(f, [(ciao - 6, 0), (ciao + 10, -2.5, "io"), (ciao + 30, 6.5, "out3"), (ciao + 96, 6.5),
                       (ciao + 132, 0, "io5")]) + 1.6 * onda
    c["busto", "x"] = c.get(("busto", "x"), np.zeros(N)) + 2.4 * onda * (np.abs(onda) > -1)
    sporge += curva(f, [(s(11.25), 0), (s(11.4), -1.2, "io"), (s(11.65), 4.0, "out3"), (s(12.0), 4.0), (s(12.4), 0, "io5")])
    sporge += curva(f, [(s(6.4), 0), (s(6.65), -2.2, "io"), (s(8.1), -2.2), (s(8.5), 0, "io")])      # guarda su, il campo
    # 4: curiosa: si sporge in avanti verso la scheda, testa piegata
    sporge += curva(f, [(s(22.7), 0), (s(23.0), -1.5, "io"), (s(23.35), 3.5, "out3"), (s(24.2), 3.5), (s(24.6), 0, "io5")])
    # 6: si gira a guardare la finestra che si accende, poi torna
    sporge += curva(f, [(s(33.0), 0), (s(33.3), -3.0, "io"), (s(34.4), -3.0), (s(34.8), 0, "io")])
    c["figura", "rot"] = c.get(("figura", "rot"), np.zeros(N)) + segue(sporge, 2.2, 0.55)
    inclina = curva(f, [(s(22.8), 0), (s(23.2), 3.6, "io"), (s(24.3), 3.6), (s(24.7), 0, "io")])
    c["testa", "rot"] = np.clip(c["testa", "rot"] + segue(inclina, 2.6, 0.7), -2.1, 4.1)
    # saltello alla scelta (2)
    hop = gobba(f, s(11.52), 10) * 40.0
    c["figura", "y"] = c.get(("figura", "y"), np.zeros(N)) - hop
    sq = (gobba(f, s(11.35), 5) * 0.03 - gobba(f, s(11.68), 5) * 0.025)
    c["figura", "sy"] = c.get(("figura", "sy"), np.ones(N)) - sq
    c["figura", "sx"] = c.get(("figura", "sx"), np.ones(N)) + sq * 0.6
    # --- occhi: battiti veloci (aperto, chiuso, aperto: niente posa a meta'), chiusi felici nei momenti di gioia
    for b in (1.5, 5.9, 10.0, 14.1, 18.8, 19.9, 23.9, 26.0, 29.0, 31.8, 34.6, 36.3):
        occhi = np.minimum(occhi, battito(f, s(b), 3, 2, 5))
    felice = np.zeros(N)
    for a, b in ((9.18, 9.75), (11.42, 11.9), (33.6, 34.3), (T["gioia"] + 0.38, T["gioia"] + 0.95)):
        k = (f >= s(a)) & (f < s(b))
        felice[k] = 1
        occhi[k] = 0.0
    c["occhi", "ap"] = occhi
    c["occhi", "felice"] = felice
    # --- sguardo (px immagine)
    gx = curva(f, [(0, 6), (s(3.2), 6), (s(3.5), 0, "io"), (s(6.4), 0), (s(6.6), -5, "io"), (s(6.8), -3, "io"),
                   (s(7.7), 7, "io"), (s(8.2), 7), (s(8.5), 0, "io"), (s(10.8), 0), (s(11.0), -6, "io"), (s(11.3), 0, "io"),
                   (s(13.0), 0), (s(13.3), 8, "io"), (s(17.0), 8), (s(18.0), 10, "io"), (s(19.2), 10), (s(19.6), 0, "io"),
                   (s(20.6), 0), (s(20.9), 6, "io"), (s(22.6), 6), (s(22.9), 2, "io"),
                   (s(26.1), 2), (s(26.4), 8, "io"), (s(27.6), 8), (s(27.9), -7, "io"), (s(29.2), -7), (s(29.5), 0, "io"),
                   (s(30.9), 0), (s(31.2), 3, "io"), (s(32.9), 3), (s(33.2), -9, "io"), (s(34.4), -9), (s(34.8), 0, "io"),
                   (s(35.3), 0), (s(35.6), 6, "io"), (s(36.7), 6), (s(37.0), 0, "io")])
    gy = curva(f, [(0, 0), (s(6.4), 0), (s(6.6), -8, "io"), (s(8.2), -8), (s(8.5), 0, "io"), (s(10.8), 0),
                   (s(11.0), -9, "io"), (s(11.3), 0, "io"), (s(17.2), 0), (s(17.6), -4, "io"), (s(19.2), -4), (s(19.6), 0, "io"),
                   (s(22.7), 0), (s(23.0), -10, "io"), (s(24.4), -10), (s(24.8), -3, "io"),
                   (s(25.3), -9, "io"), (s(29.6), -9), (s(29.9), 0, "io"),
                   (s(30.9), 0), (s(31.2), -10, "io"), (s(32.9), -10), (s(33.2), -2, "io"), (s(34.8), 0, "io")])
    for o in ("s", "d"):
        c["occhio_" + o, "x"] = gx
        c["occhio_" + o, "y"] = gy
    # --- bocca: 0 chiusa, 1 parla, 2 aperta, 3 felice
    bocca = np.zeros(N)

    def parla(t0, sillabe):
        tt = t0
        for forma, durata in sillabe:
            bocca[s(tt):s(tt + durata)] = forma
            tt += durata

    PARLA = [(1, .09), (2, .12), (1, .08), (0, .06), (2, .1), (1, .08), (0, .1), (1, .08), (2, .12), (0, .08), (1, .1),
             (2, .1), (1, .08)]
    parla(0.25, PARLA)
    parla(3.95, [(2, .14), (3, .3), (2, .1), (1, .1)])
    bocca[s(4.64):s(5.8)] = 3
    parla(7.7, [(3, .5)])
    parla(8.75, [(1, .08), (2, .12), (1, .08), (3, .2)])
    bocca[s(9.15):s(10.0)] = 3
    bocca[s(11.42):s(12.1)] = 3
    parla(12.85, PARLA[:9])
    bocca[s(13.5):s(17.1)] = np.where(bocca[s(13.5):s(17.1)] == 0, 2, bocca[s(13.5):s(17.1)])
    parla(17.3, [(1, .1), (2, .12), (1, .08), (0, .1), (2, .1), (1, .1)])
    parla(20.55, PARLA[:10])
    parla(23.0, [(2, .5)])                                  # «oh!» curiosa
    parla(25.0, PARLA)
    parla(28.3, [(1, .1), (0, .1), (1, .12)])
    parla(30.15, PARLA)
    parla(31.2, [(2, .3), (3, .5)])                         # la notifica: «eccola!»
    bocca[s(33.5):s(34.5)] = 3
    parla(35.35, PARLA[:11])
    bocca[s(T["gioia"] + 0.35):s(T["gioia"] + 1.6)] = 3
    c["bocca", "forma"] = bocca
    # --- mondo: tastiera, sera, finestra
    kb = np.clip(curva(t, [(T["tocca_campo"], 0), (T["tocca_campo"] + 0.38, 1, "out3"), (T["invio"] + 0.1, 1),
                           (T["invio"] + 0.48, 0, "io")]), 0, 1)
    sera = curva(t, [(T["sera"][0], 0), (T["sera"][1], 1, "io")])
    luce = curva(t, [(T["finestra"], 0), (T["finestra"] + 0.12, 1, "out"), (T["finestra"] + 0.22, 0.8, "io"),
                     (T["finestra"] + 0.4, 1, "io")])
    return dict(N=N, t=t, scroll=sc, xs=xs, yp=yp, scala=scala, canali=c, kb=kb, sera=sera, luce_finestra=luce,
                interfaccia=interfaccia(N), sotto=sotto)


# ---------------------------------------------------------------- interfaccia


def pop(f, t0, d=0.28):
    """Comparsa a fumetto: subito opaca (in 3 fotogrammi: niente trasparenze sulle scritte), da 0,9 a 1 con rimbalzo."""
    u = np.clip((f - s(t0)) / s(d), 0, 1)
    op = np.clip((f - s(t0) + 1) / 3.0, 0, 1)
    return op, 0.9 + 0.1 * ease(u, "back")


def sparisce(f, t0, d=0.1):
    u = np.clip((f - s(t0)) / max(1, s(d)), 0, 1)
    return 1 - ease(u, "io"), 1 - 0.04 * ease(u, "in")


def premi(f, t0):
    return 1 - 0.07 * gobba(f, s(t0 + 0.07), 6) * (f > s(t0) - 2)


def presente(f, t0, t1, d=0.28):
    """Opacita' e scala di un pezzo che c'e' da t0 a t1 (None = fino alla fine)."""
    op, sc = pop(f, t0, d)
    if t1 is not None:
        o2, s2 = sparisce(f, t1)
        op, sc = np.minimum(op, o2), sc * np.where(f >= s(t1), s2, 1)
    return op, sc


def interfaccia(N):
    """Per ogni strato d'interfaccia: opacita', scala, spostamento in y (punti) e, per i pezzi a scelta, l'indice."""
    f = np.arange(N, dtype=float)
    U = {}

    def metti(nome, op, sc=None, dy=None):
        U[nome] = dict(op=np.asarray(op, float), sc=np.ones(N) if sc is None else np.asarray(sc, float),
                       dy=np.zeros(N) if dy is None else np.asarray(dy, float))

    sch = [T["s2"], T["s3"], T["s4"], T["s5"], T["s6"], T["s7"], None]
    ini = [0.05] + [x + 0.05 for x in sch[:-1]]
    # passi in alto e bolle: una per schermata
    for i in range(7):
        t0, t1 = ini[i], sch[i]
        a = np.clip((f - s(t0 - 0.05)) / 15.0, 0, 1) if i else np.ones(N)
        b = 1 - np.clip((f - s(t1)) / 15.0, 0, 1) if t1 else np.ones(N)
        metti("passi%d" % (i + 1), np.minimum(a, b))
        op, sc = presente(f, t0, t1)
        metti("bolla%d" % (i + 1), op, sc)
    metti("cornice", np.ones(N))
    # 1: campo, lettere, tastiera, tasto tondo
    op, sc = presente(f, 0.3, T["s2"])
    let = sum((f >= s(x)).astype(int) for x in T["lettere"])
    fuoco = f >= s(T["tocca_campo"])
    blink = ((f / FPS) % 1.0) < 0.55
    ultimo = np.array([max([s(x) for x in (T["tocca_campo"],) + T["lettere"] if s(x) <= k] or [0]) for k in f])
    cur = fuoco & (((f - ultimo) < 36) | blink) & (f < s(T["invio"]))
    campo = let * 2 + cur.astype(int)                       # indice: campo_<lettere>[_cur]
    metti("campo", op, sc * (1 - 0.03 * gobba(f, s(T["tocca_campo"] + 0.06), 7)))
    U["campo"]["indice"] = campo
    o2, s2 = pop(f, T["lettere"][-1] + 0.05, 0.3)
    metti("vai", np.minimum(op, o2), s2 * premi(f, T["invio"]) * sc)
    kb = np.clip(curva(f / FPS, [(T["tocca_campo"], 0), (T["tocca_campo"] + 0.38, 1, "out3"), (T["invio"] + 0.1, 1),
                                 (T["invio"] + 0.48, 0, "io")]), 0, 1)
    metti("tastiera", (kb > 0.001).astype(float), None, (1 - ease(kb, "io")) * (KB_H + 4))
    # 2: scelte e pallino (le scelte stanno davanti a Slo)
    op, sc = presente(f, T["s2"] + 0.15, T["s3"], 0.3)
    metti("scelte", op, sc)
    u = np.clip((f - s(T["scelta"])) / s(0.22), 0, 1)
    metti("pallino", op * np.clip(u * 3, 0, 1), (0.3 + 0.7 * ease(u, "back")) * sc)
    # bottoni in basso
    for nome, t0, t1, tp in (("btn_avanti", T["s2"] + 0.2, T["s3"], T["avanti"]), ("btn_capito", T["s3"] + 0.05, T["s4"], T["capito"]),
                             ("btn_vabene", T["s4"] + 0.05, T["s5"], T["vabene"]), ("btn_7000", T["s5"] + 0.05, T["s6"], T["btn5"]),
                             ("btn_avvisami", T["s6"] + 0.05, T["s7"], T["avvisami"]),
                             ("btn_andiamo", T["s7"] + 0.05, None, None)):
        op, sc = presente(f, t0, t1, 0.3)
        metti(nome, op, sc * premi(f, tp) if tp else sc)
    op, sc = presente(f, T["s6"] + 0.1, T["s7"], 0.3)
    metti("no_grazie", op, sc)
    # 3: note che si scrivono, frecce che si disegnano (rivela: 0..1 da sinistra / dall'alto)
    for n, t0, d in (("nota1", T["note"][0], 0.55), ("freccia1", T["note"][0] + 0.45, 0.35),
                     ("nota2", T["note"][1], 0.6), ("freccia2", T["note"][1] + 0.5, 0.3)):
        op = np.where(f >= s(t0), 1.0, 0.0) * (1 - np.clip((f - s(T["s4"])) / 6.0, 0, 1))
        metti(n, op)
        U[n]["rivela"] = ease(np.clip((f - s(t0)) / s(d), 0, 1), "io")
    # 4: scheda della salute, nota
    op, sc = presente(f, T["s4"] + 0.2, T["s5"], 0.3)
    metti("card4", op, sc)
    op = np.where(f >= s(T["nota4"]), 1.0, 0.0) * (1 - np.clip((f - s(T["s5"])) / 6.0, 0, 1))
    metti("nota4", op)
    U["nota4"]["rivela"] = ease(np.clip((f - s(T["nota4"])) / s(0.6), 0, 1), "io")
    # 5: stepper (meno, numero, piu); la variante senza dati la sceglie la macchina a stati
    op, sc = presente(f, T["s5"] + 0.15, T["s6"], 0.3)
    metti("card5", op, sc)
    metti("meno", op, sc * premi(f, T["meno"]))
    metti("piu", op, sc * premi(f, T["piu"]))
    numero = ((f >= s(T["piu"] + 0.05)) & (f < s(T["meno"] + 0.05))).astype(int)    # 0 = 7.000, 1 = 7.500
    rimb = 1 + 0.08 * gobba(f, s(T["piu"] + 0.1), 6) + 0.06 * gobba(f, s(T["meno"] + 0.1), 6)
    metti("numero", op, sc * rimb)
    U["numero"]["indice"] = numero
    U["btn_7000"]["indice"] = numero                        # il bottone dice sempre il numero scelto
    metti("chip_si", op * (1 - numero), sc)
    # 6: ora e notifica che scende dall'alto
    op, sc = presente(f, T["s6"] + 0.15, T["s7"], 0.3)
    metti("card6", op, sc)
    u = np.clip((f - s(T["notifica"])) / s(0.45), 0, 1)
    o2, _ = sparisce(f, T["s7"])
    metti("notifica", np.clip(u * 4, 0, 1) * o2, None, -120 * (1 - ease(u, "back")))
    return U


# ---------------------------------------------------------------- percorso corto: chi usa gia' NEAT (terzo giro)
#
# 0 (l'annuncio e la sorpresa), 1b (solo il nome), poi la 2 e la 3 di sempre, e 7b (si parte dalla tappa, di giorno).
# La 1b finisce nello stesso fotogramma della 1, la 7b comincia dove finisce la 3.

Z = dict(
    annuncio=0.35, cadono=(0.55, 0.73, 0.91, 1.09),         # le tessere N E A T arrivano dall'alto, una per una
    onda=2.35,                                              # «cambia faccia»: saltellano in fila
    nome=4.1,                                               # «La nuova faccia si chiama Slo.»
    trema=5.25, sbircia=5.85, giu=7.35, ridacchia=7.6,      # qualcosa si muove li' dietro... sbircia, si nasconde
    zitto=8.0, salto=8.35, atterra=9.13,                    # e salta fuori
    via=9.3, bolla=9.5, ciao=9.7, bottone=10.7, fine=12.6,
)
UB0 = 5.05                                                  # la 1b usa i tempi della 1 da qui in poi
S_DIETRO = 0.74                                             # scala di Slo dietro le tessere
X_TESSERE = (66.0, 152.5, 239.0, 325.5)
Y_TESSERE = 632.0
TESSERE = "NEAT"


def _fetta(R, a, b):
    """Fotogrammi a..b (compresi) di una regia, come regia a se'."""
    sl = slice(a, b + 1)
    U = {}
    for n, d in R["interfaccia"].items():
        U[n] = {k: np.asarray(v)[sl] for k, v in d.items()}
    return dict(N=b + 1 - a, scroll=R["scroll"][sl], xs=R["xs"][sl], yp=R["yp"][sl], scala=R["scala"][sl],
                canali={k: np.asarray(v)[sl].copy() for k, v in R["canali"].items()}, kb=R["kb"][sl], sera=R["sera"][sl],
                luce_finestra=R["luce_finestra"][sl], interfaccia=U)


def _spenta(R, n):
    for d in R["interfaccia"].values():
        d["op"] = np.zeros(n)


def _ui(U, nome, f, t0, t1, tocco=None, d=0.28):
    op, sc = presente(f, t0, t1, d)
    if tocco is not None:
        sc = sc * premi(f, tocco)
    U[nome] = dict(op=op, sc=sc, dy=np.zeros(len(f)))


def _respiro_da(f0, N):
    """Il respiro come se la scena girasse dal fotogramma f0 (anche negativo), per non cambiare fase alle giunture."""
    D = anima.respiro().D
    b = respiro_lungo(D)
    i = (f0 + np.arange(N)) % D
    c = fermo_e_passo({k: v[i] for k, v in b.items()}, {}, np.zeros(N))
    for k in (("figura", "y"), ("figura", "rot"), ("busto", "x"), ("testa", "rot"), ("figura", "sx"), ("figura", "sy")):
        c.setdefault(k, np.full(N, 0.0 if k == ("figura", "rot") else anima.base(k)))
    return c


def _parla(bocca, t0, sillabe):
    for forma, durata in sillabe:
        bocca[s(t0):s(t0 + durata)] = forma
        t0 += durata


CIARLA = [(1, .09), (2, .12), (1, .08), (0, .06), (2, .1), (1, .08), (0, .1), (1, .08), (2, .12), (0, .08), (1, .1),
          (2, .1), (1, .08)]


def tessere(N):
    """Le quattro tessere: y (punti, su = negativo), rotazione, schiacciata, x; e quando stanno davanti a Slo."""
    f = np.arange(N, dtype=float)
    out = []
    for i in range(4):
        t0 = Z["cadono"][i]
        a, b = s(t0), s(t0 + 0.42)
        y = np.where(f < a, -720.0, 0.0)
        cade = (f >= a) & (f < b)
        y[cade] = -720.0 * (1 - ((f[cade] - a) / (b - a)) ** 2)
        # rimbalzo, poi le saltelli in fila, il tremito, la risatina, il colpo quando Slo atterra
        y -= 26.0 * parabola(f, b, 17) + 7.0 * parabola(f, b + 17, 9)
        o = s(Z["onda"] + 0.11 * i)
        y -= 30.0 * parabola(f, o, 22) + 9.0 * parabola(f, o + 22, 11)
        col = s(Z["atterra"])
        v0 = s(Z["via"] + 0.10 * (3 - i))                   # se ne vanno a saltelli verso destra, la T per prima
        passi = np.clip((f - v0) / 17.0, 0, 9)
        x = 62.0 * np.where(passi < 9, np.floor(passi) + ease(passi % 1.0, "sin") * 1.0, 9)
        x = x + 9.0 * passi ** 1.6
        fuori = (f >= v0) & (passi < 9)
        y -= np.where(fuori, 34.0 * 4 * (passi % 1) * (1 - passi % 1), 0)
        y -= 11.0 * parabola(f, col, 10)
        sq = 0.10 * gobba(f, b + 2, 5) + 0.05 * gobba(f, b + 18, 4) + 0.05 * gobba(f, o - 5, 6) + 0.07 * gobba(f, o + 23, 5)
        sq += 0.06 * gobba(f, col + 11, 5)
        sq += np.where(fuori & (passi > 0.0), 0.07 * (1 - np.minimum(passi % 1, 1 - passi % 1) / 0.18).clip(0, 1), 0)
        rot = 2.2 * np.sin(2 * np.pi * (f - b) / 15.0 + i) * np.exp(-np.clip(f - b, 0, None) / 13.0) * (f >= b)
        rot += 4.0 * (1 if i % 2 else -1) * parabola(f, o, 22)
        peso = (0.25, 0.6, 1.0, 0.6)[i]                    # trema soprattutto chi ha Slo dietro
        rot += peso * 1.7 * np.sin(2 * np.pi * f / 7.0 + i * 2) * curva(f, [(s(Z["trema"]), 0), (s(Z["trema"]) + 8, 1),
                                                                    (s(Z["sbircia"]) - 4, 1), (s(Z["sbircia"]) + 6, 0)])
        rot += peso * 1.5 * np.sin(2 * np.pi * f / 8.0 + i) * curva(f, [(s(Z["ridacchia"]), 0), (s(Z["ridacchia"]) + 5, 1),
                                                                 (s(Z["zitto"]), 1), (s(Z["zitto"]) + 6, 0)])
        # Slo si fa largo: quando sbircia la A si piega appena
        scosta = curva(f, [(s(Z["sbircia"]) - 2, 0), (s(Z["sbircia"]) + 12, 1, "back"), (s(Z["giu"]) + 4, 1), (s(Z["giu"]) + 16, 0)])
        rot += (0, 0, 2.4, 0)[i] * scosta
        rot += np.where(fuori, 6.0 * np.sin(np.pi * (passi % 1)), 0)
        out.append(dict(x=X_TESSERE[i] + x, y=Y_TESSERE + y, rot=rot, sx=1 + 0.6 * sq, sy=1 - sq,
                        op=((f >= a - 1) & (passi < 9)).astype(float), alta=-y))
    return out


def parabola(f, f0, d):
    u = np.clip((np.asarray(f, float) - f0) / float(d), 0, 1)
    return 4 * u * (1 - u)


def zero(R):
    """Schermata 0: annuncio, sorpresa, saluto. Finisce ferma nella posa della 1 da ferma."""
    N = s(Z["fine"]) + 1
    f = np.arange(N, dtype=float)
    f0 = s(UB0) - (N - 1)                                   # l'ultimo fotogramma e' il primo della 1b
    c = _respiro_da(f0, N)
    occhi = np.ones(N)
    occhi = np.minimum(occhi, sovrapponi(c, anima.saluto(), s(Z["ciao"]), 14, 18))
    a, b = s(Z["salto"]), s(Z["atterra"])
    u = np.clip((f - a) / (b - a), 0, 1)
    xs = X_TESSERE[2] + (158.0 - X_TESSERE[2]) * u          # nascosta dietro la A
    scala = S_DIETRO + (1 - S_DIETRO) * ease(u, "io")
    # sbircia: sale di slancio fino agli occhi sopra le tessere, poi giu' di colpo
    alto = curva(f, [(s(Z["sbircia"]), 0), (s(Z["sbircia"]) + 20, 82, "back"), (s(Z["giu"]), 82), (s(Z["giu"]) + 12, 0, "in")])
    salto = 232.0 * parabola(f, a, b - a)
    c["figura", "y"] = c["figura", "y"] - (alto + salto) / (PT * scala)
    aria = (f >= a) & (f < b)
    # si carica, si allunga in aria, si schiaccia quando tocca terra
    sq = 0.045 * gobba(f, a - 2, 7) * (f < a + 4) - 0.028 * gobba(f, a + 10, 12) + 0.05 * gobba(f, b + 3, 6) - 0.018 * gobba(f, b + 14, 8)
    c["figura", "sy"] = c["figura", "sy"] - sq
    c["figura", "sx"] = c["figura", "sx"] + 0.6 * sq
    piega = curva(f, [(a - 4, 0), (a + 8, 1, "out"), (b - 8, 1), (b, 0, "in")])     # in aria tira su le zampe, braccia larghe
    c["gamba_v", "y"] = c["gamba_v", "y"] - 26.0 * piega
    c["gamba_l", "y"] = c["gamba_l", "y"] - 22.0 * piega
    larghe = curva(f, [(a - 2, 0), (a + 12, 1, "out3"), (b - 2, 1), (b + 14, 0, "io")])
    c["braccio_v", "rot"] = c["braccio_v", "rot"] + 48.0 * larghe
    c["braccio_l", "rot"] = c["braccio_l", "rot"] - 44.0 * larghe * (f < s(Z["ciao"]) + 14)
    c["busto", "y"] = np.clip(c["busto", "y"] + 10.0 * gobba(f, b + 4, 7), -0.3, 12.5)
    # dondola la testa mentre sbircia, saluta con tutto il corpo
    guarda = curva(f, [(s(6.3), 0), (s(6.5), -1.0, "io"), (s(6.75), -1.0), (s(6.98), 1.0, "io"), (s(7.3), 1.0), (s(7.5), 0, "io")])
    ciao = s(Z["ciao"])
    onda = np.sin(2 * np.pi * (f - ciao - 30) / 16.0) * curva(f, [(ciao + 26, 0), (ciao + 36, 1, "io"), (ciao + 92, 1),
                                                                  (ciao + 104, 0, "io")])
    sporge = curva(f, [(ciao - 6, 0), (ciao + 10, -2.5, "io"), (ciao + 30, 6.5, "out3"), (ciao + 96, 6.5),
                       (ciao + 132, 0, "io5")]) + 1.6 * onda + 3.0 * guarda - 5.0 * np.sin(np.pi * u) * aria
    c["figura", "rot"] = c["figura", "rot"] + segue(sporge, 2.2, 0.55)
    c["busto", "x"] = c["busto", "x"] + 2.4 * onda
    c["testa", "rot"] = np.clip(c["testa", "rot"] + segue(1.4 + 2.6 * guarda, 2.6, 0.7) * (np.abs(guarda) > 0), -2.1, 4.1)
    c["ombra", "op"] = c.get(("ombra", "op"), np.ones(N)) * (1 - 0.45 * np.sin(np.pi * u))
    c["ombra", "sx"] = c.get(("ombra", "sx"), np.ones(N)) * (1 - 0.25 * np.sin(np.pi * u))
    for t in (6.55, 9.35, 12.2):
        occhi = np.minimum(occhi, battito(f, s(t), 3, 2, 5))
    felice = np.zeros(N)
    for x0, x1 in ((Z["salto"] + 0.22, Z["atterra"] - 0.06), (10.5, 11.0)):
        k = (f >= s(x0)) & (f < s(x1))
        felice[k], occhi[k] = 1, 0.0
    c["occhi", "ap"], c["occhi", "felice"] = occhi, felice
    gx = 9.0 * guarda
    gy = curva(f, [(s(8.0), 0), (s(8.2), -8, "io"), (s(8.7), -8), (s(9.2), 0, "io")])
    for o in ("s", "d"):
        c["occhio_" + o, "x"], c["occhio_" + o, "y"] = gx, gy
    bocca = np.zeros(N)
    bocca[s(6.95):s(7.4)] = 3
    bocca[s(Z["salto"]):s(Z["atterra"] + 0.25)] = 3
    _parla(bocca, Z["ciao"], [(2, .14), (3, .3), (2, .1), (1, .1)])
    bocca[s(Z["ciao"] + 0.64):s(Z["ciao"] + 1.4)] = 3
    _parla(bocca, Z["ciao"] + 1.4, CIARLA)
    c["bocca", "forma"] = bocca
    t = tessere(N)
    U = {n: dict(op=np.zeros(N), sc=np.ones(N), dy=np.zeros(N)) for n in R["interfaccia"]}
    U["cornice"]["op"] = np.ones(N)
    U["passi0"] = dict(op=np.ones(N), sc=np.ones(N), dy=np.zeros(N))
    U["salta"] = dict(op=np.ones(N), sc=np.ones(N), dy=np.zeros(N))
    _ui(U, "annuncio1", f, Z["annuncio"], Z["nome"] - 0.12)
    _ui(U, "annuncio2", f, Z["nome"], Z["salto"] - 0.1)
    _ui(U, "bolla0", f, Z["bolla"], None)
    _ui(U, "btn_conosci", f, Z["bottone"], None, None, 0.3)
    return dict(N=N, scroll=np.zeros(N), xs=xs, yp=np.full(N, Y_PIEDI), scala=scala, canali=c, kb=np.zeros(N), sera=np.zeros(N),
                luce_finestra=np.zeros(N), interfaccia=U, tessere=t, visibile=((f >= s(Z["sbircia"])) & (f < s(Z["giu"]) + 12) | (f >= a - 2)).astype(float),
                davanti=(f >= (a + b) // 2).astype(int))


def nome_corto(R):
    """1b: Slo si e' gia' presentata, chiede solo il nome; dal tocco sul campo in poi e' la 1."""
    a, b = s(UB0), s(T["s2"])
    r = _fetta(R, a, b)
    N = r["N"]
    f = np.arange(N, dtype=float)
    k = s(T["ciao"]) + anima.saluto().D + 1 - a             # fin qui la 1 sta ancora salutando: qui e' ferma
    for q, v in _respiro_da(a, N).items():
        r["canali"].setdefault(q, np.full(N, 0.0 if q == ("figura", "rot") else anima.base(q)))
        r["canali"][q][:k] = v[:k]
    for o in ("s", "d"):
        for p in ("x", "y"):
            r["canali"]["occhio_" + o, p][:k] = 0.0
    r["canali"]["occhi", "ap"] = np.minimum(np.where(f < k, 1.0, r["canali"]["occhi", "ap"]), battito(f, s(0.95), 3, 2, 5))
    r["canali"]["occhi", "felice"][:k] = 0
    bocca = r["canali"]["bocca", "forma"]
    bocca[:k] = 0
    _parla(bocca, 0.1, CIARLA[:8])
    U = r["interfaccia"]
    U["bolla1"]["op"] = np.zeros(N)
    fine = T["s2"] - UB0
    _ui(U, "bolla1b", f, 0.05, fine)
    op, sc = presente(f, 0.25, fine)
    U["campo"]["op"], U["campo"]["sc"] = op, U["campo"]["sc"] * np.where(f < s(0.8), sc, 1)
    return r


def parte_corto(R):
    """7b: dalla tappa della 3, senza la sera e senza avvicinarsi: Slo fa due passi, esulta e aspetta."""
    a, b = s(T["s7"]), R["N"] - 1
    r = _fetta(R, a, b)
    N = r["N"]
    t = np.arange(N) / FPS
    fine3 = s(T["s4"])
    k7 = curva(t, [(T["torna"][0] - T["s7"], 0), (T["torna"][1] - T["s7"], 1, "io")])
    xs = R["xs"][fine3] + (X_CASA - R["xs"][fine3]) * k7
    r["scroll"], r["xs"] = np.full(N, R["scroll"][fine3]), xs
    r["yp"], r["scala"] = np.full(N, Y_PIEDI), np.ones(N)
    loc, m, _ = locomozione(np.abs(np.gradient(xs)) / PT)
    nuovo = fermo_e_passo(_respiro_da(fine3, N), loc, m)
    for k in set(nuovo) | set(R["sotto"]):
        z = 0.0 if k == ("figura", "rot") else anima.base(k)
        v = r["canali"].get(k, np.full(N, z))
        r["canali"][k] = v - R["sotto"].get(k, np.full(R["N"], z))[a:b + 1] + nuovo.get(k, np.full(N, z))
    r["sera"], r["luce_finestra"] = np.zeros(N), np.zeros(N)
    # se ne va quello che c'era nella 3, non nella 6
    U, prima = r["interfaccia"], _fetta(R, fine3, fine3 + N - 1)["interfaccia"]
    for n in ("passi6", "bolla6", "card6", "notifica", "btn_avvisami", "no_grazie"):
        U[n]["op"] = np.zeros(N)
    for n in ("passi3", "bolla3", "btn_capito", "nota1", "freccia1", "nota2", "freccia2"):
        U[n] = prima[n]
    return r


VIA = dict(carica=0.22, accelera=0.5, v=330.0, fino=505.0)   # secondi, secondi, punti al secondo, x a cui e' del tutto fuori


def via(R):
    """La corsa: parte con «avanti» dalla 7 (o dalla 7b), da ferma in X_CASA, ed esce tutta a destra. Muove solo Slo e
    l'interfaccia: strada e luce restano come le ha lasciate la 7."""
    c0, ac, v = VIA["carica"], VIA["accelera"], VIA["v"]
    N = s(c0 + ac + (VIA["fino"] - X_CASA - v * ac / 2) / v) + 1
    f = np.arange(N, dtype=float)
    t = f / FPS
    u = np.clip(t - c0, 0, None)
    xs = X_CASA + np.where(u < ac, v * u ** 2 / (2 * ac), v * (u - ac / 2))
    loc, m, _ = locomozione(np.gradient(xs) / PT, 780.0)
    c = fermo_e_passo(_respiro_da(0, N), loc, m)
    giu = curva(f, [(0, 0), (s(c0 * 0.7), 1, "io"), (s(c0 + 0.12), 0, "out")])       # si carica: giu' e indietro
    c["busto", "y"] = np.clip(c["busto", "y"] + 9.0 * giu, -0.3, 12.5)
    c["figura", "rot"] = c["figura", "rot"] - 3.5 * giu
    for o in ("s", "d"):
        c["occhio_" + o, "x"], c["occhio_" + o, "y"] = curva(f, [(0, 0), (8, 9, "io")]), np.zeros(N)
    c["occhi", "ap"], c["occhi", "felice"] = np.ones(N), np.zeros(N)
    c["bocca", "forma"] = np.full(N, 3.0)
    sp = 1 - np.clip((f - 5) / 10.0, 0, 1)
    uno = np.ones(N)
    U = {n: dict(op=np.zeros(N), sc=uno, dy=0 * uno) for n in R["interfaccia"]}
    U["cornice"]["op"] = uno
    for n in ("passi7", "bolla7", "btn_andiamo"):
        U[n]["op"] = sp
    U["btn_andiamo"]["sc"] = premi(f, 0.0)
    return dict(N=N, xs=xs, yp=np.full(N, Y_PIEDI), scala=uno, canali=c, kb=0 * uno, interfaccia=U, solo_slo=True)


# ---------------------------------------------------------------- reazioni (ingressi della macchina a stati)


def reazioni():
    """Animazioni sul nodo che avvolge Slo: y in punti, rotazione, scala. Partono e finiscono a riposo."""
    out = {}
    D = s(0.75)
    f = np.arange(D + 1, dtype=float)
    h = 30.0
    su = gobba(f, s(0.30), s(0.2)) * h
    sq = gobba(f, s(0.06), 5) * 0.045 - gobba(f, s(0.30), 10) * 0.02 + gobba(f, s(0.52), 5) * 0.04
    out["esulta"] = dict(D=D, y=-su, rot=0 * f, sx=1 + sq * 0.7, sy=1 - sq)
    D = s(0.6)
    f = np.arange(D + 1, dtype=float)
    giu = gobba(f, s(0.14), 8) - 0.6 * gobba(f, s(0.36), 8)
    out["annuisce"] = dict(D=D, y=4.0 * giu, rot=-2.0 * giu, sx=1 + 0.012 * giu, sy=1 - 0.02 * giu)
    return out


if __name__ == "__main__":
    R = regia()
    for k in sorted(R["canali"]):
        v = R["canali"][k]
        print(k, round(float(v.min()), 2), round(float(v.max()), 2))
