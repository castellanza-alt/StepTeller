"""Taglia i due piani di una festa nei pezzi che l'app legge (T-077), con le regole di `ios/scripts/strada.py` (qualita' 72 e non 80: a occhio e' uguale e i due piani pesano come quelli di oggi). Non cancella niente.
python taglia_festa.py <piani interi> <uscita> : scrive <piano>_<luce>_<n>.webp e `piani.json` (le due voci di `planes` da mettere al posto di quelle di oggi)."""
import json, os, sys
sys.dont_write_bytecode = True
from PIL import Image
QUALITA = dict(quality=72, alpha_quality=90, method=6); LATO, P, LUCI = 256, 3, ("giorno", "sera", "notte")
PIANI = [("monte", .20, 1500), ("citta", .45, 1809)]


def taglia(da, a):
    os.makedirs(a, exist_ok=True); voci, peso = [], {}
    for nome, v, fine in PIANI:
        interi = [Image.open(os.path.join(da, "%s-%s.png" % (nome, l))).convert("RGBA") for l in LUCI]; largo = interi[0].width; tagli = []
        for n, x in enumerate(range(0, largo, LATO * P)):
            pezzi = [i.crop((x, 0, min(x + LATO * P, largo), fine)) for i in interi]; r = [p.getchannel("A").point(lambda q: 255 if q > 2 else 0).getbbox() for p in pezzi]; y0 = min(b[1] for b in r) // P * P; y1 = min(fine, -(-max(b[3] for b in r) // P) * P); assert not (y1 - y0) % P; tagli.append(dict(y=y0 // P, h=(y1 - y0) // P))
            for l, p in zip(LUCI, pezzi):
                p = p.crop((0, y0, p.width, y1)); f = os.path.join(a, "%s_%s_%d.webp" % (nome, l, n)); (p.convert("RGB") if p.getchannel("A").getextrema()[0] == 255 else p).save(f, **QUALITA); peso[nome] = peso.get(nome, 0) + os.path.getsize(f)
        voci.append(dict(name=nome, speed=v, width=round(largo / P, 3), tiles=tagli))
    json.dump(voci, open(os.path.join(a, "piani.json"), "w"), indent=1); print({k: "%.0f KB" % (v / 1024) for k, v in peso.items()}, "in tutto %.2f MB" % (sum(peso.values()) / 1e6)); return voci


if __name__ == "__main__":
    taglia(sys.argv[1], sys.argv[2])
