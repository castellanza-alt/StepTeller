"""La sciarpa dentro i file Rive di Slo (T-046): slo.riv e slo-entrata.riv di oggi, coi loro pezzi, stati, ingressi e nomi, piu' un gruppo suo.
Uso: python slo_rive.py slo|entrata <cartella rive nuova> [fondo RRGGBB, solo per le prove] [senza]     poi  rive <cartella> --verify ; rive <cartella> --once
Con «senza» esce Slo di oggi, identica al byte: per togliere la sciarpa a fine stagione basta rifare i due file cosi'.

Il gruppo ha due posti nell'ordine di disegno, tutti e due nel busto: sciarpa_capo fra il corpo e il braccio davanti, sciarpa_fascia fra il braccio e la
testa. Con la sciarpa il disegno della testa e' quello col mento chiuso (sciarpa.testa_chiusa), perche' oggi li' il contorno manca. Il capo e' un'immagine dritta su una rete legata a
sei ossa; gli angoli delle ossa sono canali di ogni stato, quindi si mescolano con le stesse dissolvenze delle zampe."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(QUI, "../T-040-primo-piano"), QUI]
import numpy as np
import cv2
from PIL import Image
import figura_citta as FC, sciarpa as SC
import slo_sola as SS, rive_avvio as A
from rml import El

T037, T046 = "/Volumes/SSD/Temp/NEAT/t037-animato", "/Volumes/SSD/Temp/NEAT/t046/rive"
T040 = "/Volumes/SSD/Temp/NEAT/t040/slo"                       # i pezzi grandi con cui e' fatto slo-entrata.riv di oggi
OSSA = 6
R_ = SC.LUNGO / OSSA
MARGINE = 14.0


def tela(x0, y0, x1, y1, k, fa):
    """Rende in memoria un pezzo della sciarpa: rettangolo in px di Slo, k px d'immagine per px di Slo. Restituisce (immagine, x0, y0)."""
    S = 4; W, H = int(np.ceil((x1 - x0) * k)), int(np.ceil((y1 - y0) * k)); o = np.zeros((H * S, W * S, 4), np.float32)
    fa(o, np.array([[k * S, 0, -x0 * k * S], [0, k * S, -y0 * k * S], [0, 0, 1.]])); o = cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA)
    a = o[..., 3:]; c = np.where(a > 1e-3, o[..., :3] / np.maximum(a, 1e-3), 0)
    return Image.fromarray((np.concatenate([c, a], 2).clip(0, 1) * 255 + .5).astype(np.uint8)), W / k, H / k


def pesi(s):
    """Fra il centro di un osso e il successivo il punto passa dall'uno all'altro."""
    p = np.clip(s * OSSA - .5, 0, OSSA - 1); i = min(int(p), OSSA - 2); w = int(round((p - i) * 255))
    return dict(values=(255 - w) | (w << 8), indices=(i + 1) | ((i + 2) << 8))


def angoli(q):
    """Dai quattro angoli del capo a quelli delle ossa, ognuno rispetto al precedente. q: (fotogrammi, 4)."""
    o = np.empty((len(q), OSSA))
    for j, ang in enumerate(q):
        _, a, s = SC.linea(ang); o[j] = np.degrees(np.interp((np.arange(OSSA) + .5) / OSSA, s, a))
    return np.diff(np.concatenate([np.zeros((len(q), 1)), o], 1), axis=1)


def capo_canali(stato, D):
    a = angoli(np.array([SC.capo(stato, i / 60) for i in range(D + 1)])); a[:, 0] += 90       # l'osso guarda lungo la sua x: 90 = in giu'
    return {("sciarpa_%d" % (i + 1), "rot"): a[:, i] for i in range(OSSA)}


def metti(sc, slo, riposo, cart):
    """Aggiunge il gruppo alla figura gia' fatta."""
    pz = json.load(open(os.path.join(cart, "slo", "pezzi.json"))); k = 1 / pz["testa"]["scala"]; AN = A.ANCHE
    def trova(el, nome):
        for f in getattr(el, "figli", []):
            if f.attr.get("name") == nome and f.tag == "Node":
                return f
            q = trova(f, nome)
            if q is not None:
                return q
    busto = trova(slo, "busto")
    def tre(nome, fa, x0, y0, x1, y1, perno, reti=None):
        out = []
        for l in reversed(A.LUCI):
            SC.LUCE[0] = np.array(SC.TINTE[l], np.float32); im, w, h = tela(x0, y0, x1, y1, k, fa)
            el = sc.immagine("%s_%s" % (nome, l), sc.asset("slo_%s%s" % (nome, "" if l == "giorno" else "_" + l), im, 90), x0 + w / 2 - perno[0], y0 + h / 2 - perno[1],
                             1 / k, opacity=1.0 if l == "giorno" else 0.0)
            if l != "giorno":
                sc.luce[l].append(el.attr["id"])
            out.append(el if reti is None else el.add(reti(w, h, im)))
        SC.LUCE[0] = np.ones(3, np.float32)
        return out
    # --- capo: ossa nel busto, rete legata alle ossa
    ax, ay = SC.ATTACCO; q0 = capo_canali("fermo", 0); ossa = None
    for i in reversed(range(OSSA)):
        n = "sciarpa_%d" % (i + 1); at = dict(length=float(R_), rotation=float(np.radians(q0[n, "rot"][0])), name=n, id=sc.ids.nuovo(n)); riposo[n] = (0.0, 0.0)
        o = El("Bone", **at) if i else El("RootBone", x=float(ax - AN[0]), y=float(ay - AN[1]), **at)
        ossa = o if ossa is None else o.add(ossa)
    w2 = SC.LARGO[1] / 2 + SC.CONTORNO + 6; x0, y0, x1, y1 = ax - w2, ay - MARGINE, ax + w2, ay + SC.LUNGO + 32 + SC.CONTORNO + 6
    def rete(w, h, im):
        nx, ny = 3, 20; m = El("Mesh", triangleIndexBytes=A.rete(w, h, nx, ny)[1], name="rete", id=sc.ids.nuovo())
        for j in range(ny):
            for i in range(nx):
                u, v = i / (nx - 1), j / (ny - 1)
                m.add(El("MeshVertex", x=float((u - .5) * im.width), y=float((v - .5) * im.height), u=float(u), v=float(v), name="v", id=sc.ids.nuovo()).add(
                    El("Weight", **pesi((v * h - MARGINE) / SC.LUNGO))))
        # tutto misurato dall'attacco, col capo dritto in giu': pelle = dai pixel dell'immagine a px di Slo, tendini = le ossa in quella posa
        pelle = El("Skin", xx=float(1 / k), yy=float(1 / k), tx=float(x0 + w / 2 - ax), ty=float(y0 + h / 2 - ay), name="pelle", id=sc.ids.nuovo())
        for i in range(OSSA):
            pelle.add(El("Tendon", boneId=sc.ids["sciarpa_%d" % (i + 1)], xx=0.0, xy=1.0, yx=-1.0, yy=0.0, tx=0.0, ty=float(i * R_), name="t%d" % (i + 1)))
        return m.add(pelle)
    capo = sc.nodo("sciarpa_capo", 0, 0, *tre("sciarpa_capo", lambda o, M: SC.disegna_capo(o, M, np.zeros(SC.N)), x0, y0, x1, y1, AN, rete), ossa)
    fascia = sc.nodo("sciarpa_fascia", 0, 0, *tre("sciarpa_fascia", SC.disegna_fascia, 262, 570, 832, 826, AN))
    # --- posti: il primo figlio sta davanti
    f = busto.figli; nomi = [x.attr.get("name") for x in f]
    f.insert(nomi.index("corpo_" + A.LUCI[-1]), capo); f.insert(nomi.index("braccio_v"), fascia)


def prepara():
    figura = A.figura
    def con(sc, tmp):
        asset, k = sc.asset, json.load(open(os.path.join(tmp, "slo", "pezzi.json")))["testa"]["scala"]
        def chiusa(nome, im, q=88):
            if nome.startswith("slo_testa"):
                im = Image.fromarray((SC.testa_chiusa(np.asarray(im).astype(np.float32) / 255, k).clip(0, 1) * 255 + .5).astype(np.uint8))
            return asset(nome, im, q)
        sc.asset = chiusa; slo, riposo, solo = figura(sc, tmp); sc.asset = asset; metti(sc, slo, riposo, tmp); return slo, riposo, solo
    A.figura = con
    chiavi = A.chiavi                                   # alle ossa basta un decimo di grado: un terzo delle chiavi
    A.chiavi = lambda sc, la, nodo, prop, v, *a, **q: chiavi(sc, la, nodo, prop, v, *a, **(dict(q, toll=.12) if str(nodo).startswith("sciarpa_") else q))
    for n in ("fermo", "passo", "corsa", "dorme", "saluta", "esulta", "tocco"):
        FC.STATI.setdefault(n, getattr(SS, n)())
    for n in ("fermo", "passo", "corsa", "dorme", "saluta", "esulta", "tocco"):
        c, D, ciclo = FC.STATI[n]; nuovo = dict(c); nuovo.update(capo_canali(n, D)); setattr(SS, n, lambda r=(nuovo, D, ciclo): r)


class SenzaCancellare:
    """rive_entrata.py ripulisce la sua cartella di lavoro: qui no, si riscrive sopra e non si cancella niente."""
    import shutil as _s
    rmtree = staticmethod(lambda *a, **k: None)
    copy = staticmethod(_s.copy)
    copytree = staticmethod(lambda a, b: SenzaCancellare._s.copytree(a, b, dirs_exist_ok=True))


if __name__ == "__main__":
    quale, dest = sys.argv[1:3]; senza = "senza" in sys.argv; fondo = next((x for x in sys.argv[3:] if x != "senza"), None)
    if quale == "slo":
        if not senza:
            prepara()
        SS.scrivi(T037, dest, fondo)
    else:
        import entrata as EN, rive_entrata as RE
        RE.shutil = SenzaCancellare; pezzi = os.path.join(T046, "entrata-pezzi", "slo"); SenzaCancellare.copytree(T040, pezzi)
        if not senza:
            prepara(); E0 = EN.entrata
            def con_sciarpa():
                p = E0(); p["canali"].update(capo_canali("entrata", p["N"] - 1)); return p
            SC.MOSSI["entrata"] = SC.mosso("entrata"); EN.entrata = con_sciarpa
        RE.scrivi(T037, pezzi, dest, "FF" + fondo if fondo else None)
