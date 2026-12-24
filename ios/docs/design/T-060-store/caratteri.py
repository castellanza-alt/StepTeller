"""T-060: i caratteri dei titoli hanno tutti i segni? python caratteri.py
Legge i titoli e le targhette di localizzazione/T-062-titoli.json (da store.py), la fascia bassa della Home, le righe shot* di NEAT_store_tradotto.xlsx (1.3) e, come prova piu' larga, tutti i testi dell'app.
Per ogni lingua dice che cosa manca nel carattere intero (t060/caratteri, stessi file e SHA-256 di scripts/font_asia.py) e in quello ridotto dell'app."""
import json, os, struct, sys, zipfile
import xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
IOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."); APP = IOS + "/App/Fonts/"; INTERI = "/Volumes/SSD/Temp/NEAT/t060/caratteri/"
ASIA = {"ja": ("DelaGothicOne-Regular.ttf", "DelaGothicOne-NEAT.ttf"), "ko": ("BlackHanSans-Regular.ttf", "BlackHanSans-NEAT.ttf"), "zh-Hans": ("NotoSansSC.ttf", "NotoSansSC-Black-NEAT.ttf"), "zh-Hant": ("NotoSansTC.ttf", "NotoSansTC-Black-NEAT.ttf")}
LINGUE = ("it", "en", "es", "fr", "de", "pt-BR", "ja", "ko", "zh-Hans", "zh-Hant")


def segni(f):
    """I codici che il file sa disegnare: tabella cmap, formati 4 e 12."""
    d = open(f, "rb").read(); u = lambda fo, p: struct.unpack_from(">" + fo, d, p); o = set()
    cm = next(u("I", 12 + 16 * i + 8)[0] for i in range(u("H", 4)[0]) if d[12 + 16 * i:16 + 16 * i] == b"cmap")
    for i in range(u("H", cm + 2)[0]):
        p = cm + u("HHI", cm + 4 + 8 * i)[2]; fmt = u("H", p)[0]
        if fmt == 12:
            for k in range(u("I", p + 12)[0]):
                a, b, g = u("III", p + 16 + 12 * k); o.update(c for c in range(a, b + 1) if g + c - a)
        elif fmt == 4:
            n = u("H", p + 6)[0] // 2; fine, ini, dl = u("%dH" % n, p + 14), u("%dH" % n, p + 16 + 2 * n), u("%dH" % n, p + 16 + 4 * n); r0 = p + 16 + 6 * n
            for k in range(n):
                ro = u("H", r0 + 2 * k)[0]
                for c in range(ini[k], min(fine[k], 0xFFFE) + 1):
                    g = u("H", r0 + 2 * k + ro + 2 * (c - ini[k]))[0] if ro else c
                    if g and (g + dl[k]) % 65536:
                        o.add(c)
    return o


def approvati():
    """{lingua: testi} delle righe shot* del foglio dello store."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"; r = {l: [] for l in LINGUE}
    for riga in ET.fromstring(zipfile.ZipFile(IOS + "/localizzazione/NEAT_store_tradotto.xlsx").read("xl/worksheets/sheet2.xml")).iter(n + "row"):
        c = ["".join(t.text or "" for t in x.iter(n + "t")) for x in riga.findall(n + "c")]
        if c and c[0].startswith("shot"):
            for l, t in zip(LINGUE, c[4:14]):
                r[l].append(t)
    assert all(len(v) == 15 and all(v) for v in r.values()), {l: len(v) for l, v in r.items()}
    return r


def dell_app(l):
    def v(x):
        for k, y in x.items() if isinstance(x, dict) else ():
            yield from [y] if k == "value" else v(y)
    return [t for f in ("App/Localizable.xcstrings", "Shared/Widget.xcstrings") for s in json.load(open(IOS + "/" + f))["strings"].values() for t in v(s["localizations"].get(l, {}))]


def main():
    import store
    anton, tutto = segni(APP + "Anton-Regular.ttf"), approvati(); mal = 0
    print("Anton: %d segni" % len(anton))
    for l in LINGUE:
        store.LINGUA = l; titoli = [x for (r, s) in store.TITOLI[l].values() for x in (*r, s)] + list(store.ETICHETTE[l]) + [store.testo_app(k) for k in ("unit.steps", "w.of", "home.togo.walk")] + [store.numero(12345)]
        gruppi = (("titoli 2.0", titoli), ("store 1.3", tutto[l]), ("tutta l'app", dell_app(l) if l in ASIA else []))
        if l in ASIA:
            intero, ridotto = segni(INTERI + ASIA[l][0]), segni(APP + ASIA[l][1]); print("%s: %s, %d segni (nell'app %d)" % (l, ASIA[l][0], len(intero), len(ridotto)))
        for nome, testi in gruppi:
            for quale, asia in (("intero", intero), ("ridotto dell'app", ridotto)) if l in ASIA else (("Anton", set()),):
                usati = {c for t in testi for c in t.upper() + t if not c.isspace() and c not in "\u200b\ufe0f"}; m = sorted(c for c in usati if ord(c) not in (asia if ord(c) > 0x2E7F else anton))
                if testi and not (nome == "tutta l'app" and quale != "intero"):
                    print("   %-11s %-17s %3d segni, mancano: %s" % (nome, quale, len(usati), " ".join(m) or "nessuno")); mal += bool(m) and quale != "ridotto dell'app"
    return mal


if __name__ == "__main__":
    main()
