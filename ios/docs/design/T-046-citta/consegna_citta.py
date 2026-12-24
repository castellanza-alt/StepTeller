"""Consegna della strada di citta' al Developer (T-046): python consegna_citta.py [giorno sera notte] | webp | prova
Piani interi (3 pixel per punto, neve gia' stesa) in t046/consegna/piani; `webp` li taglia con lo script dell'app (`ios/scripts/strada.py`, copiato in
t046/lavoro/strada_app.py) coi numeri della citta' e scrive t046/consegna/Strada, da mettere al posto di ios/App/Strada."""
import json, os, shutil, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo")]
import cv2, numpy as np
import citta as K, strada as M, consegna as C
T = K.T; PIANI, STRADA = T + "consegna/piani/", T + "consegna/Strada/"
ACQUA = (925 + 133, 505, 290, 77)                         # il riquadro di oggi, spostato col torrente
TRENO = (150, 700)                                        # da dietro la casa gialla a dentro il palazzo color cotto
LAMPADA = "piazza"                                        # trema solo la lanterna sotto l'arco: i lampioni di citta' stanno fermi


def su(p, q):
    return q[..., :] + p * (1 - q[..., 3:])


def lanterna():
    d = json.load(open(T + "pezzi/piazza.json")); x, k = K.PIAZZA; return [round(x + d["lampade"][0][0] * k, 1), round(M.TERRA + 1 - d["h"] * k + d["lampade"][0][1] * k + 20, 1)]


def piani(luci):
    os.makedirs(PIANI, exist_ok=True); C.OUT = PIANI; K.per_app(); x0, y0, w, h = ACQUA; x, y, w, h = (x0 + 80) * 3, (y0 + 20) * 3, w * 3, h * 3
    P, NV = K.piani("giorno"); case = su(P["case"], NV["case"]); p, X, Y = K.ACQUA["pieno"]; solo = np.zeros_like(case); K.X0 = -80; K.posa(solo, p, X, Y); solo = solo[y:y + h, x:x + w]
    vis = (np.abs(case[y:y + h, x:x + w, :3] - solo[..., :3]).max(2) < .02).astype(np.uint8); vis = cv2.erode(vis, np.ones((5, 5), np.uint8)); vis = cv2.GaussianBlur(vis.astype(np.float32), (0, 0), 1.0)[..., None]; print("acqua libera %.2f" % vis.mean())
    for l in luci:
        if l != "giorno":
            P, NV = K.piani(l)
        for n in M.VEL:
            z = su(P[n], NV[n]) if n in NV else P[n]; larghi = dict(cielo=1859, monte=2539, citta=4239, case=6620, strada=7980)[n]; C.salva(n + "-" + l, z[:2220, :larghi])
        z = su(P["case"], NV["case"])[y:y + h, x:x + w]; C.salva("treno-" + l, P["treno"])
        for k in range(C.FOTO):
            C.salva("acqua-%s-%02d" % (l, k), C.acqua(z, solo, k) * vis)
    for n in ("luna", "bagliore"):
        shutil.copy(M.M + "consegna/%s.png" % n, PIANI)


def webp():
    s = open(T + "lavoro/strada_app.py").read()
    for a, b in (('"from": 250, "to": 688', '"from": %d, "to": %d' % TRENO), ("box=q(925, 505, 290, 77)", "box=q(%d, %d, %d, %d)" % ACQUA), ("lamps=[[1292, 488 + SOPRA], [1717, 472 + SOPRA]]", "lamps=[%r]" % lanterna()),
                 ('("citta", .45, 1810)', '("citta", .45, 1809)'),          # 1810 non e' multiplo di 3: i pezzi uscivano alti un pixel piu' del dichiarato
                 ("            tagli.append(dict(y=y0 // P, h=(y1 - y0) // P))", "            y0 = min(y0, 404 * P) if (nome, len(tagli)) == ('case', 5) else y0\n            tagli.append(dict(y=y0 // P, h=(y1 - y0) // P))"),      # resta la misura gia' consegnata: `mondo.json` e il pezzo di giorno non cambiano
                 ("    for f in os.listdir(a):\n        os.remove(os.path.join(a, f))\n", "")):
        assert a in s, a; s = s.replace(a, b)
    g = {"__name__": "strada_app", "__file__": T + "lavoro/strada_app.py"}; exec(compile(s, "strada_app", "exec"), g); g["main"](PIANI, STRADA)


if __name__ == "__main__":
    if sys.argv[1:] == ["webp"]:
        webp()
    else:
        piani(sys.argv[1:] or ("giorno", "sera", "notte"))
