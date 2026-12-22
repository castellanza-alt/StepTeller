"""Tutta la striscia lunga del mondo, una luce per riga, dai file per l'app. Uso: python striscia.py <mondo> <uscita.png>"""
import json, os, sys
import numpy as np
from PIL import Image
C, OUT = sys.argv[1:3]
J = json.load(open(os.path.join(C, "mondo.json")))
Z, H, Y0 = 2, 330, 290
W = J["larghezza_totale"]
CIELO = {"giorno": ("FFF4E4", "FDEDD9"), "sera": ("EFB49A", "E9A08E"), "notte": ("2A336C", "3E4884")}
righe = []
for l in J["luci"]:
    a, b = (np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float) for c in CIELO[l])
    t = np.linspace(0, 1, H * Z)[:, None, None]
    o = Image.fromarray(np.broadcast_to(a + (b - a) * t, (H * Z, W * Z, 3)).astype(np.uint8)).convert("RGBA")
    o.paste(J["prato_sotto"][l], (0, (Y0 + 20) * Z, W * Z, H * Z))

    def metti(n, X=0):
        q = J["luci"][l][n]
        for p in q["pezzi"]:
            im = Image.open(os.path.join(C, p["file"])).convert("RGBA")
            x, y = round((X + p["x"] - J["x_da"]) * Z), round((q["y"] + Y0) * Z)
            s = Image.new("RGBA", o.size)
            s.paste(im, (x, y))
            o.alpha_composite(s)
    for n in ("colline_lontane", "colline_vicine", "primo_piano", "pale"):
        metti(n)
    for x, n in zip(J["tappe"]["3"], J["oggetti_tappe"]["3"]):
        metti(n, x + J["oggetto_dx"])
        metti("gagliardetto_bianco", x + J["gagliardetto_dx"])
    metti("asta", J["bandierina_x"])
    metti("bandiera", J["bandierina_x"])
    for i in range(1, 9):
        metti("fiori_%d" % i)
    righe.append(o)
f = Image.new("RGB", (W * Z, H * Z * len(righe)))
for i, r in enumerate(righe):
    f.paste(r.convert("RGB"), (0, i * H * Z))
f.save(OUT)
