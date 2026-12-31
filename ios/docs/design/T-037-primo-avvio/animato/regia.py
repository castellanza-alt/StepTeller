"""Regia del primo avvio animato, schermate 1-3 (T-037, secondo giro, consegna A).

Tutto e' una funzione del fotogramma (60 al secondo): cosa fa Slo (canali come in anima.py, piu' sguardo, bocca e
occhi di slo.py), dove sta, quanto scorre la strada, la tastiera, e quando entra ogni pezzo d'interfaccia.

Locomozione: Slo cammina quando va piano e corre a saltelli quando va forte; il piede a terra va sempre alla
stessa velocita' del terreno sotto di lui (ne' pattina ne' scivola): la fase del ciclo avanza della strada fatta
diviso la strada di un ciclo. Saluto ed esultanza sono quelli dell'ottavo giro di T-036, sopra la locomozione.
"""
import numpy as np
import slo as _slo                       # aggiunge la cartella del rig di T-036 al percorso
import anima
from anima import ease, curva, segue, gobba, chiudi, battito

FPS = 60
PT = 177.0 / 1244.0                      # punti dello schermo per pixel dell'immagine di William
SCALA = 2 * PT                           # pixel d'uscita (2x) per pixel dell'immagine
Y_PIEDI = 626.0                          # riga dei piedi sulla strada (punti), a mondo fermo
KB_H, KB_SU = 336.0, 112.0               # tastiera: altezza; di quanto sale il mondo quando c'e' la tastiera


def s(t):
    return int(round(t * FPS))


# ---------------------------------------------------------------- tempi (secondi)
T = dict(
    fine=21.4,
    # schermata 1
    entra=(0.0, 3.6), ciao=3.9, tocca_campo=6.55, lettere=(7.0, 7.22, 7.44, 7.66, 7.88), invio=8.55,
    # schermata 2
    s2=8.85, esulta=9.0, scelta=11.4, avanti=12.75,
    # schermata 3
    s3=13.0, scorre=(13.3, 17.3), note=(17.4, 18.3), capito=20.4,
)
D_SCORRE = 320.0                          # quanto scorre la strada (punti)
X_SLO = (-40.0, 158.0, 96.0)              # Slo sullo schermo: entra da sinistra, si ferma, poi corre un poco indietro


def liscia(v, sig):
    from scipy.ndimage import gaussian_filter1d
    return gaussian_filter1d(np.asarray(v, float), sig, mode="nearest")


def piano(N):
    """Movimento del mondo e di Slo: scorrimento, x di Slo sullo schermo, velocita' dei piedi (px immagine/fot.)."""
    t = np.arange(N) / FPS
    a, b = T["scorre"]
    sc = D_SCORRE * ease((t - a) / (b - a), "io5")
    e0, e1 = T["entra"]
    xs = X_SLO[0] + (X_SLO[1] - X_SLO[0]) * curva(t, [(e0, 0), (e1, 1, "out3")])
    xs += (X_SLO[2] - X_SLO[1]) * ease((t - a) / (b - a), "io5")
    # strada fatta dai piedi rispetto al terreno (punti): Slo che va avanti piu' il terreno che arretra
    rel = np.gradient(xs) + np.gradient(sc)
    return t, sc, xs, rel / PT              # rel in px immagine per fotogramma


def locomozione(rel):
    """Canali della locomozione dalla velocita' dei piedi `rel` (px immagine per fotogramma, >= 0)."""
    N = len(rel)
    v = np.clip(rel, 0, None)
    A, S = 28.0, 0.58                                   # passo: mezzo passo e parte a terra
    G_PASSO = 2 * A / S                                 # strada di un ciclo (due passi)
    G_CORSA = 300.0                                     # corsa: strada di un ciclo (due saltelli)
    r = ease((v - 3.2) / 3.0, "io")                     # 0 = passo, 1 = corsa (oltre ~ 6 px/fot = 50 pt/s)
    m = ease(v / 0.6, "io")                             # 0 = fermo
    G = G_PASSO + (G_CORSA - G_PASSO) * r
    fase = np.cumsum(v / G)
    out = {}
    due = 2 * np.pi * fase
    # --- passo (come anima.passo, con la fase data dalla strada)
    pw = {}
    for nome, sf in (("gamba_v", 0.0), ("gamba_l", 0.5)):
        x, y, rr = anima._piede(fase + sf, A=A, S=S, H=13.0)
        pw[nome, "x"], pw[nome, "y"], pw[nome, "rot"] = x, y, rr
    basso = 0.5 + 0.5 * np.cos(2 * (due - 2 * np.pi * 0.07))
    dond = np.sin(due - 2 * np.pi * 0.04)
    pw["busto", "y"] = 6.0 * basso
    pw["busto", "rot"] = 0.3 - 0.9 * dond
    pw["busto", "sy"] = 1 - 0.005 * basso
    pw["busto", "sx"] = 1 + 0.003 * basso
    pw["testa", "rot"] = 0.45 * dond
    pw["braccio_v", "rot"] = 8.0 + 8.0 * np.cos(due - 2 * np.pi * 0.05)
    pw["braccio_l", "rot"] = -10.0 * np.cos(due - 2 * np.pi * 0.07)
    pw["coda", "rot"] = 3.2 * np.sin(due - 2 * np.pi * 0.22) + 1.2 * np.cos(2 * (due - 2 * np.pi * 0.2))
    pw["ombra", "sx"] = 1 + 0.012 * basso
    # --- corsa a saltelli: un piede a terra per un attimo, poi in aria; il corpo salta tra un appoggio e l'altro
    Sc = 0.10
    cr = {}
    Ac = G_CORSA * Sc / 2.0
    for nome, sf in (("gamba_v", 0.0), ("gamba_l", 0.5)):
        u = (fase + sf + 0.29 - Sc / 2) % 1.0                   # stesso centro d'appoggio del passo
        x, y, rr = anima._piede(u, A=Ac, S=Sc, H=13.5)
        cr[nome, "x"], cr[nome, "y"], cr[nome, "rot"] = np.clip(x, -30, 30), y, rr
    w = (fase + 0.29) * 2 % 1.0                                 # 0 = appoggio (di uno dei due piedi)
    salto = np.sin(np.pi * np.clip((w - Sc) / (1 - Sc), 0, 1))  # in aria tra un appoggio e l'altro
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
    chiavi = set(pw) | set(cr)
    for k in chiavi:
        b = anima.base(k) if k[0] != "figura" or k[1] not in ("rot",) else 0.0
        a1 = pw.get(k, np.full(N, b))
        a2 = cr.get(k, np.full(N, b))
        out[k] = b + m * ((1 - r) * (a1 - b) + r * (a2 - b))
    # la testa e la coda arrivano dopo il corpo
    by = out["busto", "y"] + out.get(("figura", "y"), 0)
    out["testa", "y"] = np.clip(0.35 * (segue(by, 3.0, 0.55) - by), -2.4, 4.0)   # entro i limiti della giuntura
    out["figura", "rot"] = 4.5 * r * m                          # correndo si sporge in avanti
    return out, m, r


def respiro_lungo(N):
    """Il respiro dell'ottavo giro ripetuto per tutta la durata (senza i suoi battiti: li mette la regia)."""
    an = anima.respiro()
    D = an.D
    i = np.arange(N) % D
    out = {}
    for k, v in an.c.items():
        if k[0] in ("occhio_s", "occhio_d", "buio_s", "buio_d"):
            continue
        out[k] = v[i]
    return out


def sovrapponi(canali, clip, f0, dentro=12, fuori=16):
    """Mette l'animazione `clip` (anima.Anim) dal fotogramma f0, sfumando dentro e fuori."""
    N = len(next(iter(canali.values())))
    D = clip.D
    idx = np.arange(N) - f0
    w = np.clip(np.minimum((idx + 1) / dentro, (D - idx) / fuori), 0, 1)
    w = ease(w, "io")
    vivo = (idx >= 0) & (idx <= D)
    for k, v in clip.c.items():
        if k[0] in ("occhio_s", "occhio_d", "buio_s", "buio_d", "terreno", "scorri"):
            continue
        b = anima.base(k)
        cur = canali.get(k, np.full(N, b))
        val = np.full(N, b)
        val[vivo] = v[idx[vivo]]
        canali[k] = cur + w * (val - cur) * vivo
    occ = np.ones(N)
    if ("occhio_s", "sy") in clip.c:
        o = clip.c["occhio_s", "sy"]
        occ[vivo] = o[idx[vivo]]
    return occ


def regia(N=None):
    N = N or s(T["fine"])
    t, sc, xs, rel = piano(N)
    base = respiro_lungo(N)
    loc, m, r = locomozione(rel)
    c = {}
    keys = set(base) | set(loc)
    for k in keys:
        b = anima.base(k) if k != ("figura", "rot") else 0.0
        vb = base.get(k, np.full(N, b))
        vl = loc.get(k, np.full(N, b))
        c[k] = vb + m * (vl - vb) if k not in (("figura", "rot"),) else vl
    # --- saluto (schermata 1) e salto di gioia (schermata 2)
    occhi = np.ones(N)
    occhi = np.minimum(occhi, sovrapponi(c, anima.saluto(), s(T["ciao"]), 14, 18))
    es = anima.esulta()
    es.c["figura", "y"] = es.c["figura", "y"] * 2.4          # salti piu' alti: il canale della figura intera non ha giunture
    occhi = np.minimum(occhi, sovrapponi(c, es, s(T["esulta"]), 10, 16))
    # --- tutta la figura si sporge: verso la mano che saluta, avanti mentre corre, inchino alla scelta
    f = np.arange(N, dtype=float)
    sporge = curva(f, [(s(3.85), 0), (s(4.25), -2.0, "io"), (s(4.6), 5.5, "out3"), (s(5.7), 5.5), (s(6.3), 0, "io5")])
    sporge += curva(f, [(s(11.45), 0), (s(11.6), -1.2, "io"), (s(11.85), 4.0, "out3"), (s(12.2), 4.0), (s(12.6), 0, "io5")])
    sporge += curva(f, [(s(6.6), 0), (s(6.85), -2.2, "io"), (s(8.3), -2.2), (s(8.7), 0, "io")])  # guarda su, verso il campo
    c["figura", "rot"] = c.get(("figura", "rot"), 0) + segue(sporge, 2.2, 0.55)
    # alla scelta: piccolo saltello sul posto
    hop = gobba(f, s(11.72), 10) * 48.0
    c["figura", "y"] = c.get(("figura", "y"), np.zeros(N)) - hop
    sq = gobba(f, s(11.55), 5) * 0.03 - gobba(f, s(11.88), 5) * 0.025
    c["figura", "sy"] = c.get(("figura", "sy"), np.ones(N)) - sq
    c["figura", "sx"] = c.get(("figura", "sx"), np.ones(N)) + sq * 0.6
    # --- occhi: battiti sparsi, chiusi felici nel salto e alla scelta
    for b in (1.6, 6.2, 10.2, 14.2, 18.9, 20.0):
        occhi = np.minimum(occhi, battito(f, s(b), 3, 3, 6))
    felice = np.zeros(N)
    for a, b in ((9.38, 9.95), (11.62, 12.1)):
        k = (f >= s(a)) & (f < s(b))
        felice[k] = 1
        occhi[k] = 0.0
    c["occhi", "ap"] = occhi
    c["occhi", "felice"] = felice
    # --- sguardo (px immagine): avanti mentre cammina, a chi guarda quando parla, su verso il campo, alla tastiera,
    # dietro alla strada che arriva, alla bandierina
    gx = curva(f, [(0, 6), (s(3.4), 6), (s(3.7), 0, "io"), (s(6.6), 0), (s(6.8), -5, "io"), (s(7.0), -3, "io"),
                   (s(7.9), 7, "io"), (s(8.4), 7), (s(8.7), 0, "io"), (s(11.0), 0), (s(11.2), -6, "io"), (s(11.5), 0, "io"),
                   (s(13.2), 0), (s(13.5), 8, "io"), (s(17.2), 8), (s(17.6), 8), (s(18.2), 10, "io"), (s(19.4), 10),
                   (s(19.8), 0, "io")])
    gy = curva(f, [(0, 0), (s(6.6), 0), (s(6.8), -8, "io"), (s(8.4), -8), (s(8.7), 0, "io"), (s(11.0), 0),
                   (s(11.2), -9, "io"), (s(11.5), 0, "io"), (s(17.4), 0), (s(17.8), -4, "io"), (s(19.4), -4), (s(19.8), 0, "io")])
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
    parla(0.25, [(1, .09), (2, .12), (1, .08), (0, .06), (2, .1), (1, .08), (0, .1), (1, .08), (2, .12), (0, .08),
                 (1, .1), (2, .1), (1, .08)])                               # «Ciao, sono Slo...» mentre entra
    parla(4.15, [(2, .14), (3, .3), (2, .1), (1, .1)])                       # «Ciao!»
    bocca[s(4.84):s(6.0)] = 3                                                # sorride a bocca aperta salutando
    parla(7.9, [(3, .5)])                                                    # «Marta!»
    parla(8.95, [(1, .08), (2, .12), (1, .08), (3, .2)])                     # «Piacere...»
    bocca[s(9.35):s(10.2)] = 3
    bocca[s(11.62):s(12.3)] = 3
    parla(13.05, [(1, .08), (2, .1), (0, .06), (1, .1), (2, .12), (1, .08), (0, .08), (2, .1), (1, .1)])
    bocca[s(13.5):s(17.3)] = np.where(bocca[s(13.5):s(17.3)] == 0, 2, bocca[s(13.5):s(17.3)])   # corre a bocca aperta
    parla(17.5, [(1, .1), (2, .12), (1, .08), (0, .1), (2, .1), (1, .1)])
    c["bocca", "forma"] = bocca
    # interfaccia e mondo
    kb = np.clip(curva(t, [(T["tocca_campo"], 0), (T["tocca_campo"] + 0.38, 1, "out3"), (T["invio"] + 0.1, 1),
                           (T["invio"] + 0.48, 0, "io")]), 0, 1)
    return dict(N=N, t=t, scroll=sc, xs=xs, canali=c, kb=kb)


if __name__ == "__main__":
    R = regia()
    c = R["canali"]
    for k in sorted(c):
        v = c[k]
        print(k, round(float(v.min()), 2), round(float(v.max()), 2))
