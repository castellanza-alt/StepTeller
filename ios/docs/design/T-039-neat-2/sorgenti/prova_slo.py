"""(La scena delle prove ha il fondo magenta FF00FF: slo_sola.py ... FF00FF.) Fotogrammi di slo.riv negli stati e nei passaggi, e prova dei comandi dati uno sull'altro. Uso: python prova_slo.py <scena> <cartella>"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
from riprendi_b import scatta, argomenti
S, C = sys.argv[1:3]
os.makedirs(C, exist_ok=True)
EX = ThreadPoolExecutor(10)


def foto(casi):
    def u(q):
        n, (p, ev, F) = q
        f = os.path.join(C, n + ".png")
        scatta(S, f, argomenti(p, ev, F))
        a = np.asarray(Image.open(f).convert("RGBA")).copy()
        a[..., 3] = np.where((a[..., 0] > a[..., 1].astype(int) + 60) & (a[..., 2] > a[..., 1].astype(int) + 60), 0, 255)   # magenta, anche sotto l'ombra
        return Image.fromarray(a)
    return list(EX.map(u, casi))


def foglio(nome, casi, col=8, lato=240):
    im = foto([("%s_%02d" % (nome, i), c[1:]) for i, c in enumerate(casi)])
    o = Image.new("RGB", (col * lato, -(-len(im) // col) * lato), (222, 232, 184))
    for i, a in enumerate(im):
        a = a.resize((lato, lato))
        o.paste(a, (i % col * lato, i // col * lato), a)
        ImageDraw.Draw(o).text((i % col * lato + 4, i // col * lato + 3), casi[i][0], fill=(160, 0, 0))
    o.save(os.path.join(C, "_%s.png" % nome))
    return im


stati = []
for l in (0, 1, 2):
    stati.append(("fermo l%d" % l, ["luce=%d" % l], [], 40))
stati += [("cammina %d" % f, ["cammina=true"], [], f) for f in (60, 66, 72, 78, 84, 90)]
stati += [("corre %d" % f, ["cammina=true", "corre=true"], [], f) for f in (60, 64, 68, 72, 76, 80, 84)]
stati += [("saluta %d" % f, [], [(10, "saluta=1")], 10 + f) for f in (20, 40, 60, 80, 120, 150)]
stati += [("esulta %d" % f, [], [(10, "esulta=1")], 10 + f) for f in (8, 16, 24, 30, 38, 46, 60, 74, 100, 126)]
stati += [("tocco %d" % f, [], [(10, "tocco=1")], 10 + f) for f in (5, 12, 20, 28, 40, 48, 60, 76)]
stati += [("dorme n %d" % f, ["dorme=true", "luce=2"], [], f) for f in (90, 160, 230, 300)]
stati += [("parla %d" % f, ["parla=true"], [], f) for f in (12, 20, 28, 36)]
stati += [("annuisce %d" % f, [], [(10, "annuisce=1")], 10 + f) for f in (8, 14, 22)]
I = foglio("stati", stati)
bordi = [stati[k][0] for k, i in enumerate(I) if np.asarray(i)[..., 3][[0, 1, -1, -2]].any() or np.asarray(i)[..., 3][:, [0, 1, -1, -2]].any()]
print("tocca i bordi:", bordi)

# comandi uno sull'altro: dopo un po' la scena deve essere nello stato chiesto per ultimo, e lo scatto si deve vedere
rif = dict(zip(("fermo", "cammina", "corre", "dorme"), foto([("r%d" % i, (p, [], 1200)) for i, p in enumerate(
    ([], ["cammina=true"], ["cammina=true", "corre=true"], ["dorme=true"]))])))
A = lambda im: np.asarray(im.convert("RGBA")).astype(int)


def tipo(casi):
    """In che stato e': confronta due istanti con le pose tipiche (gambe che si muovono, piedi staccati, occhi chiusi)."""
    seq = foto([("c_%s_%d" % (n, k), (p, ev, F + k)) for n, (p, ev, F) in casi for k in (0, 7, 13, 20)])
    out = []
    for i in range(len(casi)):
        a = [A(x) for x in seq[i * 4:i * 4 + 4]]
        gambe = max(np.abs(a[0][430:512] - x[430:512]).max(-1).__gt__(60).sum() for x in a[1:])
        piedi = max(512 - np.where((x[..., 3] > 250).any(1))[0].max() for x in a)
        zz = max((x[20:200, 380:, 3] > 200).sum() for x in a)
        out.append("corre" if piedi > 8 else "dorme" if zz > 60 else "cammina" if gambe > 700 else "fermo")
    return out


prove = []
for d in (1, 3, 8, 14, 20, 40):
    prove += [("fermo>cam>fermo %d" % d, [], [(30, "cammina=true"), (30 + d, "cammina=false")], "fermo"),
              ("cam>fermo>cam %d" % d, ["cammina=true"], [(30, "cammina=false"), (30 + d, "cammina=true")], "cammina"),
              ("cam>corre>cam %d" % d, ["cammina=true"], [(30, "corre=true"), (30 + d, "corre=false")], "cammina"),
              ("fermo>corre %d" % d, [], [(30, "cammina=true"), (30 + d, "corre=true")], "corre"),
              ("dorme>sveglia %d" % d, ["dorme=true"], [(30, "dorme=false"), (30 + d, "cammina=true")], "cammina"),
              ("esulta mentre cam %d" % d, [], [(30, "cammina=true"), (30 + d, "esulta=1")], "cammina"),
              ("esulta poi dorme %d" % d, [], [(30, "esulta=1"), (30 + d, "dorme=true")], "dorme"),
              ("saluta poi cam %d" % d, [], [(30, "saluta=1"), (30 + d, "cammina=true")], "cammina")]
r = tipo([("p%d" % i, (p, ev, 330)) for i, (n, p, ev, _) in enumerate(prove)])
male = [(n[0], x) for n, x in zip(prove, r) if x != n[3]]
print(len(prove), "prove di stato, sbagliate:", male)
# scatti: 38 fotogrammi dopo «esulta» i piedi sono in aria, qualunque cosa succeda prima
sc = []
for d in range(0, 26, 2):
    for a, b in (("cammina=true", "esulta=1"), ("saluta=1", "esulta=1"), ("tocco=1", "esulta=1"), ("dorme=true", "esulta=1")):
        sc.append(("%s poi esulta +%d" % (a, d + 1), [], [(30, a), (31 + d, b)], 31 + d + 28))
F = foto([("s%d" % i, c[1:]) for i, c in enumerate(sc)])
persi = [c[0] for c, x in zip(sc, F) if 512 - np.where((A(x)[..., 3] > 250).any(1))[0].max() < 25]
print(len(sc), "scatti, persi:", persi)
