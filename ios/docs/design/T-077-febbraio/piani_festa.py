"""Un paesaggio di festa nelle tre luci (T-077): dai disegni ai due piani dell'app, 3 pixel per punto, stesse funzioni di luce della citta' di oggi (T-041).
python piani_festa.py <uscita> : scrive <uscita>/monte-<luce>.png e citta-<luce>.png interi; il taglio a pezzi e' quello di sempre."""
import os, subprocess, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
T = "/Volumes/SSD/Temp/NEAT/t077/"; sys.path[:0] = [T + "sorgenti", T + "sorgenti/ios/docs/design/T-041-mondo"]
from PIL import Image
import strada as M, piani as MO
import venezia as V
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; LUCI = ("giorno", "sera", "notte"); ALTO = 672
M.FORZA = dict(giorno=0, sera=.85, notte=1)


def rendi(svg, nome, w, k=3.0, doppio=2):
    """L'SVG in punti -> RGB premoltiplicato + A, k pixel per punto; reso al doppio e ridotto, cosi' le linee sottili restano pulite."""
    L = T + "lavoro/"; q = k * doppio; W, H = round(w * k) * doppio, round(ALTO * k) * doppio; f, o, fette = L + nome + ".html", L + nome + ".png", []
    for x in range(0, W, 4200):                            # a strisce: Chrome non fa finestre larghissime
        l = min(4200, W - x); open(f, "w").write('<!doctype html><meta charset="utf-8"><style>body{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%f 0 %f %f">%s</svg>' % (l, H, x / q, l / q, H / q, svg)); prima = os.path.getmtime(o) if os.path.exists(o) else 0
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--user-data-dir=" + L + "chrome", "--default-background-color=00000000", "--window-size=%d,%d" % (l, H), "--screenshot=" + o, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180); assert os.path.getmtime(o) > prima
        a = np.asarray(Image.open(o).convert("RGBA")).astype(np.float32) / 255; fette.append(a[:H, :l])
    a = np.concatenate(fette, 1); a[..., :3] *= a[..., 3:]; return cv2.resize(a, (W // doppio, H // doppio), interpolation=cv2.INTER_AREA)


def accendi(a, luci, luce, aria, vela=0.0, velo="B9DAF4"):
    """Dal disegno di giorno alla luce chiesta: foschia, tinta, finestre calde e il loro alone."""
    al = a[..., 3:]; rgb = np.clip(a[..., :3] / np.maximum(al, 1e-3), 0, 1); rgb = rgb * (1 - vela) + MO.hexa(velo) * vela; z = M.tinta(rgb.astype(np.float32), luce, aria) * al; f = M.FORZA[luce]
    if f:
        E = M.CALDO * luci[..., 3:]; M.S = 3.0; z = z * (1 - E.max(2, keepdims=True) * f) + E * f; z = z + MO.alone(E.astype(np.float32), .22 * f * f) * al
    return np.dstack([np.clip(z, 0, 1), al]).astype(np.float32)


def sopra(p, q):
    return q + p * (1 - q[..., 3:])


def monti(luce, larga, scala=.66, base=404.0):
    """Le montagne di oggi, piu' piccole e piu' basse: dalla laguna, d'inverno, si vedono cosi'."""
    from piani_oggi import piano
    im = np.asarray(piano("monte", luce)).astype(np.float32) / 255; im = im[:round(470 * 3), :round(780 * 3)]; im[..., 1] = np.minimum(im[..., 1], np.maximum(im[..., 0], im[..., 2])); im[..., :3] *= im[..., 3:]; c = cv2.GaussianBlur(np.argmax(im[..., 3] > .5, 0).astype(np.float32)[None], (31, 1), 0)[0]; serve = round(larga / scala) + 90
    # la catena si allunga con un pezzo di se stessa, mai a specchio: si taglia dove le due creste hanno la stessa altezza
    k = 150; _, a, b = min(((abs(c[a] - c[b]) + .3 * abs((c[a] - c[a - 60]) - (c[b + 60] - c[b])), a, b) for a in range(1650, 2180, 6) for b in range(160, 800, 6) if a - b + im.shape[1] >= serve + k), key=lambda t: t[0])
    # taglio netto lungo la riga dove i due pezzi si somigliano di piu': niente dissolvenza, niente macchie sfocate
    A, B = im[:, a - k:a + k], im[:, b - k:b + k]; e = cv2.GaussianBlur(np.abs(A - B).sum(2), (0, 0), 1.5); m = e.copy(); H, L = m.shape
    for y in range(1, H):
        q = m[y - 1]; m[y] += np.minimum(q, np.minimum(np.r_[1e9, q[:-1]], np.r_[q[1:], 1e9]))
    x = int(np.argmin(m[-1])); riga = np.zeros(H, int)
    for y in range(H - 1, -1, -1):
        riga[y] = x; x0 = max(0, x - 1); x = x0 + int(np.argmin(m[y - 1, x0:x + 2])) if y else x
    u = np.clip(np.arange(L)[None, :] - riga[:, None] + .5, 0, 1)[..., None].astype(np.float32); im = np.concatenate([im[:, :a - k], A * (1 - u) + B * u, im[:, b + k:]], 1)
    d = (round(im.shape[1] * scala), round(im.shape[0] * scala)); im = cv2.resize(im, d, interpolation=cv2.INTER_AREA); o = np.zeros((ALTO * 3, larga, 4), np.float32); y = round((base + 14) * 3) - d[1]; o[y:y + d[1]] = im[:, 20:20 + larga]; return o


def scrivi(a, nome, dest):
    al = a[..., 3:]; q = np.dstack([np.clip(a[..., :3] / np.maximum(al, 1e-3), 0, 1), al]); Image.fromarray((q * 255 + .5).astype(np.uint8)).save(dest + nome + ".png")


def venezia(dest, luci=LUCI):
    os.makedirs(dest, exist_ok=True); g, l = V.citta(); C, CL = rendi(g, "v-citta", 1413), rendi(l, "v-citta-l", 1413); g, l = V.laguna(); G, GL = rendi(g, "v-laguna", 846.333), rendi(l, "v-laguna-l", 846.333); g, l = V.grande(); B, BL = rendi(g, "v-grande", 846.333), rendi(l, "v-grande-l", 846.333)
    for q in luci:
        scrivi(accendi(C, CL, q, .55, .19), "citta-" + q, dest); f = monti(q, G.shape[1]); h = MO.hexa({"giorno": "7DB8F0", "sera": "F0A48E", "notte": "31477C"}[q]); f[..., :3] = f[..., :3] * .80 + h * .20 * f[..., 3:]
        # il campanile grande sta fra la laguna e la citta': foschia a meta' strada
        o = sopra(sopra(f, accendi(G, GL, q, 1, .22, "A9D2F2")), accendi(B, BL, q, .75, .15, "A9D2F2")); o[round(500 * 3):] = 0; scrivi(o, "monte-" + q, dest); print(q, flush=True)


def parigi(dest, luci=LUCI):
    import parigi as Q
    os.makedirs(dest, exist_ok=True); r = lambda n, w: [rendi(x, "p-%s%d" % (n, i), w) for i, x in enumerate(getattr(Q, n)())]; C, CL = r("citta", 1413); G, GL = r("fondo", 846.333); B, BL = r("torre", 846.333)
    for q in luci:                                         # niente montagne: dietro i tetti c'e' il cielo. La torre non ha luci
        scrivi(accendi(C, CL, q, .55, .14), "citta-" + q, dest); o = sopra(accendi(G, GL, q, 1, .24, "A9D2F2"), accendi(B, BL, q, .75, .08, "A9D2F2")); o[round(500 * 3):] = 0; scrivi(o, "monte-" + q, dest); print(q, flush=True)


def muraglia(dest, luci=LUCI):
    import muraglia as Q
    os.makedirs(dest, exist_ok=True); r = lambda n, w: [rendi(x, "w-%s%d" % (n, i), w) for i, x in enumerate(getattr(Q, n)())]; C, CL = r("citta", 1413); B, BL = r("cresta", 846.333)
    for q in luci:                                         # dietro la cresta restano le montagne di oggi, piu' basse
        scrivi(accendi(C, CL, q, .55, .12), "citta-" + q, dest); f = monti(q, B.shape[1]); h = MO.hexa({"giorno": "7DB8F0", "sera": "F0A48E", "notte": "31477C"}[q]); f[..., :3] = f[..., :3] * .72 + h * .28 * f[..., 3:]; o = sopra(f, accendi(B, BL, q, .75, .10, "A9D2F2")); o[round(500 * 3):] = 0; scrivi(o, "monte-" + q, dest); print(q, flush=True)


if __name__ == "__main__":                                 # piani_festa.py <uscita> [citta'] [luci...]
    globals()[sys.argv[2] if len(sys.argv) > 2 else "venezia"](sys.argv[1], sys.argv[3:] or LUCI)
