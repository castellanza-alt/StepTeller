import sys
sys.dont_write_bytecode = True
from bottoni import svg
from pagina import scatta
P = "/Volumes/SSD/Temp/NEAT/t040/piatti/"
NOMI = {1: "Il cartello", 2: "Il guscio", 3: "La bandiera"}
VITA = {1: "si pianta nell'erba · al tocco batte in giù e rimbalza", 2: "sbuca dal prato · al tocco si accuccia e torna su",
        3: "si srotola dall'asta · al tocco dà un colpo di vento"}
K, Y0, HC = 1.485, 438, 366                       # ingrandimento, prima riga della schermata, altezza ritagliata


def cella(n, stato, x, y):
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:584px;height:%dpx;overflow:hidden;border-radius:30px;border:4px solid #141414">'
            '<div style="position:absolute;left:0;top:0;width:393px;height:852px;transform-origin:0 0;transform:scale(%g) translateY(%dpx)">'
            '<img src="file://%sg2.png" style="width:393px;height:852px;position:absolute">%s</div></div>'
            % (x, y, HC * K, K, -Y0, P, svg(n, "Conosciamoci", stato, erba_y={1: 754, 2: 768, 3: 772}[n])))


h = '<body style="background:#FFF8EA;width:1206px;height:2094px;font-family:NeatSF;color:#141414">'
for i, n in enumerate((1, 2, 3)):
    y = 24 + i * 690
    h += '<div style="position:absolute;left:12px;top:%dpx;width:92px;height:92px;border-radius:50%%;background:#141414;color:#FFF8EA;font-weight:900;font-size:66px;line-height:88px;text-align:center">%d</div>' % (y, n)
    h += '<div style="position:absolute;left:124px;top:%dpx;font-weight:800;font-size:44px">%s</div><div style="position:absolute;left:124px;top:%dpx;font-weight:500;font-size:27px;color:#5f574c">%s</div>' % (y - 2, NOMI[n], y + 54, VITA[n])
    h += cella(n, "riposo", 12, y + 108) + cella(n, "premuto", 610, y + 108)
    for x, t in ((36, "a riposo"), (634, "premuto")):
        h += '<div style="position:absolute;left:%dpx;top:%dpx;background:#FFF8EA;border:3px solid #141414;border-radius:20px;padding:4px 18px;font-weight:700;font-size:25px">%s</div>' % (x, y + 128, t)
scatta(h, "/Volumes/SSD/Temp/NEAT/t040/D1-a-tre-bottoni.png", 1206, 2094)
