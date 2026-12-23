"""T-044: il paesaggio di oggi nei nove stili di William. Stessi ritagli, stesso posto: cambia solo il trattamento.
python stili.py 01 [02 ...] [solo=monte,ponte]     Scrive /Volumes/SSD/Temp/NEAT/t044/pezzi/<stile>/*.png. 3 pixel per punto. Lo 08 e' tutto a forme (stili.js)."""
import os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
from inchiostri import OUT, S, PEZZI, carica, hexa, mappe, mezzo, orlo, passa, punti, taglia
W, H = 1179, 2556; SOLE = (262 * S, 222 * S, 86 * S)
USATI = ("monte", "colline", "ferrovia", "treno", "ponte", "tempio", "casa", "acero")
X = lambda s: hexa(s.lstrip("#"))
mix = lambda a, c, m: a * (1 - np.asarray(m)[..., None]) + c * np.asarray(m)[..., None]
sfuma = lambda x, s: cv2.GaussianBlur(x.astype(np.float32), (0, 0), s)
disco = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))


def pieno(h, w, c):
    return np.broadcast_to(X(c), (h, w, 3)).astype(np.float32).copy()


def scala(L, gradini, morbido=.03):
    """gradini: [(soglia, colore), ...]: dal buio alla luce."""
    o = pieno(*L.shape, gradini[0][1])
    for s, c in gradini[1:]:
        o = mix(o, X(c), passa(L, s - morbido, s + morbido))
    return o


def rumore(h, w, sx, sy=None, seme=1):
    """Macchie morbide 0..1, larghe sx per sy pixel."""
    sy = sy or sx; r = np.random.default_rng(seme).random((int(h / sy) + 3, int(w / sx) + 3)).astype(np.float32)
    q = cv2.resize(r, (int(r.shape[1] * sx), int(r.shape[0] * sy)), interpolation=cv2.INTER_CUBIC)[:h, :w]; return np.clip(q, 0, 1)


def nuvola(h, w, s, seme=1, o=4):
    q, k = 0, 0
    for i in range(o):
        q = q + rumore(h, w, max(2, s / 2 ** i), seme=seme + i) / 2 ** i; k += 1 / 2 ** i
    q = q / k; return np.clip((q - q.mean()) / (q.std() * 4) + .5, 0, 1)


def grana(h, w, seme=3, s=.7):
    q = sfuma(np.random.default_rng(seme).random((h, w)), s); return np.clip((q - q.mean()) / (q.std() * 5) + .5, 0, 1)


def tratti(h, w, passo, ang):
    """Righe parallele: 0 in mezzo alla riga, 1 a meta' strada fra due righe."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); t = np.deg2rad(ang); v = (-x * np.sin(t) + y * np.cos(t)) / passo; return np.abs(v - np.round(v)) * 2


riga = lambda d, tono: np.clip((tono - d) * 5 + .5, 0, 1) * (tono > .02)
def capi(w, n):                                               # alla giunta delle colline (a specchio) il tratteggio si spegne, se no fa una punta
    x = np.arange(w, dtype=np.float32)[None]; return passa(np.minimum(x, w - 1 - x), 10, 150) if n == "colline" else np.ones((1, w), np.float32)
fili = lambda n, k=11: np.clip(n - cv2.morphologyEx(n.astype(np.float32), cv2.MORPH_OPEN, disco(k)), 0, 1)       # solo le linee, non le macchie nere


def bordo(o, al, px, col, extra=None):
    fuori = orlo(al.astype(np.float32), px); o = o * al[..., None] + X(col) * (1 - al[..., None]); return o, np.maximum(al, fuori)


# ---- i trattamenti: (rgb, al, m, nome) -> (colore, trasparenza) ------------------------------------------------------------
def s01(rgb, al, m, n):                                       # Cyber: fondo blu notte, la linea si accende
    L = m["L"]; h, w = L.shape; d = punti(h, w, 8)
    if n == "monte":
        o = scala(L, [(0, "#061B30"), (.39, "#0D3C58"), (.62, "#BFF3EE")]); y = np.arange(h)[:, None] / h
        o = mix(o, X("#0A3049"), passa(y, .42, .95) * np.ones((1, w))); e = np.zeros_like(L)
    else:
        o = scala(L, [(0, "#030F1D"), (.26, "#072338"), (.42, "#0C3E57"), (.60, "#12607A")]); o = mix(o, X("#2E9DB0"), mezzo(d, .30 * passa(L, .55, .75)))
        o = mix(o, scala(L, [(0, "#4A0F2A"), (.20, "#B52A48"), (.34, "#FF5A5E")]), m["rosso"]); o = mix(o, X("#FFE3A0"), m["giallo"])
        g = np.abs(cv2.Sobel(sfuma(L, 1.2), cv2.CV_32F, 1, 0)) + np.abs(cv2.Sobel(sfuma(L, 1.2), cv2.CV_32F, 0, 1)); e = np.maximum(fili(m["n"], 7) * .75, passa(g, .42, .95) * .8) * (1 - .72 * m["verde"])
    lu = mix(pieno(h, w, "#3CC6CC"), X("#FF7C78"), m["rosso"]); o = mix(o, lu, np.clip(e, 0, 1) * .80)
    o = np.clip(o + (sfuma(e * al, 6)[..., None] * lu) * .32, 0, 1); return bordo(o, al, 2, "#49D6D8")


def s02(rgb, al, m, n):                                       # Sumi-e: acquerello di china, linea a pennello che si interrompe
    L = m["L"]; h, w = L.shape; r = nuvola(h, w, 90, 5); g = grana(h, w, 4, 1.2); La = cv2.medianBlur((L * 255).astype(np.uint8), 15).astype(np.float32) / 255; La = sfuma(La, 2.2) + (r - .5) * .22
    if n == "monte":
        t = .62 * passa(-La, -.60, -.46) * (.55 + .75 * r); lin = 0
    else:
        t = .20 * passa(-La, -.60, -.48) + .30 * passa(-La, -.44, -.34) + .36 * passa(-La, -.28, -.16); t = t * (1 - .35 * m["rosso"])
        lin = sfuma(cv2.dilate(m["n"], disco(5)), 1.1) * passa(nuvola(h, w, 40, 9), .20, .46)
    t = np.clip(t + .9 * (t - sfuma(t, 9)), 0, 1) * (.88 + .24 * g); t = np.maximum(t, .93 * passa(lin, .42, .70)) if n != "monte" else t
    y = np.arange(h)[:, None] / h * np.ones((1, w)); f = {"monte": (.40, .92), "colline": (.05, .75), "ferrovia": (.55, 1.1)}.get(n)
    if f: t = t * (1 - .85 * passa(y + (r - .5) * .5, *f))
    a = passa(sfuma(al, 1.6) + (nuvola(h, w, 14, 12) - .5) * .5 * (al < .995), .42, .6); o = pieno(h, w, "#F7F0E2"); o = mix(o, X("#16151A"), t)
    if n == "treno": o = mix(o, X("#C8281C"), m["rosso"] * .85)
    if n == "monte":                                          # la cresta a pennello
        e = np.clip(cv2.dilate(a, disco(7)) - cv2.erode(a, disco(5)), 0, 1) * passa(nuvola(h, w, 60, 31), .30, .5); return mix(o, X("#16151A"), sfuma(e, .8) * .85), np.maximum(a, sfuma(e, .8))
    return o, a


def s03(rgb, al, m, n):                                       # Street: mascherine e bomboletta, grana ai bordi del colore
    L = m["L"]; h, w = L.shape; g = np.random.default_rng(8).random((h, w)).astype(np.float32); g = sfuma(g, .8); g = (g - g.mean()) / g.std() * .055; T = sfuma(L, 1.0) + g
    if n == "monte":
        o = scala(T, [(0, "#3C4C5A"), (.40, "#6D7E8B"), (.60, "#F3ECDD")], .01); y = np.arange(h)[:, None] / h * np.ones((1, w)); o = mix(o, X("#E9E2D2"), (g * 5 + passa(y, .45, 1.05) * 1.5 > .75).astype(np.float32))
    else:
        o = scala(T, [(0, "#171C22"), (.27, "#3E4B57"), (.43, "#8D989D"), (.58, "#EFE7D6")], .012); o = mix(o, scala(T, [(0, "#8E120B"), (.25, "#E2231A")], .012), m["rosso"]); o = mix(o, X("#F4C53A"), m["giallo"]); o = mix(o, X("#121519"), passa(cv2.dilate(m["n"], disco(3)), .4, .6))
    o, a = bordo(o, al, 4, "#121519"); return o, a


def onde(h, w, x0=0, y0=0, passo=58, seme=2):
    """Fasce che scorrono in orizzontale e si piegano: niente centro, niente raggi, niente salita. Restituisce la fase."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); x += x0; y += y0; q = y.copy()
    q = q + 46 * np.sin(x / 120 + q / 260) + 26 * np.sin(x / 61 - q / 150 + 1.3) + 60 * np.sin(q / 330 + x / 420); return q / passo


def s04(rgb, al, m, n):                                       # Pop: colori spostati, le campiture si riempiono di onde
    L = m["L"]; h, w = L.shape; f = onde(h, w, passo=30); b = np.sin(2 * np.pi * f); T = L + .055 * np.sign(b) * passa(np.abs(b), 0, .5)
    if n == "monte":
        o = scala(T, [(0, "#3F63B0"), (.37, "#7C6CC0"), (.44, "#E98BA0"), (.60, "#FFF1D8")], .01)
    else:
        v = scala(T, [(0, "#2C1A57"), (.25, "#7A2B73"), (.33, "#D9413B"), (.43, "#F08A3C"), (.56, "#FBD27A")], .012)
        o = scala(T, [(0, "#2C1A57"), (.30, "#3F63B0"), (.44, "#6FB3C4"), (.58, "#FFEFD2")], .012); o = mix(o, v, m["verde"]); o = mix(o, scala(T, [(0, "#8A1240"), (.24, "#E61B10")], .012), m["rosso"]); o = mix(o, X("#FFD23F"), m["giallo"])
        o = mix(o, X("#1C0F3A"), passa(cv2.dilate(m["n"], disco(3)), .4, .6))
    return bordo(o, al, 5, "#1C0F3A")


def s05(rgb, al, m, n):                                       # Shonen: bianco e nero da rivista, tratteggio lungo la corsa
    L = m["L"]; h, w = L.shape; d = tratti(h, w, 9, -38); T = sfuma(L, .8)
    if n == "monte":
        o = scala(T, [(0, "#0A2C43"), (.40, "#1D5171"), (.60, "#FDF3DF")], .012); y = np.arange(h)[:, None] / h * np.ones((1, w)); o = mix(o, X("#090707"), riga(d, .62 * passa(-T, -.42, -.34)) * (1 - passa(y, .75, 1))); return bordo(o, al, 7, "#090707")
    o = scala(T, [(0, "#090707"), (.33, "#FDF3DF")], .012); o = mix(o, X("#090707"), riga(d, np.maximum(.75 * passa(-T, -.56, -.36) * passa(T, .30, .34), (1 - capi(w, n)) * 1.4 * passa(-T, -.50, -.44))))
    o = mix(o, mix(scala(T, [(0, "#5C0A05"), (.24, "#E61B10")], .012), X("#090707"), riga(d, .5 * passa(-T, -.36, -.27))), m["rosso"]); o = mix(o, X("#F4C53A"), m["giallo"]); o = mix(o, X("#090707"), passa(cv2.dilate(m["n"], disco(5)), .35, .6)); return bordo(o, al, 6, "#090707")


def s06(rgb, al, m, n):                                       # Mecha: ferro fuso, luce radente, ruggine
    L = m["L"]; h, w = L.shape; La = sfuma(L, 1.3); r = nuvola(h, w, 70, 6)
    g = [(0, "#14181B"), (.24, "#39434A"), (.38, "#6A767C"), (.52, "#9AA5A9"), (.66, "#D3DADB")] if n != "monte" else [(0, "#3D4C57"), (.40, "#667680"), (.60, "#E4E9E8")]
    o = scala(La, g, .035); ri = cv2.filter2D(La, -1, np.float32([[-2, -1, 0], [-1, 0, 1], [0, 1, 2]])); o = np.clip(o - np.clip(ri, -.5, .5)[..., None] * .55, 0, 1)
    st = grana(h, w, 7, .6); st = cv2.blur(st, (31, 1)); st = (st - st.mean()) / st.std(); o = np.clip(o + st[..., None] * .016, 0, 1)
    o = mix(o, scala(La, [(0, "#3A120C"), (.22, "#9E2A1C"), (.42, "#C6402C")], .04), m["rosso"]); o = mix(o, X("#F2B632"), m["giallo"]); o = mix(o, X("#8A4A2A"), .34 * passa(r, .60, .78) * (La < .62) * (n != "monte"))
    if n != "monte": o = mix(o, X("#0D0F11"), passa(cv2.dilate(m["n"], disco(3)), .4, .62))
    return bordo(o, al, 4, "#0D0F11")


def s07(rgb, al, m, n):                                       # Noir: nero grattato, solo la luce si disegna
    L = m["L"]; h, w = L.shape; T = sfuma(L, .9); d1, d2 = tratti(h, w, 8, -52), tratti(h, w, 8, 34); s = nuvola(h, w, 30, 3)
    if n == "monte":
        y = np.arange(h)[:, None] / h * np.ones((1, w)); lu = np.maximum(passa(T, .58, .63), riga(d1, .55 * passa(T, .38, .45))) * (1 - passa(y + (s - .5) * .3, .50, .95))
    else:
        lu = np.maximum(passa(T, .57, .61), riga(d1, .80 * passa(T, .36, .56) * capi(w, n))); lu = np.maximum(lu, riga(d2, .34 * passa(T, .27, .36) * capi(w, n)) * passa(s, .4, .6)); lu = lu * (1 - passa(cv2.dilate(m["n"], disco(3)), .35, .6)); lu = np.maximum(lu, m["giallo"])
    o = mix(pieno(h, w, "#090707"), X("#F6EBD6"), lu); a2 = orlo(al.astype(np.float32), 2); e = np.clip(a2 - al, 0, 1); a = np.maximum(al, orlo(al.astype(np.float32), 6)); o = o * al[..., None] + X("#090707") * (1 - al[..., None]); return mix(o, X("#F6EBD6"), e * .9), a


def s09(rgb, al, m, n):                                       # Risograph: due matrici, rosa e blu, fuori registro e con la grana
    L = m["L"]; h, w = L.shape; g = np.random.default_rng(5).random((h, w)).astype(np.float32); g = sfuma(g, .75); g = (g - g.mean()) / g.std(); d = punti(h, w, 7, 20)
    y = np.arange(h)[:, None] / h * np.ones((1, w)); buio = .95 * passa(-L, -.62, -.18) if n != "monte" else .80 * passa(-L, -.60, -.40) * (1 - .55 * passa(y, .45, 1)) + .10
    blu = np.clip(buio * (1 - .85 * m["rosso"]), 0, 1); blu = np.clip(blu + g * .10, 0, 1) * (1 - .28 * mezzo(d, .4 * (1 - blu))); blu = np.maximum(blu, passa(cv2.dilate(m["n"], disco(3)), .4, .6) * (n != "monte") * .96)
    ros = np.maximum(m["rosso"], .36 * m["verde"] * passa(L, .30, .5)) + .16 * passa(y, .5, 1) * (n == "monte"); ros = np.clip(ros + g * .09 * (ros > .03), 0, 1)
    sp = lambda q, dx, dy: cv2.warpAffine(q.astype(np.float32), np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)); a = np.maximum(al, orlo(al.astype(np.float32), 3)); blu = np.maximum(blu, np.clip(a - cv2.erode(al, disco(3)), 0, 1)); ros = sp(ros, 7, 4)
    acqua = .30 * m["azz"] * passa(L, .4, .6); o = pieno(h, w, "#F8F2EA")
    for q, c in ((ros, "#FF4B5C"), (acqua, "#4FD0C0"), (blu, "#22407F")): o = o * (1 - q[..., None] * (1 - X(c)))
    return o, a


# ---- i fondi: cielo col sole, e pannello sotto ----------------------------------------------------------------------------
def cerchio(seme=1, mosso=0, s=40):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(x - SOLE[0], y - SOLE[1]); return SOLE[2] - d + ((nuvola(H, W, s, seme) - .5) * 2 * mosso if mosso else 0)


def pennellata(x0, y0, x1, y1, largo, seme, secco=.5):
    """Un colpo di pennello asciutto: pieno all'inizio, rigato alla fine."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); L = np.hypot(x1 - x0, y1 - y0); c, s = (x1 - x0) / L, (y1 - y0) / L; u = ((x - x0) * c + (y - y0) * s) / L; v = (-(x - x0) * s + (y - y0) * c) / largo
    rg = np.random.default_rng(seme); n = 220; f = cv2.GaussianBlur(rg.random((1, n)).astype(np.float32), (0, 0), 1.1)[0]; f = (f - f.min()) / (f.max() - f.min()); k = np.clip(((v + .5) * n), 0, n - 1).astype(int)
    lun = cv2.GaussianBlur(rg.random((1, n)).astype(np.float32), (0, 0), 2)[0]; lun = (lun - lun.min()) / (lun.max() - lun.min()); a = passa(f[k] - secco * passa(u, .1, 1) * 1.15 + .25, .0, .12) * (u < .72 + .3 * lun[k]) * (u > -.02 - .05 * lun[k]) * (np.abs(v) < .5)
    return sfuma(a.astype(np.float32), .9)


def spruzzi(seme, cx, cy, r, n, k=9, colature=0):
    """Macchia di vernice: un corpo, gocce attorno, colature."""
    a = np.zeros((H, W), np.uint8); g = np.random.default_rng(seme); pt = [(cx + r * (.75 + .5 * g.random()) * np.cos(t), cy + r * (.75 + .5 * g.random()) * np.sin(t)) for t in np.linspace(0, 6.28, 40)[:-1]]
    if r > 4: cv2.fillPoly(a, [np.int32(pt)], 255, cv2.LINE_AA)
    for _ in range(n):
        t, q = g.random() * 6.283, r * (.9 + 2.4 * g.random() ** 2); cv2.circle(a, (int(cx + q * np.cos(t)), int(cy + q * np.sin(t))), int(max(1, k * g.random() ** 3)), 255, -1, cv2.LINE_AA)
    for i in range(colature):
        x = int(cx + (i / max(1, colature - 1) - .5) * 1.5 * r); l = int(r * (.9 + 2.3 * g.random())); s = int(3 + 6 * g.random()); cv2.line(a, (x, int(cy)), (x, int(cy + l)), 255, s, cv2.LINE_AA); cv2.circle(a, (x, int(cy + l)), int(s * .85), 255, -1, cv2.LINE_AA)
    return sfuma(a / 255, 1.0)


def spray(cx, cy, r, seme, forza=1.0):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(x - cx, y - cy) / r; g = sfuma(np.random.default_rng(seme).random((H, W)), .8); g = (g - g.mean()) / g.std(); return passa(forza * np.exp(-1.9 * d ** 2) + g * .13, .30, .42)


def fondi(st):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); C = P = None; sale = y                                  # D-068: tutto in piano, le lastre sono orizzontali
    if st == "02":
        n = nuvola(H, W, 420, 3); C = pieno(H, W, "#F7F0E2") * (1 - .05 * nuvola(H, W, 7, 8)[..., None]); C = mix(C, X("#8C887F"), .34 * passa(n, .52, .80) * passa(-y, -1500, -500))
        q = cerchio(5, 9, 60); an = np.deg2rad(-24); v = (-(x - SOLE[0]) * np.sin(an) + (y - SOLE[1]) * np.cos(an)) / SOLE[2]; u = ((x - SOLE[0]) * np.cos(an) + (y - SOLE[1]) * np.sin(an)) / SOLE[2]
        f = cv2.GaussianBlur(np.random.default_rng(2).random((1, 400)).astype(np.float32), (0, 0), 1.6)[0]; f = (f - f.min()) / (f.max() - f.min()); se = f[np.clip((v + 1.3) * 153, 0, 399).astype(int)]
        q = q + 16 * (se - .5) * np.abs(u); a = passa(q, -2, 3) * (.86 + .22 * nuvola(H, W, 150, 14)) * (1 - .92 * passa(se - .62 + .34 * passa(u, .1, 1), .22, .30) * passa(u, -.2, .5)); C = mix(C, X("#D6281A"), np.clip(a, 0, 1) * .97)
        for v in ((-60, 520, 800, 190, 240, 3, .75), (-40, 700, 560, 560, 130, 7, .8)): C = mix(C, X("#16151A"), pennellata(*v) * .93)
        C = mix(C, X("#16151A"), spruzzi(4, 900, 330, 5, 60, 9) * .9); P = np.dstack([pieno(H, W, "#F7F0E2"), np.ones((H, W))]).astype(np.float32); c = mix(P[..., :3], X("#8C887F"), .30 * passa(n, .5, .8)); c = mix(c, X("#16151A"), pennellata(1230, 2290, 560, 2300, 150, 21, .8) * .28); c = mix(c, X("#16151A"), spruzzi(9, 1000, 2100, 5, 40, 8) * .8); P[..., :3] = c
    if st == "03":
        n = nuvola(H, W, 300, 2); g = grana(H, W, 3, .8); C = pieno(H, W, "#EFE7D7") * (1 - .10 * passa(n, .45, .9)[..., None] - .10 * (g < .16)[..., None]); C = mix(C, X("#5D6A74"), .55 * spray(1130, 420, 380, 4, .75)); C = mix(C, X("#E2231A"), spray(270, 640, 470, 5, .95)); C = mix(C, X("#171C22"), .85 * spray(0, 900, 210, 6, .85))
        q = cerchio(); g2 = (np.random.default_rng(9).random((H, W)) < np.clip(.35 * np.exp(q / 60), 0, 1)) * (q < 0); C = mix(C, X("#E2231A"), np.maximum(passa(q, -2, 2), sfuma(g2, .8) * 1.3).clip(0, 1)); C = mix(C, X("#E2231A"), spruzzi(12, 760, 860, 26, 26, 9, 4))
        p = C * 0 + X("#EFE7D7") * (1 - .10 * passa(n, .45, .9)[..., None] - .10 * (g < .16)[..., None]); p = mix(p, X("#E2231A"), spray(20, 2210, 330, 15, .95)); p = mix(p, X("#1D5171"), .9 * spray(1190, 2270, 330, 16, .85)); p = mix(p, X("#E2231A"), spruzzi(17, 1085, 1960, 40, 60, 12, 4)); P = np.dstack([p, np.ones((H, W))])
    if st == "04":
        pal = ["#E8543F", "#F7B45A", "#FFF0D2", "#5E8CC4", "#8E6BB8", "#F7B45A", "#FFF0D2", "#E98BA0"]; f = onde(H, W, passo=64) % len(pal); k = np.floor(f).astype(int); C = np.stack([X(c) for c in pal])[k]; e = np.minimum(f - k, 1 - f + k); C = mix(C, X("#1C0F3A"), passa(-e, -.075, -.045)); u = y + 26 * np.sin(x / 130 + .6) + 10 * np.sin(x / 47); C = mix(C, X("#1C0F3A"), passa(-u, -214, -212)); C = mix(C, X("#FFF0D2"), passa(-u, -204, -202))
        q = cerchio(); C = mix(C, X("#1C0F3A"), passa(q, -16, -14)); C = mix(C, X("#FFF0D2"), passa(q, -9, -7)); C = mix(C, X("#E61B10"), passa(q, 0, 2))
        p = pieno(H, W, "#FFF3DC"); ff = onde(H, W, x0=100, y0=0, passo=46); lim_ = passa(-(y - 2060 - 26 * np.sin(x / 70)), 0, 1) * 0; zona = np.maximum(passa(-(np.hypot((x + 30) / 1.0, y - 2130) - 210 - 34 * np.sin(np.arctan2(y - 2130, x + 30) * 7)), 0, 2), passa(-(np.hypot(x - 1240, y - 2440) - 330 - 40 * np.sin(np.arctan2(y - 2440, x - 1240) * 9)), 0, 2)); f = ff % len(pal); k = np.floor(f).astype(int); b = np.stack([X(c) for c in pal])[k]; e = np.minimum(f - k, 1 - f + k); b = mix(b, X("#1C0F3A"), passa(-e, -.09, -.055)); p = mix(p, X("#1C0F3A"), cv2.dilate(zona, disco(13))); p = mix(p, b, zona); P = np.dstack([p, np.ones((H, W))])
    if st == "06":
        def lastra(col, passo_y, seme):
            s = cv2.blur(np.random.default_rng(seme).random((H, W + 0)).astype(np.float32), (61, 1)); s = (s - s.mean()) / s.std(); n = nuvola(H, W, 380, seme); o = pieno(H, W, col) * (1 + .030 * s + .22 * (n - .5))[..., None]; o = mix(o, X("#7A4326"), .30 * passa(nuvola(H, W, 160, seme + 5), .66, .86)); return o
        def giunti(o, righe, colonne, r0=0):
            for i, yy in enumerate(righe):
                q = sale - yy; o = mix(o, X("#23292D"), passa(-np.abs(q), -4.5, -3)); o = mix(o, X("#EDF1F1"), .7 * passa(-np.abs(q - 6), -2.5, -1.5))
                for xx in range(40, W, 96): o = bullone(o, xx, int(yy + 34))
            for a, b, xx in colonne:
                q = (x - xx); k = ((sale > a) & (sale < b)).astype(np.float32); o = mix(o, X("#23292D"), k * passa(-np.abs(q), -4.5, -3)); o = mix(o, X("#EDF1F1"), .6 * k * passa(-np.abs(q - 6), -2.5, -1.5))
            return o
        def bullone(o, cx, cy, r=10):
            if not (r + 4 < cx < W - r - 4 and r + 4 < cy < H - r - 4): return o
            z = np.s_[cy - r - 4:cy + r + 5, cx - r - 4:cx + r + 5]; yy, xx = np.mgrid[-r - 4:r + 5, -r - 4:r + 5]; d = np.hypot(xx, yy); t = o[z]; t = mix(t, X("#23292D"), passa(-d, -r - 3, -r - 1)); t = mix(t, X("#8E999D") * (1.12 - .022 * (xx + yy))[..., None], passa(-d, -r + .5, -r + 2)); o[z] = np.clip(t, 0, 1); return o
        C = giunti(lastra("#B4BEC1", 0, 11), (300, 830, 1330), ((300, 830, 470), (-200, 300, 900), (830, 1330, 160))); q = cerchio(); s = cv2.blur(np.random.default_rng(4).random((H, W)).astype(np.float32), (90, 2)); s = (s - s.mean()) / s.std()
        C = mix(C, X("#23292D"), passa(q, -14, -12)); C = mix(C, X("#C8301F"), passa(q, 0, 2) * (1 - .8 * passa(s, 1.5, 2.0))); P = giunti(lastra("#C3CBCD", 0, 12), (1905, 2270), ()); k = passa(np.sin((x + y) / 21), -.08, .08); fa = passa(-np.abs(sale - 1842), -20, -18); P = mix(mix(P, X("#23292D"), passa(-np.abs(sale - 1842), -27, -25)), X("#F2B632") * k[..., None] + X("#16191B") * (1 - k[..., None]), fa); P = np.dstack([P, np.ones((H, W))])
    if st == "09":
        g = np.random.default_rng(6).random((H, W)).astype(np.float32); g = sfuma(g, .75); g = (g - g.mean()) / g.std(); d = punti(H, W, 8, 20); q = cerchio(); a = passa(q, -2, 2) * np.clip(.90 + g * .09, 0, 1); b = .5 * passa(-y, -1300, -100); b = mezzo(d, .30 * b) * .75
        C = pieno(H, W, "#F8F2EA"); teal = mezzo(punti(H, W, 9, 65), .28 * passa(np.hypot(x - 1180, y - 100), 900, 200) + 0 * x) * .8
        for k, c in ((np.clip(cv2.warpAffine(a, np.float32([[1, 0, 7], [0, 1, 4]]), (W, H)), 0, 1), "#FF4B5C"), (teal, "#4FD0C0"), (b * (1 - passa(q, -8, -4)), "#FF4B5C")): C = C * (1 - k[..., None] * (1 - X(c)))
        p = pieno(H, W, "#F8F2EA"); r = mezzo(punti(H, W, 10, 20), .55 * passa(np.hypot(x + 30, y - 2230), 420, 60)); t = mezzo(punti(H, W, 10, 65), .5 * passa(np.hypot(x - 1200, y - 2330), 460, 60))
        for k, c in ((r * np.clip(.9 + g * .1, 0, 1), "#FF4B5C"), (t, "#4FD0C0")): p = p * (1 - k[..., None] * (1 - X(c)))
        P = np.dstack([p, np.ones((H, W))])
    D = OUT + st + "/"
    if C is not None: cv2.imwrite(D + "cielo.jpg", (np.clip(C[..., ::-1], 0, 1) * 255).astype(np.uint8), [1, 95])
    if P is not None: cv2.imwrite(D + "pannello.jpg", (np.clip(P[..., 2::-1], 0, 1) * 255).astype(np.uint8), [1, 95])


FA = {"01": s01, "02": s02, "03": s03, "04": s04, "05": s05, "06": s06, "07": s07, "09": s09}
if __name__ == "__main__":
    solo = [a[5:].split(",") for a in sys.argv[1:] if a.startswith("solo=")]; quali = solo[0] if solo else USATI + ("fondi",)
    for st in [a for a in sys.argv[1:] if "=" not in a] or FA:
        os.makedirs(OUT + st, exist_ok=True)
        for n in quali:
            if n == "fondi": fondi(st); continue
            rgb, al = carica(n); o, a = FA[st](rgb, al, mappe(rgb), n); cv2.imwrite(OUT + st + "/" + n + ".png", (np.dstack([np.clip(o[..., ::-1], 0, 1), taglia(n, np.clip(a, 0, 1))]) * 255 + .5).astype(np.uint8))
        print(st, "fatto", flush=True)
