"""Animazioni e macchina a stati di Slo in piedi (usato da monta.py).

Ogni animazione e' scritta come curve campionate a 60 fotogrammi al secondo (pose con accelerazioni e
frenate, anticipo, slancio, ritardi di testa e coda calcolati come una massa su una molla), poi sfoltite: restano
solo i fotogrammi che servono perche' l'interpolazione lineare di Rive ricalchi la curva entro una frazione di pixel.
Tutte le animazioni scrivono gli stessi canali, cosi' la macchina a stati puo' sfumare da una all'altra senza salti.

Unita': x, y in pixel dell'immagine (scarto dalla posa di riposo); rot in gradi, positivi in senso orario;
sx, sy, op valori assoluti (1 = riposo).
"""
import numpy as np
from rml import El

FPS = 60
CHIAVE = {"x": 13, "y": 14, "rot": 15, "sx": 16, "sy": 17, "op": 18}       # chiavi delle proprieta' in Rive
BASE = {"x": 0.0, "y": 0.0, "rot": 0.0, "sx": 1.0, "sy": 1.0, "op": 1.0}
BASE_A_PARTE = {("terreno", "op"): 0.0,                                     # il terreno si vede solo nel passo
                ("buio_s", "op"): 0.0, ("buio_d", "op"): 0.0}               # il velo sugli occhi solo mentre si chiudono


def base(k):
    return BASE_A_PARTE.get(k, BASE[k[1]])


TOLL = {"x": 0.04, "y": 0.04, "rot": 0.012, "sx": 4e-5, "sy": 4e-5, "op": 0.004}   # errore ammesso sfoltendo

CANALI = ([("figura", p) for p in ("x", "y", "rot", "sx", "sy")] + [("busto", p) for p in ("x", "y", "rot", "sx", "sy")]
          + [("testa", p) for p in ("x", "y", "rot")] + [("occhio_s", "sy"), ("occhio_d", "sy")]
          + [("buio_s", "op"), ("buio_d", "op")]
          + [("braccio_v", "rot"), ("braccio_l", "rot"), ("coda", "rot")]
          + [(g, p) for g in ("gamba_v", "gamba_l") for p in ("x", "y", "rot")]
          + [("ombra", p) for p in ("x", "sx", "sy", "op")] + [("terreno", "op")])


# ---------------------------------------------------------------- curve

def ease(u, tipo="io"):
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    if tipo == "lin":
        return u
    if tipo == "io":                       # parte e arriva piano
        return u * u * (3 - 2 * u)
    if tipo == "io5":                      # come sopra, piu' morbido agli estremi
        return u ** 3 * (u * (6 * u - 15) + 10)
    if tipo == "sin":
        return 0.5 - 0.5 * np.cos(np.pi * u)
    if tipo == "in":                       # parte piano, arriva di slancio
        return u * u
    if tipo == "in3":
        return u ** 3
    if tipo == "out":                      # parte di slancio, arriva piano
        return 1 - (1 - u) ** 2
    if tipo == "out3":
        return 1 - (1 - u) ** 3
    if tipo == "back":                     # arriva, passa oltre del 10% e torna
        c = 1.70158
        return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    raise ValueError(tipo)


def curva(t, chiavi):
    """Curva per pose: chiavi = [(fotogramma, valore[, tipo di passaggio dalla posa prima])]."""
    t = np.asarray(t, float)
    v = np.full(t.shape, float(chiavi[0][1]))
    for (f0, v0, *_), (f1, v1, *e) in zip(chiavi, chiavi[1:]):
        m = (t > f0) & (t <= f1)
        v[m] = v0 + (v1 - v0) * ease((t[m] - f0) / float(f1 - f0), e[0] if e else "io")
    v[t > chiavi[-1][0]] = chiavi[-1][1]
    return v


def gobba(t, centro, mezza, tipo="sin"):
    """Sale da 0 a 1 e ridiscende: 1 in `centro`, 0 oltre `mezza` fotogrammi di distanza."""
    return ease(1 - np.abs(np.asarray(t, float) - centro) / float(mezza), tipo)


def ritarda(v, n, ciclo):
    """La stessa curva `n` fotogrammi dopo (anche frazioni)."""
    v = np.asarray(v, float)
    i = np.arange(len(v)) - n
    if ciclo:
        p = len(v) - 1
        return np.interp(i % p, np.arange(p + 1), v)
    return np.interp(i, np.arange(len(v)), v)


def segue(guida, hz, smorz, ciclo=False, giri=8):
    """Insegue `guida` come una massa su una molla smorzata: arriva in ritardo e oltrepassa un poco (azione
    sovrapposta). hz: prontezza della molla; smorz: 1 = nessun rimbalzo, 0.4 = rimbalzo evidente."""
    g = np.asarray(guida, float)
    w = 2 * np.pi * hz / FPS
    sub = 4
    h = 1.0 / sub
    n = len(g) - 1 if ciclo else len(g)
    x, v = g[0], 0.0
    out = np.empty(len(g))
    for giro in range(giri if ciclo else 1):
        ultimo = giro == (giri - 1 if ciclo else 0)
        for i in range(n):
            g0 = g[i]
            g1 = g[(i + 1) % n] if ciclo else g[min(i + 1, n - 1)]
            if ultimo:
                out[i] = x
            for s in range(sub):
                gt = g0 + (g1 - g0) * (s + 0.5) * h
                a = -w * w * (x - gt) - 2 * smorz * w * v
                v += a * h
                x += v * h
    if ciclo:
        out[-1] = out[0]
    return out


def chiudi(v, n, base=0.0):
    """Riporta la curva esattamente a `base` negli ultimi n fotogrammi (fine di un'animazione che non cicla)."""
    v = np.asarray(v, float).copy()
    k = ease(np.clip((np.arange(len(v)) - (len(v) - 1 - n)) / float(n), 0, 1), "io5")
    return v + (base - v) * k


def battito(t, f0, giu=4, fermo=3, su=7, minimo=0.05):
    """Scala verticale dell'occhio per un battito di ciglia che comincia al fotogramma f0."""
    return curva(t, [(f0, 1.0), (f0 + giu, minimo, "in"), (f0 + giu + fermo, minimo), (f0 + giu + fermo + su, 1.0, "out")])


def occhi_a(an, sy):
    """Mette i due occhi alla scala verticale `sy` (1 = aperti) e, mentre si chiudono, fa comparire il velo scuro
    che copre riflessi e bianco: sotto meta' apertura l'occhio diventa una forma nera piena."""
    sy = np.broadcast_to(np.asarray(sy, float), an.t.shape)
    buio = ease((0.70 - sy) / 0.50, "io")
    for o in ("s", "d"):
        an["occhio_" + o, "sy"] = sy
        an["buio_" + o, "op"] = buio


# ---------------------------------------------------------------- animazioni come oggetti

class Anim:
    def __init__(self, nome, durata, ciclo=False, gradini=False):
        self.nome, self.D, self.ciclo, self.gradini = nome, int(durata), ciclo, gradini
        self.t = np.arange(self.D + 1, dtype=float)
        self.c = {}

    def __setitem__(self, k, v):
        self.c[k] = np.broadcast_to(np.asarray(v, float), self.t.shape).copy()

    def __getitem__(self, k):
        return self.c[k] if k in self.c else np.full(self.t.shape, base(k))

    def completa(self, canali=CANALI):
        for k in canali:
            if k not in self.c:
                self[k] = base(k)
        if self.ciclo and not self.gradini:
            for k, v in self.c.items():
                assert abs(v[0] - v[-1]) < 20 * TOLL[k[1]] or k == ("scorri", "x"), (self.nome, k, v[0], v[-1])
        return self


def sfoltisci(v, toll):
    """Indici dei fotogrammi da tenere perche' l'interpolazione lineare resti entro `toll`."""
    n = len(v)
    if np.ptp(v) < toll:
        return np.array([0])
    tieni = np.zeros(n, bool)
    tieni[0] = tieni[-1] = True
    pila = [(0, n - 1)]
    while pila:
        a, b = pila.pop()
        if b - a < 2:
            continue
        i = np.arange(a + 1, b)
        e = np.abs(v[i] - (v[a] + (v[b] - v[a]) * (i - a) / float(b - a)))
        j = int(np.argmax(e))
        if e[j] > toll:
            m = a + 1 + j
            tieni[m] = True
            pila += [(a, m), (m, b)]
    return np.where(tieni)[0]


def emetti(an, ids, riposo):
    """LinearAnimation di Rive per `an`. Restituisce (elemento, numero di chiavi)."""
    la = El("LinearAnimation", duration=an.D, name=an.nome, id=ids.nuovo("anim_" + an.nome))
    if an.ciclo:
        la.attr["loopValue"] = "loop"
    per_nodo, quante = {}, 0
    for (nodo, prop), v in an.c.items():
        per_nodo.setdefault(nodo, []).append((prop, v))
    for nodo, lista in per_nodo.items():
        ko = El("KeyedObject", objectId=ids[nodo])
        for prop, v in lista:
            if prop in ("x", "y"):
                val = v + riposo[nodo][0 if prop == "x" else 1]
            elif prop == "rot":
                val = np.radians(v)
            else:
                val = v
            if an.gradini:
                idx = np.array([0] + [i for i in range(1, len(v)) if v[i] != v[i - 1]])
            else:
                idx = sfoltisci(v, TOLL[prop])
            kp = El("KeyedProperty", propertyKey=CHIAVE[prop])
            for i in idx:
                kp.add(El("KeyFrameDouble", value=float(val[i]), frame=int(i),
                          interpolationType="hold" if an.gradini else "linear"))
            quante += len(idx)
            ko.add(kp)
        la.add(ko)
    return la, quante


# ---------------------------------------------------------------- terreno che scorre

A_PASSO = 25.0        # mezzo passo: quanto va avanti e indietro ogni piede (px)
S_PASSO = 0.58        # parte del ciclo in cui il piede sta a terra
P_PASSO = 48          # fotogrammi per un ciclo (due passi)
CICLI_PASSO = 4       # cicli nell'animazione
V_TERRA = 2 * A_PASSO / (S_PASSO * P_PASSO)                 # px per fotogramma: la velocita' del piede a terra
MATTONELLA = V_TERRA * P_PASSO * CICLI_PASSO                # i segni si ripetono con questo passo: il ciclo chiude
COLORE_SEGNI = "8A91A6"

# segni a terra dentro una mattonella: (x in frazione di mattonella, y rispetto alla linea dei piedi, lunghezza, spessore)
SEGNI = [(0.07, -26, 46, 6), (0.37, 14, 64, 8), (0.57, -8, 22, 7), (0.82, 40, 54, 9), (0.90, -30, 30, 6), (0.24, 46, 26, 8),
         (0.47, 36, 30, 7), (0.70, -24, 40, 6)]


def terreno(ids, riposo, larg, x0, y0):
    """Segni a terra che scorrono verso sinistra durante il passo, sfumati ai lati.
    La sfumatura sta nella forma (ferma), i tratti stanno in un nodo interno che scorre."""
    riposo["terreno"] = (float(x0), float(y0))
    riposo["scorri"] = (0.0, 0.0)
    scorri = El("Node", x=0.0, y=0.0, name="scorri", id=ids.nuovo("scorri"))
    n = int(np.ceil((larg + 2 * MATTONELLA) / MATTONELLA)) + 1
    for k in range(-1, n):
        for (fx, y, l, s) in SEGNI:
            scorri.add(El("Rectangle", x=float((k + fx) * MATTONELLA + l / 2.0), y=float(y), width=float(l), height=float(s),
                          cornerRadiusTL=float(s / 2.0), name="segno"))
    c = COLORE_SEGNI
    sfuma = El("Fill", name="Sfumatura").add(
        El("LinearGradient", startX=0.0, startY=0.0, endX=float(larg), endY=0.0, name="Ai lati").add(
            El("GradientStop", colorValue="00" + c, position=0.03), El("GradientStop", colorValue="B0" + c, position=0.26),
            El("GradientStop", colorValue="B0" + c, position=0.74), El("GradientStop", colorValue="00" + c, position=0.97)))
    forma = El("Shape", x=0.0, y=0.0, name="segni", id=ids.nuovo("segni")).add(scorri, sfuma)
    return El("Node", x=float(x0), y=float(y0), opacity=0.0, name="terreno", id=ids.nuovo("terreno")).add(forma)


# ---------------------------------------------------------------- le quattro animazioni

# Fin dove ogni giuntura regge senza mostrare tagli, misurato sulle pose di prova scattate in Rive (prova_rive.py).
# Le animazioni restano dentro questi limiti; `controlla` lo verifica a ogni montaggio.
LIMITI = {
    # braccio vicino: indietro fin quasi all'orizzontale (sotto, il corpo e' ridipinto: fascia, piastrone, pelle);
    # in avanti no, si aprirebbe una doppia riga lungo la fascia del guscio. Oltre 76 la mano finisce dietro la testa
    ("braccio_v", "rot"): (-0.3, 76.0),
    ("braccio_l", "rot"): (-86.5, 10.5),    # alzato fino all'orizzontale: oltre, la mano finisce dietro la guancia
    ("gamba_v", "x"): (-30, 30), ("gamba_v", "y"): (-14, 0.3), ("gamba_v", "rot"): (-5.5, 0.6),
    ("gamba_l", "x"): (-30, 30), ("gamba_l", "y"): (-14, 5.0), ("gamba_l", "rot"): (-5.5, 5.5),
    ("busto", "x"): (-3.5, 3.5), ("busto", "y"): (-0.3, 12.5), ("busto", "rot"): (-2.1, 2.1),
    ("testa", "x"): (-3.0, 3.0), ("testa", "y"): (-2.6, 4.2), ("testa", "rot"): (-2.1, 4.1),
    ("coda", "rot"): (-5.2, 6.2), ("occhio_s", "sy"): (0.045, 1.001), ("occhio_d", "sy"): (0.045, 1.001),
    ("figura", "sx"): (0.96, 1.04), ("figura", "sy"): (0.95, 1.04),
}


def sfioro(an):
    """Fotogrammi in cui il contorno di sopra del braccio lontano corre quasi parallelo al contorno della testa.

    Il braccio lontano sta dietro la testa: alzandolo, il suo contorno esce da sotto la guancia. All'angolo in cui
    esce i due contorni sono quasi paralleli e per qualche grado tra loro resta un filo di fondo lungo e sottile
    (sembra un contorno doppio); piu' su si incrociano netti, piu' giu' il braccio esce dalla spalla e non si toccano.
    Non e' un taglio (i pezzi sono interi), ma fermarcisi si vede: le animazioni ci passano solo di corsa.
    Misurato sulle pose 69-97 e 118-227: con la testa a riposo comincia a -68 gradi; ogni grado di testa inclinata lo
    sposta di 4 gradi, ogni pixel di testa abbassata di 1,14; dura 5 gradi, fino a 8 con la testa inclinata di 3."""
    b, r, y = an["braccio_l", "rot"], an["testa", "rot"], an["testa", "y"]
    inizio = -68.0 + 4.0 * r + 1.14 * y
    largo = 5.0 + np.clip(r, 0, None)
    return (b <= inizio + 1.0) & (b >= inizio - largo)


SFIORO_MAX = 3          # fotogrammi di fila ammessi nella zona in cui i due contorni si sfiorano (un ventesimo di secondo)


def controlla(an):
    for k, (lo, hi) in LIMITI.items():
        v = an[k]
        assert v.min() >= lo and v.max() <= hi, "%s %s fuori dai limiti: %.2f .. %.2f (ammesso %.2f .. %.2f)" % (
            an.nome, k, v.min(), v.max(), lo, hi)
    z = sfioro(an)
    assert np.abs(an["testa", "x"][an["braccio_l", "rot"] < -40]).max(initial=0) < 0.01, an.nome   # misurato solo a x = 0
    fila = lunga = 0
    for dentro in z:
        fila = fila + 1 if dentro else 0
        lunga = max(lunga, fila)
    assert lunga <= SFIORO_MAX, "%s: il braccio lontano resta %d fotogrammi di fila a sfiorare il contorno della testa" % (
        an.nome, lunga)
    return an


def respiro():
    D = 432                                    # due respiri da 3,6 s
    an = Anim("respiro", D, ciclo=True)
    t = an.t
    T = D / 2.0
    b = curva(t % T, [(0, 0), (84, 1, "sin"), (92, 1), (188, 0, "sin"), (T, 0)]) * np.where(t < T, 1.0, 0.86)
    lento = 2 * np.pi * t / D
    an["busto", "sy"] = 1 + 0.012 * b
    an["busto", "sx"] = 1 + 0.005 * b
    an["busto", "rot"] = 0.22 * (np.sin(lento + 2.4) - np.sin(2.4))
    an["testa", "y"] = -2.2 * ritarda(b, 7, True)
    an["testa", "rot"] = 0.6 * (np.sin(lento - 0.6) - np.sin(-0.6))
    an["braccio_v", "rot"] = 1.2 * ritarda(b, 9, True)
    an["braccio_l", "rot"] = -1.4 * ritarda(b, 12, True)
    an["coda", "rot"] = 2.0 * np.sin(3 * lento) * (0.75 + 0.25 * np.sin(lento))
    occhi = np.minimum.reduce([battito(t, 100), battito(t, 316, 4, 2, 5), battito(t, 334, 3, 2, 7)])
    occhi_a(an, occhi)
    an["ombra", "sx"] = 1 + 0.004 * b
    return controlla(an.completa())


def _piede(psi, A=A_PASSO, S=S_PASSO, H=13.0):
    """Piede lungo un ciclo (psi 0..1): a terra scorre col terreno, in aria avanza con un arco.
    Restituisce (x, y, rot)."""
    psi = np.asarray(psi, float) % 1.0
    x_terra = A * (1 - 2 * psi / S)
    s = np.clip((psi - S) / (1 - S), 0, 1)
    m = -2 * A * (1 - S) / S                    # stessa velocita' del terreno a stacco e appoggio: il piede non striscia
    x_aria = ((2 * s ** 3 - 3 * s ** 2 + 1) * -A + (s ** 3 - 2 * s ** 2 + s) * m
              + (-2 * s ** 3 + 3 * s ** 2) * A + (s ** 3 - s ** 2) * m)
    y_aria = -H * np.sin(np.pi * s ** 0.9) ** 1.25
    r_aria = -4.5 * gobba(s, 0.66, 0.34)        # punta in su mentre il piede va avanti, piatto all'appoggio
    terra = psi < S
    return np.where(terra, x_terra, x_aria), np.where(terra, 0.0, y_aria), np.where(terra, 0.0, r_aria)


def passo():
    D = P_PASSO * CICLI_PASSO
    an = Anim("passo", D, ciclo=True)
    t = an.t
    fase = (t / P_PASSO + 0.79) % 1.0           # parte con la gamba vicina a mezz'aria: da fermo e' il modo naturale
    due = 2 * np.pi * fase
    for nome, sfas in (("gamba_v", 0.0), ("gamba_l", 0.5)):
        x, y, r = _piede(fase + sfas)
        an[nome, "x"], an[nome, "y"], an[nome, "rot"] = x, y, r
    basso = 0.5 + 0.5 * np.cos(2 * (due - 2 * np.pi * 0.07))            # 1 = corpo piu' basso, subito dopo ogni appoggio
    dondolo = np.sin(due - 2 * np.pi * 0.04)                            # +1 = peso sulla gamba vicina
    an["busto", "y"] = 6.0 * basso
    an["busto", "rot"] = 0.3 - 0.9 * dondolo                            # il busto ruota sull'anca vicina: si alza l'anca
    an["busto", "sy"] = 1 - 0.005 * basso                               # della gamba che avanza
    an["busto", "sx"] = 1 + 0.003 * basso
    by = an["busto", "y"]
    an["testa", "y"] = 0.6 * (segue(by, 3.2, 0.55, True) - by)
    an["testa", "rot"] = 0.5 * ritarda(0.9 * dondolo, 4, True)          # la testa resta piu' dritta del busto, in ritardo
    # le braccia vanno al contrario delle gambe, un poco in ritardo; quello vicino solo all'indietro (vedi LIMITI)
    an["braccio_v", "rot"] = 8.0 + 8.0 * np.cos(due - 2 * np.pi * 0.05)
    an["braccio_l", "rot"] = -10.0 * np.cos(due - 2 * np.pi * 0.07)
    an["coda", "rot"] = 3.2 * np.sin(due - 2 * np.pi * 0.22) + 1.2 * np.cos(2 * (due - 2 * np.pi * 0.2))
    occhi = battito(t, 62)
    occhi_a(an, occhi)
    an["ombra", "sx"] = 1 + 0.012 * basso
    an["ombra", "x"] = -1.5 * dondolo
    an["terreno", "op"] = 1.0
    an["scorri", "x"] = -V_TERRA * t
    return controlla(an.completa())


def saluto():
    D = 156
    an = Anim("saluto", D)
    t = an.t
    onda = np.sin(2 * np.pi * (t - 30) / 22.0) * curva(t, [(28, 0), (38, 1, "io"), (88, 1), (100, 0, "io")])
    # il braccio sale quasi all'orizzontale e saluta tra -66 e -86 gradi, con la testa inclinata verso la mano: a
    # quegli angoli il suo contorno incrocia netto quello della guancia. Piu' in basso (tra -54 e -63, con la testa
    # cosi') i due contorni si sfiorano (vedi `sfioro`): il saluto ci passa solo salendo e scendendo, di corsa
    guida = curva(t, [(2, 0), (9, 7, "io"), (25, -76, "io5"), (100, -76), (124, 0, "io5")]) + 9.5 * onda
    an["braccio_l", "rot"] = chiudi(segue(guida, 4.2, 0.62), 14)
    inclina = curva(t, [(6, 0), (30, 3.2, "io5"), (104, 3.2), (132, 0, "io5")])
    an["testa", "rot"] = chiudi(segue(inclina - 0.5 * ritarda(onda, 5, False), 2.6, 0.75), 12)
    an["busto", "rot"] = chiudi(segue(curva(t, [(0, 0), (8, -0.5, "io"), (28, 0.9, "io5"), (104, 0.9), (132, 0, "io5")])
                                      + 0.25 * onda, 3.0, 0.8), 12)
    an["busto", "y"] = chiudi(np.clip(segue(curva(t, [(0, 0), (8, 3.5, "io"), (24, 0, "io"), (112, 0), (120, 2.0, "io"),
                                                      (134, 0, "io")]), 3.4, 0.8), 0, None), 12)
    su = chiudi(segue(curva(t, [(8, 0), (27, 1, "io5"), (106, 1), (132, 0, "io5")]), 3.2, 0.7), 12)
    an["figura", "sy"] = 1 + 0.009 * su          # si tira su mentre saluta
    an["figura", "sx"] = 1 - 0.004 * su
    an["braccio_v", "rot"] = chiudi(np.clip(segue(curva(t, [(4, 0), (28, 4.5, "io5"), (104, 4.5), (130, 0, "io5")])
                                                  + 1.5 * ritarda(onda, 6, False), 3.0, 0.6), 0, None), 12)
    scodinzola = np.sin(2 * np.pi * (t - 18) / 18.0) * curva(t, [(18, 0), (32, 1, "io"), (104, 1), (128, 0, "io")])
    an["coda", "rot"] = chiudi(1.5 * curva(t, [(14, 0), (30, 1), (112, 1), (136, 0)]) + 3.2 * scodinzola, 10)
    occhi = np.minimum(battito(t, 12, 4, 4, 8), battito(t, 98))
    occhi_a(an, occhi)
    return controlla(an.completa())


def esulta():
    D = 128
    an = Anim("esulta", D)
    t = an.t
    # Due salti con la stessa gravita'. La parabola e' quella del baricentro (HC sopra terra), non dei piedi: a terra
    # la figura si schiaccia e si allunga attorno ai piedi, in aria attorno al baricentro (accorciandosi tira su i
    # piedi). Tempi e misure sono scelti perche' la velocita' del baricentro non abbia scatti: la spinta arriva alla
    # velocita' di stacco proprio quando i piedi lasciano terra, e all'atterraggio la schiacciata comincia al contatto
    # con la velocita' di caduta e la spegne in cinque fotogrammi. E' questo a dare il peso; prima l'allungo
    # continuava un fotogramma dopo lo stacco e la schiacciata cominciava uno prima del contatto, e la testa faceva
    # uno scatto di 47 px in un sessantesimo di secondo
    HC = 640.0
    H1, T1, a1 = 80.0, 28, 15                 # primo salto: altezza del baricentro, fotogrammi in aria, stacco
    g = 8 * H1 / T1 ** 2
    S1, Q1, B1 = 1.018, 0.964, 8.0            # allungo a stacco e atterraggio; schiacciata e cedimento del busto dopo
    f1 = a1 + T1                               # atterraggio
    T2 = 17
    H2 = g * T2 ** 2 / 8
    a2 = f1 + 15                               # a terra un quarto di secondo: 5 fotogrammi per assorbire, 10 per ripartire
    f2 = a2 + T2
    S2, Q2, B2 = 1.012, 0.980, 5.0
    sy = curva(t, [(0, 1), (9, 0.975, "out"), (a1, S1, "in"), (a1 + T1 // 2, 1.0, "out"), (f1, S1, "in"),
                   (f1 + 5, Q1, "out"), (a2, S2, "in"), (a2 + T2 // 2, 1.0, "out"), (f2, S2, "in"),
                   (f2 + 5, Q2, "out"), (f2 + 15, 1.006, "io"), (f2 + 27, 1.0, "io")])
    u1, u2 = (t - a1) / T1, (t - a2) / T2
    alto = (np.where((u1 > 0) & (u1 < 1), 4 * H1 * u1 * (1 - u1) + HC * (S1 - sy), 0)
            + np.where((u2 > 0) & (u2 < 1), 4 * H2 * u2 * (1 - u2) + HC * (S2 - sy), 0))       # altezza dei piedi
    assert alto.min() >= 0
    an["figura", "y"] = -alto
    an["figura", "sy"] = sy
    an["figura", "sx"] = 1 + (1 - sy) * 0.6
    an["busto", "y"] = curva(t, [(0, 0), (9, 12, "out"), (a1, 0, "in"), (f1, 0), (f1 + 5, B1, "io"), (a2, 0, "in"),
                                 (f2, 0), (f2 + 5, B2, "io"), (f2 + 17, 0, "io")])
    # in aria le gambe si raccolgono un poco (mai piu' in basso che a riposo: la' si aprirebbe il taglio in cima alla gamba)
    racc = curva(t, [(a1, 0), (a1 + 8, 1, "out"), (f1 - 8, 1), (f1 - 1, 0, "io"), (a2, 0), (a2 + 5, 0.5, "out"),
                     (f2 - 6, 0.5), (f2 - 1, 0, "io")])
    an["gamba_v", "y"], an["gamba_v", "x"] = -6.0 * racc, -4.0 * racc
    an["gamba_l", "y"], an["gamba_l", "x"], an["gamba_l", "rot"] = -5.0 * racc, 4.0 * racc, -4.0 * racc
    # le due braccia si spalancano allo stacco (quello lontano verso destra, quello vicino all'indietro sopra il
    # guscio), cedono a ogni atterraggio un attimo dopo il corpo e ripartono col secondo salto; scendono per ultime,
    # dopo che il corpo e' fermo (il braccio lontano in aria sta piu' su della zona in cui il suo contorno sfiora
    # quello della testa, e cedendo agli atterraggi non ci scende: vedi `sfioro`; la attraversa solo allo stacco e
    # alla fine, di corsa)
    su = curva(t, [(1, 0), (8, 8, "io"), (a1 + 6, -82, "io5"), (f1, -82), (f1 + 6, -74, "out"), (a2 + 6, -83, "io"),
                   (f2, -83), (f2 + 6, -76, "out"), (f2 + 28, 0, "io5")])
    an["braccio_l", "rot"] = chiudi(segue(su, 4.5, 0.7), 10)
    sv = curva(t, [(8, 0), (a1 + 7, 64, "io5"), (f1, 64), (f1 + 6, 48, "out"), (a2 + 7, 66, "io"), (f2, 66),
                   (f2 + 6, 50, "out"), (f2 + 30, 0, "io5")])
    an["braccio_v", "rot"] = chiudi(np.clip(segue(sv, 4.0, 0.7), 0, None), 10)
    an["testa", "rot"] = chiudi(segue(curva(t, [(0, 0), (9, 1.2, "io"), (a1 + 6, -0.9, "io"), (f1 - 1, -0.8), (f1 + 6, 1.8, "io"),
                                                (a2 + 5, -0.8, "io"), (f2 - 1, -0.7), (f2 + 6, 1.2, "io"), (f2 + 18, 0, "io")]),
                                      3.4, 0.75), 10)
    tot = -alto + an["busto", "y"]
    an["testa", "y"] = chiudi(np.clip(0.1 * (segue(tot, 3.0, 0.6) - tot), -2.5, 4), 10)
    vy = np.gradient(tot)
    an["coda", "rot"] = chiudi(segue(np.clip(0.9 * vy, -4, 5), 3.0, 0.6), 12)
    occhi = battito(t, f1, 3, 4, 8)            # chiude gli occhi all'urto, li riapre ripartendo
    occhi_a(an, occhi)
    k = alto / alto.max()
    an["ombra", "sx"] = 1 - 0.2 * k + 0.5 * (1 - sy)
    an["ombra", "sy"] = 1 - 0.2 * k
    an["ombra", "op"] = 1 - 0.45 * k
    return controlla(an.completa())


# ---------------------------------------------------------------- pose di prova

POSE = [
    {}, {("figura", "x"): 100}, {("figura", "x"): 200}, {},                     # taratura: 0..3
    {("busto", "rot"): 2}, {("busto", "rot"): -2}, {("busto", "y"): 12}, {("busto", "y"): -4},               # 4..7
    {("gamba_v", "x"): 23}, {("gamba_v", "x"): -23}, {("gamba_v", "y"): -13}, {("gamba_v", "rot"): -5},
    {("gamba_v", "rot"): 5},                                                                                 # 8..12
    {("gamba_l", "x"): 23}, {("gamba_l", "x"): -23}, {("gamba_l", "y"): -13}, {("gamba_l", "rot"): -5},
    {("gamba_l", "rot"): 5},                                                                                 # 13..17
    {("coda", "rot"): 6}, {("coda", "rot"): -5},                                                             # 18, 19
    {("braccio_v", "rot"): 12}, {("braccio_v", "rot"): -12},                                                 # 20, 21
    {("braccio_l", "rot"): 10}, {("braccio_l", "rot"): -60}, {("braccio_l", "rot"): -76},
    {("braccio_l", "rot"): -88}, {("braccio_l", "rot"): -100}, {("braccio_l", "rot"): -115},                 # 22..27
    {("testa", "rot"): 4}, {("testa", "rot"): -3}, {("testa", "y"): 4}, {("testa", "y"): -4},                # 28..31
    {("gamba_v", "y"): 5, ("gamba_l", "y"): 5}, {("gamba_v", "rot"): 5, ("gamba_l", "rot"): -5},             # 32, 33
    {("occhio_s", "sy"): 0.5, ("occhio_d", "sy"): 0.5}, {("occhio_s", "sy"): 0.05, ("occhio_d", "sy"): 0.05},  # 34, 35
    {("figura", "sy"): 0.955, ("figura", "sx"): 1.027, ("busto", "y"): 9},                                   # 36
    {("terreno", "op"): 1.0}, {("terreno", "op"): 1.0, ("scorri", "x"): -100},                               # 37, 38
    {("gamba_v", "x"): 30}, {("gamba_v", "x"): 38}, {("gamba_v", "x"): -30}, {("gamba_v", "x"): -38},        # 39..42
    {("gamba_l", "x"): 30}, {("gamba_l", "x"): 38}, {("gamba_l", "x"): -30}, {("gamba_l", "x"): -38},        # 43..46
    {("gamba_v", "y"): -20}, {("gamba_l", "y"): -20},                                                        # 47, 48
    {("gamba_v", "x"): 30, ("gamba_v", "rot"): -5, ("gamba_v", "y"): -6}, {("gamba_l", "x"): 30, ("gamba_l", "rot"): -5,
                                                                          ("gamba_l", "y"): -6},             # 49, 50
    {("gamba_v", "x"): 34, ("gamba_l", "x"): -34, ("busto", "y"): 6}, {("gamba_v", "x"): -34, ("gamba_l", "x"): 34,
                                                                       ("busto", "y"): 6},                   # 51, 52
    {("braccio_v", "rot"): 25}, {("braccio_v", "rot"): 50}, {("braccio_v", "rot"): 75}, {("braccio_v", "rot"): 100},   # 53..56
    {("braccio_v", "rot"): 125}, {("braccio_v", "rot"): -25}, {("braccio_v", "rot"): -50}, {("braccio_v", "rot"): -80},  # 57..60
    {("braccio_v", "rot"): -110}, {("braccio_v", "rot"): -140},                                              # 61, 62
    {("testa", "rot"): 6}, {("testa", "rot"): 8}, {("testa", "y"): 7}, {("testa", "x"): 5}, {("testa", "x"): -5},      # 63..67
    {("braccio_v", "rot"): 85, ("braccio_l", "rot"): -80, ("testa", "rot"): 2},                              # 68
]


# spazzate fitte delle due braccia, per trovare gli angoli a cui un contorno corre parallelo a un altro e tra i due
# resta un filo di fondo (pose 69-97: braccio lontano da -30 a -86 ogni 2 gradi; 98-117: braccio vicino da 0 a 76 ogni 4)
POSE += [{("braccio_l", "rot"): float(-30 - 2 * i)} for i in range(29)]
POSE += [{("braccio_v", "rot"): float(4 * i)} for i in range(20)]
# il braccio lontano alzato con la testa inclinata o spostata: l'angolo a cui il contorno del braccio sfiora quello
# della testa cambia con la testa (pose 118-183: testa ruotata di -1,5, 1,5 e 3 gradi, braccio da -44 a -86 ogni 2;
# 184-227: testa alzata di 2,5 e abbassata di 3,5 px)
SPALLA_ROT, SPALLA_Y = (-1.5, 1.5, 3.0), (-2.5, 3.5)
SPALLA_BRACCIO = [float(-44 - 2 * i) for i in range(22)]
POSE += [{("braccio_l", "rot"): b, ("testa", "rot"): r} for r in SPALLA_ROT for b in SPALLA_BRACCIO]
POSE += [{("braccio_l", "rot"): b, ("testa", "y"): y} for y in SPALLA_Y for b in SPALLA_BRACCIO]
# gli occhi a varie aperture, col velo scuro che copre i riflessi (pose 228-232)
POSE += [{("occhio_s", "sy"): v, ("occhio_d", "sy"): v} for v in (0.85, 0.7, 0.4, 0.25, 0.12)]


def pose():
    """Ogni posa dura due fotogrammi (2k e 2k+1): si scatta il secondo, lontano dal cambio di posa."""
    an = Anim("pose", 2 * len(POSE), ciclo=True, gradini=True)
    canali = sorted({k for p in POSE for k in p})
    for k in canali:
        v = np.array([p.get(k, base(k)) for p in POSE for _ in (0, 1)] + [base(k)], float)
        an[k] = v
    occhi_a(an, an["occhio_s", "sy"])            # nelle pose i due occhi hanno sempre la stessa apertura
    return an


# ---------------------------------------------------------------- macchina a stati

def _se_bool(vm, prop, valore):
    return El("TransitionViewModelCondition", opValue="equal").add(
        El("TransitionPropertyViewModelComparator").add(
            El("BindablePropertyBoolean").add(El("DataBindContext", sourcePathIds="%s-%s" % (vm, prop), propertyKey=634))),
        El("TransitionValueBooleanComparator", value=valore))


def _se_scatto(vm, prop):
    return El("TransitionViewModelCondition").add(
        El("TransitionPropertyViewModelComparator").add(
            El("BindablePropertyTrigger").add(El("DataBindContext", sourcePathIds="%s-%s" % (vm, prop), propertyKey=686))),
        El("TransitionValueTriggerComparator"))


def _passa(a, ms=0, uscita=None, se=None):
    """Transizione verso lo stato `a`: sfuma in `ms` millisecondi con partenza e arrivo morbidi."""
    tr = El("StateTransition", stateToId=a, duration=int(ms))
    if uscita is not None:
        tr.attr.update(enableExitTime=True, exitTimeIsPercetange=True, exitTime=int(uscita))
    if ms:
        tr.attr["interpolationType"] = "cubic"
        tr.add(El("CubicEaseInterpolator", x1=0.42, y1=0.0, x2=0.58, y2=1.0))
    return tr.add(se)


def tutto(ids, riposo, modo="vero"):
    """Tutto quello che monta.py aggiunge alla tavola: terreno, animazioni, macchina a stati, ingressi."""
    import monta
    terra = terreno(ids, riposo, monta.LARGH, 0.0, monta.TERRA[1] + monta.MY)
    sm, strato = ids.nuovo("macchina"), ids.nuovo("strato")
    macchina = El("StateMachine", name="Slo", id=sm)
    livello = El("StateMachineLayer", name="corpo", id=strato)
    macchina.add(livello)
    out = {"tavola": {"defaultStateMachineId": sm}, "davanti": [], "dietro": [terra], "macchina": macchina, "radice": []}
    if modo != "vero":
        if modo == "pose":
            an = pose()
        else:
            an = Anim("fermo", 60, ciclo=True)
            an["figura", "sy"] = 1.0
        el, n = emetti(an, ids, riposo)
        st = ids.nuovo("stato")
        livello.add(El("AnyState", x=200, y=-120), El("ExitState", x=400, y=-120),
                    El("EntryState").add(El("StateTransition", stateToId=st)),
                    El("AnimationState", x=200, animationId=ids["anim_" + an.nome], id=st))
        out["animazioni"] = [el]
        return out
    anim = [respiro(), passo(), saluto(), esulta()]
    out["animazioni"] = []
    for an in anim:
        el, n = emetti(an, ids, riposo)
        out["animazioni"].append(el)
        out.setdefault("chiavi", {})[an.nome] = n
    # ingressi: un modello di dati con un interruttore e due scatti
    vm, ist = ids.nuovo("modello"), ids.nuovo("istanza")
    p_cammina, p_saluta, p_esulta = ids.nuovo("p_cammina"), ids.nuovo("p_saluta"), ids.nuovo("p_esulta")
    out["tavola"].update(viewModelId=vm, viewModelInstanceId=ist)
    out["radice"].append(El("ViewModel", defaultInstanceId=ist, name="Slo", id=vm).add(
        El("ViewModelPropertyBoolean", name="cammina", id=p_cammina),
        El("ViewModelPropertyTrigger", name="saluta", id=p_saluta),
        El("ViewModelPropertyTrigger", name="esulta", id=p_esulta),
        El("ViewModelInstance", exports=True, name="Base", id=ist).add(
            El("ViewModelInstanceBoolean", propertyValue=False, viewModelPropertyId=p_cammina),
            El("ViewModelInstanceTrigger", viewModelPropertyId=p_saluta),
            El("ViewModelInstanceTrigger", viewModelPropertyId=p_esulta))))
    s = {n: ids.nuovo("stato_" + n) for n in ("respiro", "passo", "saluto", "esulta")}
    a = {n: ids["anim_" + n] for n in s}
    livello.add(
        El("AnyState", x=200, y=-160), El("ExitState", x=640, y=-160),
        El("EntryState", x=-80, y=0).add(_passa(s["passo"], se=_se_bool(vm, p_cammina, True)), _passa(s["respiro"])),
        El("AnimationState", x=200, y=0, animationId=a["respiro"], id=s["respiro"]).add(
            _passa(s["saluto"], 160, se=_se_scatto(vm, p_saluta)),
            _passa(s["esulta"], 120, se=_se_scatto(vm, p_esulta)),
            _passa(s["passo"], 260, se=_se_bool(vm, p_cammina, True))),
        El("AnimationState", x=200, y=140, animationId=a["passo"], id=s["passo"]).add(
            _passa(s["saluto"], 220, se=_se_scatto(vm, p_saluta)),
            _passa(s["esulta"], 160, se=_se_scatto(vm, p_esulta)),
            _passa(s["respiro"], 320, se=_se_bool(vm, p_cammina, False))),
        El("AnimationState", x=480, y=-60, animationId=a["saluto"], id=s["saluto"]).add(
            _passa(s["respiro"], 280, uscita=100)),
        El("AnimationState", x=480, y=60, animationId=a["esulta"], id=s["esulta"]).add(
            _passa(s["respiro"], 260, uscita=100)))
    return out
