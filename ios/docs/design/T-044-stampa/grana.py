"""T-044: la grana della carta, una volta sola: puntini d'inchiostro mancante e fibre. Scrive t044/pezzi/grana.png (1179 x 2556, trasparente)."""
import cv2, numpy as np
g = np.random.default_rng(7); H, W = 2556, 1179
n = cv2.GaussianBlur(g.standard_normal((H, W)).astype(np.float32), (0, 0), 1.0); n /= n.std(); m = cv2.GaussianBlur(g.standard_normal((H, W)).astype(np.float32), (0, 0), 14); m /= m.std()
chiaro = np.clip((n - 2.35 + .25 * m) / .5, 0, 1) * .34; scuro = np.clip((-n - 1.7 + .2 * m) / .8, 0, 1) * .17 + np.clip(m, 0, 2) * .012
a = np.clip(chiaro + scuro, 0, 1); c = (np.array([.79, .91, .98]) * chiaro[..., None] + np.array([.10, .16, .22]) * scuro[..., None]) / np.maximum(a, 1e-4)[..., None]
cv2.imwrite("/Volumes/SSD/Temp/NEAT/t044/pezzi/grana.png", (np.dstack([np.clip(c, 0, 1), a]) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9])
