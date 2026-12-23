"""T-044, il mondo continuo della R3. Ogni pezzo dell'app (T-041, M3) viene ridotto ai sei colori alla sua misura finale: 3 pixel per punto, mai riscalato dopo.
python mondo_r3.py pezzi|monte|colline|viadotto|vicino|tutto [notte]     Scrive in /Volumes/SSD/Temp/NEAT/t044/pezzi/R3m/"""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from inchiostri import M, OUT, mappe, orlo, passa
from stili import X, disco, mix, sfuma
from pop import campiture, colora, grosse
from sobrio import CREMA, NOTTE, MEDIO, ROSSO, ARANCIO, SABBIA, via_piccole
D = OUT + "R3m/"; S = 3
COL = (NOTTE, MEDIO, SABBIA, CREMA, ROSSO, ARANCIO, MEDIO, CREMA, ARANCIO)      # indici di ogni pezzo: la notte cambia solo questa lista. 6 e 7 = vetri (di giorno blu o crema, di notte accesi), 8 = foglie arancio
N_, M_, S_, C_, R_, A_, V_, W_, F_ = range(9)
NOTTE_N, MEDIO_N, LUNA = "081420", "1D4265", "6F8DA8"                  # di notte: inchiostro e blu piu' scuri, crema e sabbia diventano la luce della luna; rosso resta, l'arancio e' solo luce accesa
COL_NOTTE = (NOTTE_N, MEDIO_N, LUNA, LUNA, ROSSO, ARANCIO, ARANCIO, ARANCIO, MEDIO_N)


def leggi(f, largo, riq=None):
    """Il ritaglio dell'app alla misura finale. riq in frazioni. Restituisce rgb non premoltiplicato e trasparenza, ritagliati al disegno."""
    a = cv2.imread(M + f + ".png", -1).astype(np.float32) / 255; H, W = a.shape[:2]
    if riq: a = a[int(riq[1] * H):int(riq[3] * H), int(riq[0] * W):int(riq[2] * W)]
    w = round(largo * S * ((riq[2] - riq[0]) if riq else 1)); dim = (w, round(a.shape[0] * w / a.shape[1])); it = cv2.INTER_AREA if w < a.shape[1] else cv2.INTER_CUBIC
    c, al = a[..., 2::-1] * a[..., 3:], a[..., 3]; c, al = np.clip(cv2.resize(c, dim, interpolation=it), 0, 1), np.clip(cv2.resize(al, dim, interpolation=it), 0, 1)
    ys, xs = np.where(al > .5); c, al = c[ys.min():ys.max() + 1], al[ys.min():ys.max() + 1]; m = 12
    c, al = (np.pad(q, ((m, 0), (m, m)) + ((0, 0),) * (q.ndim - 2)) for q in (c, al)); return np.clip(c / np.maximum(al[..., None], 1e-3), 0, 1), passa(al, .35, .65)


def lobi(al, P, r=13, seme=1):
    """Taglia un ritaglio lungo un poligono (in frazioni), col bordo a lobi grandi come una chioma vera: niente lati dritti. I lati fuori dal riquadro si tengono comunque dentro."""
    h, w = al.shape; R = r * S; g = np.random.default_rng(seme); p = np.float32([(np.clip(x * w, 6, w - 7), max(y * h, 6)) for x, y in P]); z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [np.int32(p)], 1)
    z = cv2.erode(z, disco(int(3.0 * R) | 1), borderType=cv2.BORDER_REPLICATE); giro = np.concatenate([a + (b - a) * np.linspace(0, 1, 200)[:, None] for a, b in zip(p, np.roll(p, -1, 0))]); via = np.r_[0, np.cumsum(np.hypot(*np.diff(giro, axis=0).T))]; d = 0; k_ = 0; den = p.mean(0)
    while d < via[-1]:
        i = min(len(giro) - 2, int(np.searchsorted(via, d))); q = R * (.62 + .55 * g.random()); u = giro[min(i + 3, len(giro) - 1)] - giro[i]; n = np.float32([-u[1], u[0]]) / max(np.hypot(*u), 1e-3); n = n if n @ (den - giro[i]) > 0 else -n; c = giro[i] + n * (q + R * .55 * g.random() * (k_ % 2)); k_ += 1; cv2.circle(z, (int(c[0]), int(c[1])), int(q), 1, -1); d += q * 1.35
    return al * z


def chiome(L, ve, tinta, toni=(N_, M_), qa=.40, qb=.74):
    """Le chiome: tre toni presi dalla luce del disegno, bordo a foglie (poca lisciatura), luce spinta in alto e ombra in basso di ogni ciuffo. A misura doppia, indici 0..5."""
    h, w = L.shape; v = ve.astype(np.float32); g = sfuma(L * v, 13) / np.maximum(sfuma(v, 13), .05)                       # luce media del ciuffo
    su = np.roll(g, -16, 0) - np.roll(g, 16, 0)                                                                    # negativo dove sotto e' piu' buio: la cima di un ciuffo
    K = sfuma(L, .9) - .55 * su - .45 * sfuma(L * v, 34) / np.maximum(sfuma(v, 34), .05); q = K[ve] if ve.any() else np.array([0.]); a, b = np.quantile(q, qa), np.quantile(q, qb)
    f = campiture([K < a, (K >= a) & (K < b), K >= b], 1.25, 2); f = via_piccole(f, 3, {-1: 260, 1: 420}); t = cv2.resize(tinta.astype(np.uint8), (f.shape[1], f.shape[0]), interpolation=cv2.INTER_NEAREST)
    return np.where(f == 2, t, np.array(toni + (0,))[f])


def pezzo(rgb, al, tinta=S_, muro=(.27, .49), acqua=0, rosa=0, px=7, ciliegio=0, blu=0, tetti=0, giu=1., rossi=1500, vetri=(), acero=0, luci=()):
    """rgb -> indici dei sei colori (misura doppia) + trasparenza. tinta: colore della luce sulle chiome, un numero o una mappa. vetri: riquadri delle lanterne, in pixel."""
    m = mappe(rgb); h, w = al.shape; L = cv2.medianBlur((m["L"] * 255).astype(np.uint8), 5).astype(np.float32) / 255
    ve = (sfuma(m["verde"], 2.2) > .40); ro = (sfuma(np.maximum(m["rosso"], m["rosa"] * rosa), 1.3) > .45) & ~ve; ro = ro & (rossi > 0); gi = (sfuma(m["giallo"], 1.5) > .5) & ~ve & ~ro; Y, X_ = np.mgrid[0:h, 0:w]; fi = (sfuma(m["rosa"], 3) > .30) & ~ve & ~ro & ((Y < h * .36) | (X_ > w * .765) & (Y < h * .76)) if ciliegio else np.zeros_like(ve); rs = grosse(cv2.morphologyEx(ro.astype(np.uint8), cv2.MORPH_CLOSE, disco(5)), 9000) > 0 if acero else np.zeros_like(ve); mu = ~ve & ~ro & ~gi & ~fi; Lm = sfuma(L, .9); br = sfuma(rgb[..., 2] - rgb[..., 0], 1.2)
    if tetti: Lm = np.where((br > .035) & (Lm > muro[0]) & (Lm < tetti) & (np.mgrid[0:h, 0:w][0] < h * giu), muro[0] - .05, Lm)                                # tegole: grigio freddo, vanno in blu medio
    fine = campiture([mu & (Lm < muro[0]), mu & (Lm >= muro[0]) & (Lm < muro[1]), mu & (Lm >= muro[1]), ro & (Lm < .20), ro & (Lm >= .20), gi, ve | fi], 1.5, 2); fine = via_piccole(fine, 7, {-1: 240, 3: 600, 4: rossi, 5: 60})
    T = np.full((h, w), tinta) if np.isscalar(tinta) else tinta
    k = np.array([M_, S_, C_, N_, R_, A_, 9])[fine]; f = chiome(m["L"], ve, T); k = np.where(k == 9, f, k)
    if ciliegio: k = np.where(cv2.resize(fi.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, chiome(m["L"], fi, np.full((h, w), S_), (N_, F_), .20, .72), k)
    if blu: z = cv2.morphologyEx(((br > .14) & ~ve).astype(np.uint8), cv2.MORPH_OPEN, disco(9)) > 0; k = np.where(cv2.resize(z.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, chiome(m["L"], z, np.full((h, w), C_), (M_, M_), .3, .70), k)
    if acero: k = np.where(cv2.resize(rs.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, chiome(m["L"], rs, np.full((h, w), A_), (N_, R_), .30, .90), k)
    if acqua:                                              # il torrente: blu medio con la schiuma crema; i massi restano sabbia
        y, x = np.mgrid[0:h, 0:w]; z = (br > .16) & (y > h * .66) & (x > w * .50) & ~ve | (br > .10) & (L > .80) & (y > h * .70) & (x > w * .55) & ~ve; z = cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_CLOSE, disco(9)) > 0; z2 = cv2.resize(z.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
        sc = via_piccole(campiture([sfuma(m["L"], 1.3) < .70, sfuma(m["L"], 1.3) >= .70], 1.6, 2), 2, 420); k = np.where(z2, np.where(sc == 1, C_, M_), k)
    q = grosse(cv2.dilate(m["n"], disco(3)) * (sfuma(ve.astype(np.float32), 2) < .5), 260); lin = cv2.resize(sfuma(q, 1.0), (k.shape[1], k.shape[0])) > .5; k = np.where(lin, N_, k)
    for x0, y0, lx, ly in vetri:                            # due ante per lanterna, quattro vetri l'una
        for d in (0, lx + 5):
            k[2 * y0:2 * (y0 + ly), 2 * (x0 + d):2 * (x0 + d + lx)] = R_
            for i in (0, 1):
                for j in (0, 1): a_, b_ = (lx - 5) // 2, (ly - 5) // 2; k[2 * (y0 + 2 + j * (b_ + 2)):2 * (y0 + 2 + j * (b_ + 2) + b_), 2 * (x0 + d + 2 + i * (a_ + 2)):2 * (x0 + d + 2 + i * (a_ + 2) + a_)] = A_
    for x0, y0, x1, y1 in luci: z = k[2 * y0:2 * y1, 2 * x0:2 * x1]; z[z == M_] = V_; z[(z == C_) | (z == S_)] = W_          # finestre che di notte si accendono
    a = sfuma(al, 1.1) > .5; fuori = cv2.dilate(a.astype(np.uint8), disco(2 * px + 1)) > 0; A2 = cv2.resize(a.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    return np.where(A2, k, N_), fuori


def dipingi(k, a, col=None):
    """Indici a misura doppia -> immagine a misura giusta, coi bordi puliti."""
    h, w = a.shape; o = colora(k, col or COL, w, h); al = passa(sfuma(a.astype(np.float32), .8), .3, .7); return np.dstack([o, al])


def salva(n, o): cv2.imwrite(D + n + ".png", (np.dstack([o[..., 2::-1], o[..., 3:]]) * 255 + .5).astype(np.uint8))


def colline():
    """La citta' in collina, lontana: chiome in due blu, case crema coi tetti rossi. La mattonella si chiude su se stessa (anello)."""
    rgb, al = leggi("3a-citta", 820); rgb, al = rgb[:, 12:-12], al[:, 12:-12]; m = mappe(rgb); h, w = al.shape; L = m["L"]; ve = sfuma(np.maximum(m["verde"], m["azz"] * (L < .42)), 3) > .4
    case = np.zeros((h, w), np.uint8); ro = (sfuma(m["rosso"], 2) > .4) & ~ve; t, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(((~ve & (L > .60)) | ro).astype(np.uint8), cv2.MORPH_CLOSE, disco(13)), connectivity=8)
    for i in range(1, t):
        if st[i, cv2.CC_STAT_AREA] > 2500: case[lab == i] = 1
    case = cv2.morphologyEx(cv2.dilate(case, disco(7)), cv2.MORPH_CLOSE, disco(21)) > 0; Lm = cv2.medianBlur((L * 255).astype(np.uint8), 5) / 255.
    K = sfuma(L, 1.6); b = sfuma(L, 34); f = via_piccole(campiture([K < b + .002, K >= b + .002], 1.7, 2), 2, {-1: 900, 0: 1500})      # le chiome lontane: luce e ombra, niente terzo tono
    c = campiture([~case, case & ~ro & (Lm < .62), case & ~ro & (Lm >= .62), case & ro], 1.6, 2); c = via_piccole(c, 4, 160); k = np.where(c == 0, f, np.array([0, M_, C_, R_])[c])
    q = cv2.resize(sfuma(grosse(cv2.dilate(m["n"], disco(3)) * case, 160), 1), (k.shape[1], k.shape[0])) > .5; e = cv2.resize(sfuma(case.astype(np.float32), 2.5), (k.shape[1], k.shape[0])); k = np.where((q | (np.abs(e - .5) < .22)), N_, k)
    # le case basse uscivano a pezzetti fra gli alberi vicini, anche dietro la nuca di Slo: davanti a loro ora c'e' una siepe di chiome
    Y, X_ = np.mgrid[0:k.shape[0], 0:k.shape[1]]; siepe = 2 * (292 - 20 * np.abs(np.sin(X_ / 2 * np.pi / 66)) - 7 * np.abs(np.sin(X_ / 2 * np.pi / 29))); siepe = np.where((X_ > 2 * 390) & (X_ < 2 * 540) | (X_ > 2 * 1700) & (X_ < 2 * 1893) | (X_ > 2 * 2241), 0, siepe); giu = np.roll(k, -2 * 380, 0); C2 = cv2.resize(case.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST); C2 = cv2.dilate(C2, disco(13)) > 0
    k = np.where(C2 & (Y > siepe + 12), giu, k); k = np.where(C2 & (Y > siepe) & (Y <= siepe + 12), N_, k)
    a = sfuma(al, 1.5) > .5; e = cv2.erode(a.astype(np.uint8), disco(7), borderType=cv2.BORDER_REPLICATE); k = np.where(cv2.resize(e, (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, k, N_); return anello(k, a)


def anello(k, a, x0=130, passo=624, ov=66):
    """La mattonella delle colline si chiude su se stessa, senza specchio: la copia allo specchio faceva macchie simmetriche che parevano maschere. In ov punti i due capi hanno la stessa cresta e si uniscono lungo il taglio che si vede meno."""
    p = 6; a2 = cv2.resize(a.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST); n = ov * p; A, B = x0 * p, (x0 + passo) * p; r = a2.argmax(0); rs, rd = r[A:A + n], r[B:B + n]; u = np.linspace(0, 1, n); g = .5 * u + .5 * u * u * (3 - 2 * u); T = np.rint((1 - g) * rd + g * rs).astype(int); y = np.arange(k.shape[0])
    def porta(x, q): i = np.clip(y[:, None] - (T - q)[None], 0, k.shape[0] - 1); j = np.broadcast_to(np.arange(x, x + n), i.shape); return k[i, j], a2[i, j]
    (ks, as_), (kd, _) = porta(A, rs), porta(B, rd); c = (ks != kd).astype(np.float32) + .02 * np.abs(np.linspace(-1, 1, n))[None]; C = c.copy()
    for i in range(1, len(C)): C[i] += cv2.erode(C[i - 1][None], np.ones((1, 5), np.uint8), borderType=cv2.BORDER_REPLICATE)[0]
    x = int(C[-1].argmin()); m = np.zeros(C.shape, bool)
    for i in range(len(C) - 1, -1, -1): m[i, :x] = 1; b = max(0, x - 2); x = b + int(C[i - 1][b:x + 3].argmin()) if i else x
    q = np.where(m, kd, ks); b = cv2.GaussianBlur((q == M_).astype(np.float32), (0, 0), 5) > .5; orlo_ = cv2.erode(as_, disco(13), borderType=cv2.BORDER_REPLICATE) > 0; q = np.where(orlo_, np.where(b, M_, N_), N_)
    K = np.concatenate([q, k[:, A + n:B]], 1); Z = np.concatenate([as_, a2[:, A + n:B]], 1); return K, cv2.resize(Z.astype(np.float32), (K.shape[1] // 2, K.shape[0] // 2), interpolation=cv2.INTER_AREA) > .5


def monte():
    """Neve, fianchi e gole. Le gole chiuse dentro la neve (isole larghe in piedi: sembravano una figura) spariscono; restano i canaloni sottili."""
    from sobrio import tre_monte
    rgb, al = leggi("2-monte", 900); L = mappe(rgb)["L"]; k = tre_monte(L); neve = (k == 2).astype(np.uint8); t, lab, st, ce = cv2.connectedComponentsWithStats((k < 2).astype(np.uint8), connectivity=8)
    for i in range(1, t):
        x, y, w, h, A = st[i]
        if A < 30000 and A / max(h, 1) > 34: k[lab == i] = 2                         # larga rispetto all'altezza: macchia, non canalone
    k = via_piccole(k, 3, {-1: 1300, 0: 9000}); q = lambda *p: [np.int32([(2 * x, 2 * y) for x, y in p])]; k = k.astype(np.uint8)
    cv2.fillPoly(k, q((1318, 182), (1372, 182), (1374, 300), (1314, 300)), 2); cresta = q((1306, 318), (1319, 288), (1326, 294), (1335, 266), (1343, 283), (1351, 274), (1360, 292), (1367, 288), (1384, 326))      # a destra del fumetto una gola in piedi sembrava una figura: ora e' neve, e sotto una cresta bassa a piu' punte
    cv2.fillPoly(k, cresta, 0); cv2.polylines(k, [cresta[0][1:-1]], False, 1, 5); cv2.fillPoly(k, q((1330, 296), (1366, 296), (1372, 322), (1326, 322)), 0)
    a = sfuma(al, 1.5) > .5; fuori = cv2.dilate(a.astype(np.uint8), disco(15)) > 0; return np.where(cv2.resize(a.astype(np.uint8), (k.shape[1], k.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, np.array([N_, M_, C_])[k], N_), fuori


TUTTI = dict(tempio=("4d-tempio", 320, dict(rosa=1, rossi=500, vetri=((210, 567, 22, 32),), luci=((548, 335, 735, 408),))), ponte=("4c-ponte-intero", 560, dict(acqua=1, tetti=.46, giu=.60, luci=((412, 288, 480, 406), (614, 288, 666, 402), (603, 144, 658, 196), (718, 150, 760, 202)))), casa=("4a-casa", 330, dict(ciliegio=1, tetti=.70, rossi=0, luci=((505, 298, 666, 360), (578, 532, 712, 610)))), arrivo=("4e-arrivo", 330, dict(acero=1, vetri=((241, 330, 21, 34),))), ferrovia=("4b-ferrovia", 330, dict(tetti=.66)))

# tasselli per riempire: stessi disegni dell'app, ritagliati. file, larghezza dell'intero, riquadro in frazioni, taglio a lobi, opzioni
TASSELLI = dict(
    alb1=("4c-ponte-intero", 640, (0, 0, .200, 1), [(0, .52), (.10, .36), (.32, .14), (.55, 0), (.76, -.02), (.90, .04), (.97, .13), (1, .24), (.90, .33), (.80, .38), (.96, .45), (.93, .54), (.80, .60), (.95, .70), (1, .82), (.96, 1.1), (-.05, 1.1)], {}),
    alb2=("4d-tempio", 400, (.76, .44, 1, 1), [(.0, .24), (.04, .15), (.16, .07), (.36, .0), (.6, -.02), (1.1, .10), (1.1, 1.1), (.30, 1.1), (.28, .90), (.28, .76), (.28, .54), (.20, .44), (.02, .36)], {}),
    ces1=("4a-casa", 360, (.03, .66, .245, 1), [(-.1, -.1), (.66, .05), (.98, .42), (1.03, .7), (1, 1.1), (-.1, 1.1)], {}), ces2=("4a-casa", 360, (.765, .66, 1, 1), [(.16, .52), (.34, .24), (1.1, .1), (1.1, 1.1), (.12, 1.1), (.10, .8)], {}),
    ort=("6-fronde", 210, (.54, .52, 1, 1), [(-.1, -.1), (.9, -.1), (1.04, .2), (1.02, 1.1), (-.1, 1.1)], dict(blu=1)), ede=("6-fronde", 210, (0, .46, .40, 1), None, {}),
    pie=("4e-arrivo", 330, (0, .64, 1, 1), [(-.02, .62), (.10, .47), (.3, .43), (.7, .43), (.90, .47), (1.02, .62), (1.02, 1.1), (-.02, 1.1)], {}),
    cas=("4b-ferrovia", 340, (.215, .625, .775, 1), [(-.02, .5), (.06, .34), (.2, -.1), (.7, -.1), (1.02, .30), (1.02, 1.1), (-.02, 1.1)], dict(tetti=.66, rossi=0, luci=((130, 150, 222, 206), (322, 150, 395, 205)))),
    ces4=("4b-ferrovia", 340, (.84, .625, 1, 1), [(.26, .60), (.40, .42), (1.1, .4), (1.1, 1.1), (.18, 1.1)], {}))


def tassello(n):
    f, w, q, P, o = TASSELLI[n]; rgb, al = leggi(f, w, q); k, a = pezzo(rgb, lobi(al, P) if P else al, **o)
    if n == "alb1": z = k[2 * 222:2 * 285, 2 * 325:2 * 408]; z[(z == S_) | (z == C_)] = M_          # un ricciolo chiaro nel tronco: ripetuto lungo la strada sembrava un occhio
    return k, a


def staccionata(n, passo=25):
    """Disegnata a forme, uguale a quella rossa accanto alla pagoda ma in piano: due correnti, paletti col lato in luce."""
    w, h = (n * passo + 14) * 6, 40 * 6; k = np.zeros((h, w), np.uint8); a = np.zeros((h // 2, w // 2), np.uint8); R = lambda x, y, u, v, c: cv2.rectangle(k, (round(x * 6), round(y * 6)), (round(u * 6) - 1, round(v * 6) - 1), c, -1); B = lambda x, y, u, v: cv2.rectangle(a, (round(x * 3), round(y * 3)), (round(u * 3) - 1, round(v * 3) - 1), 1, -1); L = n * passo + 14
    for y in (12, 25): B(2, y - 2.3, L - 2, y + 7.3); R(4, y, L - 4, y + 5, R_); R(4, y + 3.6, L - 4, y + 5, N_)
    for i in range(n + 1):
        x = 3 + i * passo; B(x - 1.3, 2, x + 9.3, 40); R(x - 2.3, 4, x + 10.3, 40, N_); R(x, 5, x + 8, 40, R_); R(x, 5, x + 3, 40, S_); R(x, 4.6, x + 8, 7.6, C_); R(x, 7.6, x + 8, 8.8, N_)
    return k, a > 0


# ---- i piani -----------------------------------------------------------------------------------------------------------------
GIRO, ALTO = 2400, 270                                             # la strada vicina: un anello di 2400 punti, sei schermi


class Piano:
    def __init__(self, w, h): self.w, self.h = w * S, h * S; self.k = np.zeros((h * 6, w * 6), np.uint8); self.a = np.zeros((h * S, w * S), bool)

    def metti(self, p, x, giu=0, sp=0, buio=0):
        """x del bordo sinistro in punti (l'anello si richiude da solo); giu: punti sotto la base; sp: allo specchio; buio: chioma lontana, solo blu."""
        k, a = p; k, a = (k[:, ::-1], a[:, ::-1]) if sp else (k, a)
        if buio: k = np.array([N_, N_, M_, M_, N_, M_, N_, M_, M_], np.uint8)[k] if buio == 2 else np.array([N_, M_, M_, M_, M_, M_, M_, M_, M_], np.uint8)[k]
        y0 = self.h - a.shape[0] + round(giu * S); n = min(a.shape[0], self.h - y0); x0 = round(x * S)
        for d in (-self.w, 0, self.w):
            u0, u1 = max(0, x0 + d), min(self.w, x0 + d + a.shape[1])
            if u1 <= u0: continue
            c = slice(u0 - x0 - d, u1 - x0 - d); A = a[:n, c]; self.a[y0:y0 + n, u0:u1] |= A; A2 = np.repeat(np.repeat(A, 2, 0), 2, 1); z = self.k[2 * y0:2 * (y0 + n), 2 * u0:2 * u1]; z[A2] = k[:2 * n, 2 * c.start:2 * c.stop][A2]


def vicino():
    """La strada dal letto all'obiettivo: casa, casetta, ponte, tempio, giardino dell'acero. In mezzo bosco, pietre e staccionate; dietro, una fila di chiome lontane tutta in blu."""
    p = {}
    for n, (f, w, o) in TUTTI.items():
        if n == "ferrovia": continue
        rgb, al = leggi(f, w)
        if n == "ponte": al = lobi(al, [(-.02, .55), (.04, .36), (.10, .16), (.2, -.2), (.955, -.2), (.965, .10), (.985, .20), (.998, .32), (.985, .42), (1.0, .55), (1.0, 1.1), (-.02, 1.1)], 9)
        p[n] = pezzo(rgb, al, **o)
        if n == "tempio": k = p[n][0]; H = k.shape[0]; z = k[H - 156:H - 110, 700:780]; z[z == R_] = C_      # un punto rosso solo, nel corrente chiaro
    for n in TASSELLI: p[n] = tassello(n)
    P = Piano(GIRO, ALTO); g = np.random.default_rng(4); x = 0
    fila = ["alb1", "alb2", "alb1", "ces2", "alb2", "alb1", "ces1"]; i = 0
    while x < GIRO - 40:                                    # la fila di fondo: non resta mai un vuoto
        n = fila[i % 7]; h = p[n][1].shape[0] / S; P.metti(p[n], x, giu=max(-34, h - (104 + 34 * g.random())), sp=i % 2, buio=2); x += p[n][1].shape[1] / S * .62; i += 1
    for n, x, giu, sp in (
        ("alb1", 2262, 34, 0), ("casa", 20, 0, 0),
        ("alb2", 352, 30, 0), ("alb1", 392, 62, 1), ("staccionata", 372, 0, 0), ("ces1", 340, 22, 1),
        ("alb1", 640, 26, 1), ("cas", 505, 0, 0), ("ces2", 474, 18, 0),
        ("ponte", 723, 0, 0), ("ces1", 688, 14, 0), ("ort", 662, 52, 1),
        ("alb2", 1268, 52, 0), ("tempio", 1273, 0, 0), ("ces2", 1252, 26, 0),
        ("alb2", 1580, 10, 0), ("alb1", 1640, 48, 0), ("alb1", 1826, 34, 1), ("pie", 1690, 6, 1), ("staccionata2", 1592, 0, 0), ("ces2", 1572, 26, 0),
        ("arrivo", 1965, 0, 0), ("ces1", 1930, 12, 0),
        ("staccionata2", 2296, 0, 0), ("ces2", 2276, 20, 0), ("ort", 2372, 56, 0)):
        P.metti(staccionata(5) if n == "staccionata" else staccionata(4) if n == "staccionata2" else p[n], x, giu, sp)
    return P.k, P.a


def viadotto():
    """La mattonella del viadotto: una campata sola, 154 punti, coi capi che combaciano. Stesse misure di quello dell'app (ringhiera, cordolo, trave, palo, pilone), ridisegnate a forme: niente segni sporchi. Il pilone e' blu e dritto fino a terra: dietro la testa di Slo il fondo resta calmo."""
    P, H, cx, px = 462, 262 * S, 84, 96; K, Z = np.zeros((2 * H, 2 * P), np.uint8), np.zeros((H, P), np.uint8)
    def R(x, y, u, v, col, bordo=0):
        if bordo: cv2.rectangle(K, (2 * (x - bordo), 2 * (y - bordo)), (2 * (u + bordo) - 1, 2 * (v + bordo) - 1), N_, -1); cv2.rectangle(Z, (x - bordo, y - bordo), (u + bordo - 1, v + bordo - 1), 1, -1)
        cv2.rectangle(K, (2 * x, 2 * y), (2 * u - 1, 2 * v - 1), col, -1)
    # il palo: fusto con un lato in luce, traversa, due isolatori
    R(px - 34, 36, px + 34, 41, S_, 7); [R(px + d - 4, 28, px + d + 4, 44, C_, 7) for d in (-32, 32)]; cv2.line(K, (2 * px, 130), (2 * px - 52, 84), N_, 18); cv2.line(K, (2 * px, 130), (2 * px + 52, 84), N_, 18); cv2.line(Z, (px, 65), (px - 26, 42), 1, 9); cv2.line(Z, (px, 65), (px + 26, 42), 1, 9)
    R(px - 34, 36, px + 34, 41, S_); [R(px + d - 4, 28, px + d + 4, 44, C_) for d in (-32, 32)]; R(px - 5, 16, px + 5, 152, C_, 7); R(px - 5, 16, px - 1, 152, S_)
    # il pilone
    e = 38; R(cx - e + 4, 268, cx + e - 4, H - 0, M_, 7); R(cx - e + 16, 268, cx - e + 20, H, N_); R(cx - e - 8, 262, cx + e + 8, 280, M_, 7); [R(cx - e + 4, j, cx + e - 4, j + 4, N_) for j in range(376, H, 108)]
    # ringhiera, cordolo e trave
    Z[146:262] = 1; R(0, 146, P, 262, N_); R(0, 154, P, 158, C_); R(0, 173, P, 176, S_)
    for i in range(7): x = 33 + 66 * i; R(x - 2, 154, x + 2, 196, C_)
    R(0, 193, P, 200, C_); R(0, 205, P, 224, C_); R(0, 219, P, 224, S_); R(229, 205, 232, 224, N_); R(0, 229, P, 255, M_); R(0, 236, P, 239, N_); return K, Z > 0


def tessere(n, o, passo=400):
    """Il piano a tessere di 400 punti: si caricano solo quelle in scena e si pesano una per una."""
    p = passo * S; q = [o[:, i:i + p] for i in range(0, o.shape[1], p)]
    for i, z in enumerate(q): salva("%s-%d" % (n, i), z)
    return len(q)


def treno():
    return pezzo(*leggi("7-treno", 297), rossi=400, tetti=.60)


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True); cosa = sys.argv[1:]
    if "notte" in cosa:                                     # stessi disegni, altra lista di colori: non si ricalcola niente
        G_, D, COL = D, OUT + "R3m-notte/", COL_NOTTE; os.makedirs(D, exist_ok=True)
        for n in ("colline", "monte", "viadotto", "vicino", "treno"): z = np.load(G_ + n + ".npz"); o = dipingi(z["k"], z["a"]); salva(n, o); print(n, "notte", tessere(n, o), flush=True)
        sys.exit()
    if "pezzi" in cosa:
        for n, (f, w, o) in TUTTI.items(): salva("p-" + n, dipingi(*pezzo(*leggi(f, w), **o)))
    if "tasselli" in cosa:
        for n in TASSELLI: salva("t-" + n, dipingi(*tassello(n)))
        salva("t-stac", dipingi(*staccionata(5)))
    for n, f in (("colline", colline), ("monte", monte), ("viadotto", viadotto), ("vicino", vicino), ("treno", treno)):
        if n in cosa or "tutto" in cosa: k, a = f(); np.savez_compressed(D + n + ".npz", k=k.astype(np.uint8), a=a); o = dipingi(k, a); salva(n, o); print(n, a.shape[1] / S, a.shape[0] / S, tessere(n, o), flush=True)
