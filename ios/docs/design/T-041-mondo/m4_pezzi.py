"""Pezzi 3 e 4 della specifica M4: Storico e Impostazioni sui tre telefoni, nelle tre luci, col testo grande.
python m4_pezzi.py [nomi]   Scrive .../t041/m4/consegna/*.png (3 pixel per punto) e .../consegna/pagine/ (le testate, immagini definitive)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import m4 as A, m4_pagine as G, m4_feste as E, comandi as ui, fumetto as F
from fermo import carica, sopra
from stati import TEL
P, INK, OUT = 3, F.INK, E.OUT
PAG = {**G.PAG, "sera": {**G.PAG["giorno"]}}               # di sera la pagina e' quella del giorno, cambia la testata
pt = lambda n: "{:,}".format(n).replace(",", ".")
CSS = """.q{left:16px}.q div,.q svg{position:relative}.q .c{background:%s;border:2.6px solid %s;border-radius:12px;box-shadow:0 3px 0 %s;color:%s;padding:0}.q .c.n{background:linear-gradient(#EFE4CF,#DCCDB1)}
.q h2{font:800 20px/24px R;margin:24px 0 9px 4px}.q h3{font:750 16px R;margin:15px 0 8px 4px}.q p{font:500 14px/18px R;margin:9px 4px 0}.q .g{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:51px;padding:0 15px;font:650 17px R}
.q .g+.g{border-top:2px dashed rgba(20,20,20,.2)}.q .t{display:flex;height:44px;font:700 15px R;padding:3px}.q .t>div{flex:1 1 auto;padding:0 6px;display:flex;align-items:center;justify-content:center;white-space:nowrap}
.q .t .s{color:#fff;font-weight:800}.q .an{font-family:AN;font-weight:400;line-height:1.12}
.x h2{font-size:31px;line-height:36px}.x h3{font-size:25px;line-height:30px}.x p{font-size:23px;line-height:28px}.x .g{font-size:28px;line-height:33px;min-height:66px;padding:9px 15px}.x .g.v{display:block}.x .g.v>span{display:block!important}""" % (F.CARTA, INK, INK, INK)


def png(b, corpo, w, h):
    if ".q{" not in ui.CSS:
        ui.CSS += ("" if ".k{" in ui.CSS else A.CSS) + CSS
    ui.png(corpo, A.OUT + "giro/u.png", P, w, h); sopra(b, carica(A.OUT + "giro/u.png")[:round(h * P), :round(w * P)])


def salva(b, n):
    A.OUT, o = OUT, A.OUT; A.salva(b, n); A.OUT = o


def testata(luce, w, alto, sic, quale):
    """Il mondo in testa alla pagina: una sola immagine larga 440, ancorata in basso e centrata; il resto si taglia."""
    a = carica(OUT + "pagine/%s-%s.png" % (quale, luce))[..., :3]; x = (a.shape[1] - w * P) // 2
    return a[a.shape[0] - alto * P:, x:x + w * P]


def testate():
    """Le sei immagini definitive: solo paesaggio, senza prato, scritte o ombra dell'ora (la mette l'app)."""
    os.makedirs(OUT + "pagine", exist_ok=True)
    for luce in ("giorno", "sera", "notte"):
        for n, h, piedi, t in (("storico", 266, 559, .62), ("impostazioni", 142, 495, .36)):
            z = 1.12; b = A.mondo(luce, t, 440, h, 4 + piedi * (1 if n == "storico" else 1), z, 0, velo=False, luna=False)
            i = Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8)); f = OUT + "pagine/%s-%s" % (n, luce); i.save(f + ".png"); i.save(f + ".webp", quality=84, method=6); print(f, os.path.getsize(f + ".webp") // 1024, "KB", flush=True)


def finestra(b, tel, luce, y, ora, nome):
    """Quello che si vede sul telefono: pagina scesa di y, sfumata in fondo e, se e' scesa, piena sotto l'ora."""
    w, h, sic, _ = TEL[tel]; q = b[round(y * P):round((y + h) * P)].copy(); f = A.M3.MO.hexa(PAG[luce]["fondo"][1:]).astype(np.float32); r = np.arange(h * P)[:, None, None] / P
    if y:
        k = np.clip((sic + 12 - r) / 12, 0, 1); q = q * (1 - k) + f * k
    k = np.clip((r - (h - (52 if tel != "SE" else 26))) / 26, 0, 1); q = (q * (1 - k) + f * k).astype(np.float32)
    if tel != "SE":
        s = F.stato(ora).replace("#fff", INK) if y and luce != "notte" else F.stato(ora)
        s = '<g transform="translate(%g,%g)">%s</g>' % ((w - 393) / 2, sic - 59, s) + '<rect x="%g" y="%g" width="139" height="5" rx="2.5" fill="%s"/>' % (w / 2 - 69.5, h - 13, "#fff" if luce == "notte" else INK)
        png(q, A.svg(luce, s, w, h), w, h)
    salva(q, nome)


def tela(luce, w, alto, h_testa, sic, quale):
    b = np.zeros((alto * P, w * P, 3), np.float32) + A.M3.MO.hexa(PAG[luce]["fondo"][1:]).astype(np.float32); m = testata(luce, w, h_testa, sic, quale).copy()
    y = np.arange(m.shape[0])[:, None, None] / P; k = np.clip(1 - (y - max(8, sic - 12)) / 46, 0, 1) * .58; b[:h_testa * P] = m * (1 - k) + np.array([.02, .07, .2]) * k
    return b.astype(np.float32)


def segmenti(voci, su, k="", ax=False):
    if ax:
        return '<div class="c%s">%s</div>' % (k, "".join(scelta(v, i == su) for i, v in enumerate(voci)))
    return G.segmenti(voci, su, k)


def scelta(t, su, nota=""):
    s = '<div class="g" style="justify-content:flex-start"><svg width="26" height="26" viewBox="-13 -13 26 26" style="flex:none"><circle r="11" fill="#fff" stroke="%s" stroke-width="2.8"/>%s</svg><span style="font-weight:%d">%s' % (INK, '<circle r="6" fill="%s"/>' % F.ROSSO_S if su else "", 800 if su else 650, t)
    return s + ('<span style="display:block;font:550 14px R;color:#5F584C">%s</span>' % nota if nota else "") + "</span></div>"


# --- 3. Storico ----------------------------------------------------------------------------------------------------------
def passo(w):
    """Quanto distano i giorni: a riposo ne entrano sempre un numero intero, col piu' vecchio a 28 dal bordo."""
    n = int((w - 133) / 48); return (w - 133) / n, n


def striscia(luce, w, giorni, scelto, su):
    """I giorni sulla strada a onde. giorni: (nome, stato) dal piu' vecchio a oggi. su = quanto sta piu' in alto del 393."""
    q = F.LUCI[luce]; dp, n = passo(w); X = [28 + dp * i for i in range(n + 1)] + [w - 43]; Y = lambda x: 312 + 6 * np.sin(2 * np.pi * x / 208 + 2.4)
    xs = np.arange(-10, w + 12, 3.0); d = lambda a: "M" + " L".join("%.1f,%.1f" % (x, Y(x)) for x in a); e = w + 5; tc = INK if luce != "notte" else "#fff"
    s = '<path d="M-5,262 L%g,240 V372 H-5 Z" fill="%s"/><path d="M-5,300 C80,274 150,296 230,284 C300,274 340,286 %g,276 V372 H-5 Z" fill="%s"/><path d="M-5,258 L%g,236" stroke="%s" stroke-width="13"/><path d="M-5,258 L%g,236" stroke="#fff" stroke-width="7"/>' % (e, q["prato"], e, q["colle"], e, INK, e)
    da = min([-99 if i == 0 else x - dp / 2 for i, (x, g) in enumerate(zip(X, giorni[-len(X):])) if g[1]])      # la strada e' rossa da quando si sa qualcosa
    if luce == "notte":
        s += '<path d="%s" fill="none" stroke="#C9D1EA" stroke-width="26"/>' % d(xs)
    s += '<path d="%s" fill="none" stroke="%s" stroke-width="22"/><path d="%s" fill="none" stroke="%s" stroke-width="17"/><path d="%s" fill="none" stroke="%s" stroke-width="17"/>' % (d(xs), INK, d(xs), q["strada"], d(xs[(xs < w - 43) & (xs > da)]), F.ROSSO)
    for i, x in enumerate(np.arange(4, w - 59, 8.5)):
        if x < da + 6:
            continue
        a = np.degrees(np.arctan2(Y(x + 3) - Y(x - 3), 6)); s += '<g transform="translate(%.1f,%.1f) rotate(%.0f) translate(0,%.1f)" fill="#fff"><ellipse rx="2.5" ry="1.9"/><circle cx="3.3" cy="-1.7" r=".95"/><circle cx="3.9" cy="0" r=".95"/><circle cx="3.3" cy="1.7" r=".95"/></g>' % (x, Y(x), a, 3.4 * (-1) ** i)
    for i, (x, (nome, st)) in enumerate(zip(X, giorni[-len(X):])):
        y = Y(x) - 4; qui = i == (len(X) - 1 if scelto is None else len(X) + scelto)
        if st == "oggi":
            s += '<circle cx="%g" cy="%g" r="20" fill="%s"/><circle cx="%g" cy="%g" r="20" fill="#fff" stroke="%s" stroke-width="3"/><image href="%s" x="%g" y="%g" width="37" height="37"/>' % (x + 1.5, y - 5, INK, x, y - 8, INK, F.testina(A.TESTA), x - 18.8, y - 27)
        elif st == "jolly":
            s += '<g transform="translate(%g,%g) rotate(6)"><rect x="-13" y="-37" width="27" height="38" rx="5" fill="%s" stroke="%s" stroke-width="3"/><rect x="-9.5" y="-33.5" width="20" height="31" rx="2.5" fill="none" stroke="#fff" stroke-opacity=".65"/>%s</g>' % (x, y, F.ROSSO, INK, F.stella(.5, -18, 8.4, F.GIALLO, 2))
        elif st:
            s += G.bandierina(x - 6, y, st == "si")
        else:                                               # quel giorno non si sa niente
            s += '<circle cx="%g" cy="%g" r="4.4" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, y + 4, INK)
        if qui:
            l = max(38, 15 + 8.6 * len(nome)); s += F.poli([(x - l / 2, 338), (x + l / 2 + 1, 336.5), (x + l / 2 - 2, 359), (x - l / 2 - 2, 360)], F.ROSSO_S, 2.4)
        s += '<text x="%g" y="354" text-anchor="middle" font-size="15" fill="%s" style="font-family:R;font-weight:%d">%s</text>' % (x, "#fff" if qui else tc, 850 if qui else 700, nome)
    return '<g transform="translate(0,%g)">%s<path d="M-5,370 H%g" stroke="%s" stroke-width="3"/></g>' % (su, s, e, INK), X


def storico(nome, luce="giorno", tel="16", ora="12:40", scelto=None, frase=None, ax=False, mese=False, vuoto=False, y=0, no=False):
    w, h, sic, _ = TEL[tel]; su = max(sic - 59, -30); c = PAG[luce]; k = c["k"]; alto = 3300 if ax else 1600; L = w - 32; X = "x" if ax else ""
    gg = [("Mar", "si"), ("Mer", "si"), ("Gio", "si"), ("Ven", "no" if no else "si"), ("Sab", "jolly"), ("Dom", "si"), ("Lun", "si"), ("Mar", "si"), ("Oggi", "oggi")]
    if vuoto:
        gg = [(a, "" if a != "Oggi" else "oggi") for a, _ in gg]
    serie, lunga, conto, jolly, oggi = (0, 0, 0, 3, "1.240") if vuoto else (4, 22, 4, 0, "6.500") if no else (22, 22, 3, 3, "3.800")
    b = tela(luce, w, alto, 262 + su, sic, "storico"); s, X_ = striscia(luce, w, gg, scelto, su)
    s += '<g transform="translate(0,%g)">%s</g>' % (su, A.tondo(38, 82, "indietro") + G.targa(72, 61, "La strada fatta"))
    x = X_[-1 if scelto is None else scelto]; larg = 259; sx = min(max(16, x - larg / 2), w - 16 - larg)
    f = ui.fumetto(frase or "Oggi siamo a <b>%s</b>. La strada è ancora aperta." % oggi, x=sx, fondo=(236 if scelto is None else 250) + su, largo=larg, coda=min(max(14, x - sx - 8), larg - 46), notte=luce == "notte")
    r = '<div class="q %s" style="top:%gpx;width:%gpx;color:%s">' % (X, 384 + su, L, c["testo"]); gi = lambda n: "giorno" if n == 1 else "giorni"
    due = lambda t, v, col: '<div class="c%s" style="flex:1;padding:9px 15px 8px"><div style="font:700 %dpx R;opacity:.75">%s</div><div><span class="an" style="font-size:%dpx;color:%s">%s</span> <span style="font:750 %dpx R">%s</span></div></div>' % (k, 25 if ax else 15, t, 62 if ax else 43, col, v, 28 if ax else 17, gi(v))
    r += '<div style="display:%s;gap:12px">%s%s</div>' % ("grid" if ax else "flex", due("Serie", serie, c["rosso"]), due("Serie più lunga", lunga, INK))
    seg = "".join('<div style="flex:1;height:15px;border:2px solid %s;border-radius:4px;background:%s"></div>' % (INK, F.ROSSO if i < conto else c["vuoto"]) for i in range(15))
    r += '<div class="c%s" style="margin-top:14px;padding:13px 15px 15px"><div style="display:flex;gap:13px;align-items:center"><svg width="34" height="46" viewBox="-2 -2 34 46" style="flex:none"><rect width="29" height="41" rx="5" fill="%s" stroke="%s" stroke-width="3"/><rect x="4" y="4" width="21" height="33" rx="2.5" fill="none" stroke="#fff" stroke-opacity=".65"/>%s</svg><div><div style="font:800 %dpx/1.18 R">Prossimo Jolly tra <b style="color:%s">%d</b> giorni</div><div style="font:650 %dpx R;opacity:.75">Jolly pronti: %d</div></div></div><div style="display:flex;gap:3px;margin-top:11px">%s</div></div>' % (k, F.ROSSO, INK, F.stella(14.5, 21, 9, F.GIALLO, 2), 29 if ax else 18, c["rosso"], 15 - conto, 25 if ax else 15, jolly, seg)
    r += '<h2>I tuoi passi</h2><div class="c%s" style="padding:12px 12px 14px">%s<div style="height:9px"></div>%s' % (k, segmenti(["Settimana", "Mese", "Anno", "Sempre"], 1 if mese else 0, k, ax), segmenti(["Passi", "Chilometri"], 0, k, ax))
    r += '<div style="display:flex;justify-content:space-between;align-items:center;min-height:46px;padding:0 10px;font:750 %dpx R;text-align:center">%s<span>%s</span><span style="opacity:.3">%s</span></div>' % (27 if ax else 18, G.FRECCIA("M3,-6 L-3,0 L3,6"), "Dicembre 2026" if mese else "21 – 27 dicembre", G.FRECCIA(G.DX))
    g = np.random.default_rng(3); v = [int(q) for q in g.integers(7200, 13400, 22)] + [int(oggi.replace(".", ""))] if mese else [1240] if vuoto else [10354, 11240, int(oggi.replace(".", ""))]
    v = [0, 0, 1240] if vuoto else v; tot = pt(round(sum(v[:-1]) / max(1, len(v) - 1))) if mese else pt(sum(v))
    r += '<div style="text-align:center"><div class="an" style="font-size:%dpx">%s</div><div style="font:700 %dpx/1.15 R;opacity:.75">%s</div></div>' % (66 if ax else 52, tot, 25 if ax else 16, "passi al giorno, in media" if mese else "passi")
    n = 31 if mese else 7; larg = L - 29.2; st = larg / n; lb = min(46, st * .72); top = max(max(v), 10000) * 1.06; hh = 150; bar = ""
    for i in range(n):
        p = v[i] if i < len(v) else 0; z = p / top * hh; x0 = st * i + (st - lb) / 2
        if p:
            si = p >= 10000; bar += '<path d="M%.1f,%.1f h%.1f v%.1f h-%.1f Z" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (x0, hh + 24 - z, lb, z, lb, "url(#rosso)" if si else "#fff" if luce != "notte" else "#FFF6E3", INK, 1.5 if mese else 2.6) + ('<path d="M%.1f,%.1f h%.1f v%.1f h-%.1f Z" fill="url(#rr2)"/>' % (x0, hh + 24 - z, lb, z, lb) if si and not mese else "")
        et = "LMMGVSD"[i] if not mese else str(i + 1) if i % 5 == 0 and i != 20 or i == len(v) - 1 else ""
        fine = mese and i == 30; bar += '<text x="%.1f" y="%g" text-anchor="%s" font-size="15" fill="%s" fill-opacity="%g" style="font-family:R;font-weight:800">%s</text>' % (larg if fine else st * (i + .5), hh + 46, "end" if fine else "middle", INK, 1 if i == len(v) - 1 else .72, et)
    yo = hh + 24 - 10000 / top * hh; bar += '<path d="M2,%.1f H%g" stroke="%s" stroke-width="2.6" stroke-dasharray=".1 6.5" stroke-linecap="round"/><g transform="translate(%g,%.1f)"><rect width="58" height="24" rx="5" fill="#fff" stroke="%s" stroke-width="2.2"/><text x="29" y="17.5" text-anchor="middle" font-size="14" fill="%s" style="font-family:R;font-weight:800">10.000</text></g>' % (yo, larg, INK, larg - 60, yo - 32, INK, INK)
    r += '<svg width="%g" height="206" style="margin-top:2px"><defs>%s</defs>%s</svg><div style="border-top:2px dashed rgba(20,20,20,.2);display:%s;justify-content:space-between;padding:11px 3px 0;font:750 %dpx/1.2 R"><div style="opacity:.75">%s</div><div>%s passi</div></div></div>' % (larg, F.retino("rr2", "#9E0F0A", 176, 0, 4.6, forza=.34), bar, "block" if ax else "flex", 28 if ax else 17, "Totale nel periodo" if mese else "Media al giorno", pt(sum(v) if mese else round(sum(v[:-1]) / 2) if not vuoto else 1240))
    r += '<h2>Il tuo meglio</h2><div class="c%s" style="padding:12px 12px 16px">%s<div style="display:flex;justify-content:center;align-items:center;gap:20px;margin-top:12px"><svg width="54" height="62" viewBox="0 0 54 62" style="flex:none"><g transform="translate(-3,-6) scale(1.45)">%s</g></svg><div style="text-align:center"><div class="an" style="font-size:%dpx;color:%s">13.498</div><div style="font:750 %dpx R">passi · 7 set 2026</div></div></div></div></div>' % (k, segmenti(["Giorno", "Settim.", "Mese", "Anno", "Serie"], 0, k, ax), G.bandierina(8, 45, True), 60 if ax else 50, c["rosso"], 25 if ax else 17)
    png(b, A.svg(luce, s, w, alto) + G.f_su(f, alto) + r, w, alto); finestra(b, tel, luce, y, ora, nome)


# --- 4. Impostazioni -----------------------------------------------------------------------------------------------------
REGOLE = ["Un giorno è riuscito se i passi raggiungono l'obiettivo di quel giorno. Oggi non rompe mai la serie.", "Ogni 15 giorni riusciti di fila matura 1 Jolly (nessun limite).", "Se manchi un giorno, un Jolly salva la serie da solo: la serie resta, non aumenta e il conto verso il prossimo Jolly riparte da 0.", "Senza Jolly, un giorno mancato azzera la serie. Il record resta.", "Nessun Jolly viene speso se la serie è a 0."]


def leva(su, c):
    return '<svg width="56" height="34" viewBox="-2 -2 56 34" style="flex:none"><rect width="52" height="29" rx="9" fill="%s" stroke="%s" stroke-width="2.8"/><rect x="%d" y="3" width="23" height="23" rx="6.5" fill="#fff" stroke="%s" stroke-width="2.6"/>%s</svg>' % (F.ROSSO_S if su else c["vuoto"], INK, 26 if su else 3, INK, '<path d="M8,14.5 l4,4.5 l7,-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' if su else "")


def impostazioni(nome, luce="giorno", tel="16", ora="12:40", tagli=(0,), ax=False, regole=False, spento=False):
    w, h, sic, _ = TEL[tel]; su = max(sic - 59, -30); c = PAG[luce]; k = c["k"]; alto = 5200 if ax else 2450; L = w - 32; e = w + 5
    b = tela(luce, w, alto, 138 + su, sic, "impostazioni")
    s = '<g transform="translate(0,%g)"><path d="M-5,136 L%g,122 V160 H-5 Z" fill="%s"/><path d="M-5,133 L%g,119" stroke="%s" stroke-width="12"/><path d="M-5,133 L%g,119" stroke="#fff" stroke-width="6.5"/>' % (su, e, c["fondo"], e, INK, e) + A.tondo(38, 82, "indietro") + G.targa(72, 60, "Impostazioni") + "</g>"
    g = lambda a, z="", v=False: '<div class="g%s"><span>%s</span><span style="display:flex;align-items:center;font-weight:700">%s</span></div>' % (" v" if v else "", a, z)
    carta = lambda *r: '<div class="c%s">%s</div>' % (k, "".join(r)); nota = lambda t: '<p style="color:%s">%s</p>' % (c["tenue"], t)
    pas = lambda n, sotto: '<div class="c%s" style="display:flex;align-items:center;justify-content:space-between;padding:8px 14px 9px">%s<div style="text-align:center"><div class="an" style="font-size:%dpx">%s</div><div style="font:700 %dpx R;opacity:.75">%s</div></div>%s</div>' % (k, G.tondino("meno"), 58 if ax else 42, n, 23 if ax else 14, sotto, G.tondino("piu"))
    r = '<div class="q %s" style="top:%gpx;width:%gpx;color:%s"><h2>Tu</h2>' % ("x" if ax else "", 128 + su, L, c["testo"]) + carta(g("Come ti chiami", "Marta", ax))
    r += "<h3>Come mi rivolgo a te</h3>" + carta(scelta("Al femminile", 1), scelta("Al maschile", 0), scelta("Senza genere", 0)) + nota("Restano su questo iPhone.")
    r += "<h2>Obiettivo giornaliero</h2>" + pas("10.000", "passi") + nota("Vale da oggi. I giorni passati restano valutati con l'obiettivo che avevi allora, quindi la serie non cambia.")
    r += "<h2>Passo per contare i minuti</h2>" + pas("4", "km/h") + nota("Serve a dirti quanti minuti mancano.")
    r += "<h2>Notifiche</h2>" + carta(g("Avvisami la sera", leva(not spento, c)), '<div style="opacity:%g">%s</div>' % (.4 if spento else 1, g("Ora", '<span style="background:#E9DFCB;border-radius:8px;padding:6px 11px">21:30</span>')) if 1 else "") .replace('<div style="opacity', '<div style="border-top:2px dashed rgba(20,20,20,.2);opacity') + nota("Se l'obiettivo non è chiuso: i minuti che ti servono e, se serve, un avviso sulla serie o sul Jolly.")
    r += '<div style="height:12px"></div>' + carta(g("Avvisi di obiettivo e Jolly", leva(0, c))) + nota("Una notifica quando chiudi l'obiettivo (mai di notte) e quando guadagni o usi un Jolly. I pop-up nell'app restano.")
    r += "<h2>Tema</h2>" + segmenti(["Sistema", "Giorno", "Notte", "Orario"], 0, k, ax) + nota("Sistema: il cielo segue l'ora vera, e resta notte se il telefono è in aspetto scuro. Orario: giorno dalle 7 alle 19. Giorno e Notte restano fissi.")
    r += "<h2>Unità di misura</h2>" + segmenti(["Automatiche", "Chilometri", "Miglia"], 1, k, ax) + nota("Automatiche: miglia se il telefono usa le unità di USA o Regno Unito, altrimenti chilometri.")
    rg = '<div style="padding:0 15px 14px">%s</div>' % "".join('<div style="display:flex;gap:9px;font:550 %dpx/1.25 R;margin-top:8px"><svg width="8" height="15" viewBox="0 0 8 15" style="flex:none"><path d="M1,5 L7,4 L7,11 L0,11 Z" fill="%s"/></svg><div>%s</div></div>' % (24 if ax else 15, c["rosso"], t) for t in REGOLE) if regole else ""
    r += "<h2>Serie e Jolly</h2>" + carta(g("Partita il", '<span style="font-weight:600;opacity:.75">29 novembre 2026 · 3 Jolly</span>', ax), g("Come funzionano", G.FRECCIA("M-6,3 L0,-3 L6,3" if regole else G.GIU)), rg)
    r += "<h2>Backup</h2>" + carta(g("Esporta backup", G.FRECCIA(G.ESCE)), g("Importa backup", G.FRECCIA(G.ENTRA))) + nota("Un file con inizio della serie, storico degli obiettivi e impostazioni, da salvare dove vuoi. I passi non ci sono: restano in Salute. Se usi iCloud, una copia si salva anche lì da sola.")
    r += "<h2>Informazioni</h2>" + carta(g("Privacy", G.FRECCIA(G.SU_DX)), g("Supporto", G.FRECCIA(G.SU_DX)), g("Rivedi la presentazione di Slo", G.FRECCIA(G.DX))) + nota("Versione 2.0") + "</div>"
    png(b, A.svg(luce, s, w, alto) + r, w, alto)
    for i, y in enumerate(tagli):
        finestra(b, tel, luce, y, ora, nome + ("" if i == 0 else "-giu%s" % (i if i > 1 else "")))


FERMI = {"testate": testate,
         "4-storico-giorno": lambda: storico("4-storico-giorno"), "4-storico-sera": lambda: storico("4-storico-sera", "sera", ora="19:10"), "4-storico-notte": lambda: storico("4-storico-notte", "notte", ora="22:30", no=True),
         "4-storico-giorno-scelto": lambda: storico("4-storico-giorno-scelto", scelto=-5, frase="Sabato: <b>4.120</b> passi. Ci ha pensato un Jolly."),
         "4-storico-SE": lambda: storico("4-storico-SE", tel="SE"), "4-storico-ProMax": lambda: storico("4-storico-ProMax", tel="PM"), "4-storico-mese": lambda: storico("4-storico-mese", mese=True, y=560),
         "4-storico-notte-giu": lambda: storico("4-storico-notte-giu", "notte", ora="22:31", no=True, y=560), "4-storico-vuoto": lambda: storico("4-storico-vuoto", vuoto=True),
         "4-storico-testo-grande": lambda: storico("4-storico-testo-grande", ax=True), "4-storico-testo-grande-giu": lambda: storico("4-storico-testo-grande-giu", ax=True, y=730),
         "5-impostazioni-giorno": lambda: impostazioni("5-impostazioni-giorno", tagli=(0, 640, 1290), regole=True), "5-impostazioni-notte": lambda: impostazioni("5-impostazioni-notte", "notte", ora="22:30", tagli=(0, 640), spento=True),
         "5-impostazioni-sera": lambda: impostazioni("5-impostazioni-sera", "sera", ora="19:10"), "5-impostazioni-SE": lambda: impostazioni("5-impostazioni-SE", tel="SE"), "5-impostazioni-ProMax": lambda: impostazioni("5-impostazioni-ProMax", tel="PM"),
         "5-impostazioni-testo-grande": lambda: impostazioni("5-impostazioni-testo-grande", ax=True, tagli=(0, 1500))}

if __name__ == "__main__":
    ui.LAVORO = A.OUT + "giro/pagina"
    for n, f in FERMI.items():
        if len(sys.argv) < 2 or any(n.startswith(q) for q in sys.argv[1:]):
            f()
