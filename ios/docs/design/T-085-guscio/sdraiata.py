"""Slo che si sdraia, terzo giro di T-085: il corpo di sempre e il guscio come solido. Una figura sola per tutto il movimento; ogni posa e' un elenco di numeri.
Mentre si sdraia il guscio cresce del 15% e la testa cala del 15% (William, 29/12/2026): le due misure le da' la posa, non il tempo, quindi a figura ferma non cambiano.
python sdraiata.py pezzi                                  i pezzi nuovi, per Rive e per il video
python sdraiata.py <cartella dei pezzi> <uscita> <luce> [posa...]"""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np
import cv2
import guscio as G
import guscio_solido as S
import pose as P
from pose import M, attorno, P0, kT, PERNO_T, T0, AN

C0 = (364., 860.)                                         # il centro del bordo del guscio, in piedi
_c = lambda p: [(408 + (x - 603) * .5556, 860.5 + (y - 550) * .5556) for x, y in p]
BUSTO = G.morbida(_c([(640, -20), (588, 52), (550, 110), (510, 170), (494, 215), (459, 280), (419, 330), (394, 370), (374, 430), (359, 500), (357, 560), (363, 640), (357, 740), (334, 820), (307, 900), (307, 960), (322, 1050), (330, 1110)]))
BUSTO = np.vstack([BUSTO, _c([(1260, 1110), (1260, 330), (1090, 300), (1050, 215), (1000, 130), (985, 40), (985, -20)])])       # senza guscio, ne' a sinistra ne' la punta a destra


# --- la sciarpa a terra: stretta attorno al mento, non piu' larga della testa
def cuscino():
    p = G.morbida([(392, 1090), (318, 1120), (276, 1168), (300, 1214), (392, 1242), (500, 1252), (600, 1254), (700, 1250), (790, 1232), (842, 1190), (828, 1140), (760, 1110)]); l = np.hypot(*np.diff(p, axis=0).T).sum()
    o = np.zeros((G.H, G.W, 4), np.float32); G.sopra(o, G.col("8A1216"), G.pieno(p))      # il giro dietro la nuca: si vede solo quando alza la testa
    return G.tubo(o, p, [60, 74, 84, 84, 80, 78, 80, 84, 84, 74, 60], [(a, a + 32) for a in np.arange(30, l, 88)])


# --- i pezzi nuovi, gli stessi file per Rive e per il video: KP pixel per px di Slo, come quelli di oggi in slo.riv
KP, Q = .5, 88
DISEGNI = [7., 12., 17., 22., 27., 32., 37., 42., 47., 52., 57., 62., 68., 73., 78., 83.]      # sotto i 7 gradi il guscio e' quello dipinto di oggi
SOTTO, SOTTO_TUTTA = 30., 68.                                             # da questo angolo il bordo passa sopra la zampa dietro: prima la zampa sta davanti, come in piedi
P_LATO = (-190, 110, -70)                                 # la zampa dietro, dal centro del bordo: dove il guscio le sta davanti va nel pezzo «fronte»
FUORI = "/Volumes/SSD/Temp/NEAT/t085/pezzi-guscio/"
LUCI = ("giorno", "sera", "notte"); suf = lambda l: "" if l == "giorno" else "_" + l


def _salva(a, cx, cy, k, nome, j, KP=KP):
    """a: colori gia' moltiplicati per l'alfa, k pixel per px; cx, cy: dove sta il centro della tela. Ritaglia, rimpicciolisce, scrive il webp e il posto."""
    from PIL import Image
    a = cv2.resize(a, None, fx=KP / k, fy=KP / k, interpolation=cv2.INTER_AREA); al = a[..., 3:]; ys, xs = np.where(al[..., 0] > .004); h, w = a.shape[:2]; x0, x1, y0, y1 = max(xs.min() - 1, 0), min(xs.max() + 2, w), max(ys.min() - 1, 0), min(ys.max() + 2, h)
    o = np.dstack([np.where(al > 1e-3, a[..., :3] / np.maximum(al, 1e-3), 0), al])[y0:y1, x0:x1]; f = FUORI + nome + ".webp"; Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8)).save(f, "WEBP", quality=Q, method=6)
    j[nome] = dict(cx=cx + ((x0 + x1) / 2 - w / 2) / KP, cy=cy + ((y0 + y1) / 2 - h / 2) / KP, scala=1 / KP, w=int(x1 - x0), h=int(y1 - y0), byte=os.path.getsize(f)); return j[nome]["byte"]


def busto(l, j):
    """Il corpo senza guscio. Di sera il corpo dipinto grande non c'e' (sta solo, piccolo, nello slo.riv dell'app): si illumina quello del giorno con la stessa ricetta."""
    t = P.Tela(1, 60, 480, 780, 1190, l, "/Volumes/SSD/Temp/NEAT/t085/pezzi", 2)
    if l == "sera":
        a = t.img("corpo"); al = a[..., 3:]; q = S.luci(np.concatenate([np.where(al > 1e-3, a[..., :3] / np.maximum(al, 1e-3), 0), al], 2).astype(np.float32), l); t.c["corpo"] = np.concatenate([q[..., :3] * q[..., 3:], q[..., 3:]], 2).astype(np.float32)
    t.metti("corpo", clip=t.maschera(BUSTO)); return _salva(t.o, 420, 835, 2, "busto" + suf(l), j)


def pezzi():
    """guscio_NN e fronte_NN per ogni disegno, busto (il corpo senza guscio), sciarpa a terra; tre luci."""
    import json
    os.makedirs(FUORI, exist_ok=True); j = {}; pre = lambda a: np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]).astype(np.float32)
    for i, d in enumerate(DISEGNI):
        a = S.disegna(d); kp = KP * S.misura(d); m = S.davanti(d, P_LATO); m[:int(S.N * .40)] = 0
        for l in LUCI:
            q = pre(S.luci(a, l)); _salva(q, 0, 0, S.K, "guscio_%02d%s" % (i, suf(l)), j, kp)
            if d >= SOTTO:
                _salva(q * m[..., None], 0, 0, S.K, "fronte_%02d%s" % (i, suf(l)), j, kp)
        print(d, "fronte" if "fronte_%02d" % i in j else "-", flush=True)
    for l in LUCI:
        busto(l, j)
        _salva(pre(G.riduci(G.luci(cuscino(), None)[l], 1.)), (G.X0 + G.X1) / 2, (G.Y0 + G.Y1) / 2, G.K, "sciarpa_terra" + suf(l), j)
        t = P.Tela(1, 200, 250, 960, 700, l, "/Volumes/SSD/Temp/NEAT/t085/pezzi", 2); t.metti("guscio_sbadiglio", M(0, -G.GIU)); _salva(t.o, 580, 475, 2, "guscio_sbadiglio" + suf(l), j)
        c = pre(G.riduci(G.luci(G.ciglia(1.15), None)[l], 1.)); meta = np.arange(c.shape[1]) / G.K + G.X0 < 620                                                                  # le ciglia, una per occhio: piu' grosse, perche' la testa cala
        for lato, m in (("s", meta), ("d", ~meta)):
            _salva(c * m[None, :, None], (G.X0 + G.X1) / 2, (G.Y0 + G.Y1) / 2 - G.GIU, G.K, "ciglia_" + lato + suf(l), j)
    t = P.Tela(1, 120, 10, 920, 740, "giorno", "/Volumes/SSD/Temp/NEAT/t085/pezzi", 2); t.metti("testa"); q = t.o.copy(); q[..., :3] = G.INK * q[..., 3:]; _salva(q, 520, 375, 2, "testa_bordo", j, .25)     # la sagoma nera dietro la testa: tiene il contorno spesso com'era. Una per tutte le luci
    json.dump(j, open(FUORI + "pezzi.json", "w"), indent=1); return j


_j = {}


def pezzo(t, nome, A=np.eye(3), op=1.):
    """Mette un pezzo nuovo; quello che manca (un «fronte» vuoto) non si vede."""
    from PIL import Image
    if not _j:
        import json; _j.update(json.load(open(FUORI + "pezzi.json")))
    if nome not in _j or op <= .002:
        return
    k = nome + suf(t.luce) if nome + suf(t.luce) in _j else nome
    if (k, 0) not in _j:
        a = np.asarray(Image.open(FUORI + k + ".webp").convert("RGBA")).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; _j[(k, 0)] = a
    p = _j[k]; t.c[k] = _j[(k, 0)]; t.metti(k, A, op, p["cx"], p["cy"], p["scala"])


def viso(t, A, occhi, bocca):
    for l in ("s", "d"):
        n = occhi if isinstance(occhi, str) else occhi[l]; t.metti("%s_%s" % (n, l), A)
        if n == "chiuso":
            pezzo(t, "ciglia_" + l, A)
    pezzo(t, bocca, A) if bocca == "guscio_sbadiglio" else t.metti(bocca, A)


def coppia(piega):
    """I due disegni ai lati di quell'angolo: indice, dove posarlo, quanto si vede. Il primo resta pieno, il secondo gli compare sopra."""
    import quanti_disegni as QD
    n = len(DISEGNI); i = int(np.clip(np.searchsorted(DISEGNI, piega) - 1, 0, n - 2)); u = (piega - DISEGNI[i]) / (DISEGNI[i + 1] - DISEGNI[i]); v = float(np.clip((u - .5) / .6 + .5, 0, 1)); f = lambda x: np.vstack([QD.posa(DISEGNI[x], piega), [0, 0, 1]])
    return [(i, f(i), 1.)] * (v < 1) + [(i + 1, f(i + 1), v)] * (v > 0)


# --- la figura
DIPINTO, BUSTO_VIA = 3.5, 505.                                             # sotto questo angolo il guscio e' quello dipinto di oggi, che gira col busto
FERMA = dict(testa=(0., 0., 0.), busto=(0., 0., 0.), piega=0., gc=C0, bv=(0., 0., 0.), bl=(0., 0., 0.), gv=(0., 0., 0.), gl=(0., 0., 0.), coda=(0., 0., 0.), capo=(322., 706., 13.), fascia=(0., 0., 0.), cuscino=-1., occhi="occhio", bocca="bocca_chiusa", acc=None, ombra=(480., 1282., 470., 40., .62), sotto=0.)


LEMBO = np.array([(38, 332), (-38, 332), (-52, 320), (-54, 284), (-46, -2), (38, -9), (54, 293), (51, 320)], float); SUOLO = 1326.     # l'ingombro del lembo della sciarpa, dal suo attacco


CALA, MENTO_P, A_TERRA = .15, (532., 701.), (600., 1256.)                  # di quanto cala la testa; il punto del mento che sta fermo, nella testa e per terra
piccola = lambda y: 1 - CALA * float(np.clip((y - 60) / 455, 0, 1))        # segue la discesa della testa: comincia quando piega le gambe, finisce appena prima che il mento tocchi


def a_terra(y, r, te=1.):
    """Il lembo non affonda: quando la punta tocca il selciato ci scivola sopra, cioe' il lembo si corica quanto basta."""
    giu = lambda a: te * (LEMBO @ (np.sin(np.radians(a)), np.cos(np.radians(a)))).max()
    if y + giu(r) <= SUOLO + .3 or r > 90:
        return r
    a, b = r, 92.
    for _ in range(24):
        m = (a + b) / 2; a, b = (m, b) if y + giu(m) > SUOLO else (a, m)
    return b


def figura(t, **k):
    """busto: spostamento e giro attorno all'anca; gc: centro del bordo del guscio; testa e fascia: rispetto a dove sono in piedi; capo: attacco e giro; braccia e gambe: spostamento e giro attorno al loro perno. Tutto sullo schermo.
    cuscino: -1 non c'e'; se no 1..0, da nascosto dietro la testa a posato a terra. sotto: 0..1, l'ombra di guscio e coda posati."""
    c = {**FERMA, **k}; te = piccola(c["testa"][1]); gu = S.misura(c["piega"]); B = attorno(*AN, *c["busto"]); A = attorno(*PERNO_T, *c["testa"]) @ attorno(*MENTO_P, 0, 0, 0, te); g, pi = c["gc"], c["piega"]; pz = lambda n, q: t.metti(n, attorno(*P0[n]["perno"], *q)); x, y, r = c["capo"]; r = a_terra(y, r, te); fermo = pi <= DIPINTO; 
    if DIPINTO < pi < 18:                                  # all'inizio il centro e' quello del guscio dipinto, che gira col busto
        q = B @ (*C0, 1); u = float(G.liscio(8, 18, pi)); g = (q[0] + (g[0] - q[0]) * u, q[1] + (g[1] - q[1]) * u)
    Gc = M(*g, 0, gu)
    capo = lambda: t.metti("sciarpa_capo", M(x, y, r, te) @ M(-322, -706), cx=322, cy=868, scala=kT); t.ombra(*c["ombra"])
    if c["sotto"] > 0:
        t.ombra(g[0] - 20, 1262, 330 * gu, 34, .95 * c["sotto"]); t.ombra(c["coda"][0] + 170, 1252, 130, 24, .75 * c["sotto"])
    pz("gamba_l", c["gl"]); pz("coda", c["coda"])
    if fermo:
        pz("braccio_l", c["bl"]); t.metti("corpo", B); capo(); pz("braccio_v", c["bv"])
    else:
        due = coppia(pi); nasce = float(np.clip((pi - DIPINTO) / (DISEGNI[0] - DIPINTO), 0, 1))
        if nasce < 1:                                     # dal guscio dipinto al primo disegno: il dipinto resta sotto finche' l'altro non e' pieno
            pz("braccio_l", c["bl"]); t.metti("corpo", B)
        if pi > SOTTO_TUTTA:                              # quasi a terra la zampa dietro sta tutta sotto il guscio
            pz("gamba_v", c["gv"])
        for i, D, v in due:
            pezzo(t, "guscio_%02d" % i, Gc @ D, v * nasce)
        if nasce >= 1:
            pz("braccio_l", c["bl"])
        if c["testa"][1] < BUSTO_VIA:                     # poi la testa e la sciarpa lo coprono tutto
            pezzo(t, "busto", B)
        if pi <= SOTTO_TUTTA:
            pz("gamba_v", c["gv"])
        for i, D, v in due:
            pezzo(t, "fronte_%02d" % i, Gc @ D, v * nasce)
        capo(); pz("braccio_v", c["bv"])
    fx, fy, fr = c["fascia"]
    if c["cuscino"] != 0:
        t.metti("sciarpa_fascia", M(fx, fy) @ attorno(547, 690, 0, 0, fr, te), cx=547, cy=698, scala=kT)
    if c["cuscino"] >= 0:
        q = c["cuscino"]; pezzo(t, "sciarpa_terra", attorno(*A_TERRA, 0, 0, 0, te) @ M(70, 0) @ attorno(560, 1170, -8 * q, -150 * q, 0, 1 - .16 * q))
    P.accessorio(t, A, c["acc"], True); te < 1 and pezzo(t, "testa_bordo", A @ attorno(521, 373, 0, 0, 0, 1 + 11 * (1 / te - 1) / 340)); t.metti("testa", A); P.accessorio(t, A, c["acc"]); viso(t, A, c["occhi"], c["bocca"])
    if fermo:
        pz("gamba_v", c["gv"])


# le pose chiave: ogni riga un pezzo
IN_PIEDI = dict(FERMA)
PIEGATE = {**FERMA, **dict(testa=(26., 122., 5.), busto=(6., 88., 5.), piega=7., gc=(395., 955.), bv=(26., 96., -14.), bl=(28., 98., -10.), gv=(-16., 0., 0.), gl=(14., 0., 0.), coda=(-10., 64., -6.), capo=(348., 820., 10.), fascia=(26., 122., 2.5), occhi="chiuso")}
INCLINATA = {**FERMA, **dict(testa=(86., 322., 9.), busto=(34., 92., 10.), piega=50., gc=(356., 1034.), bv=(50., 270., 2.), bl=(96., 268., 4.), gv=(-20., 0., 0.), gl=(20., 0., 0.), coda=(-90., 78., -4.), capo=(408., 1030., 44.), fascia=(86., 324., 4.5), occhi="chiuso", ombra=(470., 1282., 560., 40., .62), sotto=.35)}
MENTO = {**FERMA, **dict(testa=(70., 552., 4.), busto=(40., 100., 14.), piega=S.FINE, gc=(358., 1108.), bv=(6., 318., 40.), bl=(71., 452., -50.), gv=(40., -34., 0.), gl=(20., -20., 0.), coda=(-145., 100., 4.), capo=(542., 1249., 85.), fascia=(70., 488., 2.), cuscino=0., occhi="chiuso", ombra=(520., 1284., 560., 38., .66), sotto=1.)}
DORME = {**MENTO, **dict(bv=(130., 250., 0.), bl=(-130., 300., -40.), gv=(70., -16., 0.))}
POSE = {"in_piedi": IN_PIEDI, "gambe_piegate": PIEGATE, "corpo_inclinato": INCLINATA, "mento_a_terra": MENTO, "dorme": DORME, "dorme_mascherina": {**DORME, "acc": "mascherina"}, "dorme_cappuccio": {**DORME, "acc": "cappuccio"}}
if __name__ == "__main__":
    if sys.argv[1] == "pezzi":
        j = pezzi(); print("%d file, %.0f KB" % (len(j), sum(x["byte"] for x in j.values()) / 1024)); sys.exit()
    cart, out, luce = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[4:] or POSE:
        t = P.Tela(.6, -260, 0, 1140, 1360, luce, cart, 2); figura(t, **POSE[n]); im = t.fine(); im.save(os.path.join(out, "%s_%s.png" % (n, luce))); print(n, im.size)
