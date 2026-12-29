"""Le pose ferme di T-085: i pezzi veri di Slo (slo-entrata.riv, sciarpa compresa) piu' quelli nuovi del guscio, messi uno sopra l'altro.
python pose.py <pezzi> <uscita> [luce] [posa...]"""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI]
import numpy as np
import cv2
from PIL import Image
import guscio as G

R = "/Volumes/SSD/Temp/NEAT/t077/rive/entrata-finale/"; P0 = json.load(open("/Volumes/SSD/Temp/NEAT/t040/slo/pezzi.json")); kT = P0["testa"]["scala"]
PERNO_T = (490.0, 680.0)


def M(x=0., y=0., rot=0., s=1.):
    a = np.radians(rot); c, n = np.cos(a) * s, np.sin(a) * s; return np.array([[c, -n, x], [n, c, y], [0, 0, 1.]])


def attorno(px, py, dx=0., dy=0., rot=0., s=1.):
    return M(px + dx, py + dy, rot, s) @ M(-px, -py)


class Tela:
    """Tela in px di Slo: k pixel per px, da (x0, y0)."""
    def __init__(self, k, x0, y0, x1, y1, luce, pezzi, ss=2):
        self.k, self.x0, self.y0, self.ss, self.luce, self.pezzi = k * ss, x0, y0, ss, luce, pezzi; self.W, self.H = int(round((x1 - x0) * k)) * ss, int(round((y1 - y0) * k)) * ss
        self.o = np.zeros((self.H, self.W, 4), np.float32); self.B = np.array([[self.k, 0, -x0 * self.k], [0, self.k, -y0 * self.k], [0, 0, 1.]]); self.info = json.load(open(os.path.join(pezzi, "pezzi.json"))); self.c = {}

    def img(self, nome):
        if nome not in self.c:
            suf = "" if self.luce == "giorno" else "_" + self.luce
            for f in (R + "slo_%s%s.webp" % (nome, suf), R + "%s%s.webp" % (nome, suf), R + "slo_%s.webp" % nome, os.path.join(self.pezzi, nome + suf + ".png"), os.path.join(self.pezzi, nome + ".png")):
                if os.path.exists(f):
                    break
            a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; self.c[nome] = a
        return self.c[nome]

    def maschera(self, poli, A=np.eye(3)):
        q = (np.c_[poli, np.ones(len(poli))] @ (self.B @ A)[:2].T); m = np.zeros((self.H, self.W), np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255

    def metti(self, nome, A=np.eye(3), op=1., cx=None, cy=None, scala=None, clip=None):
        a = self.img(nome); p = P0.get(nome) or self.info.get(nome) or {}; cx, cy, s = cx if cx is not None else p["cx"], cy if cy is not None else p["cy"], scala or p["scala"]; h, w = a.shape[:2]
        T = self.B @ A @ M(cx, cy, 0, s) @ M(-w / 2, -h / 2); r = np.hypot(T[0, 0], T[1, 0])
        if r < .6:                                       # rimpicciolito: prima si media, poi si posa
            f = r; a = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); T = T @ np.diag([w / a.shape[1], h / a.shape[0], 1])
        q = cv2.warpAffine(a, T[:2], (self.W, self.H), flags=cv2.INTER_LINEAR) * op
        if clip is not None:
            q = q * clip[..., None]
        self.o[:] = q + self.o * (1 - q[..., 3:])

    def ombra(self, cx, cy, rx, ry, op=.5):
        Y, X = np.mgrid[0:self.H, 0:self.W].astype(np.float32); X, Y = X / self.k + self.x0, Y / self.k + self.y0; a = np.clip(1.25 * np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2) * 1.6), 0, 1) * op
        c = np.array([.05, .08, .16], np.float32); q = np.dstack([c[0] * a, c[1] * a, c[2] * a, a]); self.o[:] = q + self.o * (1 - q[..., 3:])

    def fine(self):
        o = cv2.resize(self.o, (self.W // self.ss, self.H // self.ss), interpolation=cv2.INTER_AREA); al = o[..., 3:]; o = np.concatenate([np.where(al > 1e-4, o[..., :3] / np.maximum(al, 1e-4), 0), al], 2); return Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8))


T0, AN = (480., 1280.), (270., 1155.); CIGLIA = "guscio_ciglia"
ACC = {"acc_maschera": (24.72, -472.22), "acc_piume": (-163.33, -573.89), "acc_orecchio": (-348.33, -376.94), "acc_cappuccio": (31.39, -369.17), "acc_interno": (58.89, -346.11)}


def sul_guscio(t, Gs, A, acc):
    """Gli accessori restano fuori, addosso al guscio: la mascherina quasi dov'era, il cappuccio nella sua forma larga."""
    if acc == "mascherina":
        B = Gs @ M(30, -6) @ A; m = t.maschera([(326, -200), (1000, -200), (1000, 500), (326, 500)], B)     # senza il nastro: sul guscio sembra una crepa
        t.metti("acc_piume", B, cx=PERNO_T[0] + ACC["acc_piume"][0], cy=PERNO_T[1] + ACC["acc_piume"][1], scala=5 / 9); t.metti("acc_maschera", B, cx=PERNO_T[0] + ACC["acc_maschera"][0], cy=PERNO_T[1] + ACC["acc_maschera"][1], scala=5 / 9, clip=m)
    if acc == "cappuccio":
        t.metti("guscio_cappuccio", Gs)


def viso(t, A, occhi="chiuso", bocca="bocca_chiusa", clip=None):
    """occhi: aperti («occhio»), chiusi, felici; un nome solo o uno per lato. Mai a meta': la palpebra sulla pupilla nera sembra cattiva (rive_avvio.py)."""
    for s in ("s", "d"):
        n = occhi if isinstance(occhi, str) else occhi[s]; t.metti("%s_%s" % (n, s), A, clip=clip)
        if n == "chiuso" and CIGLIA:
            m = t.maschera([(150, 0), (620, 0), (620, 800), (150, 800)] if s == "s" else [(620, 0), (1000, 0), (1000, 800), (620, 800)], A); t.metti(CIGLIA, A @ M(0, -G.GIU), clip=m if clip is None else m * clip)
    t.metti(bocca, A @ M(0, -G.GIU) if bocca == "guscio_sbadiglio" else A, clip=clip)


def accessorio(t, A, quale, dietro=False):
    for n in {"mascherina": ((), ("acc_piume", "acc_maschera")), "cappuccio": (("acc_interno",), ("acc_orecchio", "acc_cappuccio"))}.get(quale, ((), ()))[0 if dietro else 1]:
        t.metti(n, A, cx=PERNO_T[0] + ACC[n][0], cy=PERNO_T[1] + ACC[n][1], scala=5 / 9)


def in_piedi(t, occhi="occhio", bocca="bocca_chiusa", acc=None, sciarpa=True, **c):
    """Slo in piedi com'e' oggi, stessi perni e stesso ordine. c: spostamenti dei pezzi, (x, y, gradi)."""
    g = lambda n: c.get(n, (0, 0, 0)); F = attorno(*T0, *g("figura")); B = F @ attorno(*AN, *g("busto")); pz = lambda n, P: t.metti(n, P @ attorno(*P0[n]["perno"], *g(n)))
    t.ombra(480, 1282, 470, 40, .62); pz("gamba_l", F); pz("coda", B); pz("braccio_l", B); t.metti("corpo", B)
    if sciarpa:
        t.metti("sciarpa_capo", B @ attorno(322, 706, *c.get("capo", (0, 0, 13))), cx=322, cy=868, scala=kT)
    pz("braccio_v", B)
    if sciarpa:
        t.metti("sciarpa_fascia", B, cx=547, cy=698, scala=kT)
    A = B @ attorno(*PERNO_T, *g("testa")); accessorio(t, A, acc, True); t.metti("testa", A); accessorio(t, A, acc); viso(t, A, occhi, bocca); pz("gamba_v", F)


def sbadiglio(t, **k):
    in_piedi(t, "chiuso", "guscio_sbadiglio", figura=(0, 0, -1.5), busto=(0, -4, 0), testa=(-6, -6, -4), braccio_v=(0, 0, 10), braccio_l=(0, 0, -16), coda=(0, 0, 4), **k)


def stiracchiata(t, **k):
    in_piedi(t, "chiuso", "bocca_aperta", figura=(0, 0, -3.5), busto=(0, -14, 0), testa=(-4, -10, -4), braccio_v=(-6, -4, 66), braccio_l=(4, -4, -93), coda=(0, 0, 12), capo=(0, 0, 18), **k)


def accovacciata(t, acc=None, sciarpa=True):
    su, giro = 138, -5; Gs = attorno(0, 1200, 0, -su, giro); A = attorno(*PERNO_T, 62, 424, 2)
    t.ombra(490, 1280, 640, 46, .62); t.metti("coda", M(-150, 60)); t.metti("gamba_l", M(-520, 6)); t.metti("guscio_interno", Gs); t.metti("guscio_petto"); t.metti("guscio_davanti", Gs)
    t.metti("gamba_v", M(-44, -4)); t.metti("gamba_l", M(236, 20))
    if sciarpa:
        t.metti("sciarpa_fascia", M(62, 424 - 10), cx=547, cy=698, scala=kT)
    accessorio(t, A, acc, True); t.metti("testa", A); accessorio(t, A, acc); viso(t, A)


def mezza_dentro(t, acc=None, sciarpa=True):
    su, giro = 138, -6; Gs = attorno(0, 1200, 0, -su, giro); A = attorno(*PERNO_T, 20, 522, 3); clip = t.maschera(G.sagoma_apertura(), Gs)
    t.ombra(490, 1280, 660, 46, .62); t.metti("guscio_interno", Gs); t.metti("guscio_petto", M(0, 14))
    if sciarpa:
        t.metti("guscio_cuscino")
    t.metti("testa", A, clip=clip); viso(t, A, clip=clip); t.metti("guscio_ombra_arco", Gs); t.metti("guscio_davanti", Gs)
    if sciarpa:
        t.metti("guscio_capo")


def addormentata(t, occhi="chiuso", bocca="bocca_chiusa", sciarpa=True, su=0., giro=0., acc=None):
    A = attorno(*PERNO_T, *G.TESTA_D, G.TESTA_R); Gs = attorno(0, 1270, 0, -su, giro); clip = t.maschera(G.sagoma_apertura(), Gs)
    t.ombra(490, 1276, 690, 46, .62); t.metti("guscio_interno"); t.metti("guscio_interno", Gs); t.metti("guscio_labbro")
    if sciarpa:
        t.metti("guscio_cuscino")
    t.metti("testa", A, clip=clip); viso(t, A, occhi, bocca, clip); t.metti("guscio_ombra_arco", Gs); t.metti("guscio_davanti", Gs); sul_guscio(t, Gs, A, acc)
    if sciarpa:
        t.metti("guscio_capo")


def un_occhio(t, **k):
    addormentata(t, dict(s="occhio", d="chiuso"), "bocca_chiusa", su=52, giro=-2.5, **k)


POSE = {"sbadiglio": sbadiglio, "accovacciata": accovacciata, "mezza_dentro": mezza_dentro, "addormentata": addormentata, "un_occhio": un_occhio, "stiracchiata": stiracchiata,
        "addormentata_mascherina": lambda t: addormentata(t, acc="mascherina"), "addormentata_cappuccio": lambda t: addormentata(t, acc="cappuccio")}
if __name__ == "__main__":
    pezzi, out, luce = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[4:] or POSE:
        t = Tela(1.0, -180, -60, 1160, 1360, luce, pezzi, 1); POSE[n](t); im = t.fine(); im.save(os.path.join(out, "%s_%s.png" % (n, luce))); print(n, im.size)
