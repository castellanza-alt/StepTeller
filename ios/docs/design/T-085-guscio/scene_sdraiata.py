"""Le quattro scene di T-085, terzo giro: Slo si sdraia in vista, un movimento solo, e la mattina rifa' la strada al contrario. Nessuno sbuffo, nessun cambio nascosto.
Ogni scena e' una fila di pose con il loro tempo; in mezzo ogni pezzo va da una all'altra senza fermarsi (curve monotone), qualcuno con qualche fotogramma di ritardo. In Rive sono fotogrammi chiave.
figura(t, scena, s): t una pose.Tela, s i secondi dentro la scena."""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from scipy.interpolate import PchipInterpolator
import sdraiata as D
import scene_guscio as V
from scene_guscio import lim, tra, morb, via, cade, mix, mol, F
from pose import attorno, P0, PERNO_T, AN, M

CANALI = ("testa", "busto", "piega", "gc", "bv", "bl", "gv", "gl", "coda", "capo", "fascia", "cuscino", "ombra", "sotto")
_n = lambda p: np.concatenate([np.atleast_1d(np.asarray(p[c], float)) for c in CANALI]); _w = [np.atleast_1d(np.asarray(D.FERMA[c], float)).size for c in CANALI]; _i = np.r_[0, np.cumsum(_w)]
RITARDO = dict(piega=2, gc=2, bv=2, bl=3, coda=4, capo=4, gv=0, gl=0)      # in fotogrammi: il guscio e le zampe seguono la testa


def piedi(busto=(0, 0, 0), testa=(0, 0, 0), bv=(0, 0, 0), bl=(0, 0, 0), coda=0., capo=0., **e):
    """Una posa in piedi: testa, zampe, coda e sciarpa rispetto al busto, come nella figura di oggi; fuori escono i posti sullo schermo."""
    B = attorno(*AN, *busto)
    def g(perno, d):
        q = B @ (perno[0] + d[0], perno[1] + d[1], 1); return (q[0] - perno[0], q[1] - perno[1], busto[2] + d[2])
    c = B @ (*D.C0, 1); k = B @ (322, 706, 1)
    return {**D.FERMA, **dict(testa=g(PERNO_T, testa), busto=tuple(busto), gc=(c[0], c[1]), bv=g(P0["braccio_v"]["perno"], bv), bl=g(P0["braccio_l"]["perno"], bl), coda=g(P0["coda"]["perno"], (0, 0, coda)), capo=(k[0], k[1], 13 + busto[2] + capo), fascia=g((547, 690), (0, 0, 0))), **e}


class Fila:
    """Pose nel tempo. Ogni posa puo' cambiare solo alcuni pezzi: gli altri tirano dritto verso la prossima che li nomina."""
    def __init__(self, *k):
        self.c = []
        for n in CANALI:
            t = [(s, p[n]) for s, p in k if n in p]; x, y = np.array([a for a, _ in t], float), np.array([np.atleast_1d(np.asarray(b, float)) for _, b in t]); self.c.append((n, x[0], x[-1], PchipInterpolator(x, y, axis=0) if len(x) > 1 else (lambda s, y=y: y[0])))

    def __call__(self, s, ritardi=1.):
        o = {}
        for n, a, b, f in self.c:
            v = np.atleast_1d(f(float(np.clip(s - RITARDO.get(n, 0) * F * ritardi, a, b))))
            if n == "capo":                               # il lembo resta attaccato alla sciarpa: in ritardo c'e' solo il dondolio
                v = np.r_[f(float(np.clip(s, a, b)))[:2], v[2]]
            o[n] = float(v[0]) if v.size == 1 and n in ("piega", "cuscino", "sotto") else tuple(float(x) for x in v)
        return o


def _fila(*k):
    return Fila(*sorted(k, key=lambda x: x[0]))


solo = lambda p, *n: {c: p[c] for c in n}
senza = lambda p, *n: {c: v for c, v in p.items() if c not in n and c in CANALI}
con = lambda p, **e: {**p, **e}


def posa(t, p, occhi, bocca, acc=None):
    if p["cuscino"] > 1.2:
        p = con(p, cuscino=-1.)
    D.figura(t, **con(p, occhi=occhi, bocca=bocca, acc=acc))


quale = lambda s, *k: next(v for a, v in reversed(k) if s >= a)
CH, OC = "chiuso", "occhio"

# --- scena 1: si addormenta ----------------------------------------------------------------------------------------------
RIPOSO = piedi(cuscino=1.6); PIEG = con(D.PIEGATE, cuscino=1.6); INCL = con(D.INCLINATA, cuscino=1.6)
TOCCA1, DURA1 = 4.80, 5.45                                # il mento arriva; le zampe sono dentro
S1 = _fila((0, RIPOSO), (.22, piedi((0, 3, .3), (3, 5, 2.5), (0, 0, 2), (0, 0, -2), -2, cuscino=1.6)),
           (.82, piedi((0, -8, -2.2), (-9, -9, -6), (0, -3, 24), (0, -2, -26), 9, 3, cuscino=1.6)), (1.25, piedi((0, -9, -2.4), (-10, -10, -6.6), (0, -3, 27), (0, -2, -30), 10, 3, cuscino=1.6)),
           (1.70, piedi((0, 5, .4), (3, 6, 2), (0, 0, 1), (0, 0, -1), -1, cuscino=1.6)),                                              # si sgonfia
           (2.36, piedi((0, 12, 1.6), (22, 34, 11), (0, 0, -3), (0, 0, 2), 0, cuscino=1.6)), (2.52, piedi((0, 0, -.6), (-3, -5, -3), (0, 0, 5), (0, 0, -6), 5, cuscino=1.6)), (2.74, piedi((0, 2, 0), (1, 2, .6), cuscino=1.6)),     # la testa ciondola e si riprende
           (3.12, piedi((0, -11, -1.2), (-3, -5, -2.4), (0, 0, 4), (0, 0, -4), 4, cuscino=1.6)),                                      # si carica
           (3.62, PIEG), (3.92, dict(gv=(26, 0, 0))), (4.28, INCL), (TOCCA1 - .06, dict(cuscino=1.1)), (TOCCA1, con(senza(D.MENTO, "cuscino", "testa"), testa=(71, 559, 4.6))), (TOCCA1 + .13, dict(testa=(70, 541, 3.2))), (TOCCA1 + .20, dict(cuscino=0.)), (TOCCA1 + .28, dict(testa=(70, 555, 4.2))), (TOCCA1 + .44, dict(testa=D.DORME["testa"])),
           (DURA1, senza(D.DORME, "testa", "cuscino")))


def scena1(t, s, acc=None):
    posa(t, S1(s), quale(s, (0, OC), (.34, CH), (1.66, OC), (1.98, CH), (2.44, OC), (2.98, CH)), "guscio_sbadiglio" if .46 < s < 1.46 else "bocca_chiusa", acc)


# --- scena 2: dorme ------------------------------------------------------------------------------------------------------
RESPIRO = 3.4


def fiato(s):
    """0 fuori, 1 dentro: dentro in 1,4 s, fuori in 2."""
    s = s % RESPIRO; return morb(s / 1.4) if s < 1.4 else 1 - morb((s - 1.4) / 2.0)


def respira(s, forza=1.):
    """Respira tutta: il guscio si alza poco e gira appena, la testa lo segue tre decimi dopo, la sciarpa resta a terra. Parte e finisce a zero; forza: solo del primo fiato."""
    q = lambda x: 0. if x < 0 else fiato(x) * (forza if x < RESPIRO else 1.); b, h = q(s), q(s - .28); d = D.DORME; return con(d, gc=(d["gc"][0] + 2 * b, d["gc"][1] - 12 * b), piega=d["piega"] - .53 * b, testa=(d["testa"][0], d["testa"][1] - 6 * h, d["testa"][2] - .5 * h), coda=(d["coda"][0], d["coda"][1], d["coda"][2] - 2 * b))


ZX, ZY = 888, 1009                                         # da dove escono le z: accanto al muso


def zeta(t, s, da=0., fino=1e9, quanto=1.):
    passo, vita = RESPIRO / 2, 2.8; i0 = int(np.floor(s / passo))
    for i in range(i0 - 2, i0 + 1):
        n = i * passo + .5
        if n < da or n > fino or not 0 <= s - n < vita:
            continue
        u = (s - n) / vita; op = lim(u / .10) * (1 - morb(tra(u, .70, 1))); k = mix(.62, 1.35, via(u * .9)); t.metti("zeta", M(ZX + 190 * u + 24 * np.sin(2 * np.pi * (u * 1.25 + .1)), ZY - 520 * u ** .92) @ M(0, 0, 7 * np.sin(2 * np.pi * u)), cx=0, cy=0, scala=k, op=op * quanto)


def scena2(t, s, z0=0., fino=1e9, sospiro=True, acc=None):
    """Il primo fiato e' il sospiro: piu' grande degli altri."""
    posa(t, respira(s, 1.9 if sospiro else 1.), CH, "bocca_parla" if sospiro and 1.45 < s < 2.05 else "bocca_chiusa", acc); zeta(t, s, z0, fino)


# --- scena 3: la tocchi --------------------------------------------------------------------------------------------------
APRE, CHIUDE, DURA3 = .16, 1.98, 2.70


def scena3(t, s, acc=None):
    """Alza appena la testa, apre un occhio, borbotta, richiude. Il guscio non si muove."""
    u = (1 - mol(s - .05, 1.9, 9) if s > .05 else 0.) if s < CHIUDE else 1 - cade(tra(s, CHIUDE, CHIUDE + .26)); z = s - CHIUDE - .26; r = 5 * np.exp(-9 * z) * np.sin(2 * np.pi * 3.2 * z) if z > 0 else 0.; b = V.parla(s - .45); d = D.DORME["testa"]; m = 1.6 if b != "bocca_chiusa" and s < CHIUDE else 0.
    posa(t, con(D.DORME, testa=(d[0] - 3 * u, d[1] - 19 * u - m - abs(r), d[2] - 3.4 * u)), dict(s=OC, d=CH) if APRE <= s < CHIUDE else CH, b, acc)


# --- scena 4: la mattina -------------------------------------------------------------------------------------------------
ALZA, DURA4 = 2.30, 4.40
_m = D.MENTO; STIRA = con(_m, testa=(80, 531, -2.5), gc=(350, 1064), piega=91., bv=(-40, 334, 60), bl=(150, 452, -68), coda=(-120, 84, 9), capo=(542, 1249, 85))
S4 = _fila((0, D.DORME), (.30, solo(D.DORME, "bv", "bl", "gv", "piega", "gc", "coda", "capo", "cuscino")), (.34, dict(testa=(70, 544, 3.))), (.80, senza(con(_m, testa=(70, 552, 4.)), "cuscino")), (1.30, STIRA), (1.74, con(STIRA, testa=(82, 528, -3.2), piega=92., gc=(350, 1060))),
           (2.08, con(_m, cuscino=0., testa=(70, 553, 4))), (ALZA - .02, dict(testa=(71, 558, 4.6), cuscino=0.)), (ALZA + .10, dict(cuscino=1.1)), (ALZA + .02, solo(_m, "piega", "gc", "bv", "bl", "gv", "gl", "busto", "fascia", "capo", "sotto", "ombra", "coda")),
           (2.90, con(INCL, testa=(84, 312, 7.5))), (3.12, dict(gv=(26, 0, 0))), (3.34, con(PIEG, testa=(22, 112, 3))), (3.72, piedi((0, -13, -1.6), (-5, -8, -3.5), (0, 0, 12), (0, 0, -14), 8, cuscino=1.6)), (3.94, piedi((0, 5, .6), (2, 4, 1.6), (0, 0, -3), (0, 0, 3), -4, cuscino=1.6)), (4.16, piedi((0, -2, -.2), (0, -1, -.4), (0, 0, 1), (0, 0, -1), 1, cuscino=1.6)), (DURA4, RIPOSO))


def scena4(t, s, acc=None):
    if s > DURA4:
        veglia(t, s - DURA4, acc=acc); return
    p = S4(s); tr = np.sin(2 * np.pi * 11 * s) * (tra(s, 1.18, 1.30) - tra(s, 1.62, 1.74)); x, y, r = p["testa"]; p = con(p, testa=(x, y + 1.2 * tr, r), gc=(p["gc"][0], p["gc"][1] + 1.4 * tr))
    posa(t, p, quale(s, (0, CH), (.36, OC), (.60, CH), (.68, OC), (.98, CH), (1.92, OC), (2.20, CH), (2.28, OC), (3.60, "felice"), (4.12, OC)), "guscio_sbadiglio" if 1.06 < s < 1.80 else "bocca_felice" if 3.52 < s < 4.30 else "bocca_chiusa", acc)


# --- in piedi, com'e' oggi -----------------------------------------------------------------------------------------------
def veglia(t, s, quanto=1., acc=None):
    r = V.respiro_in_piedi(s, quanto); posa(t, piedi(r["busto"], r["testa"], r["bv"], r["bl"], r["coda"], cuscino=1.6), "chiuso" if 1.9 < s < 2.0 else OC, "bocca_chiusa", acc)
