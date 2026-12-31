"""Slo montato dai pezzi dell'ottavo giro di T-036 piu' le parti nuove del volto (volto.py), reso in Python.

Stessa struttura, stessi perni e stesse regole di trasformazione della scena Rive (monta.py): ogni nodo e'
T(x, y) . R(rot, in senso orario) . S(sx, sy), le immagini stanno al centro. Serve a fare il video del primo avvio
senza passare un fotogramma alla volta dalla riga di comando di Rive; i canali sono quelli di anima.py piu':
  (occhio_s|occhio_d, x|y)  sguardo: spostamento degli occhi (px dell'immagine);
  (occhi, ap)               apertura degli occhi 1..0: sotto SOGLIA_CHIUSI l'occhio diventa l'arco chiuso;
  (occhi, felice)           1 = occhi chiusi all'insu' (al posto dell'arco normale);
  (bocca, forma)            0 chiusa, 1 parla, 2 aperta, 3 felice;
  (figura, rot)             tutta la figura ruota sui piedi.
"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
RIG = os.path.normpath(os.path.join(QUI, "../../T-036-concetto/rive/slo-in-piedi"))
sys.path.insert(0, RIG)
SCENA = os.path.join(RIG, "scena")
TERRA = (480.0, 1280.0)
ANCHE = (270.0, 1155.0)
SOGLIA_CHIUSI = 0.28
BOCCHE = ["bocca_chiusa", "bocca_parla", "bocca_aperta", "bocca_felice"]


def M(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0):
    c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot))
    return np.array([[c * sx, -s * sy, x], [s * sx, c * sy, y], [0, 0, 1.0]])


class Slo:
    def __init__(self, volto_dir, scala, ss=2):
        """`scala`: pixel d'uscita per pixel dell'immagine di William. `ss`: sovracampionamento."""
        self.k = scala * ss
        self.ss = ss
        dati = json.load(open(os.path.join(SCENA, "pezzi.json")))["pezzi"]
        volto = json.load(open(os.path.join(volto_dir, "volto.json")))
        self.pz = dati
        self.img = {}

        def prendi(nome, path, info, scala_file=1.0):
            a = np.asarray(Image.open(path).convert("RGBA")).astype(np.float32) / 255.0
            a[..., :3] *= a[..., 3:4]                                  # premoltiplicato
            f = self.k * scala_file
            h, w = a.shape[:2]
            nw, nh = max(1, int(round(w * f))), max(1, int(round(h * f)))
            r = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC)
            self.img[nome] = (r, info["cx"], info["cy"], w * scala_file, h * scala_file)

        for n, p in dati.items():
            if n == "testa":
                continue
            prendi(n, os.path.join(SCENA, p["file"]), p, p.get("scala", 1))
        for n, p in volto.items():
            prendi("testa" if n == "testa_nb" else n, os.path.join(volto_dir, p["file"]), p)
        self.perno = {n: tuple(p["perno"]) for n, p in dati.items()}

    def rendi(self, c, W, H, ox, oy, rot_figura=0.0):
        """Restituisce l'immagine premoltiplicata (H, W, 4) con il punto TERRA (tra i piedi) in (ox, oy) pixel.
        `c`: dizionario (nodo, proprieta') -> valore (scarti dalla posa di riposo come in anima.py)."""
        g = lambda n, p, d=None: c.get((n, p), d if d is not None else (1.0 if p in ("sx", "sy", "op") else 0.0))
        ss = self.ss
        Wb, Hb = W * ss, H * ss
        out = np.zeros((Hb, Wb, 4), np.float32)
        # dal ritaglio ai pixel d'uscita (sovracampionati)
        base = np.array([[self.k, 0, ox * ss - self.k * TERRA[0]], [0, self.k, oy * ss - self.k * TERRA[1]], [0, 0, 1]])

        def nodo(n, perno, perno_padre, P):
            return P @ M(perno[0] - perno_padre[0] + g(n, "x"), perno[1] - perno_padre[1] + g(n, "y"), g(n, "rot"),
                         g(n, "sx"), g(n, "sy"))

        def disegna(nome, P, op=1.0, perno=None, cx=None, cy=None):
            if op <= 0.002:
                return
            a, icx, icy, w, h = self.img[nome]
            px, py = perno if perno is not None else (0, 0)
            cx = icx if cx is None else cx
            cy = icy if cy is None else cy
            # dall'immagine (pixel ridotti) al ritaglio: centro in (cx, cy) relativo al perno del nodo
            A = P @ M(cx - px, cy - py) @ np.array([[1 / self.k, 0, -w / 2], [0, 1 / self.k, -h / 2], [0, 0, 1]])
            A = base @ A
            warp = cv2.warpAffine(a, A[:2], (Wb, Hb), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
            if op < 1:
                warp *= op
            out[:] = warp + out * (1 - warp[..., 3:4])

        O = np.eye(3)
        if g("ombra", "op") > 0:
            Po = O @ M(self.perno["ombra"][0] + g("ombra", "x"), self.perno["ombra"][1], 0, g("ombra", "sx"), g("ombra", "sy"))
            disegna("ombra", Po, g("ombra", "op"), self.perno["ombra"])
        # la figura ruota attorno a TERRA
        F = O @ M(TERRA[0] + g("figura", "x"), TERRA[1] + g("figura", "y"), g("figura", "rot"), g("figura", "sx"), g("figura", "sy"))
        pez = lambda n, P, padre: nodo(n, self.perno[n], padre, P)
        disegna("gamba_l", pez("gamba_l", F, TERRA), 1, self.perno["gamba_l"])
        B = nodo("busto", ANCHE, TERRA, F)
        disegna("coda", pez("coda", B, ANCHE), 1, self.perno["coda"])
        davanti = c.get(("braccio_l", "davanti"), 0) > 0.5
        if not davanti:
            disegna("braccio_l", pez("braccio_l", B, ANCHE), 1, self.perno["braccio_l"])
        disegna("corpo", B, 1, ANCHE)
        disegna("braccio_v", pez("braccio_v", B, ANCHE), 1, self.perno["braccio_v"])
        pt = self.perno["testa"]
        T = nodo("testa", pt, ANCHE, B)
        disegna("testa", T, 1, pt)
        forma = int(round(g("bocca", "forma", 0.0)))
        disegna(BOCCHE[forma], T @ M(g("bocca", "x"), g("bocca", "y")), 1, pt)
        ap = g("occhi", "ap", 1.0)
        fel = g("occhi", "felice", 0.0) > 0.5
        for o in ("s", "d"):
            po = self.perno["occhio_" + o]
            if ap > SOGLIA_CHIUSI:
                Pe = T @ M(po[0] - pt[0] + g("occhio_" + o, "x"), po[1] - pt[1] + g("occhio_" + o, "y"), 0, 1, ap)
                disegna("occhio_" + o, Pe, 1, po)
                buio = float(np.clip((0.70 - ap) / 0.50, 0, 1))
                buio = buio * buio * (3 - 2 * buio)
                disegna("buio_" + o, Pe, buio, po)
            else:
                disegna(("felice_" if fel else "chiuso_") + o, T @ M(0.4 * g("occhio_" + o, "x"), 0), 1, pt)
        if davanti:
            disegna("braccio_l", pez("braccio_l", B, ANCHE), 1, self.perno["braccio_l"])
        disegna("gamba_v", pez("gamba_v", F, TERRA), 1, self.perno["gamba_v"])
        if ss > 1:
            out = cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA)
        return out
