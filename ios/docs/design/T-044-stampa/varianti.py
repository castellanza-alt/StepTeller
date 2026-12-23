"""T-044: rende P1..P5 (stesso cielo dello 04, mondo sempre piu' semplice) sulla A, la tavola 2 x 3 con lo 04 di oggi per confronto, i contrasti misurati sui pixel e i pesi.
python varianti.py [--tavola]      Le sei di prima (4A..4F, chiuse) restano in pop.js: si rendono con pagina.py A:4E uscita.png"""
import io, os, sys
from collections import Counter
from PIL import Image
sys.dont_write_bytecode = True
from nove import O, nome, rendi, tavola
from tavola import con
POP = (("P1", "Ripulito"), ("P2", "Disegnato"), ("P3", "A onde"), ("P4", "Quasi vuoto"), ("P5", "Di notte"))
OGGI = "stile-04-pop-psichedelico.png"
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
        for n, t in POP: rendi("A:" + n, f(n, t), dict(foglie=-250))      # le foglie un po' piu' a destra: una copriva la punta della pagoda
    tavola("STESSO CIELO, MENO DETTAGLI", [(OGGI, "04", "Com'è oggi")] + [(f(n, t), n, t) for n, t in POP], 2, "pop/T-044-pop-semplificare.jpg", W=1800)
    peso = lambda k: len((Image.open(O + "pezzi/pop/%s.png" % k).save(b := io.BytesIO(), "WEBP", lossless=True), b.getvalue())[1]) / 1048576
    print("mattonella del cielo: giorno %.2f MB, notte %.2f MB, pannello di notte %.2f MB" % (peso("cielo"), peso("cielo-notte"), peso("pannello-notte")))
    for n, t in (("04", "di oggi"),) + POP:
        q = Image.open(O + (OGGI if n == "04" else f(n, t))).convert("RGB"); p = 0; D = O + "pezzi/" + n + "/"
        for i in sorted(os.listdir(D)) if os.path.isdir(D) else ():
            b = io.BytesIO(); Image.open(D + i).save(b, "WEBP", quality=88, method=4); p += len(b.getvalue())
        r = []
        for k, b in BOX.items(): c = colori(q, b, 3); r.append("%s %s su %s = %.1f (terzo %s)" % (k, hexa(c[1]), hexa(c[0]), con(hexa(c[1]), hexa(c[0])), hexa(c[2]) if len(c) > 2 else "-"))
        print(n, q.size, "%.2f MB" % (p / 1048576), "|", " | ".join(r))
