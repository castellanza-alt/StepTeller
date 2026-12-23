"""Pezzi 1 e 2 della specifica M4: il pulsante e le feste sui tre telefoni, col testo grande e nel passaggio dal grido.
python m4_feste.py [nomi]   Scrive /Volumes/SSD/Temp/NEAT/t041/m4/consegna/*.png, 3 pixel per punto. Si parte dalle regole della Home:
pannello attaccato al fondo, alto attaccato alla zona sicura, tutto per u = larghezza / 393."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import m4 as A, comandi as ui, fumetto as F
from fermo import sopra, carica
from stati import TEL
P, INK = 3, F.INK
OUT = "/Volumes/SSD/Temp/NEAT/t041/m4/consegna/"
ZOOM = 1.18                                               # quanto cresce il mondo nella festa, attorno ai piedi
SALTO = {**A.ESULTA}


def misure(tel, giu=0):
    w, h, sic, d = TEL[tel]; u = w / 393
    base = h - 852 * u + d * u; su = sic - 59 * u if tel != "SE" else -36
    return w, h, sic, u, base, su, (637 + giu) * u + base


def mondo(luce, t, tel, piedi, z, slo_x, casa_x, barra):
    """Il mondo ingrandito z rispetto alla Home: Slo sta a slo_x, e nella Home sarebbe a casa_x."""
    w, h, *_ = misure(tel); u = w / 393; q = 1.06 * u * z
    return A.mondo(luce, t, w, h, piedi, q, slo_x * u - (112 + (casa_x - 112) / 1.06) * q, velo=False, luna=False)


def velo(b, tel):
    """L'ombra dietro l'ora sta sopra i raggi: il bianco resta leggibile come nella Home."""
    w, h, sic, u, *_ = misure(tel); y = np.arange(b.shape[0])[:, None, None] / P; k = np.clip(1 - (y - max(20, sic - 12)) / (46 * u), 0, 1) * .58
    b[:] = b * (1 - k) + np.array([.02, .07, .2]) * k


def strato(b, c, tel, luce, html=""):
    w, h = TEL[tel][:2]; ui.CSS = ui.CSS if ".k{" in ui.CSS else ui.CSS + A.CSS
    ui.png(A.svg(luce, c, w, h) + html, A.OUT + "giro/u.png", P, w, h); sopra(b, carica(A.OUT + "giro/u.png")[:h * P, :w * P])


g = lambda c, y=0, u=1, x=0: '<g transform="translate(%g,%g) scale(%g)">%s</g>' % (x, y, u, c)


def bordi(tel, luce, ora):
    w, h, sic, u, *_ = misure(tel)
    if tel == "SE":
        return ""
    return g(F.stato(ora), 0, u) + '<rect x="%g" y="%g" width="139" height="5" rx="2.5" fill="%s"/>' % (w / 2 - 69.5, h - 13, "#fff" if luce == "notte" else INK)


def grande_pulsante(w, h, t, y):
    """Testo grande: la stessa targa, piu' alta e quasi dritta, SF Rounded, senza retino ne' macchie."""
    l = w - 48; q = [(3, 3), (l, 0), (l - 8, 76), (-1, 78)]
    return g(F.poli(q, INK, 3, 'transform="translate(0,6)"') + F.poli(q, F.ROSSO_S, 3.2) + F.testo(l / 2 - 1, 49, t, 28, "#fff", 0, "middle", 'style="font-family:R;font-weight:800"'), y, 1, 24)


def su_titolo(tel):
    """Quanto si sposta il titolo rispetto al 393: con la zona sicura; su SE 12 piu' in basso, che non tocchi il bordo."""
    w, h, sic, u, base, su, _ = misure(tel); return su if tel != "SE" else su + 12


def carta_alta(tel, luce, titolo, righe):
    w, h, sic, u, *_ = misure(tel)
    k = '<div class="k%s" style="top:%gpx;left:16px;width:%gpx;padding:14px 16px 16px;text-align:center;color:%s"><div style="position:static;font:900 %dpx/1.12 R">%s</div>' % (" n" if luce == "notte" else "", sic + 8, w - 32, INK, 31 if tel == "SE" else 36, titolo)
    return k + "".join('<div style="position:static;font:750 %dpx/1.2 R;margin-top:7px">%s</div>' % (21 if tel == "SE" else 24, r) for r in righe).replace("<b>", '<b style="font-weight:900;color:%s">' % ("#A8120C" if luce == "notte" else F.ROSSO_S)) + "</div>"


def festa(nome, luce="giorno", tel="16", ora="17:20", passi="10.240", ob="su 10.000", ax=False, titolo=("Bandierina", "presa!"), sotto="23 giorni di fila", bottone="Evviva!"):
    w, h, sic, u, base, su, piedi = misure(tel)
    if ax:
        piedi = h - (150 if tel == "SE" else 176)
    z, x = (1.0, 182) if ax else (1.08, 166) if tel == "SE" else (ZOOM, 150)       # posto di Slo
    b = mondo(luce, 1, tel, piedi, z, x, 182, max(20, sic - 12))
    c = A.raggi(x * u, piedi - 165 * u, luce) + ("" if ax else g(F.coriandoli(8), su, u))
    strato(b, c + g(F.bandiera(x + 80 * z, 0, 176 * z, 107 * z, 74 * z, sp=3.2), piedi - 1, u), tel, luce)
    velo(b, tel)
    A.slo(b, luce, x * u, piedi, SALTO, z * u)
    if ax:
        y = piedi + 18; q = F.LUCI[luce]
        c = '<path d="M-5,%g H%g V%g H-5 Z" fill="%s"/><path d="M-5,%g H%g" stroke="%s" stroke-width="13"/><path d="M-5,%g H%g" stroke="#fff" stroke-width="7"/>' % (y, w + 5, h + 5, q["prato"], y, w + 5, INK, y, w + 5)
        strato(b, c + grande_pulsante(w, h, bottone, h - (106 if tel == "SE" else 122)) + bordi(tel, luce, ora), tel, luce, carta_alta(tel, luce, " ".join(titolo), ["<b>%s</b> passi %s" % (passi, ob), "<b>%s</b>" % sotto.replace(" di fila", "</b> di fila<b>")]))
    else:
        c = F.pannello(luce) + F.numero(passi, ob) + A.pulsante(762, bottone)
        strato(b, g(c, base, u) + g(A.grido(list(titolo), 166, 74, sotto), su_titolo(tel), u) + bordi(tel, luce, ora), tel, luce)
    A.OUT, o = OUT, A.OUT; A.salva(b, nome); A.OUT = o; return b


GIU = -65                                                  # nelle feste dei Jolly il pannello sale


def jolly(nome, tipo, luce="giorno", tel="16", ora="17:21", t=1.0, ax=False):
    titolo, corpo, righe, pose = {
        "guadagnato": (["Un Jolly", "per te!"], 74, ["<b>15 giorni</b> di fila, e questo è il premio.", "Se salti un giorno, salva la serie.", "Ora ne hai <b>4</b>."], A.ESULTA),
        "usato": (["Ci ha pensato", "un Jolly."], 58, ["Ieri la bandierina era lontana,<br>ma la serie di <b>22 giorni</b> è salva.", "Te ne restano <b>2</b>."], A.PARLA),
        "regalo": (["Un regalo", "per te!"], 74, ["È Natale: questo Jolly te lo offro io.", "Vale come gli altri.", "Ora ne hai <b>4</b>."], A.ESULTA)}[tipo]
    w, h, sic, u, base, su, piedi = misure(tel, GIU); z = ZOOM if tel != "SE" else 1.0
    if ax:
        piedi = h - (150 if tel == "SE" else 176); z = 1.0
    x = 112 if z == 1 else 128
    b = mondo(luce, t, tel, piedi, z, x, 112, max(20, sic - 12)); allegra = tipo != "usato"
    c = (A.raggi((x + 48) * u, piedi - 166 * u, luce) + ("" if ax else g(F.coriandoli(12), su, u))) if allegra else ""
    strato(b, c + g(A.carta_jolly(x + 81 * z, -210 * z, .97 * z, 9, tipo == "regalo"), piedi, u), tel, luce)
    velo(b, tel)
    A.slo(b, luce, x * u, piedi, pose, z * u)
    if ax:
        y = piedi + 18; c = '<path d="M-5,%g H%g V%g H-5 Z" fill="%s"/><path d="M-5,%g H%g" stroke="%s" stroke-width="13"/><path d="M-5,%g H%g" stroke="#fff" stroke-width="7"/>' % (y, w + 5, h + 5, F.LUCI[luce]["prato"], y, w + 5, INK, y, w + 5)
        strato(b, c + grande_pulsante(w, h, "Grazie, Slo!", h - (106 if tel == "SE" else 122)) + bordi(tel, luce, ora), tel, luce, carta_alta(tel, luce, " ".join(titolo), righe))
    else:
        c = g(A.prato(luce, 675 + GIU + 4), base, u) + g(A.pulsante(762, "Grazie, Slo!"), base, u)
        s = .84 if tel == "SE" else 1
        c += g(A.grido(titolo, 150, corpo), su_titolo(tel) + (150 * (1 - s) * .55 * u if s < 1 else 0), u * s, w * (1 - s) / 2) + bordi(tel, luce, ora)
        k = '<div class="k%s" style="top:%gpx;left:%gpx;width:345px;padding:13px 16px 15px;font:800 18px/1.28 R;color:%s;text-align:center;border-radius:4px;transform-origin:0 0;transform:scale(%g) rotate(-1deg)">' % (" n" if luce == "notte" else "", base + 636 * u, 24 * u, INK, u)
        k += "<br>".join(r if i == 0 else '<span style="font-weight:650;font-size:16.5px">%s</span>' % r for i, r in enumerate(righe)).replace("<b>", '<b style="font-weight:900;color:%s">' % ("#A8120C" if luce == "notte" else F.ROSSO_S)) + "</div>"
        strato(b, c, tel, luce, k)
    A.OUT, o = OUT, A.OUT; A.salva(b, nome); A.OUT = o; return b


# --- il passaggio dalla camminata alla festa -------------------------------------------------------------------------------
def fotogramma(t):
    """Il momento t dopo l'arrivo, in secondi: gli stessi tempi della tabella di §2.3."""
    luce, tel = "giorno", "16"; w, h, sic, u, base, su, piedi = misure(tel)
    li = lambda a, b: float(np.clip((t - a) / (b - a), 0, 1)); mor = lambda x: x * x * (3 - 2 * x)
    corsa = mor(li(.25, .72)); alto = 12 * 4 * li(.25, .72) * (1 - li(.25, .72)); q = mor(li(1.0, 1.4)); z = 1 + (ZOOM - 1) * q
    casa = 112 + 70 * corsa; x = casa + (150 - 182) * q; cam = 182 if q else casa
    b = mondo(luce, 1, tel, piedi, z, x, casa, sic - 12)
    r = li(1.0, 1.3); palo = x + (262 - casa) * z
    strato(b, ('<g opacity="%g">%s</g>' % (r, A.raggi(x, piedi - 165, luce)) if r else "") + (F.coriandoli(8) if t > 1.5 else "") + g(F.bandiera(palo, 0, 176 * z, 107 * z, 74 * z, sp=3.2), piedi - 1), tel, luce)
    velo(b, tel)
    A.slo(b, luce, x, piedi - alto, SALTO if t >= .1 else A.PARLA, z)
    via = 1 - li(1.0, 1.2); c = F.pannello(luce)
    if via:
        c += '<g opacity="%g">%s</g>' % (via, F.strada("B", 1, luce, A.TESTA))
    e = li(1.55, 1.9); c = c + F.numero("10.240", "su 10.000") + (A.pulsante(762 + 110 * (1 - e) ** 3, "Evviva!") if e else "")
    s = g(c, base, u)
    if via:
        s += '<g opacity="%g">%s</g>' % (via, F.titolo("22 GIORNI", "QUASI FINITO") + F.jolly(3) + F.tondi())
    k = li(.10, .35)                                       # il grido: nuvola spigolosa accanto a Slo, poi la parola sola vola su
    if k:
        n = F.nuvola_esclamazione(150, 372, 200, 70, "", 27, (176, 432)); p = (.7 + .3 * k) * (1 if q == 0 else 1)
        s += '<g opacity="%g" transform="translate(150,372) scale(%g) translate(-150,-372)">%s</g>' % (1 - li(1.0, 1.15), p, n)
        co = 32 + (74 - 32) * q; xx = 150 + (188 - 150) * q; yy = 384 + (166 - 384) * q
        tt = "BANDIERINA!" if q < .5 else "BANDIERINA"
        if q < 1:
            s += '<g transform="translate(%g,%g) rotate(-4) skewX(%g) scale(%g)">%s</g>' % (xx, yy, -5 * q, p, (F.testo(3 * q, 6 * q, tt, co, INK, 15 * q, "middle") if q else "") + F.testo(0, 0, tt, co, F.ROSSO_S if q < .3 else "url(#oro)", 13 * q, "middle"))
    if q >= 1:
        titolo = ["Bandierina"] + (["presa!"] if t >= 1.4 else [])
        s += A.grido(titolo if len(titolo) > 1 else ["Bandierina", " "], 166, 74, "23 giorni di fila" if t >= 1.6 else None)
    strato(b, s + bordi(tel, luce, "17:20"), tel, luce); return b


def passaggio():
    import cv2
    T = (0, .45, .9, 1.2, 1.45, 2.0); r = []
    for t in T:
        a = cv2.resize(np.clip(fotogramma(t), 0, 1), (393, 852), interpolation=cv2.INTER_AREA); r.append(np.pad(a, ((8, 8), (8, 8), (0, 0)), constant_values=1)); print(t, flush=True)
    A.OUT, o = OUT, A.OUT; A.salva(np.vstack([np.hstack(r[:3]), np.hstack(r[3:])]), "2-passaggio"); A.OUT = o


FERMI = {"2-passaggio": passaggio,
         "2-festa-giorno": lambda: festa("2-festa-giorno"), "2-festa-sera": lambda: festa("2-festa-sera", "sera", ora="19:10"), "2-festa-notte": lambda: festa("2-festa-notte", "notte", ora="21:48"),
         "2-festa-SE": lambda: festa("2-festa-SE", tel="SE"), "2-festa-ProMax": lambda: festa("2-festa-ProMax", tel="PM"),
         "2-festa-testo-grande": lambda: festa("2-festa-testo-grande", ax=True), "2-festa-testo-grande-SE": lambda: festa("2-festa-testo-grande-SE", tel="SE", ax=True),
         "2-festa-tedesco": lambda: festa("2-festa-tedesco", titolo=("Zielfahne", "erobert!"), sotto="365 Tage in Folge", bottone="Hurra!", passi="100.240", ob="von 20.000"),
         "3-guadagnato": lambda: jolly("3-guadagnato", "guadagnato"), "3-usato": lambda: jolly("3-usato", "usato", t=0, ora="8:05"), "3-regalo": lambda: jolly("3-regalo", "regalo", "notte", ora="19:30"),
         "3-usato-SE": lambda: jolly("3-usato-SE", "usato", tel="SE", t=0), "3-regalo-ProMax": lambda: jolly("3-regalo-ProMax", "regalo", tel="PM"), "3-guadagnato-SE": lambda: jolly("3-guadagnato-SE", "guadagnato", tel="SE"),
         "3-guadagnato-testo-grande": lambda: jolly("3-guadagnato-testo-grande", "guadagnato", ax=True), "3-usato-testo-grande-SE": lambda: jolly("3-usato-testo-grande-SE", "usato", tel="SE", t=0, ax=True)}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); ui.LAVORO = A.OUT + "giro/pagina"
    for n, f in FERMI.items():
        if len(sys.argv) < 2 or any(n.startswith(q) for q in sys.argv[1:]):
            f()
