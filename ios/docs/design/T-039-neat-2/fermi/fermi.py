"""Fermi della 2.0 (T-039): un'immagine per schermata, con le misure e i colori di ../../T-039-neat-2.md.
Uso: python fermi.py [nome ...]     PNG a 2x in /Volumes/SSD/Temp/NEAT/t039/fermi/
Il mondo viene dalle strisce di D2 (t039/mondo) se ci sono, se no dagli strati di T-037; Slo da slo_ferma.py."""
import glob, json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image

B = "/Volumes/SSD/Temp/NEAT/t039/"
OUT, PZ = B + "fermi/", B + "fermi/_pezzi/"
OLD = "/Volumes/SSD/Temp/NEAT/t037-animato/"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
INK = "#141414"
LUCE = {
    "giorno": dict(alto="#FFFBF2", basso="#FDEDD9", prato="#E6E5C4", c1="#FFFEF9", c2="#FFF8EA", c3="#F6ECD8", tenue="#665E53", rosso="#C81B14",
                   su="#141414", sut="#665E53", tratt="#E2D6BE", vuota="#F3E8D2", strati="strati2"),
    "sera": dict(alto="#F7C9A6", basso="#E9A08E", prato="#E3CE9F", c1="#FFFEF9", c2="#FFF8EA", c3="#F6ECD8", tenue="#665E53", rosso="#C81B14",
                 su="#141414", sut="#5A332D", tratt="#E2D6BE", vuota="#F3E8D2", strati="strati_sera"),
    "notte": dict(alto="#141A44", basso="#3E4884", prato="#8798AE", c1="#EFE4CF", c2="#E6D9C0", c3="#DCCDB1", tenue="#564E44", rosso="#A8120C",
                  su="#F3ECDD", sut="#DCDDF0", tratt="#C9B998", vuota="#D3C5A9", strati="strati_notte"),
}
CSS = """
@font-face{font-family:Tondo;src:url(file:///System/Library/Fonts/SFNSRounded.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Tondo;color:#141414;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.a{position:absolute}.r{color:var(--rosso)}.t{color:var(--tenue)}
.carta{background:radial-gradient(120% 90% at 30% 20%,var(--c1) 0%,var(--c2) 60%,var(--c3) 100%);border:2.5px solid #141414;
 box-shadow:0 5px 0 -1px rgba(60,40,20,.12),0 10px 22px rgba(80,50,20,.14)}
.lucido{background:radial-gradient(75% 90% at 32% 12%,#F2483E 0%,#D21F18 48%,#B5150F 100%);border:2.5px solid #141414;box-shadow:0 4px 0 #141414;color:#FFF8EC;position:relative}
.a.lucido{position:absolute}
.lucido:before{content:"";position:absolute;left:7%;top:8%;width:30%;height:34%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.6),rgba(255,255,255,0))}
.btn{height:58px;border-radius:29px;font-size:20px;font-weight:800;display:flex;align-items:center;justify-content:center}
.pic{height:36px;border-radius:18px;font-size:15px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:5px;padding:0 14px;border:2px solid #141414;background:linear-gradient(var(--c1),var(--c3));box-shadow:0 2.5px 0 #141414;white-space:nowrap}
.targ{height:36px;border-radius:18px;font-size:16px;font-weight:700;display:flex;align-items:center;gap:6px;padding:0 13px 0 9px;border:2px solid #141414;background:linear-gradient(var(--c1),var(--c3));white-space:nowrap}
.tondo{width:44px;height:44px;border-radius:22px;border:2.5px solid #141414;background:radial-gradient(circle at 35% 30%,var(--c1),var(--c3));display:grid;place-items:center;box-shadow:0 2.5px 0 #141414}
.bolla{position:absolute;border-radius:24px;padding:13px 18px 14px;font-size:20px;line-height:1.24;font-weight:700;text-wrap:balance}
.coda{position:absolute;bottom:-17px;width:30px;height:19px}
.st{position:absolute;top:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:0 32px;font-size:17px;font-weight:600;color:var(--su)}
.st i{width:25px;height:12px;border-radius:4px;background:var(--su)}
.casa{position:absolute;bottom:8px;left:50%;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:#141414}
h1{font-size:30px;font-weight:800;color:var(--su);letter-spacing:-.01em}
h2{font-size:20px;font-weight:800;color:var(--su);margin:26px 4px 10px}
.nota{font-size:14px;line-height:1.36;color:var(--sut);margin:9px 4px 0;font-weight:500}
.sch{border-radius:22px;overflow:hidden}
.riga{min-height:54px;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:17px;font-weight:600}
.riga+.riga,.sep{border-top:2px dashed var(--tratt)}
.riga .v{color:var(--tenue);font-weight:600}
.int{width:54px;height:32px;border-radius:16px;border:2.5px solid #141414;background:linear-gradient(#B5150F,#D21F18);position:relative;flex:none}
.int:after{content:"";position:absolute;right:1px;top:1px;width:25px;height:25px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#F1E6D0);border:2px solid #141414}
.int.no{background:var(--vuota)}.int.no:after{right:auto;left:1px}
.pm{width:48px;height:48px;border-radius:50%;border:2.5px solid #141414;background:radial-gradient(circle at 35% 30%,var(--c1),var(--c3));box-shadow:0 3px 0 #141414;display:grid;place-items:center;font-size:29px;font-weight:700;line-height:1}
.schede{display:flex;height:44px;border-radius:22px;border:2.5px solid #141414;background:var(--vuota);padding:2px;gap:2px}
.schede span{flex:1;border-radius:18px;display:grid;place-items:center;font-size:15px;font-weight:700;color:#3a342c}
.schede .si{background:linear-gradient(#DE2A22,#B5150F);color:#FFF8EC}
.o{width:26px;height:26px;border-radius:50%;border:2.5px solid #141414;background:radial-gradient(circle at 35% 30%,#fff,#F1E6D0);display:grid;place-items:center;flex:none}
.o.si:after{content:"";width:14px;height:14px;border-radius:50%;background:radial-gradient(circle at 35% 25%,#F2564E,#B5150F)}
.num{font-variant-numeric:tabular-nums;letter-spacing:-.02em}
#fine{height:1px;background:#f0f}
"""
CODA = '<svg class="coda" style="left:%dpx" viewBox="0 0 30 19"><path d="M1,0 C6,8 4,14 2,18 C12,15 20,9 27,0" fill="var(--c3)" stroke="#141414" stroke-width="2.5" stroke-linejoin="round"/><rect x="0" y="-3" width="30" height="4.2" fill="var(--c3)"/></svg>'
I = lambda d, s=22, w=2.6: '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="#141414" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (s, s, w, d)
IC = dict(storico=I('<path d="M5 19V12M12 19V5M19 19V9"/>'), imp=I('<path d="M4 8H20M4 16H20"/><circle cx="9" cy="8" r="2.6" fill="#FFF8EA"/><circle cx="15" cy="16" r="2.6" fill="#FFF8EA"/>'),
          ind=I('<path d="M14.5 5L8 12L14.5 19"/>'), av=I('<path d="M9.5 5L16 12L9.5 19"/>', 18), dx=I('<path d="M9 6L15 12L9 18"/>', 17), giu=I('<path d="M6 9L12 15L18 9"/>', 17),
          fuori=I('<path d="M7 17L17 7M9 7H17V15"/>', 17), su=I('<path d="M12 15V4M8 8L12 4L16 8M5 13V20H19V13"/>', 19), dentro=I('<path d="M12 4V15M8 11L12 15L16 11M5 13V20H19V13"/>', 19))


def band(h, colore="rosso"):
    """Bandierina disegnata (icona): per l'app l'immagine arriva da D3."""
    f = {"rosso": "url(#bg)", "bianca": "#FFF8EA"}[colore]
    return ('<svg width="%d" height="%d" viewBox="0 0 40 60" style="display:block"><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EE4A40"/><stop offset="1" stop-color="#B5150F"/></linearGradient></defs>'
            '<path d="M9 8 C18 3 26 12 38 8 V28 C26 32 18 23 9 28Z" fill="%s" stroke="#141414" stroke-width="2.6" stroke-linejoin="round"/><rect x="5" y="4" width="5" height="54" rx="2.5" fill="#FBF4E4" stroke="#141414" stroke-width="2.2"/></svg>' % (h * 40 / 60, h, f))


JOLLY = ('<svg width="%d" height="%d" viewBox="0 0 48 48" style="display:block"><defs><radialGradient id="jj" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#FF7468"/><stop offset=".45" stop-color="#D21F18"/><stop offset="1" stop-color="#9E120C"/></radialGradient></defs>'
         '<circle cx="24" cy="24" r="21.5" fill="url(#jj)" stroke="#141414" stroke-width="3"/><circle cx="24" cy="24" r="16.5" fill="none" stroke="#FFF8EA" stroke-width="1.6" stroke-dasharray="2.6 3.4" stroke-linecap="round"/>'
         '<path d="M24 12.5l3.5 7.2 7.9 1.1-5.7 5.5 1.4 7.9-7.1-3.8-7.1 3.8 1.4-7.9-5.7-5.5 7.9-1.1z" fill="#FFF8EA" stroke="#141414" stroke-width="2" stroke-linejoin="round"/><ellipse cx="17" cy="10.5" rx="6" ry="2.6" fill="#fff" opacity=".55" transform="rotate(-28 17 10.5)"/></svg>')
SASSO = '<svg width="38" height="28" viewBox="0 0 38 28" style="display:block"><defs><radialGradient id="ss" cx=".35" cy=".2" r="1"><stop offset="0" stop-color="#F4EDE0"/><stop offset="1" stop-color="#B8AA95"/></radialGradient></defs><path d="M3 25C1 14 9 3 19 3S37 13 35 25C35 27 3 27 3 25Z" fill="url(#ss)" stroke="#141414" stroke-width="2.6"/></svg>'


class Tel:
    """Un telefono: misure, aree sicure, k."""
    def __init__(s, W=393, H=852, su=59, giu=34):
        s.W, s.H, s.su, s.giu, s.k = W, H, su, giu, W / 393
        s.piedi = H - max(giu, 12) - 178 * s.k


BASE = Tel()


def img(f, x, y, w, h=None, extra=""):
    return '<img class="a" src="file://%s" style="left:%.2fpx;top:%.2fpx;width:%.2fpx;%s%s">' % (f, x, y, w, "height:%.2fpx;" % h if h else "", extra)


def slo(t, posa, luce, x=131, piedi=None, sc=1.0):
    z = t.k * sc
    return img(PZ + "slo_%s_%s.png" % (posa, luce), x * t.k - 120 * z, (piedi or t.piedi) - 236 * z, 240 * z)


def cielo(luce):
    l = LUCE[luce]
    return "linear-gradient(%s 0%%,%s 62%%)" % (l["alto"], l["basso"])


def stelle(t):
    r = np.random.RandomState(4)
    return "".join('<div class="a" style="left:%.0fpx;top:%.0fpx;width:%.1fpx;height:%.1fpx;border-radius:50%%;background:#FFF6DA;opacity:%.2f"></div>' % (
        r.uniform(10, t.W - 10), r.uniform(.15, .55) * t.H, d, d, r.uniform(.4, 1)) for d in r.uniform(2, 4, 26))


def orme(t, da, a, scroll):
    """Orme rosse sulla strada fatta (due file sfalsate, una coppia ogni 26 punti)."""
    o, x = "", da
    n = 0
    while x < a:
        X, y = (x - scroll) * t.k, t.piedi + (-4 if n % 2 else 5) * t.k
        if -20 < X < t.W + 20:
            o += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#D8262B" stroke="#8E130E" stroke-width=".8"/>' % (X, y, 5.4 * t.k, 2.9 * t.k)
            for d in (-2.6, 0, 2.6):
                o += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#D8262B"/>' % (X + 7.6 * t.k, y + d * t.k, 1.25 * t.k)
        x += 13
        n += 1
    return '<svg class="a" style="left:0;top:0" width="%d" height="%d">%s</svg>' % (t.W, t.H, o)


def mondo(t, luce, p, tappe=(), fatta=True, guarda=0.0, bandiera=True):
    """Il mondo a frazione p dell'obiettivo (piu' `guarda` punti col dito)."""
    l, k = LUCE[luce], t.k
    h = '<div class="a" style="inset:0;background:%s"></div>' % cielo(luce)
    if luce == "notte":
        h += stelle(t) + img(OLD + "strati_notte/luna.png", 306 * k, t.piedi - 415 * k, 60 * k)
    if os.path.exists(B + "mondo/mondo.json"):
        import mondo_d2
        return h + mondo_d2.strati(t, luce, p, tappe, guarda) + (orme(t, 78, 131 + 1572 * p - 34, 1572 * p + guarda) if fatta and p > 0 and not mondo_d2.ORME else "")
    # strati di T-037 finche' non ci sono le strisce: stessa resa, strada piu' corta
    d, J = OLD + l["strati"] + "/", json.load(open(OLD + l["strati"] + "/strati.json"))["strati"]
    s = min(480, {0: 0, .25: 299}.get(p, 444 if p >= 1 else 40 + 330 * p)) + guarda
    Y = lambda y: t.piedi + (y - 626) * k
    for i, (x, y) in enumerate(((60, 350), (300, 268), (215, 392))):
        q = J["nuvola_%d" % (i + 1)]
        h += img(d + q["file"], (x - 70) * k, Y(y) - q["h"] / 2 * k, q["w"] * k)
    for n in ("colline_lontane", "colline_vicine", "primo_piano", "bandiera", "bandierina", "fiori_1", "fiori_2", "fiori_3", "fiori_4"):
        q = J[n]
        h += img(d + q["file"], (q["x"] - s * q["f"]) * k, Y(q["y"]), q["w"] * k, extra="filter:grayscale(1) brightness(2.6);" if n == "bandierina" and .25 not in tappe else "")
    h += '<div class="a" style="left:0;right:0;top:%.0fpx;bottom:0;background:%s"></div>' % (Y(760), l["prato"])
    return h + (orme(t, 78, 131 + s - 34, s) if fatta and p > 0 else "")


def alto(t, serie=22, jolly=3):
    return ('<div class="a" style="left:16px;right:16px;top:%dpx;display:flex;gap:8px;align-items:center"><div class="targ">%s%d giorni</div><div class="targ">%sJolly %d</div>'
            '<div style="flex:1"></div><div class="tondo">%s</div><div class="tondo">%s</div></div>' % (t.su + 8, band(24), serie, JOLLY % (22, 22), jolly, IC["storico"], IC["imp"]))


def bolla(t, testo, largo=None, x=16, piedi=None, sc=1.0, coda=None, extra=""):
    top = (piedi or t.piedi) - 176 * t.k * sc
    return '<div class="bolla carta" style="left:%dpx;max-width:%dpx;bottom:%.0fpx;%s">%s%s</div>' % (x, largo or t.W - 32, t.H - top + 20, extra, testo, CODA % (coda or 131 * t.k - x - 4))


def barra(p, tappe=(.25, .5, .75), L=325):
    h = '<div style="position:relative;height:26px;width:100%"><div class="a" style="left:0;right:12px;top:9px;height:14px;border-radius:7px;border:2.5px solid #141414;background:var(--vuota);overflow:hidden">'
    h += '<div style="width:%.1f%%;height:100%%;background:linear-gradient(#EE4A40,#C81B14)"></div></div>' % (min(p, 1) * 100)
    for q in tappe:
        h += '<div class="a" style="left:calc((100%% - 12px)*%.4f - 9px);top:7px;width:18px;height:18px;border-radius:50%%;border:2.5px solid #141414;background:%s"></div>' % (
            q, "radial-gradient(circle at 35% 25%,#F2564E,#B5150F)" if p >= q else "radial-gradient(circle at 35% 30%,#fff,#F1E6D0)")
    return h + '<div class="a" style="right:-4px;top:-5px">%s</div></div>' % band(32, "rosso" if p >= 1 else "bianca")


def giornata(t, passi, ob, sotto, p, bott="Guarda avanti", fr="av", tappe=(.25, .5, .75)):
    b = '<div class="pic">%s%s%s</div>' % (IC["ind"].replace('"22"', '"18"') if fr == "ind" else "", bott, IC["av"] if fr == "av" else "")
    return ('<div class="a carta" style="left:16px;right:16px;bottom:%dpx;height:136px;border-radius:24px;padding:12px 16px 12px">'
            '<div style="display:flex;justify-content:space-between;align-items:flex-start"><div style="white-space:nowrap"><span class="num" style="font-size:34px;font-weight:800;line-height:40px">%s</span>'
            '<span style="font-size:17px;font-weight:700"> passi</span></div>%s</div>'
            '<div style="margin-top:4px">%s</div><div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;margin-top:9px"><span class="t">su %s</span><span>%s</span></div></div>' % (
                max(t.giu, 12), passi, b, barra(p, tappe), ob, sotto))


def home(t, luce, p, frase, passi, sotto, posa="ferma", ob="10.000", tappe=(), extra="", torna=False, **kw):
    h = mondo(t, luce, p, tappe, **kw)
    if not torna:
        h += extra + slo(t, posa, luce) + (bolla(t, frase) if frase else "")
    h += '<div class="st" style="height:%dpx">%s</div>' % (t.su + (0 if t.su < 30 else -5), "<span>9:41</span><i></i>") + alto(t)
    h += giornata(t, passi, ob, sotto, p, *(("Torna da Slo", "ind") if torna else ()))
    return h + ('<div class="casa"></div>' if t.giu else "")


def coriandoli(t, n=60, seme=3, y1=.62):
    r = np.random.RandomState(seme)
    h = ""
    for i in range(n):
        c = ("#D8262B", "#FFF8EA", "#A8CC6C", "#F2B53C", "#D8262B")[i % 5]
        w, hh = ((9, 14), (10, 10))[i % 2]
        h += '<div class="a" style="left:%.0fpx;top:%.0fpx;width:%dpx;height:%dpx;border-radius:%s;border:1.8px solid #141414;background:%s;transform:rotate(%.0fdeg)"></div>' % (
            r.uniform(0, t.W - 10), r.uniform(.02, y1) * t.H, w, hh, "50%" if i % 4 == 1 else "3px", c, r.uniform(0, 180))
    return h


def festa(luce, posa, titolo, righe, bott, sopra="", cori=True):
    t = BASE
    h = mondo(t, luce, 1 if cori == 1 else .5, (.25, .5, .75))
    if cori:
        h += coriandoli(t, 60 if cori == 1 else 34)
    h += slo(t, posa, luce, 196.5, sc=1.25) + sopra
    h += '<div class="a carta" style="left:20px;right:20px;top:92px;border-radius:28px;padding:22px 20px 24px;text-align:center"><div style="font-size:32px;font-weight:800;line-height:1.12;text-wrap:balance">%s</div>%s</div>' % (titolo, righe)
    h += '<div class="a lucido btn" style="left:24px;right:24px;bottom:58px">%s</div><div class="casa"></div>' % bott
    return h


R_ = lambda x, s=19, w=700, c="", m=10: '<div class="%s" style="font-size:%dpx;font-weight:%d;line-height:1.28;margin-top:%dpx;text-wrap:balance">%s</div>' % (c, s, w, m, x)


def sez(titolo, *pezzi):
    return "<h2>%s</h2>%s" % (titolo, "".join(pezzi))


def sch(*r, stile=""):
    return '<div class="carta sch" style="%s">%s</div>' % (stile, "".join(r))


riga = lambda a, b="": '<div class="riga"><span>%s</span>%s</div>' % (a, b)
v = lambda x: '<span class="v">%s</span>' % x
nota = lambda x: '<p class="nota">%s</p>' % x
schede = lambda voci, si: '<div class="schede">%s</div>' % "".join('<span class="%s">%s</span>' % ("si" if i == si else "", x) for i, x in enumerate(voci))
passo_ = lambda n, u: '<div style="display:flex;align-items:center;justify-content:space-between;padding:12px 16px 14px"><div class="pm">−</div><div style="text-align:center"><div class="num" style="font-size:36px;font-weight:800;line-height:1.1">%s</div><div class="t" style="font-size:15px;font-weight:600">%s</div></div><div class="pm">+</div></div>' % (n, u)


def pagina_lunga(titolo, corpo, destra=""):
    return ('<div class="st" style="height:54px"><span>9:41</span><i></i></div><div style="padding:67px 16px 44px"><div style="display:flex;align-items:center;gap:12px;height:44px">'
            '<div class="tondo">%s</div><h1 style="flex:1">%s</h1>%s</div>%s</div><div id="fine"></div>' % (IC["ind"], titolo, destra, corpo))


def impostazioni():
    regole = "".join('<div style="display:flex;gap:9px;margin-top:8px"><span class="r" style="font-weight:800">•</span><span>%s</span></div>' % x for x in (
        "Un giorno è riuscito se i passi raggiungono l'obiettivo di quel giorno. Oggi non rompe mai la serie.", "Ogni 15 giorni riusciti di fila matura 1 Jolly (nessun limite).",
        "Se manchi un giorno, un Jolly salva la serie da solo: la serie resta, non aumenta e il conto verso il prossimo Jolly riparte da 0.",
        "Senza Jolly, un giorno mancato azzera la serie. Il record resta.", "Nessun Jolly viene speso se la serie è a 0."))
    opz = lambda x, si: '<div class="riga" style="justify-content:flex-start"><span class="o %s"></span><span>%s</span></div>' % ("si" if si else "", x)
    c = sez("Tu", sch(riga("Come ti chiami", '<span style="font-weight:700">Marta</span>')),
            '<div class="nota" style="font-size:16px;font-weight:700;margin:16px 4px 8px;color:var(--su)">Come mi rivolgo a te</div>', sch(opz("Al femminile", 1), opz("Al maschile", 0), opz("Senza genere", 0)), nota("Restano su questo iPhone."))
    c += sez("Obiettivo giornaliero", sch(passo_("10.000", "passi")), nota("Vale da oggi. I giorni passati restano valutati con l'obiettivo che avevi allora, quindi la serie non cambia."))
    c += sez("Passo per contare i minuti", sch(passo_("4", "km/h")), nota("Serve a dirti quanti minuti mancano."))
    c += sez("Notifiche", sch(riga("Avvisami la sera", '<span class="int"></span>'), riga("Ora", '<span class="pic" style="box-shadow:none">20:30</span>')),
             nota("Se l'obiettivo non è chiuso: i minuti che ti servono e, se serve, un avviso sulla serie o sul Jolly."),
             '<div style="height:14px"></div>', sch(riga("Avvisi di obiettivo e Jolly", '<span class="int"></span>')), nota("Una notifica quando chiudi l'obiettivo (mai di notte) e quando guadagni o usi un Jolly. I pop-up nell'app restano."))
    c += sez("Tema", schede(("Sistema", "Giorno", "Notte", "Orario"), 0), nota("Sistema: giorno con l'aspetto chiaro del telefono, notte con quello scuro. Orario: giorno dalle 7 alle 19."))
    c += sez("Unità di misura", schede(("Automatiche", "Chilometri", "Miglia"), 0), nota("Automatiche: miglia se il telefono usa le unità di USA o Regno Unito, altrimenti chilometri."))
    c += sez("Serie e Jolly", sch(riga("Partita il", v("8 ottobre 2026 · 3 Jolly")), '<div class="sep">' + riga("Come funzionano", IC["giu"]) + '<div style="padding:0 16px 16px;font-size:15px;line-height:1.36;font-weight:500">' + regole + "</div></div>"))
    c += sez("Backup", sch(riga("Esporta backup", IC["su"]), riga("Importa backup", IC["dentro"])), nota("Un file con inizio della serie, storico degli obiettivi e impostazioni, da salvare dove vuoi. I passi non ci sono: restano in Salute. Se usi iCloud, una copia si salva anche lì da sola."))
    c += sez("Informazioni", sch(riga("Privacy", IC["fuori"]), riga("Supporto", IC["fuori"]), riga("Rivedi la presentazione di Slo", IC["dx"])), nota("Versione 2.0"))
    return pagina_lunga("Impostazioni", c)


GIORNI = [("Mer", 1), ("Gio", 1), ("Ven", 1), ("Sab", 0), ("Dom", 2), ("Lun", 1), ("Oggi", 3)]


def strada_giorni(luce, scelto=3):
    """Testata dello Storico: 280 punti, un giorno ogni 62, oggi a destra con Slo."""
    l, t = LUCE[luce], Tel(393, 280, 0, 0)
    t.piedi = 218
    J, d = json.load(open(OLD + l["strati"] + "/strati.json"))["strati"], OLD + l["strati"] + "/"
    h = '<div style="position:relative;height:280px;margin:10px -16px 0;overflow:hidden">'
    for n, f in (("colline_lontane", 40), ("colline_vicine", 190)):
        q = J[n]
        h += img(d + q["file"], -f, 208 - (626 - q["y"]) * .72, q["w"] * .72)
    h += '<div class="a" style="left:0;right:0;top:142px;bottom:0;background:linear-gradient(%s,%s 60px)"></div>' % ({"giorno": "#D3DEAC", "sera": "#D8CB84", "notte": "#6F8D9B"}[luce], l["prato"])
    h += '<div class="a" style="left:-4px;right:-4px;top:194px;height:36px;background:%s;border:2.5px solid #141414;border-width:2.5px 0"></div>' % {"giorno": "#F3E3BB", "sera": "#EBC68F", "notte": "#8D93A8"}[luce]
    for i, (g, s) in enumerate(GIORNI):
        x = 12 + i * 52 if i < 6 else 344
        if s in (0, 1):
            h += '<div class="a" style="left:%dpx;top:137px">%s</div>' % (x + 4, band(62, "rosso" if s else "bianca"))
        if s == 2:
            h += '<div class="a" style="left:%dpx;top:172px">%s</div>' % (x - 5, SASSO)
        if i == scelto:
            h += '<div class="a" style="left:%dpx;top:129px;width:54px;height:78px;border-radius:27px;border:3px dashed %s"></div>' % (x - 6, l["rosso"] if luce != "notte" else "#FFD9C8")
        h += '<div class="a" style="left:%dpx;top:244px;width:56px;text-align:center;font-size:15px;font-weight:%d;color:%s">%s</div>' % (x - 12, 800 if i in (scelto, 6) else 600, "#141414", g)
    h += slo(t, "ferma", luce, 355, 214, .5)
    h += '<div class="bolla carta" style="left:16px;bottom:176px;max-width:330px;font-size:18px">Sabato: <span class="r">8.120</span> passi, fino al ponte.%s</div>' % (CODA % (12 + scelto * 52 - 6))
    return h + "</div>"


def grafico(luce):
    l = LUCE[luce]
    dati = [("L", 10240), ("M", 11870), ("M", 10410), ("G", 12033), ("V", 10025), ("S", 8120), ("D", 5400)]
    H, mx = 150, 12500
    h = '<svg width="329" height="196" viewBox="0 0 329 196" style="display:block;margin-top:14px"><defs><linearGradient id="br" x1="0" x2="1"><stop offset="0" stop-color="#EE4A40"/><stop offset="1" stop-color="#B5150F"/></linearGradient><linearGradient id="bc" x1="0" x2="1"><stop offset="0" stop-color="#FFFDF6"/><stop offset="1" stop-color="#E4D6BC"/></linearGradient></defs>'
    for i, (g, n) in enumerate(dati):
        a = n / mx * H
        x = 4 + i * 46.5
        h += '<rect x="%.1f" y="%.1f" width="32" height="%.1f" rx="9" fill="%s" stroke="#141414" stroke-width="2.5"/>' % (x, 166 - a, a, "url(#br)" if n >= 10000 else "url(#bc)")
        h += '<text x="%.1f" y="188" text-anchor="middle" font-size="15" font-weight="700" font-family="Tondo" fill="%s">%s</text>' % (x + 16, "#141414" if i == 6 else l["tenue"], g)
    y = 166 - 10000 / mx * H
    h += '<path d="M0 %.1fH329" stroke="#141414" stroke-width="2.2" stroke-dasharray="1 6" stroke-linecap="round"/>' % y
    return h + '<rect x="262" y="%.1f" width="64" height="24" rx="12" fill="%s" stroke="#141414" stroke-width="2"/><text x="294" y="%.1f" text-anchor="middle" font-size="14" font-weight="700" font-family="Tondo">10.000</text></svg>' % (y - 30, l["c2"], y - 13)


def storico(luce="giorno"):
    tit = lambda x: '<div class="t" style="font-size:15px;font-weight:700">%s</div>' % x
    c = strada_giorni(luce) + '<div style="height:14px"></div>'
    c += ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px"><div class="carta sch" style="padding:13px 16px">%s<div style="display:flex;align-items:baseline;gap:6px"><span class="num r" style="font-size:44px;font-weight:800;line-height:1.1">22</span><b style="font-size:17px">giorni</b></div></div>'
          '<div class="carta sch" style="padding:13px 16px">%s<div style="display:flex;align-items:baseline;gap:6px"><span class="num" style="font-size:44px;font-weight:800;line-height:1.1">41</span><b style="font-size:17px">giorni</b></div></div></div>' % (tit("Serie"), tit("Serie più lunga")))
    tac = "".join('<i style="flex:1;height:14px;border-radius:5px;border:2px solid #141414;background:%s"></i>' % ("linear-gradient(#EE4A40,#C81B14)" if i < 7 else "var(--vuota)") for i in range(15))
    c += '<div class="carta sch" style="padding:14px 16px 16px;margin-top:12px"><div style="display:flex;align-items:center;gap:12px">%s<div style="flex:1"><div style="font-size:18px;font-weight:800">Prossimo Jolly tra <span class="r">8</span> giorni</div><div class="t" style="font-size:15px;font-weight:600">Jolly pronti: 3</div></div></div><div style="display:flex;gap:3px;margin-top:12px">%s</div></div>' % (JOLLY % (44, 44), tac)
    c += "<h2>I tuoi passi</h2>" + '<div class="carta sch" style="padding:14px 14px 16px">%s<div style="height:8px"></div>%s' % (schede(("Settimana", "Mese", "Anno", "Sempre"), 0), schede(("Passi", "Chilometri"), 0))
    c += '<div style="display:flex;align-items:center;justify-content:space-between;margin-top:10px"><div class="tondo" style="box-shadow:none;border-color:transparent;background:none">%s</div><b style="font-size:18px">14 – 20 dicembre</b><div class="tondo" style="opacity:.3;box-shadow:none;border-color:transparent;background:none">%s</div></div>' % (IC["ind"], IC["av"].replace('"18"', '"22"'))
    c += '<div style="text-align:center"><div class="num" style="font-size:52px;font-weight:800;line-height:1.05">68.098</div><div class="t" style="font-size:16px;font-weight:700">passi</div></div>%s<div class="sep" style="margin-top:12px;padding-top:12px;display:flex;justify-content:space-between;font-size:17px;font-weight:600"><span class="t">Media al giorno</span><b>9.728 passi</b></div></div>' % grafico(luce)
    c += "<h2>Il tuo meglio</h2>" + '<div class="carta sch" style="padding:14px 14px 20px">%s<div style="text-align:center;margin-top:16px;display:flex;justify-content:center;gap:16px;align-items:center">%s<div><div class="num r" style="font-size:52px;font-weight:800;line-height:1.05">21.480</div><div style="font-size:17px;font-weight:700">passi · <span class="t">14 novembre 2026</span></div></div></div></div>' % (
        schede(("Giorno", "Settim.", "Mese", "Anno", "Serie"), 0), band(74))
    return pagina_lunga("La strada fatta", c)


def widget(luce="giorno"):
    l = LUCE[luce]

    def strada(W, H, x, p, sc, y):
        t = Tel(W, H, 0, 0); t.k = 1; t.piedi = y
        q = json.load(open(OLD + l["strati"] + "/strati.json"))["strati"]["colline_vicine"]
        h = img(OLD + l["strati"] + "/colline_vicine.png", -20, y - 9 - (600 - q["y"]) * .42, q["w"] * .42)
        h += '<div class="a" style="left:-4px;right:-4px;top:%dpx;height:80px;background:%s"></div>' % (y - 36, l["prato"])
        h += '<div class="a" style="left:-4px;right:-4px;top:%dpx;height:16px;background:%s;border:2px solid #141414"></div>' % (y - 9, {"giorno": "#F3E3BB", "sera": "#EBC68F", "notte": "#8D93A8"}[luce])
        o = '<svg class="a" style="left:0;top:0" width="%d" height="%d">' % (W, H)
        for i in range(int((x - 16) / 9)):
            o += '<ellipse cx="%d" cy="%d" rx="3" ry="1.7" fill="#D8262B"/>' % (4 + i * 9, y + (-3 if i % 2 else 2))
        return h + o + "</svg>" + '<div class="a" style="right:8px;top:%dpx">%s</div>' % (y - 50, band(48, "bianca")) + slo(t, "ferma", luce, x, y, sc)
    box = lambda x, y, W, H, c: '<div class="a" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:24px;overflow:hidden;background:%s;box-shadow:0 10px 26px rgba(0,0,0,.25)">%s</div>' % (x, y, W, H, cielo(luce), c)
    tx = lambda s: '<div class="a" style="left:14px;top:11px;color:%s">%s</div>' % (l["su"], s)
    n = '<div class="num" style="font-size:27px;font-weight:800;line-height:1.1;white-space:nowrap">3.465 <span style="font-size:15px">passi</span></div>'
    h = '<div class="a" style="inset:0;background:linear-gradient(160deg,#8FA6BE,#C9B9A6)"></div>'
    h += box(27, 90, 158, 158, tx(n + '<div style="font-size:13px;font-weight:600;color:%s;line-height:1.2">su 10.000</div>' % l["sut"]) + strada(158, 158, 58, .35, .42, 140))
    h += box(27, 290, 338, 158, tx(n.replace("27px", "32px") + '<div style="font-size:15px;font-weight:600;color:%s">su 10.000</div>' % l["sut"]) + '<div class="a" style="right:14px;top:14px;font-size:15px;font-weight:700;color:%s">65 min alla bandierina</div>' % l["su"] + strada(338, 158, 122, .35, .46, 140))
    lk = '<div class="a" style="left:%dpx;top:520px;width:%dpx;height:%dpx;color:#fff;%s">%s</div>'
    h += '<div class="a" style="left:0;right:0;top:490px;height:150px;background:#2A3242"></div>'
    h += lk % (40, 76, 76, "", '<svg width="76" height="76" viewBox="0 0 76 76"><circle cx="38" cy="38" r="33" fill="rgba(255,255,255,.14)" stroke="rgba(255,255,255,.35)" stroke-width="7"/><circle cx="38" cy="38" r="33" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-dasharray="72 300" transform="rotate(-90 38 38)"/><text x="38" y="45" text-anchor="middle" font-family="Tondo" font-weight="800" font-size="19" fill="#fff">3.465</text></svg>')
    h += lk % (150, 172, 76, "", '<div class="num" style="font-size:24px;font-weight:800;line-height:1.1">3.465 passi</div><div style="font-size:15px;font-weight:600">65 min alla bandierina</div><div style="height:9px;border-radius:5px;background:rgba(255,255,255,.3);margin-top:7px"><div style="width:35%;height:9px;border-radius:5px;background:#fff"></div></div>')
    return h


def splash(luce="giorno"):
    t = BASE
    h = mondo(t, luce, 0, fatta=False)
    d = OLD + ("strati_notte" if luce == "notte" else "strati2") + "/tessera_%s.png"
    for i, c in enumerate("NEAT"):
        h += img(d % c, (66.0, 152.5, 239.0, 325.5)[i] - 50, t.piedi + 6 - 170, 100)
    return h + '<div class="casa"></div>'


r = lambda x: '<span class="r">%s</span>' % x
F = {
    "home-1-mattina": lambda: (BASE, "giorno", home(BASE, "giorno", 0, "Buongiorno, Marta! La prima tappa è la panchina, a %s passi." % r("2.500"), "0", "159 min alla bandierina", "saluta")),
    "home-2-a-meta-strada": lambda: (BASE, "giorno", home(BASE, "giorno", .38, "La fontana: mancano %s passi." % r("1.200"), "3.800", "62 min alla bandierina", "cammina", tappe=(.25,))),
    "home-3-tappa-presa": lambda: (BASE, "giorno", home(BASE, "giorno", .25, "%s Un quarto di strada è fatto." % r("La panchina!"), "2.500", "75 min alla bandierina", "felice", tappe=(.25,))),
    "home-4-bandierina": lambda: (BASE, "giorno", home(BASE, "giorno", 1, "%s Sei stata brava, Marta." % r("Bandierina presa!"), "10.240", "Obiettivo raggiunto", "esulta", tappe=(.25, .5, .75), extra=coriandoli(BASE, 40, 5, .5))),
    "home-5-sera": lambda: (BASE, "sera", home(BASE, "sera", .78, "Un giretto prima di cena? Bastano %s minuti." % r("22"), "7.800", "22 min alla bandierina", "ferma", tappe=(.25, .5, .75))),
    "home-6-notte": lambda: (BASE, "notte", home(BASE, "notte", .68, "Buonanotte, Marta. A domani.", "6.800", "32 min alla bandierina", "dorme", tappe=(.25, .5))),
    "home-7-guarda-avanti": lambda: (BASE, "giorno", home(BASE, "giorno", .38, "", "3.800", "62 min alla bandierina", tappe=(.25,), torna=True, guarda=290)),
    "home-8-senza-dati": lambda: (BASE, "giorno", senza_dati(BASE)),
    "home-SE": lambda: (SE, "giorno", home(SE, "giorno", .38, "La fontana: mancano %s passi." % r("1.200"), "3.800", "62 min alla bandierina", "cammina", tappe=(.25,))),
    "home-ProMax": lambda: (PM, "giorno", home(PM, "giorno", .38, "La fontana: mancano %s passi." % r("1.200"), "3.800", "62 min alla bandierina", "cammina", tappe=(.25,))),
    "storico": lambda: (Tel(393, 2600), "giorno", storico()),
    "storico-notte": lambda: (Tel(393, 2600), "notte", storico("notte")),
    "impostazioni": lambda: (Tel(393, 3400), "giorno", impostazioni()),
    "impostazioni-notte": lambda: (Tel(393, 3400), "notte", impostazioni()),
    "festa-1-obiettivo": lambda: (BASE, "giorno", festa("giorno", "esulta", "Bandierina presa!", '<div class="num r" style="font-size:60px;font-weight:800;line-height:1.1;margin-top:6px">10.240</div>' + R_("passi su 10.000", 18, 700, "t", 0) + R_("23 giorni di fila", 20), "Evviva!", cori=1)),
    "festa-2-jolly-guadagnato": lambda: (BASE, "giorno", festa("giorno", "felice", "Un Jolly per te!", GETT + R_("30 giorni di fila, e questo è il premio.") + R_("Se salti un giorno, salva la serie.", 17, 600, "t") + R_("Ora ne hai %s." % r("4"), 19), "Grazie, Slo!", cori=2)),
    "festa-3-jolly-usato": lambda: (BASE, "sera", festa("sera", "saluta", "Ci ha pensato un Jolly.", GETT + R_("Ieri la bandierina era lontana, ma la serie di %s giorni è salva." % r("22")) + R_("Te ne restano 2.", 17, 600, "t"), "Grazie, Slo!", cori=0)),
    "festa-4-jolly-regalo": lambda: (BASE, "notte", festa("notte", "felice", "Un regalo per te!", GETT + R_("È Natale: questo Jolly te lo offro io.") + R_("Vale come gli altri.", 17, 600, "t"), "Grazie, Slo!", cori=2)),
    "widget": lambda: (Tel(393, 660), "giorno", widget()), "widget-notte": lambda: (Tel(393, 660), "notte", widget("notte")),
    "splash": lambda: (BASE, "giorno", splash()), "splash-notte": lambda: (BASE, "notte", splash("notte")),
}
SE, PM = Tel(375, 667, 20, 0), Tel(440, 956, 62, 34)
GETT = '<div style="display:grid;place-items:center;margin-top:12px">%s</div>' % (JOLLY % (76, 76))


def senza_dati(t):
    h = mondo(t, "giorno", 0, fatta=False) + slo(t, "ferma", "giorno") + bolla(t, "Non riesco a vedere i tuoi passi.")
    h += '<div class="st" style="height:54px"><span>9:41</span><i></i></div>' + alto(t)
    h += '<div class="a carta" style="left:16px;right:16px;bottom:%dpx;height:136px;border-radius:24px;padding:14px 16px;text-align:center"><div style="font-size:16px;font-weight:700">Salute → Condivisione → App → NEAT</div><div class="lucido btn" style="margin-top:14px">Apri Impostazioni</div></div><div class="casa"></div>' % t.giu
    return h


def scatta(nome, tmp):
    t, luce, corpo = F[nome]()
    l = LUCE[luce]
    var = ";".join("--%s:%s" % (k, l[k]) for k in ("c1", "c2", "c3", "tenue", "rosso", "su", "sut", "tratt", "vuota"))
    f = "%s/%s.html" % (tmp, nome)
    open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s</style><body style="width:%dpx;height:%dpx;background:%s;%s">%s' % (CSS, t.W, t.H, cielo(luce) if t.H < 1000 else "linear-gradient(%s 0,%s 900px)" % (l["alto"], l["basso"]), var, corpo))
    p = OUT + nome + ".png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--allow-file-access-from-files", "--user-data-dir=%s/p_%s" % (tmp, nome),
                    "--force-device-scale-factor=2", "--window-size=%d,%d" % (max(500, t.W), t.H), "--screenshot=" + p, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True, timeout=90)
    im = Image.open(p).convert("RGB")
    H = im.height
    if t.H > 1000:                                          # pagina lunga: si taglia alla riga magenta della fine
        a = np.asarray(im)[:, 20]
        H = int(np.where((a[:, 0] > 240) & (a[:, 1] < 20) & (a[:, 2] > 240))[0][0])
    im.crop((0, 0, t.W * 2, H)).save(p)
    return nome


if __name__ == "__main__":
    tmp = tempfile.mkdtemp(dir=B)
    try:
        nomi = [n for n in F if not sys.argv[1:] or any(n.startswith(a) for a in sys.argv[1:])]
        with ThreadPoolExecutor(5) as ex:
            print(*ex.map(lambda n: scatta(n, tmp), nomi))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
