"""La piazzetta con la torre dell'orologio (T-046): python piazza.py. Da grezzi/piazza.png (Canva, fondo magenta) a pezzi/piazza.png e .json.
In locale: torre alzata, vani in cima senza campane (e' una torre civica), una fila di pietra sotto, luci e appoggi della neve. 3 pixel per punto."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo")]
import cv2, numpy as np
from ritaglia import ritaglia
import kit as K
T = "/Volumes/SSD/Temp/NEAT/t046/"; SU, ZOC = 60, 18      # di quanto si alza la torre; quanto e' alta la fila di pietra
TORRE = (504, 757); TAGLIO = 674                          # colonne del fusto; riga dove si apre

if __name__ == "__main__":
    o, _ = ritaglia(cv2.imread(T + "grezzi/piazza.png")); o = o.astype(np.float32); h, w = o.shape[:2]
    # vani: buio pieno al posto delle campane, un po' piu' chiaro in basso
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); L = o[..., :3].max(2)
    for cx in (592, 669.5):
        r = 28; m = ((np.abs(x - cx) < r) & (y > 359) & (y < 432)) | ((np.hypot(x - cx, y - 359) < r + .5) & (y <= 359)); buio = np.array([.13, .15, .20]) + np.clip((y - 340) / 95, 0, 1)[..., None] * np.array([.07, .08, .10])
        k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + buio * k
    # la torre sale: il pezzo in alto si sposta, in mezzo si ripete il muro a specchio
    a = np.zeros((h + SU, w, 4), np.float32); a[SU:] = o; x0, x1 = TORRE; top = np.zeros_like(a); q = o[:TAGLIO].copy(); q[560:, :x0] = 0; q[560:, x1:] = 0
    tetti = np.zeros((h, w), bool); tetti[520:560, :x0 - 1] = True; tetti[520:560, x1 + 1:] = True; q[tetti[:TAGLIO]] = 0
    camini = [(130, 192), (1070, 1124)]; tieni = np.zeros(w, bool)
    for c0, c1 in camini:
        tieni[c0:c1] = True
    a[SU:SU + 520, ~tieni] = 0; q[:520, tieni] = 0; a[SU + 520:SU + 560, x0:x1] = 0      # sotto resta solo quel che non e' torre
    top[:TAGLIO] = q; m1 = o[TAGLIO:TAGLIO + SU // 2, x0:x1]; muro = np.concatenate([m1[:, ::-1], m1]); top[TAGLIO:TAGLIO + SU, x0:x1] = muro
    top[470:560, :506] = 0; top[470:560, 756:] = 0      # i tetti accanto non salgono con la torre
    al = top[..., 3:]; a = np.dstack([a[..., :3] * (1 - al) + top[..., :3] * al, np.maximum(a[..., 3:], al)])
    n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > .02).astype(np.uint8)); a[st[lab, 4] < 400] = 0      # briciole
    ys = np.where((a[..., 3] > .5).any(1))[0]; xs = np.where((a[..., 3] > .5).any(0))[0]; print("disegno", xs[0], xs[-1], ys[0], ys[-1])
    X0, Y0 = xs[0] - 2, ys[0] - 2; a = a[Y0:ys[-1] + 1, X0:xs[-1] + 3]; H, W = a.shape[:2]; piede = 1050 + SU - Y0      # riga dove poggiano le case
    # la fila di pietra: dal piede delle case al bordo della strada, dietro la fontana
    z = np.zeros((max(H, piede + ZOC), W, 4), np.float32); g = np.random.default_rng(4); K.forma(z, [(6, piede - 2), (W - 7, piede - 2), (W - 7, piede + ZOC - 1), (6, piede + ZOC - 1)], K.hexa("DCD3C1"), 0)
    z[piede - 2:piede + 4, 6:W - 7, :3] = K.hexa("F3ECDD"); z[piede + ZOC - 6:, 6:W - 7, :3] *= .84; K.riga(z, 6, piede - 2, W - 7, piede - 2, 3); K.riga(z, 6, piede - 2, 6, piede + ZOC, 3); K.riga(z, W - 7, piede - 2, W - 7, piede + ZOC, 3); c = 60
    while c < W - 40:
        K.riga(z, c, piede, c + 2, piede + ZOC, 2); c += int(g.uniform(56, 96))
    al = a[..., 3:]; z[:H] = np.dstack([z[:H, :, :3] * (1 - al) + a[..., :3] * al, np.maximum(z[:H, :, 3:], al)]); H = z.shape[0]
    p = lambda x_, y_, su=0: (int(x_ - X0), int(y_ + (SU if not su else 0) - Y0))      # dalle quote dell'immagine a quelle del pezzo; su=1 se e' salito con la torre
    R = lambda a_, b_, c_, d_, su=0: list(p(a_, b_, su) + p(c_, d_, su))
    luci = [R(176, 682, 236, 758), R(353, 682, 412, 758), R(850, 670, 902, 745), R(1032, 670, 1084, 745), R(818, 898, 1020, 1046), R(1028, 898, 1128, 1046)]
    N = lambda k, x_, x2, y_, *r, su=0: [k, p(x_, y_, su)[0], p(x2, y_, su)[0], p(x_, y_, su)[1]] + list(r)
    neve = [N("tetto", 138, 500, 544, 80), N("tetto", 762, 1118, 538, 80), N("punta", 612, 652, 177, 90, 118, su=1), N("bordo", 500, 762, 446, 8, su=1), N("bordo", 500, 762, 768, 8), N("bordo", 78, 500, 824, 8),
            N("davanzale", 164, 244, 664, 11), N("davanzale", 342, 422, 664, 11), N("davanzale", 836, 912, 652, 11), N("davanzale", 1020, 1095, 652, 11),
            N("tenda", 770, 1168, 820, 78), N("comignolo", 1070, 1114, 512, 8), N("comignolo", 140, 184, 514, 8), N("tavolo", 822, 1016, 1006, 6), N("tavolo", 774, 826, 994, 5), N("tavolo", 1074, 1128, 994, 5)]
    cv2.imwrite(T + "pezzi/piazza.png", (np.clip(np.dstack([z[..., 2::-1], z[..., 3]]), 0, 1) * 255 + .5).astype(np.uint8))
    # davanti alla vetrina del caffe': vasca, colonna della fontana con le cannelle e l'acqua, piani dei tavolini. Quote del pezzo, sul filo dell'inchiostro
    tondo = [(856 + 11 * np.cos(t), 848 + 11 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)]; getto = lambda v: [(x_ - 1.4, y_) for x_, y_ in v] + [(x_ + 1.4, y_) for x_, y_ in v[::-1]]
    ombre = [[(750, 937), (960, 937), (960, 1005), (750, 1005)], tondo, [(850, 856), (862, 856), (871, 861), (882, 867), (882, 877), (876, 880), (876, 930), (879, 932), (879, 953), (832, 953), (832, 932), (836, 930), (836, 880), (830, 877), (830, 867), (841, 861)],
             [(824, 893), (841, 890), (841, 903), (826, 902)], [(871, 890), (887, 893), (886, 902), (871, 903)], getto([(823.5, 900), (820.4, 916), (819, 932), (818.4, 951)]), getto([(888, 900), (890.4, 914), (892, 932), (892.6, 951)]),
             [(708, 929), (766, 929), (766, 941), (708, 941)], [(1010, 929), (1064, 929), (1068, 934), (1064, 940), (1010, 940), (1006, 934)]]
    vetri = [[(554.3, 807.5), (579.2, 807.5), (575.4, 828.5), (557.6, 828.5)]]      # il vetro della lanterna: e' un trapezio, non un riquadro
    json.dump(dict(luci=luci, neve=neve, ombre=ombre, tondi=[list(p(630, 562, 1)) + [64]], lampade=[list(p(630, 868))], vetri=vetri, w=W, h=H), open(T + "pezzi/piazza.json", "w")); print("piazza", W, "x", H, "piede", piede)
    k = z[..., 3:]; v = z[..., :3] * k + np.array([.62, .69, .75]) * (1 - k); v = (v * 255).astype(np.uint8).copy()
    for r in luci:
        cv2.rectangle(v, (r[0], r[1]), (r[2], r[3]), (255, 0, 255), 1)
    for r in neve:
        cv2.line(v, (r[1], r[3]), (r[2], r[3]), (0, 0, 255), 2)
    cv2.imwrite(T + "giro/piazza.jpg", v[..., ::-1])
