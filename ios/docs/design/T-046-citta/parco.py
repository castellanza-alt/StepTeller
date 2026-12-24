"""Il parco in fondo alla strada (T-046): python parco.py. Disegnati qui: panchina di legno e ferro, ringhiera bassa, muretto della stessa pietra del ponte.
Scrive pezzi/panchina.png, ringhiera.png, muretto.png e i loro json (appoggi della neve). 10 pixel per punto. Albero, siepi e lampione sono quelli della strada."""
import json, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI]
import cv2, numpy as np
from ponte import campo, filo, corsi, fascia, INK, PIETRA
T = "/Volumes/SSD/Temp/NEAT/t046/pezzi/"; K = 10
FERRO, FERRO_L = np.array([.20, .235, .27]), np.array([.36, .41, .46]); LEGNO, LEGNO_L = np.array([.62, .37, .20]), np.array([.78, .50, .29])
R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def esce(n, o, neve):
    cv2.imwrite(T + n + ".png", (np.clip(np.dstack([o[..., 2::-1], o[..., 3]]), 0, 1) * 255 + .5).astype(np.uint8)); json.dump(dict(luci=[], neve=neve, w=o.shape[1], h=o.shape[0]), open(T + n + ".json", "w")); print(n, o.shape[1], "x", o.shape[0])


def asse(o, x0, y0, x1, y1):
    campo(o, R(x0, y0, x1, y1), LEGNO); campo(o, R(x0, y0, x1, y0 + (y1 - y0) * .42), LEGNO_L); campo(o, R(x0, y1 - (y1 - y0) * .22, x1, y1), LEGNO * .74)
    g = np.random.default_rng(int(y0)); x = x0 + g.uniform(30, 120)
    while x < x1 - 120:                                  # venature
        l = g.uniform(30, 96); y = y0 + (y1 - y0) * g.uniform(.48, .68); filo(o, [(x, y), (x + l, y)], 2, LEGNO * .62); x += l + g.uniform(60, 210)
    filo(o, R(x0, y0, x1, y1), 9, INK, True)


def panchina():
    """Vista di fronte: 84 x 46 punti; sedile a 22 da terra."""
    o = np.zeros((480, 860, 4), np.float32)
    def curva(p, w):
        filo(o, p, w + 14, INK); filo(o, p, w, FERRO); filo(o, np.asarray(p) + (-w * .22, -w * .1), max(3, w // 4), FERRO_L)
    for s in (1, -1):                                   # gambe e braccioli di ghisa
        X = lambda x: x if s == 1 else 860 - x; f = lambda t: np.stack([X(np.interp(t, [0, .5, 1], [96, 112, 74])), 268 + t * 196], 1); t = np.linspace(0, 1, 14); curva(f(t), 17); curva([(X(104), 40), (X(104), 280)], 15); campo(o, [(X(50), 452), (X(100), 452), (X(104), 472), (X(44), 472)], FERRO, INK, 8)
        a = np.linspace(.15 * np.pi, 1.45 * np.pi, 18); curva(np.stack([X(62 + 0 * a) + s * 24 * np.cos(a), 176 + 24 * np.sin(a)], 1), 9); curva([(X(108), 158), (X(62), 152)], 13)
    curva([(100, 420), (430, 372), (760, 420)], 8)      # tirante sotto il sedile
    for y in (30, 84, 138):
        asse(o, 40, y, 820, y + 42)
    for y, d in ((226, 0), (258, 6)):
        asse(o, 34 - d, y, 826 + d, y + 34)
    esce("panchina", o, [["ringhiera", 44, 816, 30], ["davanzale", 34, 826, 228]])


def ringhiera(passi=6):
    """Un tratto lungo passi x 26 punti, alto 34: si ripete senza giunta."""
    P = 260; M = 30; L = P * passi; z = np.zeros((350, L + 2 * M, 4), np.float32); o = z[:, M:-M]
    for x in np.arange(P / 8, L, P / 4):
        filo(o, [(x, 52), (x, 344)], 17, INK); filo(o, [(x, 52), (x, 344)], 8, FERRO_L * .8); campo(o, [(x - 13, 52), (x, 18), (x + 13, 52)], FERRO, INK, 6)
    for y in (84, 306):
        campo(o, R(-20, y, L + 20, y + 22), FERRO); filo(o, [(-20, y + 6), (L + 20, y + 6)], 5, FERRO_L); filo(o, [(-20, y), (L + 20, y)], 6); filo(o, [(-20, y + 22), (L + 20, y + 22)], 6)
    for x in np.arange(P / 4, L, P / 4):                 # anelli fra una barra e l'altra
        c = np.stack([(x - P / 4 + P / 8) + P / 8 + 20 * np.cos(np.linspace(0, 2 * np.pi, 24)), 136 + 20 * np.sin(np.linspace(0, 2 * np.pi, 24))], 1); filo(o, c, 14, INK); filo(o, c, 6, FERRO_L * .8)
    for x in np.arange(0, L + 1, P * 2):
        x = x + M; campo(z, R(x - 17, 34, x + 17, 350), FERRO, INK, 8); a = np.linspace(0, 2 * np.pi, 24); campo(z, np.stack([x + 21 * np.cos(a), 24 + 21 * np.sin(a)], 1), FERRO, INK, 8)
    esce("ringhiera", z, [["ringhiera", M, L + M, 84]])


def muretto(largo=372, alto=24):
    g = np.random.default_rng(15); o = np.zeros((alto * K, largo * K, 4), np.float32); su = lambda x: np.zeros_like(np.asarray(x, float)); corsi(o, su, [40, 138, 236], 6, largo * K - 6, g, .97, (130, 230)); filo(o, R(6, 40, largo * K - 6, 236), 9, INK, True); fascia(o, su, 6, 48, 6, largo * K - 6, 1.05, 9)
    esce("muretto", o, [["bordo", 6, largo * K - 6, 8]])


if __name__ == "__main__":
    panchina(); ringhiera(); muretto()
    v = []
    for n in ("panchina", "ringhiera", "muretto"):
        a = cv2.imread(T + n + ".png", -1).astype(np.float32); al = a[..., 3:] / 255; c = a[..., :3] * al + np.array([190, 175, 160.]) * (1 - al); z = np.full((490, 1600, 3), 170.); c = c[:490, :1600]; z[:c.shape[0], :c.shape[1]] = c; v.append(z)
    cv2.imwrite(T + "../giro/parco.jpg", cv2.resize(np.vstack(v), None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA).astype(np.uint8))
