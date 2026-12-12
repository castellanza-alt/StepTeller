from base import *
from pittura import *
from regioni import pezzi, PEZZI
a = carica()
ink, et, dist, spess = pezzi(a)
RB0 = [(477, 1292), (470, 1316), (463, 1337), (446, 1352), (429, 1372), (416, 1395), (407, 1420), (401, 1450), (397, 1480),
       (395, 1520), (396, 1560), (395, 1600), (392, 1640), (389, 1675), (381, 1705), (377, 1740), (376, 1772)]
RB, sRB = aggancia(RB0, ink)
print("RB spessori", np.round(sRB[::40], 1))
C0 = [(640, 1362), (610, 1361), (590, 1366), (572, 1381), (559, 1402), (550, 1425), (546, 1442)]
C, sC = aggancia(C0, ink)
print("C spessori", np.round(sC[::15], 1), "fine", C[-1])
V0 = [(455, 1636), (456, 1650), (457, 1666)]
Vv, sV = aggancia(V0, ink)
print("V", Vv[0], Vv[-1], np.round(sV[::10], 1))
vis = a.copy()
segni = [([tuple(p) for p in RB], (255, 0, 0)), ([tuple(p) for p in C], (0, 200, 0)), ([tuple(p) for p in Vv], (0, 200, 0))]
ingrandisci(vis, (360, 1270, 620, 1500), k=4, nome="q-rb1.png", segni=segni)
ingrandisci(vis, (340, 1480, 620, 1800), k=3, nome="q-rb2.png", segni=segni)
