"""Le quattro scene di T-085, un fotogramma alla volta: solo pezzi rigidi che si spostano e girano, ritagli e ordine dei piani. Tutto cio' che c'e' qui si puo' rifare in Rive.
Il segreto dei passaggi: (1 -> 2) si lascia cadere, la testa scende davanti al corpo e lo copre, uno sbuffo di neve copre i fianchi per tre fotogrammi e li' il guscio grande prende posto DIETRO; quando la neve si
abbassa lui sale da dietro la testa, sempre della sua misura. (2 -> 3) il guscio si alza finche' il bordo e' tutto sopra la cima della testa: davanti o dietro e' uguale, si cambia ordine, poi cala.
figura(t, scena, s): t una pose.Tela, s i secondi dentro la scena."""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
import cv2
import guscio as G
import pose as P
from pose import M, attorno, P0, kT, PERNO_T, T0, AN

F = 1 / 60
lim = lambda x: float(np.clip(x, 0, 1))
tra = lambda s, a, b: lim((s - a) / (b - a))                              # 0..1 fra a e b
morb = lambda u: u * u * (3 - 2 * u)
via = lambda u: 1 - (1 - lim(u)) ** 3                                          # parte veloce
cade = lambda u: u * u                                                    # cade
mix = lambda a, b, u: a + (b - a) * u
mol = lambda s, f, d: float(np.exp(-d * s) * np.cos(2 * np.pi * f * s)) if s > 0 else 1.0        # molla che si spegne, da 1 a 0


def chiavi(s, *k):
    """Valore a s da una fila di (tempo, valore, curva d'arrivo)."""
    if s <= k[0][0]:
        return k[0][1]
    for (a, x, *_), (b, y, *c) in zip(k, k[1:]):
        if s <= b:
            return mix(x, y, (c[0] if c else morb)(tra(s, a, b)))
    return k[-1][1]


# --- lo sbuffo -----------------------------------------------------------------------------------------------------------
NEVE = {"notte": ("B9C6F2", "8594D2"), "giorno": ("FFFFFF", "C9DBF2"), "sera": ("FFE9DD", "D9AEB4")}
# (x, y e raggio al massimo, strato, ritardo in fotogrammi, durata in s): i grandi stanno ai due lati della testa, i piccoli in basso davanti
PALLE = [(150, 985, 172, 0, 0, .42), (24, 1120, 156, 0, 0, .46), (-76, 1216, 104, 0, 1, .42), (250, 850, 142, 0, 0, .36), (905, 985, 172, 0, 0, .42), (1026, 1115, 156, 0, 0, .46), (1126, 1212, 104, 0, 1, .42), (806, 850, 134, 0, 0, .36),
         (170, 1238, 92, 1, 0, .40), (310, 1262, 76, 1, 1, .36), (430, 1276, 64, 1, 1, .32), (560, 1282, 60, 1, 0, .30), (690, 1276, 66, 1, 1, .32), (810, 1260, 80, 1, 1, .36), (930, 1236, 94, 1, 0, .40), (40, 1256, 72, 1, 2, .42), (1060, 1254, 72, 1, 2, .42)]
SUOLO = 1300                                              # la neve si posa: scende sotto questa riga e sparisce li', non per aria


def _raggio(q, vita):
    """Si gonfia in tre fotogrammi, resta piena altri quattro, poi si sgonfia mentre si posa."""
    return 0. if q <= 0 or q >= vita else (.45 + .55 * via(q / .05)) * (1 - .62 * morb(tra(q, .115, vita)))


def sbuffo(t, q, strato, forza=1.0):
    if not 0 < q < .6:
        return
    bi, om = [G.col(c) for c in NEVE[t.luce]]; k = t.k; b = []
    for x, y, r, st, rit, vita in PALLE:
        z = q - rit * F
        if st != strato or not 0 < z < vita:
            continue
        r = r * _raggio(z, vita) * forza; u = morb(tra(z, .115, vita)); apre = via(z / .06); verso = np.sign(x - 520) * (.35 + abs(x - 520) / 700)
        b.append((520 + (x - 520) * mix(.86, 1.0, apre) + verso * 60 * via(z / vita), mix(1280 - (1280 - y) * mix(.62, 1.0, apre), SUOLO + r + 8, u), r))
    if not b:
        return
    giu = np.zeros((t.H, t.W), np.float32); giu[:max(0, int((SUOLO - t.y0) * k))] = 1
    def cerchi(dr, dx=0., dy=0., f=1.):
        m = np.zeros((t.H, t.W), np.uint8)
        for x, y, r in b:
            cv2.circle(m, (int(round((x + dx * r - t.x0) * k * 16)), int(round((y + dy * r - t.y0) * k * 16))), int(round(max(1, r * f + dr) * k * 16)), 255, -1, cv2.LINE_AA, 4)
        return m.astype(np.float32) / 255 * giu
    def posa(m, c):
        q_ = np.concatenate([c * m[..., None], m[..., None]], 2); t.o[:] = q_ + t.o * (1 - m[..., None])
    posa(cerchi(8.5), G.INK); pieno = cerchi(0); posa(pieno, om); posa(cerchi(0, -.10, -.14, .86) * pieno, bi)


def fiocchetti(t, q, forza=1.0):
    """I granelli che schizzano via: senza contorno, come i fiocchi che cadono."""
    if not 0 < q < .5:
        return
    bi = G.col(NEVE[t.luce][0]); r = np.random.RandomState(11)
    for i in range(16):
        lato = -1 if i % 2 else 1; vx, vy = lato * r.uniform(500, 1300), -r.uniform(900, 1900); x, y = 520 + lato * r.uniform(330, 560) + vx * q * (1 - .5 * q), 1120 + vy * q + 3600 * q * q; g = r.uniform(6, 12) * (1 - tra(q, .22, .48)) * forza
        if y > SUOLO or g < 1.5:
            continue
        m = np.zeros((t.H, t.W), np.uint8); cv2.circle(m, (int((x - t.x0) * t.k * 16), int((y - t.y0) * t.k * 16)), int(g * t.k * 16), 255, -1, cv2.LINE_AA, 4); m = (m.astype(np.float32) / 255)[..., None]; t.o[:] = np.concatenate([bi * m, m], 2) + t.o * (1 - m)


# --- le due figure -------------------------------------------------------------------------------------------------------
def in_piedi(t, occhi="occhio", bocca="bocca_chiusa", figura=(0, 0, 0), busto=(0, 0, 0), testa=(0, 0, 0), bv=(0, 0, 0), bl=(0, 0, 0), coda=0., capo=13., fascia=0., sb=-1., forza=1.0, ombra=1.0):
    """Slo com'e' oggi. testa e' rispetto al busto. fascia 0..1: quanto la sciarpa va dietro alla testa che scende. La zampa vicina sta dietro alla testa: quando scende la copre."""
    Fi = attorno(*T0, *figura); B = Fi @ attorno(*AN, *busto); pz = lambda n, Q, c=(0, 0, 0): t.metti(n, Q @ attorno(*P0[n]["perno"], *c)); A = B @ attorno(*PERNO_T, *testa)
    t.ombra(480, 1282, 470, 40, .62 * ombra); pz("gamba_l", Fi); pz("coda", B, (0, 0, coda)); pz("braccio_l", B, bl); t.metti("corpo", B); t.metti("sciarpa_capo", B @ attorno(322, 706, 0, 0, capo), cx=322, cy=868, scala=kT)
    pz("braccio_v", B, bv); pz("gamba_v", Fi); sbuffo(t, sb, 0, forza); t.metti("sciarpa_fascia", B @ M(testa[0] * fascia, testa[1] * fascia), cx=547, cy=698, scala=kT); t.metti("testa", A); P.viso(t, A, occhi, bocca); sbuffo(t, sb, 1, forza); fiocchetti(t, sb, forza)


ORLO = np.array([(-700, -400), (1700, -400), (1700, 1284), (-700, 1284)], float)      # sotto la strada il guscio non si vede


def a_terra(t, su=0., giro=0., testa=(0, 552, 4), occhi="chiuso", bocca="bocca_chiusa", davanti=True, zampe=(0., 0., 1.), collo=0., largo=1., capo=1., stira=0., sb=-1., forza=1.0, dondolo=0.):
    """Lei a terra. su, giro: il guscio. davanti: il guscio davanti o dietro alla testa. zampe: (quanto sono rientrate le davanti, le dietro). collo 1: la sciarpa e' ancora al collo; largo 0..1: quanto si e' aperta a cuscino; capo 0..1: quanto e' uscito il capo."""
    Gs = attorno(-40 if dondolo < 0 else 1030, 1270, 0, 0, dondolo) @ attorno(0, 1200, 0, -su, giro); A = attorno(*PERNO_T, *testa); rd, rt = zampe[0], zampe[1]; fuori = t.maschera(ORLO)
    t.ombra(490, 1280, 670, 46, .62)
    if rt < 1:
        t.metti("coda", M(-190 + 330 * rt, 60))
    t.metti("guscio_interno", Gs, clip=fuori); t.metti("guscio_petto")
    rg = max(rt, morb(lim(stira * 2.6)))                          # mentre si stira la zampa dietro sta sotto la pancia, coperta da quella davanti
    if rg < 1:
        t.metti("gamba_l", M(-540 + 420 * rg, 12 - 40 * rg))
    if not davanti:
        t.metti("guscio_davanti", Gs, clip=fuori)
    if rd < 1:
        t.metti("gamba_v", M(-44 + 190 * rd, -4 - 46 * rd)); t.metti("gamba_l", M(236 - 210 * rd, 20 - 46 * rd))
    if stira > 0:
        braccia(t, stira)
    sbuffo(t, sb, 0, forza)
    if capo > 0:
        c = via(capo); t.metti("guscio_capo", M(190 * (1 - c), -16 * (1 - c)))
    if largo > 0:
        d = 150 * (1 - via(largo))
    if largo > 0 and d < 1:
        t.metti("guscio_cuscino")
    elif largo > 0:
        s1, s2 = [t.maschera([(a, 900), (b, 900), (b, 1400), (a, 1400)], M(dx, 0)) for a, b, dx in ((-200, 602, d), (598, 1300, -d))]; t.metti("guscio_cuscino", M(d, 0), clip=s1); t.metti("guscio_cuscino", M(-d, 0), clip=s2)
    if collo > 0:
        t.metti("sciarpa_fascia", M(testa[0], min(testa[1] - 10, 470)), cx=547, cy=698, scala=kT)
    clip = t.maschera(G.sagoma_apertura(), Gs) if davanti else None; t.metti("testa", A, clip=clip); P.viso(t, A, occhi, bocca, clip)
    if davanti:
        t.metti("guscio_ombra_arco", Gs); t.metti("guscio_davanti", Gs, clip=fuori)
        if capo > 0:
            c = via(capo); t.metti("guscio_capo", M(190 * (1 - c), -16 * (1 - c)), clip=t.maschera([(-200, 1200), (232, 1200), (232, 1400), (-200, 1400)]))
    sbuffo(t, sb, 1, forza); fiocchetti(t, sb, forza)


def braccia(t, u):
    """Le zampe davanti distese a terra, come un gatto che si stira: escono da sotto la testa scivolando in avanti, sempre della loro misura."""
    s = via(lim(u)); t.metti("braccio_v", M(mix(400, 282, s), mix(1080, 1092, s)) @ M(0, 0, 54) @ M(-420, -725)); t.metti("braccio_l", M(mix(680, 842, s), mix(1080, 1096, s)) @ M(0, 0, -50) @ M(-666.9, -724.4))


# --- scena 1: si addormenta ----------------------------------------------------------------------------------------------
CADE, TOCCA, CAMBIO = 1.30, 1.30 + 8 * F, 1.30 + 10 * F       # si lascia andare; il mento arriva giu'; il corpo cambia dietro alla neve
GIU0, GIU1, GIU2, DURA1 = 1.92, 2.18, 2.42, 3.40              # il colpo di sonno; il bordo passa davanti; il guscio tocca terra; fine del dondolio
SVEGLIA, SONNO, DORME = (62., 424., 2.), (40., 610., 3.), (0., 552., 4.)      # la testa: a quattro zampe, col mento che cade sulla sciarpa, appoggiata
SU2, GIRO2, SU_C, GIRO_C = 138., -5., 172., -6.               # il guscio a quattro zampe, e quando il bordo e' tutto sopra la testa (bordo.py: libero gia' a 150)
tre = lambda a, b, u: tuple(mix(x, y, u) for x, y in zip(a, b))


def in_sonno(t, s, q, cala=cade):
    """Da quattro zampe a dentro il guscio, e al contrario se q torna indietro: il mento cade sulla sciarpa e la copre, li' la sciarpa si apre a cuscino; il bordo passa davanti e cala. q in secondi, 0 .. 0,5"""
    dq = GIU1 - GIU0; giu = q >= dq; e, g = tra(q, 0, dq - 2 * F), tra(q, dq, GIU2 - GIU0)
    testa = tre(SVEGLIA, SONNO, cade(e)) if not giu else tre(SONNO, DORME, morb(tra(q, dq, dq + .27))); su = mix(SU2, SU_C, morb(e)) if not giu else mix(SU_C, 0, cala(g)); giro = mix(GIRO2, GIRO_C, morb(e)) if not giu else mix(GIRO_C, 0, morb(g)); z = tra(q, .02, dq - 2 * F)
    return dict(su=su, giro=giro, testa=testa, davanti=giu, zampe=(morb(z), morb(z)), collo=0. if giu else 1., largo=tra(q, dq + .02, dq + .25) if giu else 0., capo=tra(q, dq + .04, dq + .26))


def scena1(t, s):
    if s < CAMBIO:
        y = chiavi(s, (0., 0.), (.42, 1.), (.86, 1.), (1.12, 0.)); u = tra(s, CADE, TOCCA); molla = chiavi(s, (1.08, 0.), (CADE, 1.), (CADE + 3 * F, 0., cade))
        occhi = "occhio" if s < .10 else "chiuso"; bocca = "guscio_sbadiglio" if .20 < s < .98 else "bocca_chiusa"; piedi(t, cade(u), y, molla, occhi, bocca, s - TOCCA + 2 * F); return
    q = s - CAMBIO; b = s - TOCCA
    if s < GIU0:
        su = mix(-190, SU2, 1 - mol(q - 1 * F, 1.7, 9.5)) if q > F else -190; rimb = 16 * np.exp(-9 * b) * np.sin(2 * np.pi * 3.4 * b)
        a_terra(t, su=su, giro=GIRO2, testa=(62, 424 + rimb, 2 + .8 * np.exp(-8 * b)), davanti=False, zampe=(0, 0), collo=1., largo=0., capo=0., sb=b + 2 * F); return
    z = s - GIU2; don = 2.8 * np.exp(-3.6 * z) * np.sin(2 * np.pi * 1.75 * z) * (1 - tra(z, .6, .98)) if z > 0 else 0.
    a_terra(t, dondolo=don, **in_sonno(t, s, s - GIU0))


def respiro_in_piedi(s, quanto=1.):
    """Il fiato di quando sta ferma, leggero, come nella figura di oggi; parte da zero."""
    k = lim(s / .6) * quanto; n = np.sin; w = 2 * np.pi / 3.4
    return dict(busto=(0, -3 * k * n(w * s), 0), testa=(0, -2.5 * k * n(w * (s - .25)), .5 * k * n(w * s / 2)), bv=(0, 0, 1.2 * k * n(w * s)), bl=(0, 0, -1.2 * k * n(w * s)), coda=2 * k * n(w * s))


def piedi(t, giu, y=0., molla=0., occhi="occhio", bocca="bocca_chiusa", sb=-1., forza=1.0, resp=None, quanto=1.):
    """In piedi. giu 0..1: quanto e' scesa la testa davanti al corpo; y: lo sbadiglio; molla: si carica in punta di piedi."""
    p = respiro_in_piedi(resp, quanto) if resp is not None else dict(busto=(0, 0, 0), testa=(0, 0, 0), bv=(0, 0, 0), bl=(0, 0, 0), coda=0.)
    in_piedi(t, occhi, bocca, figura=(0, 0, -1.6 * y), busto=(0, p["busto"][1] - 5 * y - 15 * molla + 84 * giu, 0), testa=(-6 * y + 62 * giu, p["testa"][1] - 9 * y - 7 * molla + 340 * giu, p["testa"][2] - 4.5 * y + 2 * giu), bv=(0, 0, p["bv"][2] + 12 * y + 9 * giu),
             bl=(0, 0, p["bl"][2] - 18 * y - 12 * giu), coda=p["coda"] + 5 * y + 16 * giu, capo=13 + 3 * y, fascia=max(giu, 0), sb=sb, forza=forza)


# --- scena 2: dorme ------------------------------------------------------------------------------------------------------
RESPIRO = 3.6


def respiro(s):
    """0 fuori, 1 dentro: inspira in 1,5 s, espira in 2,1. Riparte da dove finisce."""
    s = s % RESPIRO; return morb(s / 1.5) if s < 1.5 else 1 - morb((s - 1.5) / 2.1)


def zeta(t, s, da=0., fino=1e9, quanto=1.):
    """Le «z» dal muso: una ogni mezzo respiro, salgono e si allargano. s: secondi di sonno; ne nasce solo fra `da` e `fino`."""
    passo, vita = RESPIRO / 2, 2.9; i0 = int(np.floor(s / passo))
    for i in range(i0 - 2, i0 + 1):
        n = i * passo + .5
        if n < da or n > fino or not 0 <= s - n < vita:
            continue
        u = (s - n) / vita; op = lim(u / .10) * (1 - morb(tra(u, .70, 1))); k = mix(.62, 1.35, via(u * .9)); x = 800 + 250 * u + 26 * np.sin(2 * np.pi * (u * 1.25 + .1)); y = 1090 - 560 * u ** .92
        t.metti("zeta", M(x, y, 0, 1) @ M(0, 0, 7 * np.sin(2 * np.pi * u)), cx=0, cy=0, scala=ZK * k, op=op * quanto)


ZK = 1.0


def scena2(t, s, z0=0., fino=1e9):
    b = respiro(s); a_terra(t, su=19 * b, giro=-.7 * b, testa=(0, 552 - 2.5 * b, 4), zampe=(1, 1), collo=0.); zeta(t, s, z0, fino)


# --- scena 3: la tocchi --------------------------------------------------------------------------------------------------
APRE, CHIUDE, DURA3 = .14, 1.95, 2.75
FORME = [("bocca_parla", 5), ("bocca_aperta", 4), ("bocca_chiusa", 4), ("bocca_parla", 6), ("bocca_chiusa", 3), ("bocca_aperta", 5), ("bocca_parla", 4), ("bocca_chiusa", 9), ("bocca_parla", 5), ("bocca_aperta", 5), ("bocca_chiusa", 3), ("bocca_parla", 6)]


def parla(s):
    f = s / F
    for n, d in FORME if s >= 0 else ():
        if f < d:
            return n
        f -= d
    return "bocca_chiusa"


def scena3(t, s):
    """Il guscio si alza di 52 e sotto c'e' lei; un occhio solo; borbotta; richiude."""
    if s < CHIUDE:
        u = 1 - mol(s - .04, 2.1, 9) if s > .04 else 0.
    else:
        u = 1 - cade(tra(s, CHIUDE, CHIUDE + .22))
    z = s - CHIUDE - .22; don = 1.1 * np.exp(-4.5 * z) * np.sin(2 * np.pi * 2.0 * z) * (1 - tra(z, .3, .57)) if z > 0 else 0.
    a_terra(t, su=52 * u, giro=-2.5 * u, testa=(0, 552 - 8 * u, 4 - 1.2 * u), occhi=dict(s="occhio", d="chiuso") if APRE <= s < CHIUDE - .02 else "chiuso", bocca=parla(s - .42), zampe=(1, 1), dondolo=don)


# --- scena 4: la mattina -------------------------------------------------------------------------------------------------
ESCE, STIRA, SALTA, CAMBIO4, DURA4 = .50, .60, 1.72, 1.72 + 5 * F, 2.95


def scena4(t, s):
    if s < ESCE:                                         # la scena 1 al contrario: il guscio si alza, il bordo passa dietro, la testa viene fuori
        a_terra(t, **in_sonno(t, s, (GIU2 - GIU0 + .03) * (1 - morb(tra(s, 0, ESCE))), cala=morb)); return
    if s < CAMBIO4:
        g = chiavi(s, (STIRA, 0.), (1.08, 1.), (1.36, 1.), (1.62, 0.)); tr = 1.6 * np.sin(2 * np.pi * 11 * s) * (tra(s, 1.02, 1.12) - tra(s, 1.30, 1.38)); c = morb(tra(s, 1.60, SALTA)); cade_ = cade(tra(s, SALTA, CAMBIO4)); b = s - SALTA
        a_terra(t, su=mix(SU2, 204, g) - 30 * c - 300 * cade_ + tr, giro=mix(GIRO2, -5.5, g), testa=(62 - 6 * g, 424 + 92 * g + 26 * c * (1 - cade_), 2 + 2 * g), davanti=False, zampe=(morb(tra(s, STIRA, .73)) - morb(tra(s, 1.54, 1.66)), 0), stira=chiavi(s, (.70, 0.), (1.06, 1.), (1.36, 1.), (1.56, 0.)),
                collo=1., largo=0., capo=0., bocca="bocca_aperta" if .72 < s < 1.46 else "bocca_chiusa", sb=b, forza=.92)
        return
    b = s - SALTA; q = s - CAMBIO4; giu = 1 - via(q / (9 * F)) if q < 9 * F else 0.; r = q - 9 * F; molla = 1.5 * np.exp(-6.5 * r) * np.sin(2 * np.pi * 2.6 * r) if r > 0 else 0.
    occhi = "chiuso" if s < 2.12 else "occhio" if s < 2.56 or s > 2.66 else "chiuso"; piedi(t, giu, 0., molla, occhi, "bocca_felice" if 2.12 < s < 2.75 else "bocca_chiusa", sb=b, forza=.92, resp=max(0, s - 2.4) if s > 2.4 else None)


SCENE = {1: scena1, 2: scena2, 3: scena3, 4: scena4}
