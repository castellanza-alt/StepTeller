"""Uno schermo dai piani interi, senza app: python prova.py <festa> <uscita> <luce> <alto del monumento, 0 = senza> <percentuali...>. Serve a guardare in fretta; le prove vere sono nell'app."""
import json, sys
from PIL import Image
T = "/Volumes/SSD/Temp/NEAT/t089/"; ST = "/Volumes/SSD/Developer/neat-design/ios/App/Strada/"; sys.path.insert(0, T + "lavoro")
from intero import piano
VT, XT, BASE = .12, dict(parigi=309.0, venezia=309.0, muraglia=285.0), 404.0


MONUMENTI = dict(parigi="torre", venezia="campanile", muraglia="vetta")


def schermo(luce, c, H, festa="parigi"):
    cart = T + festa + "/"
    o = Image.new("RGBA", (1113, 2016)); q = lambda im, v, extra=0: o.alpha_composite(im, (0, 0), (min(round((6.34 + c * v + 100 * v) * 3), im.width - 1113), 0, min(round((6.34 + c * v + 100 * v) * 3), im.width - 1113) + 1113, 2016))
    q(piano("cielo", luce), .1)
    if H: t = Image.open(cart + "%s-%s.png" % (MONUMENTI[festa], luce)); k = H / 292; t = t.resize((round(t.width * k), round(t.height * k)), Image.LANCZOS); x = round((XT[festa] - 6.34 - VT * c) * 3 - t.width / 2); y = round(BASE * 3 - 296 * k * 3); z = Image.new("RGBA", o.size); z.paste(t, (x, y)); o.alpha_composite(z)
    for n, v in (("monte", .2), ("citta", .45), ("case", .8)):
        im = Image.open(cart + "%s-%s.png" % (n, luce)); q(im, v)
    q(piano("strada", luce), 1.0); return o.convert("RGB")


if __name__ == "__main__":
    festa, u, luce, H, p = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5:]; r = [schermo(luce, 2107 * float(a) / 100, H, festa).crop((0, 300, 1113, 1960)).resize((556, 830), Image.LANCZOS) for a in p]; o = Image.new("RGB", (566 * len(r), 830)); [o.paste(i, (566 * j, 0)) for j, i in enumerate(r)]; o.save(u); print(o.size)
