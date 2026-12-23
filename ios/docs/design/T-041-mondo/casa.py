"""La casa intera prima del ponte: dal paesaggio approvato (canva-1-4x), allineata e cucita alla scena 4c, con l'albero a sinistra.
Scrive m3/4c-ponte-intero.png: la scena 4c con SIN pixel in piu' a sinistra, 0,6 volte l'originale."""
import sys
sys.dont_write_bytecode = True
import cv2, numpy as np
M = "/Volumes/SSD/Temp/NEAT/t041/m3/"; K, SIN = .6, 1500
c = cv2.imread(M + "../gen/canva-1-4x.jpg")[1500:3300, :2900]
p = cv2.imread(M + "4c-ponte.png", -1); p = cv2.resize(p.astype(np.float32), None, fx=K, fy=K, interpolation=cv2.INTER_AREA)
h, w = p.shape[:2]; a = p[..., 3:] / 255; pv = (p[..., :3] * a + 128 * (1 - a)).astype(np.uint8)
s = cv2.SIFT_create(6000); g = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
mz = np.zeros((h, w), np.uint8); mz[int(.38 * h):, :int(.33 * w)] = 1
k1, d1 = s.detectAndCompute(g(c), None); k2, d2 = s.detectAndCompute(g(pv), mz)
m = [x for x, y in cv2.BFMatcher().knnMatch(d1, d2, k=2) if x.distance < .78 * y.distance]
A = np.float32([k1[x.queryIdx].pt for x in m]); B = np.float32([k2[x.trainIdx].pt for x in m]) + (SIN, 0)
T, ok = cv2.estimateAffine2D(A, B, ransacReprojThreshold=12, maxIters=20000); print(len(m), "punti,", int(ok.sum()), "buoni\n", T)
print("errore mediano", np.median(np.linalg.norm((A @ T[:, :2].T + T[:, 2] - B)[ok[:, 0] > 0], axis=1)))
np.save(M + "casa-T.npy", T)
z = cv2.warpAffine(c, T, (w + SIN, h), flags=cv2.INTER_AREA); cv2.imwrite(M + "casa-w.png", z)
Q = lambda x, y: (x / .55, y / .55 + 1000)              # i punti qui sotto sono letti su v1.png
# la linea di terra a sinistra sale di 30: si stira la parte bassa finche' torna dritta
H2, W2 = z.shape[:2]; Y, X = np.mgrid[0:H2, 0:W2].astype(np.float32)
terra, su = Q(0, 975)[1], Q(0, 520)[1]; salita = np.clip((Q(850, 0)[0] - X) / Q(850, 0)[0], 0, 1) * 34 / .55
z = cv2.remap(z, X, np.where(Y > su, su + (Y - su) * (terra - salita - su) / (terra - su), Y).astype(np.float32), cv2.INTER_CUBIC)
fuori = np.array([Q(*q) for q in [(-20, 530), (30, 470), (70, 440), (125, 440), (135, 370), (160, 300), (250, 245), (320, 190), (390, 168), (450, 180), (500, 200), (540, 245), (585, 280), (600, 292), (612, 262), (820, 122), (1000, 122), (1000, 1000), (-20, 1000)]], np.int32)
dentro = np.array([Q(*q) for q in [(20, 580), (60, 510), (110, 490), (190, 510), (190, 370), (260, 310), (340, 245), (400, 215), (460, 235), (500, 290), (530, 330), (590, 370), (650, 340), (640, 300), (820, 165), (1000, 165), (1000, 960), (20, 960)]], np.int32)
g = np.full(z.shape[:2], cv2.GC_BGD, np.uint8); cv2.fillPoly(g, [fuori], cv2.GC_PR_FGD); cv2.fillPoly(g, [dentro], cv2.GC_FGD)
macchia = (np.hypot(X - Q(172, 0)[0], Y - Q(0, 390)[1]) < 62) & (z[..., 2].astype(int) > z[..., 1].astype(int) - 12) & (z.max(2) > 90); g[cv2.dilate(macchia.astype(np.uint8), np.ones((7, 7))) > 0] = cv2.GC_BGD      # un resto di viadotto
y0, x1 = int(Q(0, 90)[1]), int(Q(900, 0)[0]); r = slice(y0, None, 2), slice(0, x1, 2)
q, gg = z[r].copy(), g[r].copy(); cv2.grabCut(q, gg, None, np.zeros((1, 65)), np.zeros((1, 65)), 7, cv2.GC_INIT_WITH_MASK)
m = np.isin(gg, (1, 3)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(1 - m); m[st[lab, 4] < 1500] = 1
al = np.zeros(z.shape[:2], np.float32); al[y0:, :x1] = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (x1, H2 - y0), interpolation=cv2.INTER_LINEAR), (0, 0), 1.6)
al = np.clip((al - .35) / .5, 0, 1); al[int(terra):] = 0
o = np.zeros((H2, W2, 4), np.float32); o[:, SIN:] = np.dstack([p[..., :3] * a, p[..., 3:]]) / 255
k = np.clip((X - np.where(Y < Q(0, 240)[1], Q(866, 0)[0], Q(838, 0)[0])) / 22, 0, 1)[..., None]     # la cucitura, sulla facciata
o = np.dstack([z / 255. * al[..., None], al]) * (1 - k) + o * k
al = np.clip(o[..., 3:], 1e-3, 1); o[..., :3] = np.clip(o[..., :3] / al, 0, 1)
cv2.imwrite(M + "4c-ponte-intero.png", (o * 255 + .5).astype(np.uint8)); print(o.shape)
v = o[1000:2820, :3200]; v = v[..., :3] * v[..., 3:] + (1 - v[..., 3:]) * np.array([.95, .8, .6]); cv2.imwrite(M + "v2.png", (cv2.resize(v, None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA) * 255).astype(np.uint8))
