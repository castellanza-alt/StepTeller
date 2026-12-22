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
    # 7: si parte
    s7=35.3, andiamo=37.0, parte=(37.25, 40.6),
    fine=41.0,
)
TAGLI = [0.0, T["s2"], T["s3"], T["s4"], T["s5"], T["s6"], T["s7"], T["fine"]]
REAZIONI = [(T["piu"] + 0.05, "esulta"), (T["meno"] + 0.05, "annuisce")]
D_SCORRE = 320.0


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
    a7, b7 = T["parte"]
    k7 = curva(t, [(a7, 0), (b7, 1, "in")])                  # parte piano e accelera
    xs += 300.0 * k7
    rientra = curva(t, [(a7, 0), (a7 + 1.2, 1, "io")])      # torna sulla strada mentre va
    yp -= 24.0 * rientra
    scala -= 0.14 * rientra
    sc7 = 70.0 * curva(t, [(a7 + 0.8, 0), (b7, 1, "io")])  # la strada la segue un poco
    sc = sc + sc7
    xs -= sc7
    # strada fatta dai piedi rispetto al terreno (punti -> px dell'immagine): avanti + terreno che arretra; quando
    # viene verso di noi conta anche lo spostamento in giu' (sulla strada in prospettiva vale circa il doppio)
    dx = np.gradient(xs) + np.gradient(sc)
    dy = np.gradient(yp) * 2.0
    rel = np.hypot(dx, dy) / (PT * scala)
    return t, sc, xs, yp, scala, rel


def locomozione(rel):
    """Passo (camminata.py) che diventa corsa a saltelli quando si va forte."""
    N = len(rel)
    v = np.clip(rel, 0, None)
    G_CORSA = 300.0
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


def finestra(f, t0, d):
    return np.clip((f - s(t0)) / max(1, s(d)), 0, 1)


def regia():
    N = s(T["fine"]) + 1
    t, sc, xs, yp, scala, rel = piano(N)
    base = respiro_lungo(N)
    loc, m, r = locomozione(rel)
    c = {}
    for k in set(base) | set(loc):
        b = 0.0 if k == ("figura", "rot") else anima.base(k)
        vb = base.get(k, np.full(N, b))
        vl = loc.get(k, np.full(N, b))
        c[k] = vb + m * (vl - vb)
    f = np.arange(N, dtype=float)
    occhi = np.ones(N)
    occhi = np.minimum(occhi, sovrapponi(c, anima.saluto(), s(T["ciao"]), 14, 18))
    es = anima.esulta()
    es.c["figura", "y"] = es.c["figura", "y"] * 1.5          # piu' alto della ottava, ma la testa resta sotto le scelte
    occhi = np.minimum(occhi, sovrapponi(c, es, s(T["esulta"]), 10, 16))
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
    # 7: carica la partenza (giu' e indietro) e parte
    sporge += curva(f, [(s(36.7), 0), (s(37.0), -3.5, "io"), (s(37.3), 3.0, "out3"), (s(38.0), 0, "io")])
    c["figura", "rot"] = c.get(("figura", "rot"), np.zeros(N)) + segue(sporge, 2.2, 0.55)
    inclina = curva(f, [(s(22.8), 0), (s(23.2), 3.6, "io"), (s(24.3), 3.6), (s(24.7), 0, "io")])
    c["testa", "rot"] = np.clip(c["testa", "rot"] + segue(inclina, 2.6, 0.7), -2.1, 4.1)
    # saltelli: alla scelta (2), all'invito a partire (7)
    hop = gobba(f, s(11.52), 10) * 40.0 + gobba(f, s(36.05), 11) * 46.0 + gobba(f, s(36.45), 10) * 34.0
    c["figura", "y"] = c.get(("figura", "y"), np.zeros(N)) - hop
    sq = (gobba(f, s(11.35), 5) * 0.03 - gobba(f, s(11.68), 5) * 0.025 + gobba(f, s(35.88), 5) * 0.03
          - gobba(f, s(36.25), 4) * 0.02 - gobba(f, s(36.63), 5) * 0.025)
    c["figura", "sy"] = c.get(("figura", "sy"), np.ones(N)) - sq
    c["figura", "sx"] = c.get(("figura", "sx"), np.ones(N)) + sq * 0.6
    # carica la partenza: si abbassa
    c["busto", "y"] = np.clip(c["busto", "y"] + 9.0 * curva(f, [(s(36.75), 0), (s(37.05), 1, "io"), (s(37.25), 0, "out")]),
                              -0.3, 12.5)
    # --- occhi: battiti veloci (aperto, chiuso, aperto: niente posa a meta'), chiusi felici nei momenti di gioia
    for b in (1.5, 5.9, 10.0, 14.1, 18.8, 19.9, 23.9, 26.0, 29.0, 31.8, 34.6, 39.3):
        occhi = np.minimum(occhi, battito(f, s(b), 3, 2, 5))
    felice = np.zeros(N)
    for a, b in ((9.18, 9.75), (11.42, 11.9), (33.6, 34.3), (35.85, 36.8)):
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
                   (s(36.9), 0), (s(37.2), 9, "io"), (s(41.0), 9)])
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
    bocca[s(35.85):s(36.9)] = 3
    bocca[s(37.3):s(40.6)] = np.where(bocca[s(37.3):s(40.6)] == 0, 3, bocca[s(37.3):s(40.6)])
    c["bocca", "forma"] = bocca
    # --- mondo: tastiera, sera, finestra
    kb = np.clip(curva(t, [(T["tocca_campo"], 0), (T["tocca_campo"] + 0.38, 1, "out3"), (T["invio"] + 0.1, 1),
                           (T["invio"] + 0.48, 0, "io")]), 0, 1)
    sera = curva(t, [(T["sera"][0], 0), (T["sera"][1], 1, "io")])
    luce = curva(t, [(T["finestra"], 0), (T["finestra"] + 0.12, 1, "out"), (T["finestra"] + 0.22, 0.8, "io"),
                     (T["finestra"] + 0.4, 1, "io")])
    return dict(N=N, t=t, scroll=sc, xs=xs, yp=yp, scala=scala, canali=c, kb=kb, sera=sera, luce_finestra=luce,
                interfaccia=interfaccia(N))


# ---------------------------------------------------------------- interfaccia


def pop(f, t0, d=0.28):
    """Comparsa a fumetto: subito opaca (in 3 fotogrammi: niente trasparenze sulle scritte), da 0,9 a 1 con rimbalzo."""
    u = np.clip((f - s(t0)) / s(d), 0, 1)
    op = np.clip((f - s(t0) + 1) / 3.0, 0, 1)
    return op, 0.9 + 0.1 * ease(u, "back")


def via(f, t0, d=0.1):
    u = np.clip((f - s(t0)) / max(1, s(d)), 0, 1)
    return 1 - ease(u, "io"), 1 - 0.04 * ease(u, "in")


def premi(f, t0):
    return 1 - 0.07 * gobba(f, s(t0 + 0.07), 6) * (f > s(t0) - 2)


def presente(f, t0, t1, d=0.28):
    """Opacita' e scala di un pezzo che c'e' da t0 a t1 (None = fino alla fine)."""
    op, sc = pop(f, t0, d)
    if t1 is not None:
        o2, s2 = via(f, t1)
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
                             ("btn_andiamo", T["s7"] + 0.05, None, T["andiamo"])):
        op, sc = presente(f, t0, t1, 0.3)
        metti(nome, op, sc * premi(f, tp))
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
    o2, _ = via(f, T["s7"])
    metti("notifica", np.clip(u * 4, 0, 1) * o2, None, -120 * (1 - ease(u, "back")))
    return U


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
