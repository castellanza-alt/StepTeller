"""Prove dei file Rive con la sciarpa: ogni fotogramma e' uno scatto della riga di comando di Rive, su bianco e su nero (alfa vera).
Uso: python prova_rive.py stati | entrata      -> fogli in t046/giro/
     python prova_rive.py pose                 -> le 18 pose ferme (widget, avvio, primo istante della Home) in t046/consegna/Mondo/slo/
     python prova_rive.py video                -> Slo in tutti gli stati, dal file vero, in t046/T-046-A-slo.mp4"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import slo_rive as Q
from riprendi_b import scatta, argomenti
import numpy as np
from PIL import Image, ImageDraw
R, G = Q.T046, "/Volumes/SSD/Temp/NEAT/t046/giro"


def alfa(scena, nome, arg):
    im = []
    for c in ("FFFFFF", "000000"):
        f = os.path.join(G, ".%s-%s.png" % (nome, c)); scatta("%s/%s-%s" % (R, scena, c), f, arg); im.append(np.asarray(Image.open(f).convert("RGB")).astype(np.float32) / 255)
    a = (1 - (im[0] - im[1]).mean(-1, keepdims=True)).clip(0, 1); return im[1], a              # colore gia' moltiplicato, trasparenza


def su(im, fondo):
    c, a = im; return Image.fromarray(((c + np.array(fondo, np.float32) / 255 * (1 - a)).clip(0, 1) * 255 + .5).astype(np.uint8))


STATI = {"fermo": ([], [], (30, 100)), "passo": (["cammina=true"], [], (60, 66, 72, 78)), "corsa": (["cammina=true", "corre=true"], [], (60, 64, 68, 72)),
         "dorme": (["dorme=true"], [], (100, 240)), "saluta": ([], [(10, "saluta=1")], (30, 50, 70, 100)), "esulta": ([], [(10, "esulta=1")], (24, 36, 48, 60, 72, 90)),
         "tocco": ([], [(10, "tocco=1")], (24, 40, 56, 66)), "annuisce": ([], [(10, "annuisce=1")], (30,))}
CIELO = [(214, 226, 226), (240, 205, 170), (52, 62, 110)]

if __name__ == "__main__":
    if sys.argv[1] == "stati":
        lav = [(n, l, F) for l in range(3) for n, (p, ev, fs) in STATI.items() for F in fs]
        def uno(q):
            n, l, F = q; p, ev, _ = STATI[n]; im = su(alfa("slo", "%s%d%d" % q, argomenti(p + ["luce=%d" % l], ev, F)), CIELO[l]); ImageDraw.Draw(im).text((8, 8), "%s %d" % (n, F), fill=(255, 0, 0)); return im
        ims = list(ThreadPoolExecutor(6).map(uno, lav)); per = len(lav) // 3
        for l in range(3):
            col = 7; fo = Image.new("RGB", (col * 400, -(-per // col) * 440), CIELO[l])
            for i, im in enumerate(ims[l * per:(l + 1) * per]):
                fo.paste(im.crop((80, 80, 480, 520)), (i % col * 400, i // col * 440))
            fo.save("%s/rive-stati-%d.png" % (G, l))
    elif sys.argv[1] == "pose":                                # gli stessi istanti di oggi (T-039, slo_ferme.py), 560 x 560, piedi a (280, 512)
        POSE = {"ferma": ([], [], 40), "cammina": (["cammina=true"], [], 84), "saluta": ([], [(10, "saluta=1")], 68), "esulta": ([], [(10, "esulta=1")], 40),
                "felice": ([], [(10, "tocco=1")], 26), "dorme": (["dorme=true"], [], 160)}
        def uno(q):
            n, l = q; p, ev, F = POSE[n]; c, a = alfa("slo", "posa-%s%d" % q, argomenti(p + ["luce=%d" % l], ev, F)); rgb = np.where(a > .004, c / np.maximum(a, .004), 0)
            f = "/Volumes/SSD/Temp/NEAT/t046/consegna/Mondo/slo/%s_%s.webp" % (n, ("giorno", "sera", "notte")[l])
            Image.fromarray((np.dstack([rgb, a]).clip(0, 1) * 255 + .5).astype(np.uint8)).save(f, quality=90, method=6); return os.path.getsize(f)
        print("pose, byte in tutto:", sum(ThreadPoolExecutor(6).map(uno, [(n, l) for n in POSE for l in range(3)])))
    elif sys.argv[1] == "video":
        import subprocess
        ev = [(60, "cammina=true"), (190, "corre=true"), (330, "cammina=false"), (331, "corre=false"), (390, "esulta=1"), (540, "saluta=1"), (720, "tocco=1"), (830, "dorme=true"), (960, "luce=1"), (1040, "luce=2")]
        cart = G + "/slo-video"; os.makedirs(cart, exist_ok=True); N = 1140
        fs = list(ThreadPoolExecutor(6).map(lambda F: scatta(R + "/slo-D6E2E2", "%s/f%05d.png" % (cart, F), argomenti([], ev, F)), range(N)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-r", "60", "-i", cart + "/f%05d.png", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "/Volumes/SSD/Temp/NEAT/t046/T-046-A-slo.mp4"])
    else:
        fs = [40, 48, 60, 72, 85, 100, 110, 125, 135, 145, 155, 170, 185, 200, 215, 240]
        for l, d in enumerate(([], ["notte=true"])):
            ims = list(ThreadPoolExecutor(6).map(lambda F: su(alfa("entrata", "e%d%d" % (l, F), argomenti(d, [], F)), CIELO[l * 2]).resize((393, 852), Image.LANCZOS), fs))
            fo = Image.new("RGB", (8 * 393, 2 * 852))
            for i, im in enumerate(ims):
                fo.paste(im, (i % 8 * 393, i // 8 * 852))
            fo.save("%s/rive-entrata-%d.png" % (G, l))
