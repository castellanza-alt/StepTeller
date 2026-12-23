"""I fermi dell'entrata (T-040, D1 c), composti a 1206 punti di larghezza coi pezzi del primo piano."""
import json, sys
sys.dont_write_bytecode = True
import numpy as np, cv2
from PIL import Image
T = "/Volumes/SSD/Temp/NEAT/t040/"
PZ = json.load(open(T + "slo/pezzi.json"))
ORD = ["gamba_l", "coda", "braccio_l", "corpo", "braccio_v", "testa", "BOCCA", "OCCHIO_s", "OCCHIO_d", "gamba_v"]
G = 1206 / 393


def compone(fondo, x, y, scala, bocca="bocca_chiusa", occhi="occhio_", notte=False, rot=0.0, ombra=1.0):
    """Slo coi piedi in (x, y) punti; scala: punti per pixel di William."""
    W, H = 1206, 2616
    out = np.asarray(Image.open(T + "piatti/%s.png" % fondo).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    k = scala * G
    if ombra:
        o = Image.open("/Volumes/SSD/Temp/NEAT/t037-animato/slo/ombra.webp").convert("RGBA")
        a = np.asarray(o).astype(np.float32) / 255
        A = np.array([[4 * k, 0, x * G + (456 - 456 - a.shape[1] * 2 + (456 - 480)) * k], [0, 4 * k, y * G + (1254 - 1280 - a.shape[0] * 2) * k]])
        w = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_LINEAR) * ombra
        out = out * (1 - w[..., 3:]) + a[..., :3].min() * w[..., 3:]
    for n in ORD:
        n = {"BOCCA": bocca, "OCCHIO_s": occhi + "s", "OCCHIO_d": occhi + "d"}.get(n, n)
        p = PZ[n]
        a = np.asarray(Image.open(T + "slo/" + n + ("_notte" if notte else "") + ".webp").convert("RGBA")).astype(np.float32) / 255
        a[..., :3] *= a[..., 3:]
        f = p["scala"] * k
        M = np.array([[f, 0, (p["cx"] - 480) * k - a.shape[1] / 2 * f + .5 * f - .5], [0, f, (p["cy"] - 1280) * k - a.shape[0] / 2 * f + .5 * f - .5]])
        c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot))
        M = np.array([[c, -s], [s, c]]) @ M
        M[0, 2] += x * G; M[1, 2] += y * G
        w = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA if f < .7 else cv2.INTER_LINEAR)
        out = w[..., :3] + out * (1 - w[..., 3:])
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


if __name__ == "__main__":
    s1 = 0.60                                         # il volto largo 427 punti su 393: la nuca esce, occhi bocca e ciglia no
    # ciglia 305..872, occhi y 395, cima 50 (pixel di William)
    x = 196.5 - (588 - 480) * s1
    y, s0 = 426 + (1280 - 395) * s1, .88 * s1
    L = [("1-spunta", "v0", x + 4, 845 + (1280 - 490) * s0, s0, {}, 0), ("2-primo-piano", "v0", x, y, s1, {}, 0),
         ("2-primo-piano-sorride", "v0", x, y, s1, dict(bocca="bocca_felice", occhi="felice_"), 0),
         ("2-primo-piano-notte", "v0n", x, y, s1, dict(notte=True), 0),
         ("3-indietreggia", "v0", 176, 760, .285, dict(rot=-3), 1), ("4-al-suo-posto", "v0", 158, 626, 177 / 1244, dict(bocca="bocca_parla"), 1)]
    for n, f, a, b, c, o, om in L:
        compone(f, a, b, c, ombra=om, **o).save(T + "D1-c-%s.png" % n)
