"""I piani lontani di Venezia (T-089): `citta` (la riva di la', bassa), `monte` (la laguna con le isole) e `campanile`, il monumento che si vede tutto il giorno.
python lontano_venezia.py [luci] -> t089/venezia/{citta,monte,campanile}-<luce>.png. I disegni sono quelli di T-077 (`venezia_t077.py`), rimontati a un'altra misura. Tutto inventato."""
import inspect, os, sys
sys.dont_write_bytecode = True
import numpy as np
import venezia_t077 as V
from fogli import rendi, scrivi, accendi, T
K, Y = .66, V.ACQUA_Y
LARGA, ALTA, PIEDE = 236.0, 302.0, 296.0                                                # il monumento, in punti: il campanile sta nel mezzo


def riva(larga=1413, basso=603):
    """I palazzi di T-077 piu' piccoli e di tre piani al massimo: sopra si vede il campanile."""
    f = V.Foglio(7); x = -10.0; muri, vuoti = [], []; i = 0
    while x < larga:
        tipo, w, k = V.FILA[(i * 5) % len(V.FILA)]; i += 1; w = w * K
        if tipo == "p": k = dict(k, piani=min(k.get("piani", 2), 3 if i % 3 else 2)); muri.append((x, w, k))
        else: vuoti.append((x, w, tipo))
        x += w
    def misura(x, w, disegna):
        v = V.Foglio(int(x) % 89 + 3); disegna(v); t = '<g transform="translate(%.2f %.2f) scale(%.2f)">%%s</g>' % (x, Y * (1 - K), K); q = "".join(v.g).replace('id="p', 'id="r%dp' % (int(x) + 20)).replace("url(#p", "url(#r%dp" % (int(x) + 20)); f.g.append(t % q); f.l.append(t % "".join(v.l))
    for x, w, tipo in vuoti:
        if tipo == "ponte": misura(x, w, lambda v: V.ponte(v, 0, w / K))
    for x, w, k in muri: misura(x, w, lambda v: V.palazzo(v, 0, w / K, **k))
    V.acqua(f, 0, larga, basso, riflessi=[(x, w, V.MURI[k["muro"]][0]) for x, w, k in muri])
    for x, w, k in muri: f.p("M%.2f %.2fh%.2f" % (x, Y - .6, w), w=1.6, col="#5e8a6c", opacity=.75)
    for x, w, tipo in vuoti: [V.palo(f, x + q, Y + 6, 19, ("#d8392c", "#2a62c4")[int(x) % 2]) for q in (-4, w + 4)]
    for x, y, L, v in ((92, 470, 66, 1), (268, 452, 54, 1), (420, 482, 74, -1), (640, 458, 58, 1), (858, 444, 60, 1), (1010, 476, 70, -1), (1118, 446, 56, -1), (1290, 466, 64, 1)):
        V.gondola(f, x, y, L, v); V.palo(f, x + v * L * .36, y + 2, 25 + (y - Y) * .25, "#2a62c4"); V.palo(f, x - v * L * .62, y + 1, 23 + (y - Y) * .25, "#d8392c")
    return "".join(f.g), "".join(f.l)


def monumento():
    """Campanile rosa, cupola di piombo e torre sottile di `V.grande`, ingranditi e senza le case ai piedi."""
    s = inspect.getsource(V.grande); s = s[:s.index("    # le case sull'acqua")] + "    return f\n"; q = dict(vars(V)); exec(s, q); f = q["grande"](); n = len(f.g); m = LARGA / 2
    p = lambda corpo, cx, k, X: '<g transform="translate(%.2f %.2f) scale(%.3f) translate(%.2f -404)">%s</g>' % (X, PIEDE, k, -cx, corpo); parti = lambda e: (p(e[0], 338, 1.12, m - 82), p(e[1], 477, 1.20, m + 74), p("".join(e[2:]), 430, 1.58, m))
    return "".join(parti(f.g)), "".join(parti(f.l if len(f.l) > 2 else ["", "", ""]))


if __name__ == "__main__":
    os.makedirs(T + "venezia", exist_ok=True); g, l = riva(); A, AL = rendi(g, "vriva", 1413), rendi(l, "vriva-l", 1413); g, l = V.laguna(); F, FL = rendi(g, "vlaguna", 846.333), rendi(l, "vlaguna-l", 846.333); g, l = monumento(); W, WL = [rendi(x, "vcamp%d" % i, LARGA)[:round(ALTA * 3)] for i, x in enumerate((g, l))]
    for q in sys.argv[1:] or ["giorno"]:
        scrivi(accendi(A, AL, q, .50, .13), "citta-" + q, T + "venezia/"); z = accendi(F, FL, q, 1, .24, "A9D2F2"); z[1500:] = 0; scrivi(z, "monte-" + q, T + "venezia/"); scrivi(accendi(W, WL, q, .50, .07, "A9D2F2"), "campanile-" + q, T + "venezia/"); print(q, flush=True)
