"""Icona della 2.0: Slo dalle spalle in su, sorride. Livelli per Icon Composer e PNG 1024.
Uso: python icona.py <volto> <uscita>"""
import json, os, sys
import numpy as np
from PIL import Image
import slo as SL
V, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)
N = 1024


def slo(k, ox, oy, c=None):
    s = SL.Slo(V, k, ss=2)
    r = s.rendi({("ombra", "op"): 0.0, **(c or {})}, N, N, ox, oy)
    if r.shape[0] != N:
        r = r.reshape(N, 2, N, 2, 4).mean((1, 3))
    return r


def h(s):
    return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)]) / 255.0


CHIARA, SCURA = ("D3E8A2", "86B552"), ("3E4884", "141A44")     # prato di giorno, cielo di notte (alto, basso)


def fai():
    k = 1.12
    r = slo(k, 540 - 42.5 * k, 100 + 1225 * k, {("bocca", "forma"): 3})
    a = r[..., 3:4]
    d = os.path.join(OUT, "AppIcon.icon")
    os.makedirs(os.path.join(d, "Assets"), exist_ok=True)
    nud = np.where(a > 1e-4, r[..., :3] / np.maximum(a, 1e-4), 0)
    Image.fromarray((np.dstack([nud, a]) * 255 + .5).clip(0, 255).astype(np.uint8)).save(os.path.join(d, "Assets", "slo.png"), optimize=True)
    col = lambda x: "srgb:%.5f,%.5f,%.5f,1.00000" % tuple(h(x))
    fondo = lambda c: {"linear-gradient": [col(c[0]), col(c[1])], "orientation": {"start": {"x": .5, "y": 0}, "stop": {"x": .5, "y": 1}}}
    doc = {"fill-specializations": [{"value": fondo(CHIARA)}, {"appearance": "dark", "value": fondo(SCURA)}],
           "groups": [{"name": "Slo", "layers": [{"name": "slo", "image-name": "slo.png", "glass": False}],
                       "specular": False, "shadow": {"kind": "neutral", "opacity": 0.35}, "translucency": {"enabled": False, "value": 0.0}}],
           "supported-platforms": {"squares": "shared"}}
    json.dump(doc, open(os.path.join(d, "icon.json"), "w"), indent=2)
    y = (np.arange(N) / (N - 1.0))[:, None, None]
    for nome, c in (("chiara", CHIARA), ("scura", SCURA)):
        bg = h(c[0]) * (1 - y) + h(c[1]) * y
        Image.fromarray(((r[..., :3] + (1 - a) * bg) * 255 + .5).clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "icona-%s-1024.png" % nome), optimize=True)
    g = (r[..., :3] * [.2126, .7152, .0722]).sum(2, keepdims=True)                       # colorata: grigi, la tinta la mette iOS
    bg = (h("2B2B2B") * (1 - y) + h("0F0F0F") * y)
    Image.fromarray(((g + (1 - a) * bg) * 255 + .5).clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "icona-colorata-1024.png"), optimize=True)


if __name__ == "__main__":
    fai()
