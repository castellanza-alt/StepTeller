"""I tre bottoni alla prova: spento, scritta piu' lunga del 40%, notte."""
import sys
sys.dont_write_bytecode = True
from bottoni import svg
from pagina import scatta
P = "/Volumes/SSD/Temp/NEAT/t040/piatti/"
h = '<body style="background:#FFF8EA;width:1200px;height:660px;font-family:NeatSF">'
for r, (sf, st, t) in enumerate((("g2", "spento", "Avanti"), ("g2", "riposo", "Kennenlernen, los geht's"), ("n4", "riposo", "Va bene"))):
    for i in (1, 2, 3):
        h += ('<div style="position:absolute;left:%dpx;top:%dpx;width:393px;height:210px;overflow:hidden"><img src="file://%s%s.png" style="position:absolute;width:393px;top:-600px">%s</div>'
              % (4 + (i - 1) * 400, 6 + r * 216, P, sf, svg(i, t, st, erba_y={1: 154, 2: 168, 3: 172}[i] + 10)))
scatta(h, "/Volumes/SSD/Temp/NEAT/t040/D1-a-tenuta.png", 1200, 660, 1.5)
