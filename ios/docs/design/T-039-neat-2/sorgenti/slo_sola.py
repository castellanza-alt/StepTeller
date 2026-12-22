"""slo.riv: solo Slo, fondo trasparente, comandata dall'app (T-039). Stessi pezzi, giunture e camminata di T-037.

Uso: python slo_sola.py <tmp di T-037> <cartella rive> [colore di fondo, solo per le prove]   poi  rive <cartella> --verify ; rive <cartella> --once
PYTHONPATH: T-037-primo-avvio/animato e T-036-concetto/rive/slo-in-piedi.

Tavola 560 x 560 = 280 x 280 punti. Piedi a (140, 256) punti. Ingressi (modello di dati «Slo»):
  luce 0 giorno, 1 sera, 2 notte · cammina, corre, dorme, parla si/no · saluta, esulta, annuisce, tocco scatti.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
import anima, camminata
import regia_b as R
import rive_avvio as A
from anima import curva, gobba, battito, ease, segue
from rml import El

LATO, PIEDI = 280, (140.0, 256.0)
CICLO_P, CICLO_C = 36, 26                               # fotogrammi di un ciclo: passo, corsa
PT_P, PT_C = camminata.G * R.PT, 300.0 * R.PT          # strada di un ciclo, punti


def z(k):
    return 0.0 if k == ("figura", "rot") else anima.base(k)


def finisci(c, N, vista=None, bocca=None):
    c = {k: np.asarray(v, float) * np.ones(N) for k, v in c.items() if k[0] not in ("occhi", "bocca", "terreno", "scorri", "buio_s", "buio_d")
         and k[1] != "sy" or k[0] in ("figura", "busto", "ombra") and k[1] == "sy"}
    c["vista"] = np.zeros(N) if vista is None else vista
    c["bocca"] = np.zeros(N) if bocca is None else bocca
    return c


def chiusi(f, *quando):
    v = np.zeros(len(f))
    for b in quando:
        v = np.where(battito(f, b, 3, 2, 5) > 0.8, v, 1)
    return v


def fermo():
    """14,4 s: respira, batte gli occhi, ogni tanto si guarda attorno."""
    b = anima.respiro()
    D = b.D * 2
    i = np.arange(D + 1) % b.D
    f = np.arange(D + 1, dtype=float)
    c = {k: v[i].copy() for k, v in b.c.items()}
    gx = curva(f, [(0, 0), (470, 0), (482, 8, "io"), (560, 8), (572, -7, "io"), (640, -7), (654, 0, "io"), (D, 0)])
    for o in ("s", "d"):
        c["occhio_" + o, "x"] = gx
        c["occhio_" + o, "y"] = -0.35 * np.abs(gx)
    c["testa", "rot"] = np.clip(c["testa", "rot"] + curva(f, [(0, 0), (474, 0), (500, 1.6, "io"), (562, 1.6), (590, -1.2, "io"), (644, -1.2), (680, 0, "io"), (D, 0)]), -2.1, 4.1)
    c["coda", "rot"] = c["coda", "rot"] + 3 * np.sin(2 * np.pi * f / 16) * gobba(f, 700, 34)
    return finisci(c, D + 1, chiusi(f, 100, 316, 334, 566, 700, 806)), D, True


def passo():
    n = 5
    D = CICLO_P * n
    f = np.arange(-2 * CICLO_P, D + CICLO_P + 1)
    c = camminata.passo(f / CICLO_P + 4)
    s = slice(2 * CICLO_P, 2 * CICLO_P + D + 1)
    c = {k: np.asarray(v)[s].copy() for k, v in c.items()}
    for v in c.values():
        v[-1] = v[0]
    g = np.arange(D + 1, dtype=float)
    for o in ("s", "d"):
        c["occhio_" + o, "x"] = np.full(D + 1, 5.0)
    return finisci(c, D + 1, chiusi(g, 96)), D, True


def corsa():
    n = 5
    D = CICLO_C * n
    N = CICLO_C * (n + 8)
    c, _, _ = R.locomozione(np.full(N, 300.0 / CICLO_C))
    s = slice(CICLO_C * 6 - 1, CICLO_C * 6 + D)
    c = {k: np.asarray(v)[s].copy() for k, v in c.items()}
    for v in c.values():
        v[-1] = v[0]
    for o in ("s", "d"):
        c["occhio_" + o, "x"] = np.full(D + 1, 7.0)
    return finisci(c, D + 1, chiusi(np.arange(D + 1.0), 70), np.full(D + 1, 3.0)), D, True


def dorme():
    """In piedi, testa bassa, respiro lento e profondo (4,8 s); le zeta salgono."""
    D = 576
    f = np.arange(D + 1, dtype=float)
    T = D / 2
    b = curva(f % T, [(0, 0), (120, 1, "sin"), (134, 1), (262, 0, "sin"), (T, 0)])
    c = {("busto", "y"): 9.0 - 1.5 * b, ("busto", "sy"): 1 + 0.02 * b, ("busto", "sx"): 1 + 0.008 * b,
         ("testa", "rot"): 3.6 - 1.5 * b, ("testa", "y"): 3.4 - 4.2 * b, ("figura", "rot"): 0.8 * np.sin(2 * np.pi * f / D),
         ("braccio_v", "rot"): 3.0 + 1.5 * b, ("braccio_l", "rot"): -3.0 - 1.5 * b, ("coda", "rot"): 1.2 * np.sin(2 * np.pi * f / D)}
    return finisci(c, D + 1, np.ones(D + 1)), D, True


def saluta():
    an = anima.saluto()
    D = an.D
    f = np.arange(D + 1, dtype=float)
    c = {k: v.copy() for k, v in an.c.items()}
    onda = np.sin(2 * np.pi * (f - 30) / 16.0) * curva(f, [(26, 0), (36, 1, "io"), (92, 1), (104, 0, "io")])
    sp = curva(f, [(0, 0), (10, -2.5, "io"), (30, 6.0, "out3"), (96, 6.0), (138, 0, "io5")]) + 1.6 * onda
    c["figura", "rot"] = anima.chiudi(segue(sp, 2.2, 0.55), 12)
    c["busto", "x"] = 2.4 * onda
    b = np.zeros(D + 1)
    for a, q, v in ((14, 22, 2), (22, 40, 3), (40, 46, 2), (46, 52, 1), (52, 118, 3)):
        b[a:q] = v
    v = chiusi(f, 12)
    v[60:92] = 2
    return finisci(c, D + 1, v, b), D, False


def esulta():
    an = anima.esulta()
    D = an.D
    f = np.arange(D + 1, dtype=float)
    c = {k: v.copy() for k, v in an.c.items()}
    c["figura", "y"] = c["figura", "y"] * 2.3
    v = np.zeros(D + 1)
    v[14:104] = 2
    b = np.full(D + 1, 0.0)
    b[4:118] = 3
    return finisci(c, D + 1, v, b), D, False


def tocco():
    """Il solletico: si stringe, dondola ridendo, un saltello."""
    D = 78
    f = np.arange(D + 1, dtype=float)
    k = curva(f, [(0, 0), (6, 1, "out"), (44, 0.8), (62, 0, "io"), (D, 0)])
    on = np.sin(2 * np.pi * f / 13.0)
    hop = 4 * np.clip((f - 40) / 17, 0, 1) * (1 - np.clip((f - 40) / 17, 0, 1))
    sq = 0.035 * gobba(f, 5, 6) + 0.02 * gobba(f, 37, 5) + 0.035 * gobba(f, 60, 5)
    c = {("figura", "rot"): 3.2 * on * k, ("figura", "y"): -78.0 * hop, ("figura", "sy"): 1 - sq, ("figura", "sx"): 1 + .6 * sq,
         ("busto", "y"): 5.0 * k, ("busto", "x"): 3.0 * on * k, ("testa", "rot"): np.clip(-1.8 * on * k + 0.8 * k, -2.1, 4.1),
         ("braccio_v", "rot"): 14 * k + 6 * on * k, ("braccio_l", "rot"): -18 * k + 7 * on * k,
         ("coda", "rot"): 5.0 * np.sin(2 * np.pi * f / 9.0) * k,
         ("ombra", "sx"): 1 - .1 * hop, ("ombra", "op"): 1 - .25 * hop}
    v = np.zeros(D + 1); v[5:64] = 2
    b = np.zeros(D + 1); b[3:70] = 3
    return finisci(c, D + 1, v, b), D, False


def zeta(sc):
    """Tre zeta crema col contorno nero."""
    K = 4
    im = Image.new("RGBA", (44 * K, 44 * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pt = [(11, 12), (32, 12), (12, 32), (33, 32)]
    for col, w in (((20, 20, 20, 255), 15), ((255, 248, 234, 255), 8.5)):
        for a, b in zip(pt, pt[1:]):
            d.line([tuple(q * K for q in a), tuple(q * K for q in b)], fill=col, width=int(w * K))
        for q in pt:
            r = w * K / 2
            d.ellipse((q[0] * K - r, q[1] * K - r, q[0] * K + r, q[1] * K + r), fill=col)
    aid = sc.asset("zeta", im.resize((88, 88), Image.LANCZOS), 95)
    return [sc.nodo("zeta_%d" % i, 0, 0, sc.immagine("zeta_i%d" % i, aid, 0, 0, 0.5), opacity=0.0) for i in range(3)]


def scrivi(tmp, dest, fondo=None):
    sc = A.Scena(dest)
    ids = sc.ids
    tav, stile = ids.nuovo("tavola"), ids.nuovo("stile")
    slo, riposo, solo = A.figura(sc, tmp)
    slo.attr["x"], slo.attr["y"] = PIEDI[0] * 2, PIEDI[1] * 2
    zz = zeta(sc)
    corpo = {"fermo": fermo(), "passo": passo(), "corsa": corsa(), "dorme": dorme(), "saluta": saluta(), "esulta": esulta(), "tocco": tocco()}
    canali = sorted(set().union(*({k for k in c if isinstance(k, tuple)} for c, _, _ in corpo.values())))
    anim, n = [], 0
    for nome, (c, D, ciclo) in corpo.items():
        la = A.animazione(sc, nome, D, ciclo)
        for k in canali:
            nodo, prop = k
            if nodo not in riposo and nodo != "ombra":
                continue
            v = np.asarray(c.get(k, np.full(D + 1, z(k))), float)
            if k in A.LIMITI:
                v = np.clip(v, *A.LIMITI[k])
            if prop in ("x", "y"):
                v = v + riposo[nodo][0 if prop == "x" else 1]
            n += A.chiavi(sc, la, nodo, prop, v)
        for o in ("s", "d"):
            A.chiavi_solo(sc, la, *solo["vista_" + o], c["vista"])
        A.chiavi_solo(sc, la, *solo["bocca"], c["bocca"])
        f = np.arange(D + 1, dtype=float)
        for i in range(3):
            if nome != "dorme":
                A.chiavi(sc, la, "zeta_%d" % i, "op", np.zeros(D + 1))
                continue
            u = ((f - 60 - i * 62) % 288) / 288.0
            A.chiavi(sc, la, "zeta_%d" % i, "op", np.clip(np.minimum(u / .12, (0.78 - u) / .2), 0, 1))
            A.chiavi(sc, la, "zeta_%d" % i, "x", 2 * (PIEDI[0] + 52 + 26 * u + 5 * np.sin(2 * np.pi * u * 1.4 + i)))
            A.chiavi(sc, la, "zeta_%d" % i, "y", 2 * (PIEDI[1] - 158 - 66 * u))
            for p in ("sx", "sy"):
                A.chiavi(sc, la, "zeta_%d" % i, p, 0.45 + 0.75 * u)
        anim.append(la)
    # la bocca che parla, sopra a qualunque posa
    forme = []
    rnd = np.random.RandomState(5)
    while len(forme) < 220:
        forme += [int(rnd.choice([1, 2, 2, 1, 3, 0], p=[.24, .22, .16, .14, .08, .16]))] * int(rnd.randint(4, 8))
    forme = np.array(forme[:220] + forme[:1])
    la = A.animazione(sc, "parla", 220, True)
    A.chiavi_solo(sc, la, *solo["bocca"], forme)
    muta = A.animazione(sc, "muta", 1)
    anim += [la, muta]
    anim += [a for a in A.reazioni(sc) if a.attr["name"] in ("reazione_annuisce", "reazione_riposo")]
    for k, nome in enumerate(("giorno", "sera", "notte")):
        la = A.animazione(sc, "luce_" + nome, 1)
        for l in ("sera", "notte"):
            for oid in sc.luce[l]:
                A.chiavi(sc, la, None, "op", np.full(2, float(l == nome)), ogg_id=oid)
        anim.append(la)
    # ---- macchina
    vm, ist = ids.nuovo("modello"), ids.nuovo("istanza")
    tipi = dict(luce=("Number", 0.0), cammina=("Boolean", False), corre=("Boolean", False), dorme=("Boolean", False), parla=("Boolean", False),
                saluta=("Trigger", None), esulta=("Trigger", None), annuisce=("Trigger", None), tocco=("Trigger", None))
    P = {k: ids.nuovo("p_" + k) for k in tipi}
    modello = El("ViewModel", defaultInstanceId=ist, name="Slo", id=vm)
    istanza = El("ViewModelInstance", exports=True, name="Base", id=ist)
    for k, (tp, val) in tipi.items():
        modello.add(El("ViewModelProperty" + tp, name=k, id=P[k]))
        at = dict(viewModelPropertyId=P[k])
        if val is not None:
            at["propertyValue"] = val
        istanza.add(El("ViewModelInstance" + tp, **at))
    modello.add(istanza)
    AN = {a.attr["name"]: a.attr["id"] for a in anim}
    si = lambda k, v=True: A._cond(vm, P[k], "bool", v)
    sc_ = lambda k: A._cond(vm, P[k], "trigger")
    num = lambda v: A._cond(vm, P["luce"], "num", v)

    def tr(a, ms, *cond, uscita=None):
        t = A._tr(a, ms, uscita, cond[0] if cond else None).add(*cond[1:])
        if ms:
            t.attr["enableEarlyExit"] = True
        return t

    m = El("StateMachine", name="Slo", id=ids.nuovo("macchina"))
    st = {k: ids.nuovo("st_" + k) for k in corpo}
    lv = El("StateMachineLayer", name="corpo", id=ids.nuovo())
    # vai(da): dove si va secondo gli interruttori. Dormire vince su camminare; correre vale solo se cammina
    def vai(da, uscita=None, ms=240):
        q = [("dorme", 500, (si("dorme"),)), ("corsa", ms, (si("dorme", False), si("cammina"), si("corre"))),
             ("passo", ms, (si("dorme", False), si("cammina"), si("corre", False))), ("fermo", ms if da != "dorme" else 500, (si("dorme", False), si("cammina", False)))]
        return [tr(st[a], t, *c, uscita=uscita) for a, t, c in q if a != da]
    lv.add(El("AnyState", x=0.0, y=-200.0).add(tr(st["esulta"], 120, sc_("esulta")), tr(st["saluta"], 160, sc_("saluta")), tr(st["tocco"], 90, sc_("tocco"))),
           El("ExitState", x=900.0, y=-200.0), El("EntryState", x=-200.0, y=0.0).add(*vai(None, ms=0)))
    for t in lv.figli[-1].figli:
        t.attr["duration"] = 0
    for j, k in enumerate(corpo):
        una = k in ("saluta", "esulta", "tocco")
        lv.add(El("AnimationState", x=j * 150.0, y=0.0, animationId=AN[k], id=st[k]).add(*vai(k, 100 if una else None, 200 if una else 240)))
    m.add(lv)
    a, b = ids.nuovo(), ids.nuovo()
    m.add(El("StateMachineLayer", name="bocca", id=ids.nuovo()).add(
        El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0), El("EntryState", x=-200.0, y=0.0).add(tr(b, 0, si("parla")), tr(a, 0)),
        El("AnimationState", x=0.0, y=0.0, animationId=AN["muta"], id=a).add(tr(b, 0, si("parla"))),
        El("AnimationState", x=200.0, y=0.0, animationId=AN["parla"], id=b).add(tr(a, 0, si("parla", False)))))
    a, b = ids.nuovo(), ids.nuovo()
    m.add(El("StateMachineLayer", name="cenno", id=ids.nuovo()).add(
        El("AnyState", x=0.0, y=-200.0).add(tr(b, 0, sc_("annuisce"))), El("ExitState", x=600.0, y=-200.0), El("EntryState", x=-200.0, y=0.0).add(tr(a, 0)),
        El("AnimationState", x=0.0, y=0.0, animationId=AN["reazione_riposo"], id=a),
        El("AnimationState", x=200.0, y=0.0, animationId=AN["reazione_annuisce"], id=b).add(tr(a, 0, uscita=100))))
    L = [ids.nuovo() for _ in range(3)]
    lv = El("StateMachineLayer", name="luce", id=ids.nuovo()).add(
        El("AnyState", x=0.0, y=-200.0), El("ExitState", x=600.0, y=-200.0),
        El("EntryState", x=-200.0, y=0.0).add(tr(L[1], 0, num(1)), tr(L[2], 0, num(2)), tr(L[0], 0)))
    for i, nome in enumerate(("giorno", "sera", "notte")):
        lv.add(El("AnimationState", x=i * 200.0, y=0.0, animationId=AN["luce_" + nome], id=L[i]).add(*[tr(L[j], 600, num(j)) for j in range(3) if j != i]))
    m.add(lv)
    fo = None if not fondo else El("Shape", x=0.0, y=0.0, name="fondo").add(      # solo per le prove e i ritagli: mai nell'app
        El("Rectangle", width=LATO * 2.0, height=LATO * 2.0, originX=0.0, originY=0.0, name="r"),
        El("Fill", name="f").add(El("SolidColor", colorValue="FF" + fondo, name="c")))
    t = El("Artboard", width=LATO * 2, height=LATO * 2, styleId=stile, name="Slo", id=tav, defaultStateMachineId=m.attr["id"],
           viewModelId=vm, viewModelInstanceId=ist, clip=False)
    t.add(El("LayoutComponentStyle", name="Stile", id=stile), *zz, slo, fo, m, *anim)
    open(os.path.join(dest, "scene.rml"), "w").write(El("Rive", version="1", kind="fragment").add(t, modello, *sc.risorse).xml())
    open(os.path.join(dest, "rive.yaml"), "w").write("name: slo\nlogs:\n  file: build/rive.log\n  problems: build/problems.log\n")
    print("immagini %d, disco %.0f KB, aperte %.1f MB, chiavi %d" % (len(sc.aperte), sc.peso / 1024, sum(sc.aperte.values()) / 1e6, n))
    print("passo: %.2f pt per ciclo di %d fotogrammi = %.1f pt/s; corsa: %.2f pt, %d fot = %.1f pt/s" % (
        PT_P, CICLO_P, PT_P * 60 / CICLO_P, PT_C, CICLO_C, PT_C * 60 / CICLO_C))


if __name__ == "__main__":
    scrivi(*sys.argv[1:4])
