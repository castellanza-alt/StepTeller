"""I fermi I1 di T-042, 1179 x 2556, nel mondo di T-041 (ingrandito 1,06: lo spazio del bottone va a Slo e alla strada).
Prima: MONDO_FATTORE=1.15717 MONDO_LUNA=760,330 MONDO_PIANI=/Volumes/SSD/Temp/NEAT/t042/piani/ python ../T-041-mondo/piani.py"""
import os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo")]
os.environ["MONDO_FATTORE"] = "1.15717"
import numpy as np
from PIL import Image
from figura import Figura
from fermo import carica, sopra, D
import comandi as ui, fumetto as F
from piani import Q
OUT = "/Volumes/SSD/Temp/NEAT/t042/"; W, H, P, Z = 1179, 2556, 3.0, 1.06
SX, SY, SC = 112, 601 * Z, .1375 * Z


def mondo(x_src, luce):
    b = None; x = round(x_src * Q)
    for n in ("cielo", "monte", "citta", "case", "strada"):
        a = np.load(OUT + "piani/%s_%s.npy" % (n, luce), mmap_mode="r")[:H, x:x + W].astype(np.float32) / 255
        b = a[..., :3].copy() if b is None else a[..., :3] + b * (1 - a[..., 3:4])
    y = np.arange(H)[:, None, None] / P; k = np.clip(1 - y / 70, 0, 1) * .45           # solo dietro l'ora e la batteria
    return (np.clip(b, 0, 1) * (1 - k) + np.array([.02, .07, .2]) * k).astype(np.float32)


def testina():
    f = Figura(D + "slo/oggi", .28, ss=2); a = f.rendi({}, 420, 420, 210, 385)
    a = a[5:230]; ys, xs = np.where(a[..., 3] > .5); m = ys < 205; x0, x1, y0 = xs[m].min(), xs[m].max(), ys.min()
    a = f.rendi({("gamba_v", "x"): 0}, 420, 420, 210, 385)
    t = Figura(D + "slo/oggi", .28, ss=2)
    for n in ("ombra", "gamba_l", "gamba_v", "coda", "corpo", "braccio_v", "braccio_l"):
        im, cx, cy, w, h = t.img[n]; t.img[n] = (im * 0, cx, cy, w, h)
    a = t.rendi({}, 420, 420, 210, 385); ys, xs = np.where(a[..., 3] > .02)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; s = max(a.shape[:2]); o = np.zeros((s, s, 4), np.float32); y, x = (s - a.shape[0]) // 2, (s - a.shape[1]) // 2
    o[y:y + a.shape[0], x:x + a.shape[1]] = a; o[..., :3] = np.where(o[..., 3:] > 0, o[..., :3] / np.maximum(o[..., 3:], 1e-4), 0)
    Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT + "giro/testina.png"); return OUT + "giro/testina.png"


def fai(nome, x_src, luce, pose, corpo, salto=0):
    b = mondo(x_src, luce); fig = Figura(D + "slo/oggi", SC * P, luce, ss=2)
    ui.CSS = ui.CSS if "AN" in ui.CSS else ui.CSS + F.CSS
    dietro, davanti = corpo
    if dietro:
        ui.png(dietro, OUT + "giro/d.png", P); sopra(b, carica(OUT + "giro/d.png")[:H, :W])
    sopra(b, fig.rendi(pose, W, H, round(SX * P), round((SY - salto) * P)))
    ui.png(davanti, OUT + "giro/u.png", P); sopra(b, carica(OUT + "giro/u.png")[:H, :W])
    Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT + nome + ".png")


if __name__ == "__main__":
    ui.LAVORO = OUT + "giro/pagina"; t = testina(); quali = sys.argv[1:] or ["a", "b", "c"]
    fondo = 436
    if "a" in quali:
        for v in "AB":
            s = F.schermata("giorno", "12:40", "22 GIORNI", "CAPITOLO 3 · IL PONTE", 3, "5.053", "su 10.000", .5053, v, t, F.nastro(24, 818, "57 min alla bandierina", 12.5, rot=-1.5))
            fai("I1-giorno-strada-" + v, 2046, "giorno", {("bocca", "forma"): 2.0, ("testa", "rot"): -1.5, ("occhio_s", "x"): 5, ("occhio_d", "x"): 4}, ("", s + ui.fumetto("Metà strada!<br>Ora il <b>ponte</b>.", largo=172, fondo=fondo)))
    if "b" in quali:
        s = F.schermata("notte", "03:55", "1 GIORNO", "CAPITOLO 1 · LA CASA", 0, "0", "su 10.000", 0, "A", t, F.nastro(24, 818, "117 min alla bandierina", 12.5, rot=-1.5), sopra=F.zeta(192, 508))
        fai("I1-notte", 640, "notte", {("occhi", "ap"): 0.0, ("testa", "rot"): 2.5, ("testa", "y"): 3}, ("", s + ui.fumetto("Io dormo qui.<br>Domani <b>strada nuova</b>.", largo=236, fondo=fondo - 4, notte=True)))
    if "c" in quali:
        s = F.schermata("sera", "18:52", "23 GIORNI", "CAPITOLO 5 · LA BANDIERINA", 3, "10.240", "su 10.000", 1, "A", t, F.nastro(24, 818, "Obiettivo raggiunto!", 12.5, F.ROSSO_S, "#fff", rot=-1.5), sopra=F.coriandoli() + F.nuvola_esclamazione(128, 392, 178, 62, "BANDIERINA!", 27, (124, 446)))
        d = '<svg style="left:0;top:0" width="393" height="852">%s</svg>' % F.bandiera(262, 636, 176, 112, 74, sp=3.2)
        fai("I1-obiettivo", 5000, "sera", {("occhi", "ap"): 0.0, ("occhi", "felice"): 1.0, ("bocca", "forma"): 3.0, ("braccio_l", "rot"): -80, ("braccio_v", "rot"): 40}, (d, s), 0)
