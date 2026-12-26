"""Scatta fotogrammi dalla scena Rive (riga di comando di Rive, senza finestra) e li monta in video o fogli.

Ogni fotogramma e' uno scatto a se': `rive <scena> --screenshot=f.png [--data=...] --advance=N ...`, in parallelo.
Le sequenze sono liste di passi: ("avanza", n) oppure ("dato", "nome=valore"); un dato messo prima di ogni
avanzamento e' un valore di partenza, messo dopo e' un passo (Rive avanza di un fotogramma quando lo applica).
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from base import *

RIVE = "/opt/homebrew/bin/rive"


def argomenti(passi, fotogramma):
    """Argomenti per scattare il fotogramma numero `fotogramma` (0 = prima di tutto) di una sequenza di passi."""
    arg, resto = [], fotogramma
    for tipo, v in passi:
        if tipo == "dato":
            if arg and resto <= 0:            # un dato a meta' corsa: solo se ci siamo arrivati
                break
            arg.append("--data=" + v)
            if any(a.startswith("--advance") for a in arg):
                resto -= 1                    # il dato a meta' corsa consuma un fotogramma
        else:
            n = min(v, resto)
            if n > 0 or not any(a.startswith("--advance") for a in arg):
                arg.append("--advance=%d" % n)
            resto -= n
            if resto <= 0 and n < v:
                break
    return arg


def scatta(scena, uscita, arg):
    r = subprocess.run([RIVE, scena, "--screenshot=" + uscita] + arg, capture_output=True, text=True)
    testo = r.stdout + r.stderr
    if (r.returncode != 0 or not os.path.exists(uscita) or re.search(r"\b[1-9]\d* errors?\b", testo)
            or "no property" in testo or ", mid-run:" in testo):
        raise RuntimeError("scatto fallito %s %s\n%s\n%s" % (uscita, arg, r.stdout[-600:], r.stderr[-600:]))
    return uscita


def serie(scena, cartella, passi, fotogrammi, prefisso="f", lavoratori=8):
    """Scatta i fotogrammi indicati; restituisce i percorsi in ordine."""
    os.makedirs(cartella, exist_ok=True)
    lavori = [(os.path.join(cartella, "%s%04d.png" % (prefisso, f)), argomenti(passi, f)) for f in fotogrammi]
    with ThreadPoolExecutor(lavoratori) as ex:
        return list(ex.map(lambda l: scatta(scena, l[0], l[1]), lavori))


if __name__ == "__main__":
    # prova: python riprendi.py <scena> <cartella> <primo> <ultimo>
    scena, cartella, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    print(len(serie(scena, cartella, [("avanza", 100000)], range(a, b + 1))), "fotogrammi")
