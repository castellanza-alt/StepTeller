"""Le parti morbide degli accessori (piume, orecchio) arrivano un attimo dopo la testa (T-077): una molla smorzata tirata dal movimento vero
della testa in ogni animazione. Niente cifre a mano: si legge la scena, si calcola, si scrivono i gradi per fotogramma."""
import xml.etree.ElementTree as ET
import numpy as np


def moto(scena):
    """nome -> (gira, x, y, ciclo): giro totale della testa (rad) e posizione (px di Slo), un valore per fotogramma."""
    r = ET.parse(scena).getroot(); par = {c: p for p in r.iter() for c in p}; q = next(e for e in r.iter("Node") if e.get("name") == "testa"); cat = []
    while q.tag == "Node":
        cat.append(q); q = par[q]
    cat = [c for c in cat if c.get("name") in ("testa", "busto", "figura")]; o = {}
    for a in r.iter("LinearAnimation"):
        n = int(a.get("duration")); f = np.arange(n + 1); v = {}
        for ko in a.findall("KeyedObject"):
            for kp in ko:
                if kp.get("propertyKey") not in ("13", "14", "15"):
                    continue
                v[ko.get("objectId"), kp.get("propertyKey")] = np.interp(f, [int(k.get("frame")) for k in kp], [float(k.get("value")) for k in kp])
        if (cat[0].get("id"), "15") in v:
            g = lambda c, p, s: v.get((c.get("id"), p), np.full(n + 1, float(c.get(s, "0")))); rot = np.zeros(n + 1); x = np.zeros(n + 1); y = np.zeros(n + 1)
            for c in cat:                                # dalla testa in su: ogni nodo gira e sposta quello che tiene
                w = g(c, "15", "rotation"); x, y = x * np.cos(w) - y * np.sin(w) + g(c, "13", "x"), x * np.sin(w) + y * np.cos(w) + g(c, "14", "y"); rot += w
            o[a.get("name")] = rot, x, y, a.get("loopValue") == "loop"
    return o


def molla(scena, verso, leva, periodo, smorza=.22, forza=1.6, brezza=0.0, scatti={}, tetto=13.0):
    """Funzione per Pezzo(gira=): verso = direzione della parte (dx, dy), leva = quanto e' lunga (px), periodo in secondi, brezza in gradi;
    scatti = {animazione: [fotogrammi]}: un colpetto d'orecchio."""
    m = moto(scena); d = np.array(verso, float) / np.hypot(*verso); w0 = 2 * np.pi / periodo; fatte = {}
    for nm, (rot, x, y, ciclo) in m.items():
        n = len(rot) - 1; giri = 4 if ciclo else 1; u = lambda v: np.concatenate([v[:-1]] * giri + [v[-1:]]) if ciclo else v
        def acc(v):
            s = u(v) if ciclo else np.r_[np.full(8, v[0]), v, np.full(8, v[-1])]; k = np.array([1, 4, 6, 4, 1]) / 16; s = np.convolve(np.pad(s, 2, mode="edge"), k, "valid"); q = np.gradient(np.gradient(s)) * 3600; return q if ciclo else q[8:-8]
        ax, ay, ar = acc(x), acc(y), acc(rot); t = np.arange(len(ax)); th, om, o = 0.0, 0.0, []; f = -ar * forza + (d[0] * -ay - d[1] * -ax) / leva * forza
        for s in scatti.get(nm, ()):
            f = f + sum(np.where((t % n >= s + e) & (t % n < s + e + 3), c, 0) for e, c in ((0, 330.0), (13, 260.0)))
        for i in t:
            for _ in range(8):
                om += (f[i] - w0 ** 2 * th - 2 * smorza * w0 * om) / 480; th += om / 480
            o.append(th)
        o = np.degrees(np.array(o)[-(n + 1):])
        if ciclo:
            o[-1] = o[0]; c = max(1, round(n / 150)); o = o + brezza * (.7 * np.sin(2 * np.pi * c * np.arange(n + 1) / n) + .3 * np.sin(2 * np.pi * (2 * c + 1) * np.arange(n + 1) / n))
        else:
            o = o * np.clip((n - np.arange(n + 1)) / 14.0, 0, 1)
        fatte[nm] = tetto * np.tanh(o / tetto)
    return lambda nome: fatte.get(nome)
