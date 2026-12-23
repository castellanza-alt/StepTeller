"""T-044: rende le sei varianti dello 04 Pop sulla A, la tavola 2 x 3, i contrasti (misurati sui pixel delle immagini) e i pesi.  python varianti.py [--tavola]"""
import io, os, sys
from collections import Counter
from PIL import Image
sys.dont_write_bytecode = True
from nove import O, nome, rendi, tavola
from tavola import con
POP = (("4A", "Più ordinata"), ("4B", "Coi nostri colori"), ("4C", "Anni Settanta"), ("4D", "Al massimo"), ("4E", "Mondo a forme"), ("4F", "Di notte"))
f = lambda n, t: "pop/" + n + "-" + t.lower().replace("ù", "u").replace(" ", "-") + ".png"
# riquadri in punti: targa dei giorni, fumetto, numero, strada fatta
BOX = dict(targa=(31, 70, 181, 113), fumetto=(39, 317, 223, 365), numero=(31, 638, 241, 725), strada=(40, 762, 196, 784))
hexa = lambda c: "%02X%02X%02X" % c
lontani = lambda a, b: sum(abs(x - y) for x, y in zip(a, b)) > 60


def colori(q, box, n):
    """I colori pieni piu' presenti nel riquadro, dal piu' esteso: le sfumature dei bordi non contano."""
    c = Counter(q.crop([v * 3 for v in box]).getdata()); out = []
    for k, _ in c.most_common(60):
        if all(lontani(k, o) for o in out): out.append(k)
        if len(out) == n: break
    return out


if __name__ == "__main__":
    os.makedirs(O + "pop", exist_ok=True)
    if "--tavola" not in sys.argv:
        for n, t in POP: rendi("A:" + n, f(n, t))
    tavola("POP, SEI VARIANTI", [(f(n, t), n, t) for n, t in POP], 2, "pop/T-044-pop-sei-varianti.jpg", W=1800)
    for n, t in POP:
        q = Image.open(O + f(n, t)).convert("RGB"); p = 0; D = O + "pezzi/" + n + "/"
        for i in sorted(os.listdir(D)) if os.path.isdir(D) else ():
            if n == "4D" and i[:-4] in ("monte", "colline"): continue
            b = io.BytesIO(); Image.open(D + i).save(b, "WEBP", quality=88, method=4); p += len(b.getvalue())
        r = []
        for k, b in BOX.items(): c = colori(q, b, 3); r.append("%s %s su %s = %.1f (terzo %s)" % (k, hexa(c[1]), hexa(c[0]), con(hexa(c[1]), hexa(c[0])), hexa(c[2]) if len(c) > 2 else "-"))
        print(n, q.size, "%.2f MB" % (p / 1048576), "|", " | ".join(r))
