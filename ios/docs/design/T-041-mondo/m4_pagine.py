"""Le pagine di M4: Storico, Impostazioni, due schermate del primo avvio, widget. Si lanciano da m4.py."""
import numpy as np
import cv2
import fumetto as F, comandi as ui
import m4 as A
from m4 import INK, CARTA, P, W, H
from fermo import carica, sopra

PAG = dict(giorno=dict(fondo="#FFF6E3", testo=INK, tenue="#5F584C", carta=CARTA, vuoto="#E9DFCB", rosso=F.ROSSO_S, k=""),
           notte=dict(fondo="#1B2C50", testo="#FFF3DA", tenue="#C3CBE2", carta="#EFE4CF", vuoto="#C9BBA0", rosso="#A8120C", k=" n"))
CSS = """.fl{left:16px;width:361px}.fl div,.fl svg{position:relative}.fl .c{background:%s;border:2.6px solid %s;border-radius:12px;box-shadow:0 3px 0 %s;color:%s}.fl .c.n{background:linear-gradient(#EFE4CF,#DCCDB1)}
.fl h2{font:800 20px/24px R;margin:24px 0 9px 4px}.fl p{font:500 14px/18px R;margin:9px 4px 0}.fl .g{display:flex;align-items:center;justify-content:space-between;min-height:51px;padding:0 15px;font:650 17px R}
.fl .g+.g{border-top:2px dashed rgba(20,20,20,.2)}.fl .t{display:flex;height:44px;font:700 15px R;padding:3px}.fl .t>div{flex:1 1 auto;padding:0 7px;display:flex;align-items:center;justify-content:center;white-space:nowrap}
.fl .t .s{color:#fff;font-weight:800}.fl .an{font-family:AN;font-weight:400;line-height:1.12}""" % (CARTA, INK, INK, INK)


def png(b, corpo, w=W, h=H):
    if ".fl{" not in ui.CSS:
        ui.CSS += (A.CSS if ".k{" not in ui.CSS else "") + CSS
    ui.png(corpo, A.OUT + "giro/u.png", P, w, h); sopra(b, carica(A.OUT + "giro/u.png")[:round(h * P), :round(w * P)])


def targa(x, y, t, c=27):
    """Il titolo della pagina: la targa gialla della Home."""
    t = t.upper(); w = F.largo(t, c) + 34; p = [(0, 3), (w, 0), (w - 5, 42), (-5, 44)]
    return '<g transform="translate(%g,%g) rotate(-3) skewX(-5)">%s</g>' % (x, y, F.schizzo(w - 4, 38, 15, 6) + F.poli(p, INK, 2.6, 'transform="translate(3,4.5)"') + F.poli(p, "url(#oro)", 0) + F.poli(p, "url(#rg)", 0) + F.poli(p, "none", 2.8) + F.testo(16, 32.5, t, c, "#fff", 6.5))


def segmenti(voci, su, k=""):
    s = '<div class="c t%s">' % k
    for i, v in enumerate(voci):
        s += '<div class="s" style="z-index:1"><svg width="100%%" height="100%%" viewBox="0 0 100 34" preserveAspectRatio="none" style="position:absolute;left:0;top:0;z-index:-1"><path d="M2,2 L99,1 L96,33 L1,33 Z" fill="%s" stroke="%s" stroke-width="2.4" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>%s</div>' % (F.ROSSO_S, INK, v) if i == su else "<div>%s</div>" % v
    return s + "</div>"


def tondino(segno, spento=False):
    d = {"meno": "M-8,0 H8", "piu": "M-8,0 H8 M0,-8 V8"}[segno]
    return '<svg width="48" height="52" viewBox="-24 -23 48 52"><circle cx="0" cy="3.5" r="21" fill="%s"/><circle r="21" fill="#fff" stroke="%s" stroke-width="2.8"/><path d="%s" stroke="%s" stroke-width="3.8" stroke-linecap="round"/></svg>' % (INK, INK, d, INK)


def passo(n, sotto, k="", corpo=42):
    return '<div class="c%s" style="display:flex;align-items:center;justify-content:space-between;padding:8px 14px 9px">%s<div style="text-align:center"><div class="an" style="font-size:%gpx">%s</div><div style="font:700 14px R;opacity:.72">%s</div></div>%s</div>' % (k, tondino("meno"), corpo, n, sotto, tondino("piu"))


FRECCIA = lambda d: '<svg width="20" height="20" viewBox="-10 -10 20 20"><path d="%s" fill="none" stroke="%s" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>' % (d, INK)
SU_DX, GIU, DX, ESCE, ENTRA = "M-5,5 L5,-5 M-3,-5 H5 V3", "M-6,-3 L0,3 L6,-3", "M-3,-6 L3,0 L-3,6", "M0,4 V-8 M-4,-4 L0,-8 L4,-4 M-7,-1 V8 H7 V-1", "M0,-8 V4 M-4,0 L0,4 L4,0 M-7,-1 V8 H7 V-1"


def tela(luce, alto, testata, mondo):
    q = A.M3.MO.hexa(PAG[luce]["fondo"][1:]).astype(np.float32); b = np.zeros((round(alto * P), W * P, 3), np.float32) + q
    b[:testata * P] = mondo[:testata * P]; return b


def taglia(b, luce, y, ora, nome):
    """La finestra della pagina a partire da y; se e' scesa, sotto l'ora il fondo resta pieno."""
    q = b[round(y * P):round((y + H) * P)].copy(); c = PAG[luce]
    if y:
        f = A.M3.MO.hexa(c["fondo"][1:]).astype(np.float32); r = np.arange(H * P)[:, None, None] / P; k = np.clip((58 - r) / 12, 0, 1); q = (q * (1 - k) + f * k).astype(np.float32)
    f = A.M3.MO.hexa(c["fondo"][1:]).astype(np.float32); r = np.arange(H * P)[:, None, None] / P; k = np.clip((r - 800) / 26, 0, 1); q = (q * (1 - k) + f * k).astype(np.float32)
    s = F.stato(ora) + A.casa_bar(luce)
    if y and luce == "giorno":
        s = F.stato(ora).replace("#fff", INK) + A.casa_bar(luce)
    png(q, A.svg(luce, s)); A.salva(q, nome)


# --- Storico --------------------------------------------------------------------------------------------------------------
def bandierina(x, y, presa):
    s = '<path d="M%g,%g V%g" stroke="%s" stroke-width="6" stroke-linecap="round"/><path d="M%g,%g V%g" stroke="#F3D9A4" stroke-width="2.2" stroke-linecap="round"/>' % (x, y, y - 40, INK, x, y, y - 40)
    if presa:
        return s + F.poli([(x + 1, y - 40), (x + 27, y - 35), (x + 20, y - 27), (x + 27, y - 18), (x + 1, y - 18)], F.ROSSO, 2.6) + F.stella(x + 10, y - 28.5, 5.6, F.GIALLO, 1.4)
    return s + F.poli([(x + 1, y - 34), (x + 14, y - 30), (x + 18, y - 14), (x + 1, y - 17)], "#F4F0E8", 2.6)      # non presa: bianca e floscia


def giorni(luce, stati, passi, frase):
    """I giorni sulla strada a onde: la stessa della Home, continua a sinistra col dito."""
    q = F.LUCI[luce]; X = [28 + 52 * i for i in range(6)] + [350]; Y = lambda x: 312 + 6 * np.sin(2 * np.pi * x / 208 + 2.4)
    xs = np.arange(-10, 404, 3.0); d = lambda a: "M" + " L".join("%.1f,%.1f" % (x, Y(x)) for x in a)
    s = '<path d="M-5,262 L398,240 V372 H-5 Z" fill="%s"/><path d="M-5,300 C80,274 150,296 230,284 C300,274 340,286 398,276 V372 H-5 Z" fill="%s"/><path d="M-5,258 L398,236" stroke="%s" stroke-width="13"/><path d="M-5,258 L398,236" stroke="#fff" stroke-width="7"/>' % (q["prato"], q["colle"], INK)
    if luce == "notte":
        s += '<path d="%s" fill="none" stroke="#C9D1EA" stroke-width="26"/>' % d(xs)
    s += '<path d="%s" fill="none" stroke="%s" stroke-width="22"/><path d="%s" fill="none" stroke="%s" stroke-width="17"/><path d="%s" fill="none" stroke="%s" stroke-width="17"/>' % (d(xs), INK, d(xs), q["strada"], d(xs[xs < 350]), F.ROSSO)
    for i, x in enumerate(np.arange(4, 334, 8.5)):
        a = np.degrees(np.arctan2(Y(x + 3) - Y(x - 3), 6)); s += '<g transform="translate(%.1f,%.1f) rotate(%.0f) translate(0,%.1f)" fill="#fff"><ellipse rx="2.5" ry="1.9"/><circle cx="3.3" cy="-1.7" r=".95"/><circle cx="3.9" cy="0" r=".95"/><circle cx="3.3" cy="1.7" r=".95"/></g>' % (x, Y(x), a, 3.4 * (-1) ** i)
    for x, n, st in zip(X, ("Gio", "Ven", "Sab", "Dom", "Lun", "Mar", "Oggi"), stati + ["oggi"]):
        y = Y(x) - 4
        if st == "oggi":
            s += '<circle cx="%g" cy="%g" r="20" fill="%s"/><circle cx="%g" cy="%g" r="20" fill="#fff" stroke="%s" stroke-width="3"/><image href="%s" x="%g" y="%g" width="37" height="37"/>' % (x + 1.5, y - 5, INK, x, y - 8, INK, F.testina(A.TESTA), x - 18.8, y - 27)
        elif st == "jolly":
            s += '<g transform="translate(%g,%g) rotate(6)"><rect x="-13" y="-37" width="27" height="38" rx="5" fill="%s" stroke="%s" stroke-width="3"/><rect x="-9.5" y="-33.500" width="20" height="31" rx="2.5" fill="none" stroke="#fff" stroke-opacity=".65"/>%s</g>' % (x, y, F.ROSSO, INK, F.stella(.5, -18, 8.4, F.GIALLO, 2))
        else:
            s += bandierina(x - 6, y, st == "si")
        s += '<text x="%g" y="354" text-anchor="middle" font-size="15" fill="%s" style="font-family:R;font-weight:%d">%s</text>' % (x, INK if luce == "giorno" else "#fff", 900 if st == "oggi" else 700, n)
    return s + '<path d="M-5,370 H398" stroke="%s" stroke-width="3"/>' % INK


def storico(luce, dati, tagli):
    c = PAG[luce]; k = c["k"]; alto = 1560
    b = tela(luce, alto, 370, A.mondo(luce, .62, W, H, 556, 1.0, 0, luna=False))
    s = giorni(luce, dati["giorni"], dati["oggi"], "") + A.tondo(38, 82, "indietro") + targa(72, 61, "La strada fatta")
    f = ui.fumetto("Oggi siamo a <b>%s</b>. La strada è ancora aperta." % dati["oggi"], x=118, fondo=236, largo=259, coda=208, notte=luce == "notte")
    n, g = dati["serie"], dati["conto"]
    h = '<div class="fl" style="top:384px;color:%s">' % c["testo"]
    due = lambda t, v, col: '<div class="c%s" style="flex:1;padding:9px 15px 8px"><div style="font:700 15px R;opacity:.75">%s</div><div><span class="an" style="font-size:43px;color:%s">%s</span> <span style="font:750 17px R">giorni</span></div></div>' % (k, t, col, v)
    h += '<div style="display:flex;gap:12px">%s%s</div>' % (due("Serie", n, c["rosso"]), due("Serie più lunga", dati["lunga"], INK))
    seg = "".join('<div style="flex:1;height:15px;border:2px solid %s;border-radius:4px;background:%s"></div>' % (INK, F.ROSSO if i < g else c["vuoto"]) for i in range(15))
    h += '<div class="c%s" style="margin-top:14px;padding:13px 15px 15px"><div style="display:flex;gap:13px;align-items:center"><svg width="34" height="46" viewBox="-2 -2 34 46"><rect width="29" height="41" rx="5" fill="%s" stroke="%s" stroke-width="3"/><rect x="4" y="4" width="21" height="33" rx="2.500" fill="none" stroke="#fff" stroke-opacity=".65"/>%s</svg><div><div style="font:800 18px R">Prossimo Jolly tra <b style="color:%s">%d</b> giorni</div><div style="font:650 15px R;opacity:.75">Jolly pronti: %d</div></div></div><div style="display:flex;gap:3px;margin-top:11px">%s</div></div>' % (k, F.ROSSO, INK, F.stella(14.5, 21, 9, F.GIALLO, 2), c["rosso"], 15 - g, dati["jolly"], seg)
    # i passi della settimana
    v = dati["settimana"]; top = 12200; hh = 150; bar = ""
    for i, (g_, p) in enumerate(zip("LMMGVSD", v + [0] * (7 - len(v)))):
        x = 47.3 * i; z = p / top * hh
        if p:
            bar += '<path d="M%.1f,%.1f h34 v%.1f h-34 Z" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (x + 6, hh + 24 - z, z, "url(#rosso)" if p >= 10000 else "#fff" if luce == "giorno" else "#FFF6E3", INK) + ('<path d="M%.1f,%.1f h34 v%.1f h-34 Z" fill="url(#rr2)"/>' % (x + 6, hh + 24 - z, z) if p >= 10000 else "")
        bar += '<text x="%.1f" y="%g" text-anchor="middle" font-size="15" fill="%s" fill-opacity="%g" style="font-family:R;font-weight:800">%s</text>' % (x + 23, hh + 46, INK, 1 if i == len(v) - 1 else .7, g_)
    y = hh + 24 - 10000 / top * hh
    bar += '<path d="M2,%.1f H330" stroke="%s" stroke-width="2.6" stroke-dasharray=".1 6.5" stroke-linecap="round"/>' % (y, INK) + '<g transform="translate(272,%.1f)"><rect width="58" height="24" rx="5" fill="#fff" stroke="%s" stroke-width="2.2"/><text x="29" y="17.500" text-anchor="middle" font-size="14" fill="%s" style="font-family:R;font-weight:800">10.000</text></g>' % (y - 32, INK, INK)
    pt = lambda q: "{:,}".format(q).replace(",", ".")
    h += '<h2>I tuoi passi</h2><div class="c%s" style="padding:12px 12px 14px">%s<div style="height:9px"></div>%s' % (k, segmenti(["Settimana", "Mese", "Anno", "Sempre"], 0, k), segmenti(["Passi", "Chilometri"], 0, k))
    h += '<div style="display:flex;justify-content:space-between;align-items:center;height:46px;padding:0 10px;font:750 18px R">%s<span>21 – 27 dicembre</span><span style="opacity:.3">%s</span></div>' % (FRECCIA("M3,-6 L-3,0 L3,6"), FRECCIA(DX))
    h += '<div style="text-align:center"><div class="an" style="font-size:52px">%s</div><div style="font:700 16px R;opacity:.75">passi</div></div>' % pt(sum(v))
    h += '<svg width="332" height="206" style="margin-top:2px"><defs>%s</defs>%s</svg><div style="border-top:2px dashed rgba(20,20,20,.2);display:flex;justify-content:space-between;padding:11px 3px 0;font:750 17px R"><span style="opacity:.75">Media al giorno</span><span>%s passi</span></div></div>' % (F.retino("rr2", "#9E0F0A", 176, 0, 4.6, forza=.34), bar, pt(round(sum(v[:-1]) / len(v[:-1]))))
    h += '<h2>Il tuo meglio</h2><div class="c%s" style="padding:12px 12px 16px">%s<div style="display:flex;justify-content:center;align-items:center;gap:20px;margin-top:12px"><svg width="54" height="62" viewBox="0 0 54 62"><g transform="translate(-3,-6) scale(1.45)">%s</g></svg><div style="text-align:center"><div class="an" style="font-size:50px;color:%s">13.498</div><div style="font:750 17px R">passi · 7 set 2026</div></div></div></div></div>' % (k, segmenti(["Giorno", "Settim.", "Mese", "Anno", "Serie"], 0, k), bandierina(8, 45, True), c["rosso"])
    png(b, A.svg(luce, s, W, alto) + f_su(f, alto) + h, W, alto)
    for n_, y_, ora in tagli:
        taglia(b, luce, y_, ora, n_)


def f_su(f, alto):
    """Il fumetto della Home si ancora al fondo di 852: qui la tela e' piu' lunga."""
    return '<div style="left:0;top:0;width:393px;height:852px">%s</div>' % f


# --- Impostazioni ---------------------------------------------------------------------------------------------------------
def impostazioni():
    luce = "giorno"; c = PAG[luce]; alto = 2100
    b = tela(luce, alto, 140, A.mondo(luce, .36, W, H, 492, 1.0, 0))
    s = '<path d="M-5,136 L398,122 V160 H-5 Z" fill="%s"/><path d="M-5,133 L398,119" stroke="%s" stroke-width="12"/><path d="M-5,133 L398,119" stroke="#fff" stroke-width="6.5"/>' % (c["fondo"], INK) + A.tondo(38, 82, "indietro") + targa(72, 60, "Impostazioni")
    g = lambda a, z="": '<div class="g"><span>%s</span><span style="display:flex;align-items:center;font-weight:700">%s</span></div>' % (a, z)
    carta = lambda *r: '<div class="c">%s</div>' % "".join(r); nota = lambda t: '<p style="color:%s">%s</p>' % (c["tenue"], t)
    def scelta(t, su):
        return '<div class="g" style="justify-content:flex-start;gap:12px"><svg width="26" height="26" viewBox="-13 -13 26 26"><circle r="11" fill="#fff" stroke="%s" stroke-width="2.8"/>%s</svg><span style="font-weight:%d">%s</span></div>' % (INK, '<circle r="6" fill="%s"/>' % F.ROSSO_S if su else "", 800 if su else 650, t)
    def leva(su):
        return '<svg width="56" height="34" viewBox="-2 -2 56 34"><rect width="52" height="29" rx="9" fill="%s" stroke="%s" stroke-width="2.8"/><rect x="%d" y="3" width="23" height="23" rx="6.500" fill="#fff" stroke="%s" stroke-width="2.6"/></svg>' % (F.ROSSO_S if su else c["vuoto"], INK, 26 if su else 3, INK)
    h = '<div class="fl" style="top:128px;color:%s"><h2>Tu</h2>' % INK + carta(g("Come ti chiami", "Marta"))
    h += '<div style="font:750 16px R;margin:15px 0 8px 4px">Come mi rivolgo a te</div>' + carta(scelta("Al femminile", 1), scelta("Al maschile", 0), scelta("Senza genere", 0)) + nota("Restano su questo iPhone.")
    h += "<h2>Obiettivo giornaliero</h2>" + passo("10.000", "passi") + nota("Vale da oggi. I giorni passati restano valutati con l'obiettivo che avevi allora, quindi la serie non cambia.")
    h += "<h2>Passo per contare i minuti</h2>" + passo("4", "km/h") + nota("Serve a dirti quanti minuti mancano.")
    h += "<h2>Notifiche</h2>" + carta(g("Avvisami la sera", leva(1)), g("Ora", "21:30")) + nota("Se l'obiettivo non è chiuso: i minuti che ti servono e, se serve, un avviso sulla serie o sul Jolly.")
    h += '<div style="height:12px"></div>' + carta(g("Avvisi di obiettivo e Jolly", leva(0))) + nota("Una notifica quando chiudi l'obiettivo (mai di notte) e quando guadagni o usi un Jolly. I pop-up nell'app restano.")
    h += "<h2>Tema</h2>" + segmenti(["Sistema", "Giorno", "Notte", "Orario"], 0) + nota("Sistema: il cielo segue l'ora vera, e resta notte se il telefono è in aspetto scuro. Orario: giorno dalle 7 alle 19. Giorno e Notte restano fissi.")
    h += "<h2>Unità di misura</h2>" + segmenti(["Automatiche", "Chilometri", "Miglia"], 1) + nota("Automatiche: miglia se il telefono usa le unità di USA o Regno Unito, altrimenti chilometri.")
    h += "<h2>Serie e Jolly</h2>" + carta(g("Partita il", '<span style="font-weight:600;opacity:.75">29 novembre 2026 · 3 Jolly</span>'), g("Come funzionano", FRECCIA(GIU)))
    h += "<h2>Backup</h2>" + carta(g("Esporta backup", FRECCIA(ESCE)), g("Importa backup", FRECCIA(ENTRA))) + nota("Un file con inizio della serie, storico degli obiettivi e impostazioni, da salvare dove vuoi. I passi non ci sono: restano in Salute. Se usi iCloud, una copia si salva anche lì da sola.")
    h += "<h2>Informazioni</h2>" + carta(g("Privacy", FRECCIA(SU_DX)), g("Supporto", FRECCIA(SU_DX)), g("Rivedi la presentazione di Slo", FRECCIA(DX))) + "</div>"
    png(b, A.svg(luce, s, W, alto) + h, W, alto)
    taglia(b, luce, 0, "12:40", "5-impostazioni-giorno"); taglia(b, luce, 700, "12:41", "5-impostazioni-giorno-giu")


# --- Primo avvio ------------------------------------------------------------------------------------------------------------
def trattini(n, tot):
    return "".join('<path d="M%g,72 h20 l-3,9 h-20 Z" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/>' % (20 + i * 25, F.ROSSO if i < n else "#fff", INK) for i in range(tot))


def avvio(nome, passo_, tot, t, piedi, bordo, frase, comandi, bottone, pose, fondo, salta=False, treno=300):
    luce = "giorno"; b = A.mondo(luce, t, W, H, piedi, treno=treno, barra=60); A.slo(b, luce, 124, piedi, pose, 1.0)
    s = A.prato(luce, bordo) + trattini(passo_, tot) + A.pulsante(762, bottone) + F.stato("9:41") + A.casa_bar(luce)
    if salta:
        s += '<text x="373" y="83" text-anchor="end" font-size="17" fill="#fff" stroke="%s" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="font-family:R;font-weight:800">Salta</text>' % INK
    png(b, A.svg(luce, s) + ui.fumetto(frase, x=16, fondo=fondo, largo=361, coda=112) + comandi); A.salva(b, nome)


def avvii():
    p = '<span style="font:600 16px/1.28 R;display:block;margin-top:4px;color:#3B372F">%s</span>'
    avvio("6-primo-avvio-chi-aggiorna", 1, 5, 0, 650, 694, '<span style="font-size:25px;font-weight:900">Ciao, sono <b>Slo</b>!</span>' + p % "Ti guido io, solo per questa prima volta: poche schermate per conoscerci." + '<span style="display:block;border-top:2px dashed rgba(20,20,20,.2);margin-top:9px;padding-top:7px;font:600 14.5px R;color:#5F584C">Obiettivo, serie e storico restano come sono.</span>',
          "", "Conosciamoci", {**A.PARLA, ("braccio_l", "rot"): -92}, 440, True)
    chip = "".join('<div style="flex:1;height:44px;border:2.6px solid %s;border-radius:10px;background:%s;color:%s;box-shadow:0 3px 0 %s;font:400 19px/39px AN;text-align:center">%s</div>' % (INK, F.ROSSO_S if n == "7.000" else CARTA, "#fff" if n == "7.000" else INK, INK, n) for n in ("5.000", "7.000", "10.000"))
    k = '<div class="fl" style="top:590px;left:24px;width:345px;color:%s">%s<div style="display:flex;gap:10px;margin-top:13px">%s</div></div>' % (INK, passo("7.000", "passi al giorno", corpo=40), chip)
    avvio("6-primo-avvio-obiettivo", 5, 7, .25, 528, 572, '<span style="font-size:24px;font-weight:900;line-height:1.12;display:block">Quanti passi al giorno proviamo a fare?</span>' + p % "Scegli tu da dove partire. Lo cambi<br>quando vuoi.",
          k, "Va bene così", A.PARLA, 322)


# --- Widget -----------------------------------------------------------------------------------------------------------------
def cifra(x, y, t, c, passi=0):
    w = F.largo(t, c); s = F.testo(x + 1.5, y + 3, t, c, INK, c * .13) + F.testo(x, y, t, c, "#fff", c * .125)
    return s + (F.testo(x + w + 7, y, "PASSI", passi, "#fff", passi * .24) if passi else "")


def piccolo(luce, n, ob, av, sotto, t):
    w = h = 158; z = .47; b = A.mondo(luce, t, w, h, 127, z, 0, velo=False, luna=False); fatto = av >= 1
    y = np.arange(h * P)[:, None, None] / P; k = np.clip(1 - y / 62, 0, 1) * .5; b[:] = b * (1 - k) + np.array([.02, .07, .2]) * k
    if n:
        png(b, A.svg(luce, F.bandiera(103, 129, 66, 40, 26, sp=2.2) if fatto else "", w, h), w, h)
    A.slo(b, luce, 66 if fatto else 116 if n else 80, 127, A.ESULTA if fatto else A.PARLA, .40 if n else .44)
    q = F.LUCI[luce]; s = '<path d="M-4,133 L162,127 V162 H-4 Z" fill="%s"/><path d="M-4,132 L162,126" stroke="%s" stroke-width="6.5"/><path d="M-4,132 L162,126" stroke="#fff" stroke-width="3"/>' % (q["prato"], INK)
    if n:
        x = 14 + 118 * av
        s += "" if fatto else '<path d="M14,146 H132" stroke="%s" stroke-width="13" stroke-linecap="round"/><path d="M14,146 H132" stroke="%s" stroke-width="8.5" stroke-linecap="round"/><path d="M14,146 H%g" stroke="%s" stroke-width="8.5" stroke-linecap="round"/>' % (INK, q["strada"], x, F.ROSSO) + F.bandiera(138, 152, 20, 15, 10, sp=1.7)
        s += cifra(13, 41, n, 33) + (F.nastro(24, 133.5, ob, 12, F.ROSSO_S, "#fff", rot=-2, coda=7) if fatto else F.nastro(19, 47, ob, 12, rot=-2, coda=7))
    else:
        s += cifra(14, 38, "Apri NEAT".upper(), 27)
    png(b, A.svg(luce, s, w, h), w, h); return b


def medio(luce, n, ob, av, sotto, t):
    w, h = 338, 158; b = A.mondo(luce, t, w, h, 106, .87, 0, velo=False, luna=False); fatto = av >= 1
    y = np.arange(h * P)[:, None, None] / P; k = np.clip(1 - y / 80, 0, 1) * .5; b[:] = b * (1 - k) + np.array([.02, .07, .2]) * k
    A.slo(b, luce, 274, 105, A.ESULTA if fatto else A.PARLA, .46); q = F.LUCI[luce]
    s = '<path d="M-4,111 L342,95 V162 H-4 Z" fill="%s"/><path d="M-4,111 L342,95" stroke="%s" stroke-width="7.5"/><path d="M-4,111 L342,95" stroke="#fff" stroke-width="3.6"/>' % (q["prato"], INK)
    s += '<g transform="translate(-4,-538) scale(.85)">%s</g>' % F.strada("B", av, luce, A.TESTA)
    s += cifra(15, 50, n, 43, 18) + F.nastro(22, 58, ob, 12.5, rot=-2, coda=8) + F.nastro(103, 55, sotto, 11.5, *((F.ROSSO_S, "#fff") if fatto else ()), rot=-2, coda=8)
    png(b, A.svg(luce, s, w, h), w, h); return b


def widget():
    y, x = np.mgrid[0:H * P, 0:W * P].astype(np.float32); k = (y / (H * P))[..., None]
    b = (np.array([.60, .70, .80]) * (1 - k) + np.array([.36, .40, .52]) * k).astype(np.float32)
    r = [(piccolo("giorno", "3.800", "su 10.000", .38, "", .38), 27, 70), (piccolo("notte", "10.240", "Bandierina presa!", 1, "", 1), 208, 70),
         (medio("giorno", "3.800", "su 10.000", .38, "73 min alla bandierina", .5), 27, 256), (medio("notte", "10.240", "su 10.000", 1, "Bandierina presa!", 1), 27, 442),
         (piccolo("sera", "7.510", "su 10.000", .751, "", .75), 27, 628), (piccolo("giorno", "", "", 0, "", 0), 208, 628)]
    for a, x0, y0 in r:
        h, w = a.shape[:2]; m = np.zeros((h, w), np.uint8); q = 23 * P
        cv2.rectangle(m, (q, 0), (w - q - 1, h), 255, -1); cv2.rectangle(m, (0, q), (w, h - q - 1), 255, -1)
        for cx, cy in ((q, q), (w - q - 1, q), (q, h - q - 1), (w - q - 1, h - q - 1)):
            cv2.circle(m, (cx, cy), q, 255, -1, cv2.LINE_AA)
        m = (m / 255.0)[..., None].astype(np.float32); z = b[y0 * P:y0 * P + h, x0 * P:x0 * P + w]; z[:] = np.clip(a, 0, 1) * m + z * (1 - m)
    A.salva(b, "7-widget")


GIORNO = dict(giorni=["si", "si", "jolly", "si", "si", "si"], oggi="3.800", serie=22, lunga=22, conto=3, jolly=3, settimana=[10354, 11240, 3800])
NOTTE = dict(giorni=["si", "no", "si", "si", "si", "si"], oggi="6.500", serie=4, lunga=22, conto=4, jolly=0, settimana=[10354, 11240, 6500])
FERMI = {"4-storico-giorno": lambda: storico("giorno", GIORNO, [("4-storico-giorno", 0, "12:40"), ("4-storico-giorno-giu", 612, "12:41")]),
         "4-storico-notte": lambda: storico("notte", NOTTE, [("4-storico-notte", 0, "22:30")]),
         "5-impostazioni": impostazioni, "6-primo-avvio": avvii, "7-widget": widget}
