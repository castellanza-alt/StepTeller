"""Mette in fila dei PNG: python foglio.py uscita.png altezza colonne file..."""
import sys
from PIL import Image
o, h, c, f = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = [Image.open(x).convert("RGB") for x in f]
ims = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in ims]
w = max(i.width for i in ims)
r = -(-len(ims) // c)
t = Image.new("RGB", (c * (w + 12) + 12, r * (h + 12) + 12), (30, 30, 30))
for k, i in enumerate(ims):
    t.paste(i, (12 + k % c * (w + 12), 12 + k // c * (h + 12)))
t.save(o)
