"""Le strisce di D2 (mondo.json) messe in HTML per i fermi: stesse regole che servono nell'app (T-039-neat-2.md, §5)."""
import json
D = "/Volumes/SSD/Temp/NEAT/t039/mondo/"
J = json.load(open(D + "mondo.json"))
ORME = False                                    # le orme si disegnano in codice


def pezzo(luce, nome, x, y, z, extra=""):
    """Tutti i pezzi di `nome` con l'origine in (x, y) dello schermo, ingranditi di z."""
    q = J["luci"][luce][nome]
    return "".join('<img class="a" src="file://%s%s" style="left:%.2fpx;top:%.2fpx;width:%.2fpx;%s">' % (
        D, p["file"], x + p["x"] * z, y + q["y"] * z, p["w"] * z, extra) for p in q["pezzi"])


def strati(t, luce, p, prese, guarda=0.0):
    k, s, y = t.k, 1572 * min(p, 1) + guarda, t.piedi
    P = lambda n, X=0, f=1.0, dy=0: pezzo(luce, n, (X - s * f) * k, y + dy * k, k)
    h = '<div class="a" style="left:0;right:0;top:%.1fpx;bottom:0;background:%s"></div>' % (y + 80 * k, J["prato_sotto"][luce])
    c = J["cielo"]
    A = (t.piedi - t.su - 62 * k) / k - 290                       # cielo libero tra testata e fumetto
    if luce != "notte":
        q = c["sole_" + luce]
        h += pezzo(luce, "sole", q["x"] * k, y - (290 + q["q"] * A) * k, k)
    for n in c["nuvole"]:
        h += pezzo(luce, n["nome"], ((n["x"] - s * n["f"] + 90) % 573 - 90) * k, y - (290 + n["q"] * A) * k, k)
    h += P("colline_lontane", f=.25) + P("colline_vicine", f=.55) + P("primo_piano") + P("pale")
    for q, x, n in zip((.25, .5, .75), J["tappe"]["3"], J["oggetti_tappe"]["3"]):
        h += P(n, x + J["oggetto_dx"]) + P("gagliardetto_rosso" if q in prese else "gagliardetto_bianco", x + J["gagliardetto_dx"])
    h += P("asta", J["bandierina_x"]) + P("bandiera", J["bandierina_x"])
    return h + "".join(P("fiori_%d" % i) for i in range(1, 9))
