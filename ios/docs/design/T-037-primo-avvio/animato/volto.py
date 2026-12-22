"""Le parti nuove del volto di Slo (T-037, secondo giro), aggiunte ai pezzi dell'ottavo giro di T-036.

- testa_nb: la testa senza bocca (la pelle sotto la riga della bocca ridipinta dai pixel vicini);
- bocca_chiusa: la bocca dell'immagine di William, staccata con la trasparenza misurata sull'inchiostro;
- bocca_aperta, bocca_parla, bocca_felice: bocche aperte disegnate con lo stesso inchiostro (bordo nero, dentro
  rosso scuro, lingua rosa), che partono dagli stessi angoli della bocca chiusa;
- chiuso_s, chiuso_d: occhi chiusi (arco nero pieno con le ciglia verso l'esterno, come quelle aperte);
- felice_s, felice_d: occhi chiusi all'insu', per l'esultanza.
Scrive i PNG e volto.json (centro e perno in coordinate del ritaglio di lavoro) nella cartella data.
"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

QUI = os.path.dirname(os.path.abspath(__file__))
SCENA = os.path.normpath(os.path.join(QUI, "../../T-036-concetto/rive/slo-in-piedi/scena"))
INK = (20, 20, 20)
K = 4                                         # sovracampionamento del disegno


def carica(nome):
    return np.asarray(Image.open(os.path.join(SCENA, nome + ".webp")).convert("RGBA")).astype(np.float32)


def angolo_testa(pz):
    p = pz["testa"]
    return p["cx"] - p["larg"] / 2.0, p["cy"] - p["alt"] / 2.0


def testa_senza_bocca(pz):
    t = carica("testa")
    ox, oy = angolo_testa(pz)
    x0, y0, x1, y1 = 418, 440, 575, 505                      # riquadro della bocca nella testa
    rgb = t[..., :3].astype(np.uint8).copy()
    scuro = rgb.max(2) < 200
    m = np.zeros(scuro.shape, np.uint8)
    m[y0:y1, x0:x1] = scuro[y0:y1, x0:x1]
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    pelle = cv2.inpaint(rgb, m, 9, cv2.INPAINT_TELEA)
    pelle = cv2.GaussianBlur(pelle, (0, 0), 1.2) * (m[..., None] > 0) + pelle * (m[..., None] == 0)
    nb = t.copy()
    nb[..., :3] = pelle
    # la bocca vera: trasparenza dall'inchiostro misurato rispetto alla pelle ridipinta
    sk = pelle[y0:y1, x0:x1].astype(np.float32).mean(2)
    v = t[y0:y1, x0:x1, :3].mean(2)
    a = np.clip((sk - v) / np.maximum(sk - 20.0, 1), 0, 1) * (cv2.dilate(m, np.ones((5, 5), np.uint8))[y0:y1, x0:x1] > 0)
    bocca = np.zeros((y1 - y0, x1 - x0, 4), np.float32)
    bocca[..., :3] = INK
    bocca[..., 3] = a * 255
    return nb, bocca, (ox + (x0 + x1) / 2.0, oy + (y0 + y1) / 2.0)


def tela(w, h):
    im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def riduci(im):
    w, h = im.size
    a = np.asarray(im).astype(np.float32)
    pm = a.copy()
    pm[..., :3] *= a[..., 3:4] / 255.0
    pm = cv2.resize(pm, (w // K, h // K), interpolation=cv2.INTER_AREA)
    al = pm[..., 3:4]
    pm[..., :3] = np.where(al > 0, pm[..., :3] * 255.0 / np.maximum(al, 1e-3), 0)
    return np.clip(pm, 0, 255)


def curva(p0, p1, p2, n=60):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)


def tratto(d, pts, w0, w1=None, col=INK):
    """Tratto a pennello: spessore da w0 a w1 lungo la curva (punte affusolate se w1 piccolo)."""
    w1 = w0 if w1 is None else w1
    pts = np.asarray(pts)
    n = len(pts)
    for i in range(n):
        u = i / (n - 1)
        w = (w0 + (w1 - w0) * u) * K / 2
        x, y = pts[i] * K
        d.ellipse((x - w, y - w, x + w, y + w), fill=col + (255,))


def bocca_aperta(larg, giu, su_angoli, lingua=True, W=200, H=150):
    """Bocca aperta: sopra una curva appena a sorriso tra i due angoli, sotto una U profonda `giu`."""
    im, d = tela(W, H)
    cx, cy = W / 2, 26
    l, r = (cx - larg / 2, cy - su_angoli), (cx + larg / 2, cy - su_angoli)
    sopra = curva(l, (cx, cy + 6), r)
    t = np.linspace(0, 1, 80)[:, None]
    sotto = np.array(r) + (np.array(l) - np.array(r)) * t
    sotto = np.column_stack([cx + (sotto[:, 0] - cx) * (1 - 0.18 * np.sin(np.pi * t[:, 0]) ** 2),
                             sotto[:, 1] + giu * np.sin(np.pi * t[:, 0]) ** 0.8])
    poly = [tuple(p * K) for p in np.vstack([sopra, sotto])]
    d.polygon(poly, fill=(120, 28, 30, 255))
    if lingua:
        lm = Image.new("L", im.size, 0)
        ImageDraw.Draw(lm).polygon(poly, fill=255)
        li = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(li).ellipse(((cx - larg * .28) * K, (cy + giu * .55) * K, (cx + larg * .28) * K, (cy + giu * 1.6) * K),
                                   fill=(236, 112, 112, 255))
        im.paste(li, (0, 0), Image.fromarray(np.minimum(np.asarray(lm), np.asarray(li)[..., 3])))
    tratto(d, np.vstack([sopra, sotto, sopra[:1]]), 7.5)
    for p, s in ((l, -1), (r, 1)):                       # i riccioli agli angoli, come nella bocca chiusa
        tratto(d, curva(p, (p[0] + s * 5, p[1] - 3), (p[0] + s * 7, p[1] - 9), 20), 7, 3)
    return riduci(im), (cx, cy)


def occhio_chiuso(larg, verso, ciglia, felice=False, W=280, H=120):
    """Occhio chiuso: arco nero pieno (verso il basso; all'insu' se felice) e le ciglia dalla parte `ciglia`."""
    im, d = tela(W, H)
    cx, cy = W / 2, H / 2
    a, b = (cx - larg / 2, cy), (cx + larg / 2, cy)
    pancia = -34 if felice else 26
    arco = curva(a, (cx, cy + pancia), b, 80)
    w = np.sin(np.linspace(0, np.pi, 80)) ** 0.7 * 15 + 10  # piu' spesso al centro, come la palpebra
    for i in range(80):
        x, y = arco[i] * K
        r = w[i] * K / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=INK + (255,))
    if not felice:
        e = a if ciglia < 0 else b
        for k, (dx, dy) in enumerate(((-22, -18), (-28, 0))):
            p2 = (e[0] + ciglia * -dx, e[1] + dy)
            tratto(d, curva(e, ((e[0] + p2[0]) / 2, e[1] + dy * .2 - 3), p2, 24), 10, 2.5)
    return riduci(im), (cx, cy)


def palpebra(pz, o, k, ciglia):
    """Occhio con la palpebra scesa a `k` (0 aperto, 1 chiuso): la parte sopra la riga sparisce (sotto c'e' la pelle
    della testa) e lungo la riga c'e' il bordo nero della palpebra, con le ciglia all'esterno. La riga segue la forma
    dell'occhio, quindi scende curva come una palpebra vera e l'occhio non si schiaccia."""
    e = carica("occhio_" + o)
    b = carica("buio_" + o)
    pe, pb = pz["occhio_" + o], pz["buio_" + o]
    h, w = e.shape[:2]
    # maschera del bulbo (il velo scuro dell'ottavo giro) portata nelle coordinate dell'occhio
    dx = (pb["cx"] - pb["larg"] / 2.0) - (pe["cx"] - pe["larg"] / 2.0)
    dy = (pb["cy"] - pb["alt"] / 2.0) - (pe["cy"] - pe["alt"] / 2.0)
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    bulbo = cv2.warpAffine(b[..., 3], M, (w, h)) > 128
    cols = np.where(bulbo.any(0))[0]
    x0, x1 = cols.min(), cols.max()
    top = np.array([np.argmax(bulbo[:, x]) if bulbo[:, x].any() else 0 for x in range(w)], float)
    bot = np.array([h - 1 - np.argmax(bulbo[::-1, x]) if bulbo[:, x].any() else 0 for x in range(w)], float)
    xs = np.arange(w)
    dentro = (xs >= x0) & (xs <= x1)
    alto = float((bot - top)[dentro].max())
    giu = top + k * alto                                     # il bordo di sopra dell'occhio che scende: stessa curva,
    b = max(0.0, (k - 0.45) / 0.55)                          # poi sempre piu' piatta verso l'occhio chiuso
    piano = giu[dentro & (giu < bot)].mean() if (dentro & (giu < bot)).any() else giu[dentro].mean()
    giu = (1 - b) * giu + b * piano
    vis = dentro & (giu < bot - 1)                           # dove la palpebra e' ancora dentro l'occhio
    riga = np.interp(xs, xs[dentro], giu[dentro])            # il taglio prosegue anche fuori: niente avanzi ai lati
    riga = cv2.GaussianBlur(riga.reshape(1, -1).astype(np.float32), (0, 0), 1.5).ravel()
    out = e.copy()
    yy = np.arange(h)[:, None]
    taglio = np.clip(yy - riga[None, :] + 0.5, 0, 1)        # sopra la riga trasparente, bordo di mezzo pixel
    out[..., 3] *= taglio
    # bordo della palpebra e ciglia, disegnati a 4x
    pad = 40
    im, d = tela(w + 2 * pad, h + 2 * pad)
    sel = np.where(vis)[0]
    pts = np.column_stack([xs[sel] + pad, riga[sel] + pad]).astype(float)
    lung = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    u = np.linspace(0, lung[-1], int(lung[-1] * 2) + 2)
    pts = np.column_stack([np.interp(u, lung, pts[:, 0]), np.interp(u, lung, pts[:, 1])])
    n = len(pts)
    spess = np.sin(np.linspace(0, np.pi, n)) ** 0.6 * 6 + 9
    for i in range(n):
        x, y = pts[i] * K
        r = spess[i] * K / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=INK + (255,))
    est = pts[0] if ciglia < 0 else pts[-1]
    for ddx, ddy in ((-22, -18), (-28, 0)):
        p2 = (est[0] + ciglia * -ddx, est[1] + ddy)
        tratto(d, curva(est, ((est[0] + p2[0]) / 2, est[1] + ddy * .2 - 3), p2, 24), 10, 2.5)
    linea = riduci(im)
    tela_o = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.float32)
    tela_o[pad:pad + h, pad:pad + w] = out
    a1, a2 = linea[..., 3:4] / 255.0, tela_o[..., 3:4] / 255.0
    rgb = linea[..., :3] * a1 + tela_o[..., :3] * a2 * (1 - a1)
    al = a1 + a2 * (1 - a1)
    res = np.concatenate([np.where(al > 0, rgb / np.maximum(al, 1e-4), 0), al * 255], 2)
    return res, (pe["cx"], pe["cy"])


def salva(cart, nome, arr, centro_crop, info):
    Image.fromarray(arr.astype(np.uint8)).save(os.path.join(cart, nome + ".png"))
    info[nome] = {"file": nome + ".png", "cx": float(centro_crop[0]), "cy": float(centro_crop[1]),
                  "larg": arr.shape[1], "alt": arr.shape[0]}


def fai(cart):
    os.makedirs(cart, exist_ok=True)
    pz = json.load(open(os.path.join(SCENA, "pezzi.json")))["pezzi"]
    info = {}
    nb, bocca, cb = testa_senza_bocca(pz)
    salva(cart, "testa_nb", nb, (pz["testa"]["cx"], pz["testa"]["cy"]), info)
    salva(cart, "bocca_chiusa", bocca, cb, info)
    bx, by = cb[0] + 1, cb[1] - 6                         # dove stanno gli angoli della bocca chiusa (circa)
    for nome, (larg, giu, su) in {"bocca_parla": (84, 26, 1), "bocca_aperta": (108, 46, 3), "bocca_felice": (128, 58, 8)}.items():
        arr, (cx, cy) = bocca_aperta(larg, giu, su)
        salva(cart, nome, arr, (bx + arr.shape[1] / 2 - cx, by + arr.shape[0] / 2 - cy), info)
    for o, larg, ciglia in (("s", 196, -1), ("d", 112, 1)):
        p = pz["occhio_" + o]
        for nome, fel in (("chiuso_", False), ("felice_", True)):
            arr, (cx, cy) = occhio_chiuso(larg, 0, ciglia, fel)
            centro = (p["cx"] - 4 * ciglia, p["cy"] + (14 if fel else 34))
            salva(cart, nome + o, arr, (centro[0] + arr.shape[1] / 2 - cx, centro[1] + arr.shape[0] / 2 - cy), info)
    for o, ciglia in (("s", -1), ("d", 1)):
        for i, k in enumerate((0.32, 0.62, 0.86)):
            arr, c = palpebra(pz, o, k, ciglia)
            salva(cart, "palpebra%d_%s" % (i + 1, o), arr, c, info)
    json.dump(info, open(os.path.join(cart, "volto.json"), "w"), indent=1)
    return info


if __name__ == "__main__":
    print(fai(sys.argv[1] if len(sys.argv) > 1 else "/Volumes/SSD/Temp/NEAT/t037-animato/volto").keys())
