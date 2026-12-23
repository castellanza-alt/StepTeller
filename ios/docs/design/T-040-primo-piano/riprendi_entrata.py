"""Video dell'entrata (T-040, D2) come la vedra' chi usa l'app: slo-entrata.riv sopra la scena del primo avvio, piu' fumetti,
bottone 2 e trattini veri al loro posto (misure di D1). Uno scatto di Rive per fotogramma, 60 al secondo.
Uso: python riprendi_entrata.py <cartella rive> <uscita.mp4 | cartella> installa|aggiorna [notte] [f1,f2,...]
Nella cartella rive servono app, entrata-b (fondo bianco) e entrata-n (fondo nero)."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import riprendi_b as RB
import entrata as EN
from regia_b import s
from anima import ease
from pagina import scatta as pagina
from bottoni import svg
import fermi

T = "/Volumes/SSD/Temp/NEAT/t040/"


def strato(nome, html):
    """Uno strato d'interfaccia a 786 x 1704: colore e trasparenza ricavati da due fondi."""
    out = []
    for c in ("#fff", "#000"):
        p = T + "prove/ui_%s_%s.png" % (nome, c[1])
        pagina('<style>%s body{background:%s;width:393px;height:852px}</style><body>%s' % (fermi.CSS, c, html), p, 393, 852, 2)
        out.append(np.asarray(Image.open(p).convert("RGB")).astype(np.float32) / 255)
    b, n = out
    return n, 1 - (b - n).mean(-1, keepdims=True).clip(0, 1)      # colore gia' moltiplicato, trasparenza


def bolla(corpo, coda=None, fondo=431.0, extra=""):
    return '<div class="carta" style="left:18px;right:18px;bottom:%gpx;border-radius:26px;padding:13px 18px 13px;%s">%s%s</div>' % (
        852 - fondo, extra, corpo, "" if coda is None else fermi.CODA % coda)


def interfaccia(caso, notte):
    tit = lambda n, corpo: '<h1 style="font-size:25px">%s</h1>%s' % (fermi.TESTI[n][0], corpo)
    ink = "#F3EAD6" if notte else "#6f675c"
    q = 5 if caso == "aggiorna" else 7
    U = {"passi": '<div class="passi" style="top:66px">%s</div>' % "".join('<i class="%s"></i>' % ("si" if i < 1 else "") for i in range(q)),
         "salta": '<div style="position:absolute;right:22px;top:60px;font-size:15px;font-weight:600;color:%s">Salta</div>' % ink}
    if caso == "installa":
        U["bolla1"] = bolla(tit(1, '<p style="font-size:15.5px;margin-top:8px">%s</p>' % fermi.TESTI[1][1]), 161)
        U["campo"] = '<div class="carta" style="left:18px;right:18px;top:658px;height:60px;border-radius:30px;padding-left:20px;line-height:54px;font-size:20px;font-weight:600;color:#9a9184">Il tuo nome</div>'
    else:
        ann = lambda x: bolla('<h1 style="font-size:28px;text-align:center;padding:9px 0 10px">%s</h1>' % x)
        U["annuncio1"], U["annuncio2"] = ann("Dalla versione 2.0<br>NEAT cambia faccia."), ann("La nuova faccia<br>si chiama <b>Slo</b>.")
        U["bolla0"] = bolla(tit(0, '<p style="font-size:17px;margin-top:8px;color:#141414">Ti guido io, solo per questa prima volta: poche schermate per conoscerci.</p>'
                            '<div style="border-top:2px dashed #E2D6BE;margin:8px -3px"></div><p style="font-size:14px">Obiettivo, serie e storico restano come sono.</p>'), 161)
        U["bottone"] = svg(2, "Conosciamoci", "riposo", L=345, sinistra=24, erba_y=738)
    with ThreadPoolExecutor(4) as ex:
        return dict(zip(U, ex.map(lambda k: strato(k, U[k]), U)))


def quando(caso):
    """nome -> (entra, esce, perno y): secondi dall'inizio."""
    f = EN.FINE / 60.0
    if caso == "installa":
        return {"passi": (f, None, 70), "salta": (0, None, None), "bolla1": (f + .05, None, 450), "campo": (f + .3, None, 688)}
    Z = EN.Z
    return {"passi": (f, None, 70), "salta": (0, None, None), "annuncio1": (f + Z["annuncio"], f + Z["nome"] - .12, 380), "annuncio2": (f + Z["nome"], f + Z["bolla"] - .12, 380),
            "bolla0": (f + Z["bolla"], None, 450), "bottone": (f + Z["bottone"], None, 750)}


def sopra(im, strato_, op, sc, py):
    col, al = strato_
    if sc != 1:
        import cv2
        M = np.float32([[sc, 0, 393 * (1 - sc)], [0, sc, py * 2 * (1 - sc)]])
        col = cv2.warpAffine(col, M, (786, 1704), flags=cv2.INTER_LINEAR)
        al = cv2.warpAffine(al, M, (786, 1704), flags=cv2.INTER_LINEAR)[..., None]
    return im * (1 - al * op) + col * op


def main(rive, out, caso, notte, quali=None):
    durata = EN.FINE + (s(5.0) if caso == "installa" else s(EN.Z["fine"]) + 20)
    quali = quali or list(range(durata))
    cart = out[:-4] + "_fot" if out.endswith(".mp4") else out
    os.makedirs(cart, exist_ok=True)
    U, Q = interfaccia(caso, notte), quando(caso)
    base = ["entrata=true", "schermata=%d" % (1 if caso == "installa" else 0)] + (["gia_utente=true"] if caso == "aggiorna" else []) + (["notte=true"] if notte else [])
    leggi = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32) / 255

    def uno(F):
        p = os.path.join(cart, "f%05d.png" % F)
        im = leggi(RB.scatta(rive + "/app", p, RB.argomenti(base, [], F)))
        if F < (EN.FERMA + EN.FINE) // 2:                      # a meta' della posa ferma quella grande se ne va
            a = [leggi(RB.scatta(rive + "/entrata-" + k, p[:-4] + k + ".png", RB.argomenti(["notte=true"] if notte else [], [], F))) for k in "bn"]
            al = 1 - (a[0] - a[1]).mean(-1, keepdims=True).clip(0, 1)
            im = im * (1 - al) + a[1]
            for k in "bn":
                os.remove(p[:-4] + k + ".png")
        t = F / 60.0
        for n, (t0, t1, py) in Q.items():
            if t < t0 or t1 is not None and t > t1 + .1:
                continue
            op, sc = min(1.0, (t - t0) * 20 + 1 / 3), 0.9 + 0.1 * float(ease((t - t0) / .28, "back"))
            if t1 is not None and t > t1:
                op, sc = 1 - (t - t1) / .1, 1.0
            im = sopra(im, U[n], op, 1 if py is None else sc, py)
        Image.fromarray((im.clip(0, 1) * 255 + .5).astype(np.uint8)).save(p)
        return p
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        files = list(ex.map(uno, quali))
    if out.endswith(".mp4"):
        RB.video(files, out)
    print(out, len(files), "fotogrammi")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], "notte" in a, [int(x) for x in a[-1].split(",")] if a[-1][0].isdigit() else None)
