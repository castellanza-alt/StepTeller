"""Regia dell'entrata di Slo in primo piano (T-040, D2) e della nuova schermata 0, a 60 fotogrammi al secondo.

L'entrata vive in un file suo (rive_entrata.py -> slo-entrata.riv, sfondo trasparente) sopra la scena di sempre: le immagini
grandi si liberano quando finisce. Le due scene hanno lo stesso Slo nella stessa posa ferma da FERMA a FINE: li' si scambiano.

Si allontana in prospettiva: la distanza cresce a ogni passo, la grandezza e' 1/distanza e i piedi stanno sul piano di terra
(y = ORIZZONTE + 164 x grandezza), quindi salgono verso il loro posto da soli.
"""
import numpy as np
import regia_b as R
import anima
import camminata
from anima import ease, curva, segue, gobba, battito
from regia_b import s, FPS, PT

E = dict(spunta=0.40, sbircia=0.74, sale=1.08, su=1.42, batte=1.52, ride=1.78, serio=2.08, via=2.14, arriva=3.52, ferma=3.75, fine=4.0)
PASSI = 5
S_GRANDE = 0.60                                  # punti per pixel di William al culmine: il volto e' largo 427 punti su 393
GRANDE = S_GRANDE / PT                           # la stessa, con 1 = al suo posto
PRIMA = 0.88                                     # quanto e' grande quando sbircia, prima di sporgersi (parte di GRANDE)
ORIZZONTE, TERRA_Y = 462.0, 164.0
# ciglia (305..872) centrate nello schermo, la nuca esce a sinistra; occhi (y 395) a meta' altezza, 426
X_GRANDE, X_POSTO = 196.5 - (588 - 480) * S_GRANDE, 158.0
Y_GRANDE = 426 + (1280 - 395) * S_GRANDE
INIZIO_1 = s(3.55)                               # la 1 comincia qui: Slo e' gia' al suo posto, sta per salutare
FERMA, FINE = s(E["ferma"]), s(E["fine"])
RIPOSO = ("scala", "y", "x")


def riposo_1():
    """La posa ferma in cui le due scene si scambiano: il primo fotogramma della 1 (respiro e basta)."""
    return {k: float(v[0]) for k, v in R._respiro_da(INIZIO_1, 1).items()}


def entrata():
    N = FINE + 1
    f = np.arange(N, dtype=float)
    rip = riposo_1()
    c = {k: np.full(N, v) for k, v in rip.items()}
    v = lambda k: c.setdefault(k, np.full(N, rip.get(k, 0.0 if k == ("figura", "rot") else anima.base(k))))

    # --- quanto e' lontana: passi all'indietro, ognuno parte e si posa
    a, b = s(E["via"]), s(E["arriva"])
    q = np.clip((f - a) / (b - a), 0, 1) * PASSI
    k = np.minimum(np.floor(q), PASSI - 1)
    u = q - k
    passo = (k + 0.35 * u + 0.65 * ease(u, "sin")) / PASSI
    lon = 0.25 * (1 + (GRANDE - 1) * passo) + 0.75 * GRANDE ** passo
    r = GRANDE / lon
    r = r * (1 + 0.022 * curva(f, [(s(1.94), 0), (a + 2, 1, "io"), (a + 12, 0, "io")]))          # prima viene un filo avanti
    # --- spunta: prima gli occhi, poi si sporge verso chi legge, piu' in alto e piu' grande. Il volto sta sopra il punto dove lo
    # metterebbe il piano di terra: lo raggiunge arretrando, prima che si vedano i piedi
    sporta = curva(f, [(0, 0), (s(E["sale"]), 0), (s(E["su"]) + 2, 1, "io5")])
    r = r * (PRIMA + (1 - PRIMA) * sporta)
    s0 = S_GRANDE * PRIMA
    basso, meta = 852 + 1230 * s0 + 14, 845 + (1280 - 490) * s0                                # nascosta; occhi appena sopra il bordo
    giu = curva(f, [(s(E["spunta"]), basso), (s(E["sbircia"]) - 5, meta - 15, "out3"), (s(E["sbircia"]) + 6, meta, "io"), (s(E["sale"]) - 5, meta),
                    (s(E["sale"]) + 1, meta + 12, "io"),
                    (s(E["su"]) + 2, Y_GRANDE, "back")])
    su = Y_GRANDE - (ORIZZONTE + TERRA_Y * GRANDE)
    y = np.where(f < s(1.92), giu, ORIZZONTE + TERRA_Y * r + su * ease((r - 2.3) / (GRANDE - 2.3), "io"))
    x = X_POSTO + (X_GRANDE - X_POSTO) * (r - 1) / (GRANDE - 1)

    # --- il passo: gambe, busto, braccia di camminata.py, girate all'indietro
    m = curva(f, [(a - 2, 0), (a + 6, 1, "io"), (b - 4, 1), (b + 8, 0, "io")])
    fase = -(q / 2.0)
    pw = camminata.passo(fase)
    amp = {("gamba_v", "x"): .45, ("gamba_l", "x"): .45, ("gamba_v", "rot"): .6, ("gamba_l", "rot"): .6, ("figura", "rot"): -1.3}
    for kk, val in pw.items():
        if kk[0] == "ombra":
            continue
        z = 0.0 if kk == ("figura", "rot") else anima.base(kk)
        c[kk] = v(kk) + m * amp.get(kk, 1.0) * (np.broadcast_to(val, (N,)) - z)
    c["braccio_v", "rot"] = c["braccio_v", "rot"] + 1.9 * m                                      # mai oltre il fianco
    posa = sum(gobba(f, a + (i + 1) * (b - a) / PASSI + 2, 7) for i in range(PASSI))                # il peso a ogni appoggio
    lato = np.sin(np.pi * q) * m
    x = x + 2.6 * r * lato
    c["figura", "sy"] = v(("figura", "sy")) - 0.020 * posa
    c["figura", "sx"] = v(("figura", "sx")) + 0.013 * posa

    # --- il corpo nel primo piano: si allunga salendo, si schiaccia quando si ferma, si piega quando ride
    vel = -np.gradient(giu) / 44.0
    allunga = np.clip(segue(vel, 6.0, 0.55), -0.7, 1.0)
    c["figura", "sy"] = c["figura", "sy"] + 0.026 * allunga
    c["figura", "sx"] = c["figura", "sx"] - 0.018 * allunga
    guarda = curva(f, [(s(.74), 0), (s(.80), -1, "io"), (s(.90), -1), (s(.97), .7, "io"), (s(1.06), .7), (s(1.2), 0, "io")])
    ride = curva(f, [(s(E["ride"]) - 4, 0), (s(E["ride"]) + 8, 1, "back"), (s(E["serio"]) - 4, 1), (s(E["serio"]) + 10, 0, "io")])
    c["testa", "rot"] = v(("testa", "rot")) + segue(1.2 * guarda + 2.6 * ride, 3.2, 0.6)
    c["testa", "y"] = v(("testa", "y")) + segue(-2.4 * posa * m, 3.0, 0.6)
    pende = -0.9 * guarda - 0.9 * ride + curva(f, [(a - 6, 0), (a + 4, 1.2, "io"), (a + 18, -2.6, "io"), (b - 8, -2.6), (b + 8, 0, "io5")])
    c["figura", "rot"] = v(("figura", "rot")) + segue(pende, 2.6, 0.6)

    # negli ultimi fotogrammi torna esattamente alla posa ferma
    z = ease(np.clip((f - b) / (FERMA - b), 0, 1), "io5")
    for kk in list(c):
        base = rip.get(kk, 0.0 if kk == ("figura", "rot") else anima.base(kk))
        c[kk] = c[kk] + (base - c[kk]) * z
    x, y, r = x + (X_POSTO - x) * z, y + (R.Y_PIEDI - y) * z, r + (1 - r) * z

    # --- volto
    # cosi' grande un occhio che si chiude in un fotogramma sfarfalla: si schiaccia in 4 e si riapre in 6
    ap = np.minimum(battito(f, s(E["batte"]) - 1, 4, 3, 6, .2), battito(f, s(3.42), 3, 2, 5, .2))
    ap = np.minimum(ap, curva(f, [(s(E["ride"]) - 4, 1), (s(E["ride"]), .2, "in"), (s(E["serio"]), .2), (s(E["serio"]) + 6, 1, "out")]))
    chiusi = ap < 0.35
    felice = (chiusi & (f >= s(E["ride"]) - 4) & (f < s(E["serio"]) + 6)).astype(float)
    occhi = np.where(chiusi, 0.0, 1.0)
    c["occhi", "ap"], c["occhi", "felice"] = occhi, felice
    gx = 8.0 * guarda - 3.0 * curva(f, [(s(1.2), 0), (s(1.4), 1, "io"), (a, 1), (a + 20, 0, "io")])
    for o in ("s", "d"):
        c["occhio_" + o, "x"], c["occhio_" + o, "y"] = gx, np.zeros(N)
    bocca = np.zeros(N)
    bocca[s(E["ride"]) - 5:s(E["serio"]) + 8] = 3
    c["bocca", "forma"] = bocca
    return dict(N=N, xs=x, yp=y, scala=r, canali=c, palpebra=ap)


def dietro(rg):
    """La scena di sempre durante l'entrata: mondo fermo e vuoto; Slo compare, gia' al suo posto, sotto a quello grande."""
    N = FINE + 1
    uno = np.ones(N)
    c = {k: v * uno for k, v in riposo_1().items()}
    c["occhi", "ap"], c["occhi", "felice"], c["bocca", "forma"] = uno, 0 * uno, 0 * uno
    for o in ("s", "d"):
        c["occhio_" + o, "x"], c["occhio_" + o, "y"] = 0 * uno, 0 * uno
    U = {n: dict(op=0 * uno, sc=uno, dy=0 * uno) for n in rg["interfaccia"]}
    for n in ("cornice", "salta"):
        U[n] = dict(op=uno, sc=uno, dy=0 * uno)
    return dict(N=N, scroll=0 * uno, xs=X_POSTO * uno, yp=R.Y_PIEDI * uno, scala=uno, canali=c, kb=0 * uno, sera=0 * uno,
                luce_finestra=0 * uno, interfaccia=U, visibile=(np.arange(N) >= FERMA + 1).astype(float))


# ---------------------------------------------------------------- 0: chi aggiorna, dopo la sorpresa

Z = dict(annuncio=0.10, nome=2.35, gioia=2.95, bolla=4.55, ciao=4.7, bottone=5.7, fine=7.6)


def zero(rg):
    """«NEAT cambia faccia», «La nuova faccia si chiama Slo» (salta di gioia sul suo nome), poi si presenta e saluta.
    Comincia nella posa ferma dell'entrata e finisce nel primo fotogramma della 1b."""
    N = s(Z["fine"]) + 1
    f = np.arange(N, dtype=float)
    da, a_ = R._respiro_da(INIZIO_1, N), R._respiro_da(s(R.UB0) - (N - 1), N)
    k = ease(f / 90.0, "io5")
    c = {n: da[n] * (1 - k) + a_[n] * k for n in da}
    occhi = np.ones(N)
    es = anima.esulta()
    occhi = np.minimum(occhi, R.sovrapponi(c, es, s(Z["gioia"]), 10, 16))
    occhi = np.minimum(occhi, R.sovrapponi(c, anima.saluto(), s(Z["ciao"]), 14, 18))
    ciao = s(Z["ciao"])
    onda = np.sin(2 * np.pi * (f - ciao - 30) / 16.0) * curva(f, [(ciao + 26, 0), (ciao + 36, 1, "io"), (ciao + 92, 1), (ciao + 104, 0, "io")])
    sporge = curva(f, [(ciao - 6, 0), (ciao + 10, -2.5, "io"), (ciao + 30, 6.5, "out3"), (ciao + 96, 6.5), (ciao + 132, 0, "io5")]) + 1.6 * onda
    su = curva(f, [(s(.3), 0), (s(.6), 1, "io"), (s(1.5), 1), (s(1.85), 0, "io")])                # guarda su, le parole
    c["figura", "rot"] = c["figura", "rot"] + segue(sporge - 2.0 * su, 2.2, 0.55)
    c["busto", "x"] = c["busto", "x"] + 2.4 * onda
    for t in (0.25, 1.75, 4.35, 7.2):
        occhi = np.minimum(occhi, battito(f, s(t), 3, 2, 5))
    felice = np.zeros(N)
    for x0, x1 in ((Z["gioia"] + 0.38, Z["gioia"] + 0.95), (5.5, 6.0)):
        q = (f >= s(x0)) & (f < s(x1))
        felice[q], occhi[q] = 1, 0.0
    c["occhi", "ap"], c["occhi", "felice"] = occhi, felice
    for o in ("s", "d"):
        c["occhio_" + o, "x"], c["occhio_" + o, "y"] = 3.0 * su, -8.0 * su
    bocca = np.zeros(N)
    bocca[s(Z["gioia"]) + 8:s(Z["gioia"] + 1.35)] = 3
    R._parla(bocca, Z["ciao"], [(2, .14), (3, .3), (2, .1), (1, .1)])
    bocca[s(Z["ciao"] + 0.64):s(Z["ciao"] + 1.4)] = 3
    R._parla(bocca, Z["ciao"] + 1.4, R.CIARLA)
    c["bocca", "forma"] = bocca
    U = {n: dict(op=np.zeros(N), sc=np.ones(N), dy=np.zeros(N)) for n in rg["interfaccia"]}
    for n in ("cornice", "passi0", "salta"):
        U[n] = dict(op=np.ones(N), sc=np.ones(N), dy=np.zeros(N))
    R._ui(U, "annuncio1", f, Z["annuncio"], Z["nome"] - 0.12)
    R._ui(U, "annuncio2", f, Z["nome"], Z["bolla"] - 0.12)
    R._ui(U, "bolla0", f, Z["bolla"], None)
    R._ui(U, "btn_conosci", f, Z["bottone"], None, None, 0.3)
    uno = np.ones(N)
    return dict(N=N, scroll=0 * uno, xs=X_POSTO * uno, yp=R.Y_PIEDI * uno, scala=uno, canali=c, kb=0 * uno, sera=0 * uno,
                luce_finestra=0 * uno, interfaccia=U)


def volto(p):
    """Dov'e' la testa, ogni 3 fotogrammi, in punti sulla tavola 393 x 852: [cima della testa, bocca x, bocca y]."""
    c, N = p["canali"], p["N"]
    g = lambda n, q, z=0.0: np.broadcast_to(np.asarray(c.get((n, q), z), float), (N,))
    k = PT * p["scala"]
    a = np.radians(g("figura", "rot"))
    def punto(px, py):
        # testa attorno a (490, 680), busto e figura attorno ai piedi (approssimazione: il busto si sposta e basta)
        b = np.radians(np.clip(g("testa", "rot"), -2.1, 4.1))
        dx, dy = px - 490, py - 680
        X = 490 - 480 + dx * np.cos(b) - dy * np.sin(b) + g("busto", "x")
        Y = 680 - 1280 + dx * np.sin(b) + dy * np.cos(b) + np.clip(g("busto", "y"), -.3, 12.5) + g("testa", "y")
        X, Y = X * g("figura", "sx", 1.0), Y * g("figura", "sy", 1.0)
        return (p["xs"] + k * (X * np.cos(a) - Y * np.sin(a) + g("figura", "x")),
                p["yp"] + k * (X * np.sin(a) + Y * np.cos(a) + g("figura", "y")))
    cima, (bx, by) = punto(522, 50)[1], punto(657, 518)
    return [[round(float(v), 1) for v in t] for t in zip(cima[::3], bx[::3], by[::3])]
