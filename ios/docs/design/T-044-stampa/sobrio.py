"""T-044, giro sobrio (R1..R4): il paesaggio di oggi in pochi inchiostri piatti, dettagliato ma pulito, e i cieli a onde calmi.
python sobrio.py [R1 R2 R3 cieli] [solo=tempio,casa]     Scrive /Volumes/SSD/Temp/NEAT/t044/pezzi/<variante>/*.png e pezzi/sobrio/cielo-*.png. 3 pixel per punto."""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from inchiostri import OUT, carica, mappe, orlo, passa, taglia
from stili import USATI, W, X, disco, mix, onde, sfuma
from pop import campiture, colora, grosse
# i sei colori del giro: carta, inchiostro, blu medio, rosso, arancio, sabbia
CREMA, NOTTE, MEDIO, ROSSO, ARANCIO, SABBIA = "FBEBCF", "0C1C2E", "2F6690", "D4180E", "F09A36", "E8C89A"
# bosco = tre toni; accento = colore di qualche gruppo di foglie in luce (None = nessuno); s_* = quanto si arrotondano le forme, area = la macchia piu' piccola che resta
TAV = {
    "R1": dict(bosco=(NOTTE, MEDIO, CREMA), accento=None, oro=CREMA, muro=(NOTTE, MEDIO, CREMA), s_foglie=2.2, s_muro=1.6, area=190, segni=170),
    "R2": dict(bosco=(NOTTE, MEDIO, CREMA), accento=ARANCIO, quanto=.10, oro=ARANCIO, muro=(NOTTE, MEDIO, CREMA), s_foglie=2.2, s_muro=1.6, area=190, segni=170),
    "R3": dict(bosco=(NOTTE, MEDIO, SABBIA), accento=ARANCIO, quanto=.24, oro=ARANCIO, muro=(MEDIO, SABBIA, CREMA), s_foglie=4.2, s_muro=2.4, area=420, segni=420),
}


def via_piccole(k, n, area):
    """Le macchie piu' piccole di area prendono il colore di quelle attorno."""
    for c in range(n):
        t, lab, st, _ = cv2.connectedComponentsWithStats((k == c).astype(np.uint8), connectivity=4); p = st[:, cv2.CC_STAT_AREA] < (area.get(c, area[-1]) if isinstance(area, dict) else area); p[0] = False; m = p[lab]
        if m.any():
            b = np.stack([cv2.GaussianBlur(((k == q) & ~m).astype(np.float32), (0, 0), 6) for q in range(n)]); k = np.where(m, b.argmax(0), k)
    return k


def tre_monte(L, semplice=False):
    """0 gole, 1 fianchi, 2 neve. I canaloni nella neve escono dal contrasto locale: solo quelli lunghi, niente graffi."""
    L = sfuma(L, 2.0); solco = sfuma(L, 13) - sfuma(L, 1.2) > (.040 if semplice else .030); neve = L >= .575
    k = campiture([L < .37, (L >= .37) & ~neve | neve & solco, neve & ~solco], 2.2 if semplice else 1.6, 2); k = via_piccole(k, 3, {-1: 2600 if semplice else 1300, 0: 9000})
    return np.maximum(k, 1) if semplice else k


def monte_forme(eps=2.2):
    """Il monte in forme per R4: neve e gole come poligoni a spigoli vivi. Scrive monte-r4.js (coordinate in punti, angolo del ritaglio in 0,0)."""
    rgb, al = carica("monte"); k = tre_monte(mappe(rgb)["L"]); al2 = cv2.resize(al, (k.shape[1], k.shape[0])) > .5; out = {}
    for nome, z, area in (("sagoma", al2, 9e4), ("neve", (k == 2) & al2, 900), ("gole", (k == 0) & al2, 2600)):
        c, _ = cv2.findContours(z.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); d = []
        for q in c:
            if cv2.contourArea(q) < area: continue
            q = cv2.approxPolyDP(q, eps * (1.4 if nome == "sagoma" else 2), True)[:, 0] / 6.
            if len(q) > 2: d.append("M" + "L".join("%.1f,%.1f" % tuple(u) for u in q) + "Z")
        out[nome] = "".join(d); print(nome, len(d), "forme", len(out[nome]), "caratteri")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "monte-r4.js"), "w").write("// scritto da sobrio.py forme: il monte di oggi in poligoni\nconst MONTE4 = " + json.dumps(out) + ";\n")


def fai(n, p):
    rgb, al = carica(n); m = mappe(rgb); h, w = al.shape; L = cv2.medianBlur((m["L"] * 255).astype(np.uint8), 5).astype(np.float32) / 255; ink = X(NOTTE); y, x = np.mgrid[0:h, 0:w].astype(np.float32); lin = 0; px = 7
    if n == "monte": o = colora(tre_monte(m["L"], p["s_foglie"] > 3), (NOTTE, MEDIO, CREMA), w, h)
    elif n == "colline":                                   # citta' lontana: sagome calme, case leggibili
        ve = sfuma(m["verde"], 3) > .4; ro = (sfuma(m["rosso"], 2) > .4) & ~ve; mu = ~ve & ~ro; Lv = sfuma(L, 5)
        case = np.zeros((h, w), np.uint8); t, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(((mu & (m["L"] > .60)) | ro).astype(np.uint8), cv2.MORPH_CLOSE, disco(13)), connectivity=8)
        for i in range(1, t):
            if st[i, cv2.CC_STAT_AREA] > 2500: case[lab == i] = 1
        case = cv2.morphologyEx(cv2.dilate(case, disco(9)), cv2.MORPH_CLOSE, disco(25)) > 0; Lm = cv2.medianBlur((m["L"] * 255).astype(np.uint8), 5) / 255.
        fo = campiture([Lv > .355, Lv <= .355], 11); fi = campiture([~case, case & ~ro & (Lm < .62), case & ~ro & (Lm >= .62), case & ro], 1.8)
        o = colora(np.where(fi == 0, fo, fi + 1), (MEDIO, NOTTE, MEDIO, CREMA, ROSSO), w, h); q = grosse(cv2.dilate(m["n"], disco(3)) * case, 120); lin = passa(sfuma(q, 1), .42, .58); e = sfuma(case.astype(np.float32), 2.5); lin = np.maximum(lin, passa(-np.abs(e - .5), -.34, -.22))
    else:
        ve = sfuma(m["verde"], 3) > .40; ro = (sfuma(np.maximum(m["rosso"], m["rosa"] * (n == "tempio")), 1.3) > .45) & ~ve; gi = (sfuma(m["giallo"], 1.5) > .5) & ~ve & ~ro; mu = ~ve & ~ro & ~gi; Lm = sfuma(L, 1.0)
        fine = campiture([mu & (Lm < .27), mu & (Lm >= .27) & (Lm < .49), mu & (Lm >= .49), ro & (Lm < .20), ro & (Lm >= .20), gi, ve], p["s_muro"], 2); fine = via_piccole(fine, 7, {-1: p["area"], 3: 700, 4: 700, 5: 60})
        o = colora(np.where(fine == 6, 0, fine), p["muro"] + (NOTTE, ROSSO, p["oro"]), w, h)
        # foglie a gruppi: tre toni presi dalla luce del disegno, larghi quanto un ciuffo
        Lf = sfuma(m["L"], p["s_foglie"] * .55); v = Lf[ve] if ve.any() else np.array([0.]); a, b = np.quantile(v, .46), np.quantile(v, .80); f = campiture([Lf < a, (Lf >= a) & (Lf < b), Lf >= b], p["s_foglie"], 2); f = via_piccole(f, 3, p["area"] * 1.3)
        z = p["bosco"]
        if p["accento"]:                                   # qualche albero prende l'arancio nelle luci
            u = np.sin(x / 173 + 1.1) * np.sin(y / 149 + .4) + .6 * np.sin((x + y) / 97 + 2.0); t = np.quantile(u, 1 - p["quanto"] * 2.2); _, lab = cv2.connectedComponents((f == 2).astype(np.uint8)); g = cv2.resize(u, None, fx=2, fy=2)[:lab.shape[0], :lab.shape[1]]; c = np.bincount(lab.ravel(), g.ravel()) / np.maximum(np.bincount(lab.ravel()), 1); f = np.where((f == 2) & (c[lab] > t), 3, f); z = z + (p["accento"],)      # un ciuffo intero o niente
        fo = colora(f, z, w, h); vv = cv2.resize((fine == 6).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)[..., None]; o = o * (1 - vv) + fo * vv
        q = grosse(cv2.dilate(m["n"], disco(3)) * (sfuma(ve, 2) < .5), p["segni"]); lin = passa(sfuma(q, 1.0), .42, .58); px = 8
    o = o * (1 - np.asarray(lin)[..., None]) + ink * np.asarray(lin)[..., None]
    if n == "tempio":                                      # la lanterna: quattro vetri per lato, dritti
        for x0 in (262, 297):
            o[718:755, x0 - 1:x0 + 26] = X(ROSSO)
            for i in (0, 1):
                for j in (0, 1): o[720 + j * 18:735 + j * 18, x0 + 1 + i * 13:x0 + 12 + i * 13] = X(p["oro"])
    a = passa(sfuma(al, 2.0), .42, .58); fuori = orlo(a.astype(np.float32), px); o = o * a[..., None] + ink * (1 - a[..., None]); return np.clip(o, 0, 1), taglia(n, np.maximum(a, fuori))


# le otto fasce del cielo, nell'ordine dello 04
CIELI = {
    "R2": ((CREMA, CREMA, CREMA, MEDIO, CREMA, ARANCIO, CREMA, MEDIO), .055),
    "R4": ((CREMA, SABBIA, CREMA, MEDIO, CREMA, ARANCIO, CREMA, CREMA), .055),
    "R3": ((ARANCIO, SABBIA, CREMA, MEDIO, SABBIA, CREMA, MEDIO, CREMA), .070),
}


def cielo(pal, linea, ink=NOTTE, cima=CREMA):
    """Le stesse onde dello 04 (stessa mattonella di due schermi), coi colori del giro sobrio e il contorno un po' piu' fine."""
    G = 2 * W; y, x = np.mgrid[0:1980, 0:G].astype(np.float32); b = passa(x, W, G); b = b * b * (3 - 2 * b)
    f = onde(1980, G, passo=64) * (1 - b) + onde(1980, G, x0=-G, passo=64) * b; k = np.floor(f); r = f - k; k = k.astype(int) % len(pal); e = np.minimum(r, 1 - r); o = lambda x: 26 * np.sin(x / 130 + .6) + 10 * np.sin(x / 47); u = y + o(x) * (1 - b) + o(x - G) * b
    C = np.stack([X(q) for q in pal])[k]; C = mix(C, X(ink), passa(-e, -linea - .012, -linea + .012)); C = mix(C, X(ink), passa(-u, -213, -211)); return np.clip(mix(C, X(cima), passa(-u, -205, -203)), 0, 1)


if __name__ == "__main__":
    if "forme" in sys.argv: monte_forme()
    if "cieli" in sys.argv:
        os.makedirs(OUT + "sobrio", exist_ok=True)
        n_, m_, l_ = "081420", "1D4265", "6F8DA8"; cv2.imwrite(OUT + "sobrio/cielo-R3N.png", (cielo((m_, n_, n_, m_, n_, m_, n_, n_), .036, l_, n_)[..., ::-1] * 255 + .5).astype(np.uint8))      # la R3 di notte: due blu e il filo della luna
        for q, (pal, l) in CIELI.items(): cv2.imwrite(OUT + "sobrio/cielo-%s.png" % q, (cielo(pal, l)[..., ::-1] * 255 + .5).astype(np.uint8))
    solo = [a[5:].split(",") for a in sys.argv[1:] if a.startswith("solo=")]
    for v in [a for a in sys.argv[1:] if "=" not in a and a in TAV]:
        os.makedirs(OUT + v, exist_ok=True)
        for n in solo[0] if solo else USATI:
            o, a = fai(n, TAV[v]); cv2.imwrite(OUT + v + "/" + n + ".png", (np.dstack([o[..., ::-1], a]) * 255 + .5).astype(np.uint8))
        print(v, "fatto", flush=True)
