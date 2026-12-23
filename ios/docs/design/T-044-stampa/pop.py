"""T-044, varianti dello 04 Pop: il paesaggio di oggi ridotto a pochi colori piatti, senza grana e senza trama.
python pop.py [4A 4B 4C 4D] [solo=monte,ponte]     Scrive /Volumes/SSD/Temp/NEAT/t044/pezzi/<variante>/*.png. 4E e 4F sono tutte a forme (pop.js)."""
import os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from inchiostri import OUT, carica, hexa, mappe, orlo, passa, taglia
from stili import USATI, X, disco, sfuma
# ink = contorno; muro = dal buio alla luce; bosco = tre toni; rosso = due toni; monte = fianco, fianco chiaro, neve
TAV = {
    "4A": dict(ink="1C0F3A", muro=("3A2A7A", "5E8CC4", "FFF0D2"), bosco=("5B3A94", "E8543F", "F7B45A"), rosso=("A81240", "E61B10"), oro="FFD23F", monte=("3F63B0", "8E6BB8", "FFF8E8"), colle=("3A2A7A", "3F63B0", "5E8CC4")),
    "4B": dict(ink="08161F", muro=("0A2C43", "2C6A8C", "FAE8C9"), bosco=("0A2C43", "2C6A8C", "F2B233"), rosso=("9E130B", "E61B10"), oro="F2B233", monte=("0F3A58", "2C6A8C", "FFF6E4"), colle=("0A2C43", "0F3A58", "2C6A8C")),
    "4C": dict(ink="33180D", muro=("6B3018", "C98A2B", "FBE9C6"), bosco=("7A3417", "D9661F", "EDB03A"), rosso=("8E1F10", "D8301A"), oro="F6C64A", monte=("8A3C1C", "B5532A", "FFF3DA"), colle=("5A2814", "7A3417", "A5491F")),
}
TAV["4D"] = dict(TAV["4A"])


def campiture(masch, s, giri=3):
    """A ogni punto il colore piu' presente li' attorno: spariscono i granelli e i bordi diventano morbidi. masch: (n, h, w)."""
    for _ in range(giri):
        b = np.stack([cv2.GaussianBlur(q.astype(np.float32), (0, 0), s) for q in masch]); masch = (b == b.max(0)).astype(np.float32)
    b = [cv2.resize(cv2.GaussianBlur(q, (0, 0), s * .8), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC) for q in masch]; k = np.argmax(np.stack(b), 0); return k      # a misura doppia: poi si riduce, cosi' il bordo e' pulito


def colora(k, col, w, h):
    return cv2.resize(np.stack([X(c) for c in col])[k].astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)


def grosse(n, area):
    """Solo le linee lunghe: via i puntini."""
    t, lab, st, _ = cv2.connectedComponentsWithStats((n > .5).astype(np.uint8), connectivity=8); ok = st[:, cv2.CC_STAT_AREA] >= area; ok[0] = False; return ok[lab].astype(np.float32)


def fai(n, p):
    rgb, al = carica(n); m = mappe(rgb); L = cv2.medianBlur((m["L"] * 255).astype(np.uint8), 9).astype(np.float32) / 255; h, w = L.shape
    if n == "monte":
        L = sfuma(L, 3); y, x = np.mgrid[0:h, 0:w].astype(np.float32); u = y - 26 * np.sin(x / 190) - 12 * np.sin(x / 83 + 1); ne = L >= .56      # il fianco: due fasce larghe che seguono le onde
        o = colora(campiture([~ne & (u < 520), ~ne & (u >= 520), ne], 6), p["monte"], w, h); lin = 0; px = 9
    elif n == "colline":
        ve = sfuma(m["verde"], 3) > .4; ro = (sfuma(m["rosso"], 2) > .4) & ~ve; mu = ~ve & ~ro; Lv = sfuma(L, 5)
        case = np.zeros((h, w), np.uint8); t, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(((mu & (m["L"] > .60)) | ro).astype(np.uint8), cv2.MORPH_CLOSE, disco(13)), connectivity=8)
        for i in range(1, t):
            if st[i, cv2.CC_STAT_AREA] > 2500: case[lab == i] = 1
        case = cv2.morphologyEx(cv2.dilate(case, disco(9)), cv2.MORPH_CLOSE, disco(25)) > 0; Lm = cv2.medianBlur((m["L"] * 255).astype(np.uint8), 5) / 255.
        fo = campiture([Lv > .355, Lv <= .355], 11); fi = campiture([~case, case & ~ro & (Lm < .62), case & ~ro & (Lm >= .62), case & ro], 1.8)
        o = colora(np.where(fi == 0, fo, fi + 1), (p["colle"][1], p["colle"][0], p["muro"][1], p["muro"][2], p["rosso"][1]), w, h); q = grosse(cv2.dilate(m["n"], disco(3)) * case, 120); lin = passa(sfuma(q, 1), .42, .58); e = sfuma(case.astype(np.float32), 2.5); lin = np.maximum(lin, passa(-np.abs(e - .5), -.34, -.22)); px = 7
    else:
        ve = sfuma(m["verde"], 4) > .38; ro = (sfuma(m["rosso"], 1.5) > .45) & ~ve; gi = (sfuma(m["giallo"], 1.5) > .5) & ~ve & ~ro; mu = ~ve & ~ro & ~gi; Lv = sfuma(L, 4)
        fine = campiture([mu & (L < .27), mu & (L >= .27) & (L < .50), mu & (L >= .50), ro & (L < .22), ro & (L >= .22), gi, ve], 2.0); fo = campiture([Lv < .27, (Lv >= .27) & (Lv < .43), Lv >= .43], 6)
        o = colora(np.where(fine == 6, 6 + fo, fine), p["muro"] + p["rosso"] + (p["oro"],) + p["bosco"], w, h)
        q = grosse(cv2.dilate(m["n"], disco(3)) * (1 - ve), 260); lin = passa(sfuma(q, 1.1), .42, .58); e = ve.astype(np.float32); lin = np.maximum(lin, passa(sfuma(cv2.morphologyEx(e, cv2.MORPH_GRADIENT, disco(5)), 1), .4, .6) * .0); px = 8
    ink = X(p["ink"]); o = o * (1 - np.asarray(lin)[..., None]) + ink * np.asarray(lin)[..., None]
    a = passa(sfuma(al, 2.2), .42, .58); fuori = orlo(a.astype(np.float32), px); o = o * a[..., None] + ink * (1 - a[..., None]); return np.clip(o, 0, 1), taglia(n, np.maximum(a, fuori))


if __name__ == "__main__":
    solo = [a[5:].split(",") for a in sys.argv[1:] if a.startswith("solo=")]
    for v in [a for a in sys.argv[1:] if "=" not in a] or TAV:
        os.makedirs(OUT + v, exist_ok=True)
        for n in solo[0] if solo else USATI:
            o, a = fai(n, TAV[v]); cv2.imwrite(OUT + v + "/" + n + ".png", (np.dstack([o[..., ::-1], a]) * 255 + .5).astype(np.uint8))
        print(v, "fatto", flush=True)
