"""Il cappuccio di T-077 quando Slo dorme: resta fuori, addosso al guscio. Stessi riccioli, corna, orecchi e lana di disegni.py (T-077), messi lungo l'arco dell'apertura."""
import os, subprocess, sys
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import guscio as G
sys.path.append("/Volumes/SSD/Temp/NEAT/t085")           # git show origin/design/T-077-febbraio:ios/docs/design/T-077-febbraio/disegni.py > …/t085/disegni_t077.py
import disegni_t077 as D                                  # copia di T-077-febbraio/disegni.py (ramo design/T-077-febbraio)

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; LAV = "/Volumes/SSD/Temp/NEAT/t085/lavoro/"


def svg():
    D.C, D.A_ = (600.0, 1215.0), 1400.0                   # riccioli tutti uguali: il guscio non gira come la testa
    col, chiaro, scuro, ric, _ = D.LANA["avena"]; sp = lambda p, x, y: [(a + x, b + y) for a, b in p]
    bordo = G.arco(24, 9, 173, 260); q = np.linspace(0, 1, 200); largo = 46 + 118 * np.sin(np.pi * np.clip(q * 1.06 - .03, 0, 1)) ** .8; b = G.arco(24, 12, 170, 200); f = np.stack([600 + (b[:, 0] - 600) * (1 + largo * .55 / 392), b[:, 1] - largo * np.clip((1240 - b[:, 1]) / 300, 0, 1)], 1)
    lana = np.vstack([f, b[::-1]]); o = ["<defs>%s</defs>" % D.SFOCA, D.orecchio((962, 872), (1078, 930), 72, 6, col, scuro)]
    o.append('<defs><clipPath id="lana"><path d="%s"/></clipPath><radialGradient id="gl" gradientUnits="userSpaceOnUse" cx="640" cy="680" r="520"><stop offset="0" stop-color="%s"/><stop offset=".45" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient></defs>' % (D.d(lana), chiaro, col, scuro))
    o.append(D.filo(f, D.FILO * 2) + '<path d="%s" fill="url(#gl)"/><g clip-path="url(#lana)">' % D.d(lana))
    for r, w in ((52, .10), (84, .06), (116, .02), (148, 0)):  # la maglia: file di V lungo l'arco
        p = G.arco(24 + r, 16, 166, 78); z = p + np.stack([np.zeros(78), np.where(np.arange(78) % 2, 9, 0)], 1); o.append(D.filo(z, 5.0, scuro, opacity=.55))
    o.append(D.filo(f, 40, scuro, opacity=.5, filter="url(#s12)")); V, L = sp(D.CORNO_V, 34, 622), sp(D.CORNO_L, 84, 626)
    for p, w in ((V, 66), (L, 54)):
        o.append(D.filo(D.morbida(p, 12, False) + (-4, 16), w, "#6b4a2a", opacity=.38, filter="url(#s7)"))
    o.append("</g>" + D.corno(L, 58, 8, 9) + D.corno(V, 72, 9, 10))
    o.append(D.fiocchi([((512, 688), 19), ((458, 744), 19), ((493, 721), 23)], ric) + D.fiocchi([((710, 692), 16), ((768, 724), 16), ((737, 713), 19)], ric)); o.append(D.nuvolette(bordo[::1], 60, 34)); o.append(D.orecchio((236, 880), (92, 952), 86, -12, col, scuro)); return "".join(o)


def pezzo():
    os.makedirs(LAV, exist_ok=True); f, u = LAV + "cappuccio.html", LAV + "cappuccio.png"; w, h = G.X1 - G.X0, G.Y1 - G.Y0
    open(f, "w").write('<body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%d %d %d %d" style="display:block">%s</svg>' % (G.W, G.H, G.X0, G.Y0, w, h, svg())); prima = os.path.getmtime(u) if os.path.exists(u) else 0
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--user-data-dir=" + LAV + "chrome", "--default-background-color=00000000", "--window-size=%d,%d" % (G.W, G.H), "--screenshot=" + u, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120); assert os.path.getmtime(u) > prima
    return np.asarray(Image.open(u).convert("RGBA")).astype(np.float32)[:G.H, :G.W] / 255
