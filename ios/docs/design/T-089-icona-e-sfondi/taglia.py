"""Taglia una festa nei pezzi che l'app legge (T-089): python taglia.py <piani interi> <uscita> [luci]
Come `T-077-febbraio/taglia_festa.py`, piu' il piano `case` e la torre in un'immagine sola; `piani.json` porta anche la torre e che cosa si spegne. Non cancella niente.
Con meno di tre luci scrive le mancanti uguali alla prima: solo per le prove."""
import json, os, sys
sys.dont_write_bytecode = True
from PIL import Image
QUALITA = dict(quality=72, alpha_quality=90, method=6); LATO, P, LUCI = 256, 3, ("giorno", "sera", "notte")
PIANI = [("monte", .20, 1500), ("citta", .45, 1809), ("case", .80, 1818)]
MONUMENTI = dict(parigi=dict(name="torre", speed=.12, x=309, base=404, w=164, h=302, foot=296),                                 # x: il mezzo a inizio strada; foot: dove poggia, dentro l'immagine
                 venezia=dict(name="campanile", speed=.12, x=309, base=404, w=236, h=302, foot=296),
                 muraglia=dict(name="vetta", speed=.12, x=285, base=404, w=340, h=302, foot=296))


def taglia(da, a, luci=LUCI):
    TORRE = MONUMENTI.get(os.path.basename(os.path.normpath(da)))                       # la festa e' il nome della cartella; senza monumento non si scrive
    os.makedirs(a, exist_ok=True); voci, peso = [], {}; apri = lambda n: [Image.open(os.path.join(da, "%s-%s.png" % (n, l if l in luci else luci[0]))).convert("RGBA") for l in LUCI]
    def salva(p, nome, f): f = os.path.join(a, f); (p.convert("RGB") if p.getchannel("A").getextrema()[0] == 255 else p).save(f, **QUALITA); peso[nome] = peso.get(nome, 0) + os.path.getsize(f)
    for nome, v, fine in PIANI:
        interi = apri(nome); largo = interi[0].width; tagli = []
        for n, x in enumerate(range(0, largo, LATO * P)):
            pezzi = [i.crop((x, 0, min(x + LATO * P, largo), fine)) for i in interi]; r = [p.getchannel("A").point(lambda q: 255 if q > 2 else 0).getbbox() for p in pezzi]; y0 = min(b[1] for b in r) // P * P; y1 = min(fine, -(-max(b[3] for b in r) // P) * P); tagli.append(dict(y=y0 // P, h=(y1 - y0) // P))
            for l, p in zip(LUCI, pezzi): salva(p.crop((0, y0, p.width, y1)), nome, "%s_%s_%d.webp" % (nome, l, n))
        voci.append(dict(name=nome, speed=v, width=round(largo / P, 3), tiles=tagli))
    if TORRE:
        for l, p in zip(LUCI, apri(TORRE["name"])): assert p.size == (TORRE["w"] * P, TORRE["h"] * P), p.size; salva(p, TORRE["name"], "%s_%s.webp" % (TORRE["name"], l))
    json.dump(dict(planes=voci, **({"monument": TORRE} if TORRE else {}), train=False, water=False), open(os.path.join(a, "piani.json"), "w"), indent=1); print({k: "%.0f KB" % (v / 1024) for k, v in peso.items()}, "in tutto %.2f MB" % (sum(peso.values()) / 1e6)); return voci


if __name__ == "__main__":
    taglia(sys.argv[1], sys.argv[2], sys.argv[3:] or LUCI)
