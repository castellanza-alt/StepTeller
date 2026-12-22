"""Riprende il primo avvio dalla scena Rive (T-037, consegna B): ogni fotogramma e' uno scatto della riga di comando di
Rive, che fa girare la macchina a stati vera con i suoi ingressi; poi ffmpeg monta il video H.264 a 60 fps.

Uso: python riprendi_b.py <scena> <uscita.mp4 | cartella/> <ripresa> [--fotogrammi a,b,c]
  ripresa: giorno | notte-1 | notte-3 | notte-7 | senza-dati-5 | zero-uno | tre-sette (chi usa gia' NEAT; anche con
  -notte in fondo)
Gli ingressi si danno come con `--data`: un valore prima di ogni avanzamento e' quello di partenza, uno a meta' e' un
passo (e Rive avanza di un fotogramma quando lo applica: qui e' contato).
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
import regia_b as R

RIVE = "/opt/homebrew/bin/rive"
TAGLI = [R.s(t) for t in R.TAGLI]
SALTA = 18                                       # le riprese di una schermata sola partono un attimo dopo il cambio


def ripresa(nome):
    """(dati di partenza, eventi [(fotogramma, dato)], primo fotogramma, ultimo)."""
    if nome == "giorno":
        ev = [(TAGLI[i], "avanti=1") for i in range(1, 8)] + [(R.s(t), n + "=1") for t, n in R.REAZIONI]
        return ["schermata=1"], sorted(ev), 0, TAGLI[-1] + 115                   # in fondo la corsa
    if nome.startswith("notte-"):
        k = int(nome[-1])
        return ["schermata=%d" % k, "notte=true"], [], SALTA if k > 1 else 0, TAGLI[k] - TAGLI[k - 1] - (1 if k < 7 else 0)
    if nome == "senza-dati-5":
        a = TAGLI[4]
        ev = [(R.s(t) - a, n + "=1") for t, n in R.REAZIONI]
        return ["schermata=5", "senza_dati=true"], ev, SALTA, TAGLI[5] - a - 1
    base, notte = (nome[:-6], ["notte=true"]) if nome.endswith("-notte") else (nome, [])
    if base == "zero-uno":                       # la 0 intera, poi la 1 corta fino a prima del tocco sul campo
        fine = R.s(R.Z["fine"])
        return ["gia_utente=true", "schermata=0"] + notte, [(fine, "avanti=1")], 0, fine + 75
    if base == "tre-sette":                      # dalla fine della 3 alla partenza
        fine = TAGLI[3] - TAGLI[2]
        return (["gia_utente=true", "schermata=3"] + notte, [(fine, "avanti=1"), (fine + TAGLI[7] - TAGLI[6], "avanti=1")],
                fine - 100, fine + TAGLI[7] - TAGLI[6] + 115)
    raise ValueError(nome)


def argomenti(partenza, eventi, F):
    arg = ["--data=" + d for d in partenza]
    p = 0
    for fe, d in eventi:
        if fe > F:
            break
        arg.append("--advance=%d" % (fe - 1 - p))
        arg.append("--data=" + d)
        p = fe
    arg.append("--advance=%d" % (F - p))
    return arg


def scatta(scena, out, arg):
    r = subprocess.run([RIVE, scena, "--screenshot=" + out] + arg, capture_output=True, text=True)
    if r.returncode or not os.path.exists(out):
        raise RuntimeError(r.stdout[-500:] + r.stderr[-500:])
    return out


def fotogrammi(scena, cart, nome, quali=None, lavoratori=os.cpu_count()):
    partenza, eventi, a, b = ripresa(nome)
    quali = list(range(a, b + 1)) if quali is None else quali
    os.makedirs(cart, exist_ok=True)
    lavori = [(os.path.join(cart, "f%05d.png" % F), argomenti(partenza, eventi, F)) for F in quali]
    with ThreadPoolExecutor(lavoratori) as ex:
        return list(ex.map(lambda l: scatta(scena, *l), lavori))


def video(files, out):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "786x1704", "-r", "60",
                          "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "animation", "-g", "600",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in files:
        im = Image.open(f).convert("RGB")
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    scena, out, nome = sys.argv[1:4]
    quali = None
    if "--fotogrammi" in sys.argv:
        quali = [int(x) for x in sys.argv[sys.argv.index("--fotogrammi") + 1].split(",")]
    if out.endswith(".mp4"):
        cart = out[:-4] + "_fot"
        files = fotogrammi(scena, cart, nome, quali)
        video(files, out)
        print(out, len(files), "fotogrammi")
    else:
        print(len(fotogrammi(scena, out, nome, quali)), "fotogrammi in", out)
