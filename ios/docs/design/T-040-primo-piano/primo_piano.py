"""I pezzi di Slo per il primo piano (T-040): gli stessi dell'ottavo giro e di volto.py, a 1,8 volte l'immagine di William e con
i bordi ricalcolati (nitida.py), di giorno e di notte. Uso: python primo_piano.py <volto> <cartella>
Scrive <pezzo>.webp, <pezzo>_notte.webp e pezzi.json (centri, perni, scala = pixel di William per pixel del pezzo)."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(QUI, "../T-037-primo-avvio/animato"), os.path.join(QUI, "../T-036-concetto/rive/slo-in-piedi")]
import numpy as np
import cv2
from PIL import Image
import luci_slo as L
import volto as V
from nitida import nitida, livello
K = 1.8
MENTO = {"testa": (188, 604, 512, 668), "corpo": (276, 88, 602, 142)}      # le pieghe sotto il mento, a cavallo di due pezzi
DISEGNATI = {"bocca_parla", "bocca_aperta", "bocca_felice", "chiuso_s", "chiuso_d", "felice_s", "felice_d"}


def ridisegna():
    """Le bocche aperte e gli occhi chiusi sono disegnati da volto.py: qui si ridisegnano piu' fitti, non si ingrandiscono."""
    vecchio, V.K = V.K, 16
    def riduci(im):
        a = np.asarray(im).astype(np.float32)
        w, h = im.size
        n = (round(w / 16 * K), round(h / 16 * K))
        a[..., :3] *= a[..., 3:4] / 255
        r = cv2.resize(a, n, interpolation=cv2.INTER_AREA)
        r[..., :3] = np.where(r[..., 3:4] > 0, r[..., :3] * 255 / np.maximum(r[..., 3:4], 1e-3), 0)
        return np.clip(r, 0, 255)
    vr, V.riduci = V.riduci, riduci
    out = {n: V.bocca_aperta(*a)[0] for n, a in {"bocca_parla": (84, 26, 1), "bocca_aperta": (108, 46, 3), "bocca_felice": (128, 58, 8)}.items()}
    for o, larg, c in (("s", 196, -1), ("d", 112, 1)):
        for n, f in (("chiuso_", False), ("felice_", True)):
            out[n + o] = V.occhio_chiuso(larg, 0, c, f)[0]
    V.K, V.riduci = vecchio, vr
    return out


def fai(volto, dest):
    os.makedirs(dest, exist_ok=True)
    pz = json.load(open(os.path.join(L.SL.SCENA, "pezzi.json")))["pezzi"]
    vo = json.load(open(os.path.join(volto, "volto.json")))
    sorg = {n: (os.path.join(L.SL.SCENA, p["file"]), p) for n, p in pz.items() if n not in ("testa", "buio_s", "buio_d", "ombra")}
    for n, p in vo.items():
        sorg["testa" if n == "testa_nb" else n] = (os.path.join(volto, p["file"]), p)
    fo = L.forma(sorg)
    dis = ridisegna()
    out = {}
    for n, (f, p) in sorg.items():
        a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32)
        if n == "braccio_v":                     # un segnetto grigio rimasto nell'immagine: da vicino sembra sporco
            x0, y0, x1, y1 = 32, 168, 88, 234
            q = a[y0:y1, x0:x1, :3]
            q[:] = cv2.GaussianBlur(cv2.inpaint(q.astype(np.uint8), np.pad(np.ones((y1 - y0 - 8, x1 - x0 - 8), np.uint8), 4), 9, cv2.INPAINT_TELEA), (0, 0), 3)
        if n in DISEGNATI:
            r = dis[n]
        elif n == "bocca_chiusa":
            m = livello(a[..., 3], 120, K, 0.8)
            r = np.dstack([np.full(m.shape + (3,), 12.0), m * 255])
        else:
            r = nitida(a, K, guance=n == "testa", morbida=MENTO.get(n))
        r = np.clip(r, 0, 255).astype(np.float32) / 255
        sc = a.shape[1] / r.shape[1]
        L.salva(r, os.path.join(dest, n + ".webp"))
        L.salva(L.illumina_notte(r, p["cx"], p["cy"], sc, fo), os.path.join(dest, n + "_notte.webp"))
        out[n] = {"cx": p["cx"], "cy": p["cy"], "scala": sc}
        if n in pz:
            out[n]["perno"] = pz[n]["perno"]
    out["testa"]["perno"] = pz["testa"]["perno"]
    json.dump(out, open(os.path.join(dest, "pezzi.json"), "w"), indent=1)


if __name__ == "__main__":
    fai(sys.argv[1], sys.argv[2])
