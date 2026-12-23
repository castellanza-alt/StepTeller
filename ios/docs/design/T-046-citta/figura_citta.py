"""Slo com'e' nell'app (T-046): pezzi di oggi, canali esatti di slo.riv (slo_sola.py), stati con la stessa dissolvenza, piu' la sciarpa."""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(QUI, p) for p in ("../T-041-mondo", "../T-037-primo-avvio/animato", "../T-036-concetto/rive/slo-in-piedi", "../T-039-neat-2/sorgenti")]
import numpy as np
import slo_sola as SS

OGGI = "/Volumes/SSD/Temp/NEAT/t041/slo/oggi"
STATI = {}
for _n in ("fermo", "passo", "corsa", "esulta"):
    _c, _D, _ciclo = getattr(SS, _n)()
    STATI[_n] = (_c, _D, _ciclo)
VOLTI = 0.24                                             # dissolvenza fra due stati, come nella macchina di Rive


def base(k):
    return SS.z(k)


def canali(stato, t):
    """I canali di uno stato a t secondi dall'ingresso; interpolati, perche' Rive li legge a tempo vero."""
    c, D, ciclo = STATI[stato]; f = t * 60; f = f % D if ciclo else min(max(f, 0), D); i = int(f); u = f - i; j = min(i + 1, D); o = {}
    for k, v in c.items():
        o[k] = float(v[i]) if isinstance(k, str) else float(v[i] * (1 - u) + v[j] * u)
    return o


def misto(a, b, u):
    o = {}
    for k in set(a) | set(b):
        if isinstance(k, str):
            o[k] = (a if u < .5 else b).get(k, 0); continue
        z = base(k); o[k] = a.get(k, z) * (1 - u) + b.get(k, z) * u
    return o


def per_figura(c):
    """Dai canali di Rive (vista: 0 aperti, 1 chiusi, 2 felici; bocca: forma) a quelli di Slo.rendi."""
    o = {k: v for k, v in c.items() if not isinstance(k, str)}
    v, b = int(round(c.get("vista", 0))), int(round(c.get("bocca", 0)))
    o["occhi", "ap"] = 1.0 if v == 0 else 0.0; o["occhi", "felice"] = float(v == 2); o["bocca", "forma"] = b
    return o


import cv2
import slo as SL
from figura import Figura


class SloCitta(Figura):
    """La figura di oggi, resa a grandezza finale; `capo`: angoli della sciarpa, None senza sciarpa."""
    def __init__(self, cart, scala, luce="giorno", ss=2):
        super().__init__(cart, scala, luce, ss); self.luce = luce

    def rendi(self, c, W, H, ox, oy, capo=None):
        import sciarpa as SC
        SC.LUCE[0] = np.array(SC.TINTE[self.luce], np.float32)
        g = lambda n, p: c.get((n, p), 1.0 if p in ("sx", "sy", "op") else 0.0)
        ss = self.ss; Wb, Hb = W * ss, H * ss; o = np.zeros((Hb, Wb, 4), np.float32); M, T0, AN = SL.M, SL.TERRA, SL.ANCHE
        base_ = np.array([[self.k, 0, ox * ss - self.k * T0[0]], [0, self.k, oy * ss - self.k * T0[1]], [0, 0, 1]])
        nodo = lambda n, p, pp, P: P @ M(p[0] - pp[0] + g(n, "x"), p[1] - pp[1] + g(n, "y"), g(n, "rot"), g(n, "sx"), g(n, "sy"))
        def disegna(nome, P, op=1.0, perno=(0, 0)):
            if op <= .002:
                return
            a, cx, cy, w, h = self.img[nome]; A = base_ @ P @ M(cx - perno[0], cy - perno[1]) @ np.array([[1 / self.k, 0, -w / 2], [0, 1 / self.k, -h / 2], [0, 0, 1]])
            q = cv2.warpAffine(a, A[:2], (Wb, Hb), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * op; o[:] = q + o * (1 - q[..., 3:])
        pr = self.perno; O = np.eye(3)
        disegna("ombra", O @ M(pr["ombra"][0] + g("ombra", "x"), pr["ombra"][1], 0, g("ombra", "sx"), g("ombra", "sy")), g("ombra", "op"), pr["ombra"])
        F = O @ M(T0[0] + g("figura", "x"), T0[1] + g("figura", "y"), g("figura", "rot"), g("figura", "sx"), g("figura", "sy"))
        pez = lambda n, P, pp: disegna(n, nodo(n, pr[n], pp, P), 1, pr[n])
        pez("gamba_l", F, T0); B = nodo("busto", AN, T0, F); pez("coda", B, AN); pez("braccio_l", B, AN); disegna("corpo", B, 1, AN)
        AB = base_ @ B @ M(-AN[0], -AN[1])                  # la sciarpa sta col busto
        if capo is not None:
            SC.disegna_capo(o, AB, capo)
        pez("braccio_v", B, AN)
        if capo is not None:
            SC.disegna_fascia(o, AB)
        pt = pr["testa"]; T = nodo("testa", pt, AN, B); disegna("testa", T, 1, pt)
        if capo is not None:
            SC.tratto(o, SC.mento(*self.img["testa"]), base_ @ T @ M(-pt[0], -pt[1]), SC.CONTORNO)
        disegna(SL.BOCCHE[int(round(g("bocca", "forma")))], T @ M(g("bocca", "x"), g("bocca", "y")), 1, pt)
        ap, fel = c.get(("occhi", "ap"), 1.0), g("occhi", "felice") > .5
        for s in ("s", "d"):
            po = pr["occhio_" + s]
            if ap > SL.SOGLIA_CHIUSI:
                disegna("occhio_" + s, T @ M(po[0] - pt[0] + g("occhio_" + s, "x"), po[1] - pt[1] + g("occhio_" + s, "y"), 0, 1, ap), 1, po)
            else:
                disegna(("felice_" if fel else "chiuso_") + s, T @ M(.4 * g("occhio_" + s, "x"), 0), 1, pt)
        pez("gamba_v", F, T0)
        return cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA) if ss > 1 else o
