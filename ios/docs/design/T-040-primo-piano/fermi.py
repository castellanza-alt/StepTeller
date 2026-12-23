"""I fermi e le misure delle schermate del primo avvio (T-040, D1 b): fumetto accanto al volto, comandi sotto la strada.

L'impaginazione e' una regola sola, dal basso in su: bottone, comandi, strada; la scena sale di S quanto serve; il fumetto
finisce sopra la testa. Le stesse formule valgono per ogni telefono. Scrive i PNG e misure.json.
"""
import json, os, sys
sys.dont_write_bytecode = True
from pagina import scatta
from guscio import svg as guscio
import piccoli as pc
T = "/Volumes/SSD/Temp/NEAT/t040/"
PT = 177.0 / 1244.0
SLO = {0: (158, 626, 1), 1: (158, 626, 1), 2: (158, 626, 1), 3: (96, 626, 1), 4: (178, 650, 1.14), 5: (178, 650, 1.14), 6: (178, 650, 1.14), 7: (131, 626, 1)}
CSS = """
body{font-family:NeatSF;color:#141414;overflow:hidden;position:relative}
.carta{background:radial-gradient(120% 90% at 30% 20%,#FFFEF9 0%,#FFF8EA 60%,#F6ECD8 100%);border:2.5px solid #141414;box-shadow:0 4px 0 rgba(0,0,0,.12),0 10px 22px rgba(80,50,20,.13);position:absolute}
h1{font-weight:800;letter-spacing:-.012em;line-height:1.19}h1 b{color:#D21A12}p{color:#6f675c;font-weight:500;line-height:1.24}p b{color:#141414}
.passi{position:absolute;left:22px;display:flex;gap:6px}.passi i{width:19px;height:7px;border-radius:4px;background:#F3EAD6;border:1.6px solid #141414}.passi .si{background:linear-gradient(#F2564E,#C81B14)}
.pill{position:absolute;height:58px;border-radius:29px;border:2.5px solid #141414;background:radial-gradient(70% 90% at 30% 15%,#F2453B,#D21A12 55%,#B0130D);box-shadow:0 4px 0 #141414;color:#FFF8EC;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center}
.opz{display:flex;align-items:center;gap:13px;padding:0 16px}.opz+.opz{border-top:2px dashed #E2D6BE}.o{width:26px;height:26px;border-radius:50%;border:2.5px solid #141414;background:#FFF8EA;flex:none}
.o.si{background:radial-gradient(#D21A12 38%,#FFF8EA 42%)}.t{font-size:17px;font-weight:800;line-height:1.2}.e{font-size:14px;color:#6f675c;font-weight:500;line-height:1.2}
.pm{position:absolute;width:48px;height:48px;border-radius:50%;border:2.5px solid #141414;box-shadow:0 3px 0 #141414;background:#FFF8EA;font-size:30px;font-weight:700;line-height:40px;text-align:center}
.chip{border:2px solid #141414;border-radius:18px;height:36px;padding:0 14px;font-weight:700;font-size:15px;line-height:32px;box-shadow:0 2.5px 0 #141414;background:#FFF8EA}
.nota{position:absolute;font-family:"Bradley Hand";font-weight:700;color:#D21A12;line-height:1.05;white-space:nowrap;text-shadow:0 0 3px #FFF8EA,0 0 5px #FFF8EA,0 0 8px #FFF8EA}
.kb{position:absolute;left:0;right:0;bottom:0;background:#d3d5db;border-radius:14px 14px 0 0}
.kb .r{display:flex;justify-content:center;gap:6px;margin-top:11px}.kb .k{height:42px;width:8.4%;border-radius:5px;background:#fff;display:grid;place-items:center;font:400 22px NeatSF;box-shadow:0 1px 0 rgba(0,0,0,.3)}
"""
NOTTE = """.carta{background:radial-gradient(120% 90% at 30% 20%,#EFE4CF 0%,#E6D9C0 60%,#DCCDB1 100%)}p{color:#564E44}h1 b{color:#A8120C}.nota{color:#FFD9C8;text-shadow:0 0 4px #3E4884,0 0 7px #3E4884}.e{color:#564E44}"""
CODA = '<svg style="position:absolute;left:%gpx;bottom:-19px" width="30" height="21" viewBox="0 -2 30 21"><path d="M1,0 C6,8 4,14 2,18 C12,15 20,9 27,0" fill="#F8EEDB" stroke="#141414" stroke-width="2.5" stroke-linejoin="round"/><rect x="0" y="-3" width="30" height="4.2" fill="#F8EEDB"/></svg>'
TESTI = {
    0: ("Ciao, sono <b>Slo</b>!", "GUIDO", "Conosciamoci"),
    1: ("Ciao, sono <b>Slo</b>.<br>E tu come ti chiami?", "Ti chiamo così quando camminiamo insieme.", None),
    2: ("Piacere, <b>William</b>!<br>Come preferisci che ti parli?", "Così so come dirti le cose.", "Avanti"),
    3: ("Tu cammini, io vado avanti.", "Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina.", "Ho capito"),
    4: ("Mi fai vedere<br>i tuoi passi?", "Li leggo da Salute per sapere quanta strada fare. <b>Leggo e basta</b>: non scrivo niente e i dati restano nel tuo account Apple.", "Va bene"),
    5: ("Quanti passi al giorno<br>proviamo a fare?", "Scegli tu da dove partire. Lo cambi quando vuoi.", "Va bene così"),
    6: ("La sera ti dico<br>quanto manca?", "Una notifica sola, all'ora che vuoi tu. Se hai già fatto, festeggiamo. Se no, ti dico quanto manca.", "Sì, avvisami"),
    7: ("Si parte, William!", "La prima tappa è a 2.500 passi. Io sono già sulla strada.", "Andiamo!")}
TEL = {"iphone": dict(W=393, H=852, su=54, giu=34, kb=336, corto=False), "se": dict(W=375, H=667, su=20, giu=0, kb=260, corto=True),
       "promax": dict(W=440, H=956, su=62, giu=34, kb=346, corto=False)}


def fermo(n, tel, notte=False, tastiera=True, spento=False):
    D = TEL[tel]
    W, H, c = D["W"], D["H"], D["corto"]
    k = max(W / 393, H / 852)
    X = lambda v: W / 2 + (v - 196.5) * k
    Y = lambda v: H / 2 + (v - 426) * k
    xs, yp, sc = SLO[n]
    col = {"g": ("#E5E6C4", "#FFFBF2"), "s": ("#E3CD9E", "#F7C8A6")}["s" if n in (6, 7) else "g"]
    tit, sub, btn = TESTI[n]
    ft, fs, pad = (22, 14, 11) if c else (25, 15.5, 13)
    posto = 76 if c else 96                                   # il posto del bottone, qualunque forma scelga William
    margine = 8 if c else 20
    g = 8 if c else 12                                        # tra i pezzi sotto la strada
    # comandi: altezza
    hc = {1: 52 if c else 60, 2: 156 if c else 176, 4: 72, 5: 138 if c else 146, 6: 122 if c else 138}.get(n, 0)
    sotto = 32 if n == 6 else 0                               # «No, grazie»
    kb = tastiera and n == 1
    if n == 1:
        fondo = H - (D["kb"] + (4 if c else 10) if kb else margine + D["giu"] / 2 + posto)
        alto_blocco = fondo - hc
    elif hc:
        alto_blocco = H - margine - sotto - posto - g - hc
    else:
        alto_blocco = None
    bordo = Y(max(644, yp + 8))                               # fine della strada, o dei piedi se Slo e' venuta avanti
    S = max(0, bordo + (8 if c else 12) - alto_blocco) if alto_blocco else 0
    if n == 1 and not kb:
        S, alto_blocco = 0, bordo + 14
    if n == 3 and c:
        S = 24
    testa = Y(yp - 175 * sc) - S
    bocca = (X(xs + 25.2 * sc), Y(yp - 108.4 * sc) - S)
    aria = 14 if c else 20
    fb = testa - aria
    mx = 14 if c else 18
    coda = bocca[0] - mx - 2.5 - 2
    if alto_blocco is None:
        y_btn = H - margine - posto                           # sempre lo stesso posto (T-040, seconda parte)
    else:
        y_btn = alto_blocco + hc + g
    h = '<style>%s body{width:%dpx;height:%dpx;background:%s}</style><body>' % (CSS + (NOTTE if notte else ""), W, H, "#141A44" if notte else col[1])
    if notte:
        col = ("#8798AE", "#141A44")
    iw, ih = 393 * k, 852 * k
    h += '<img src="file://%s%d.png" style="position:absolute;left:%gpx;top:%gpx;width:%gpx;height:%gpx">' % (T + "piatti/" + ("n" if notte else "g"), 2 if n < 2 else n, W / 2 - iw / 2, H / 2 - ih / 2 - S, iw, ih)
    h += '<div style="position:absolute;left:0;right:0;bottom:0;height:%gpx;background:%s"></div>' % (max(0, H - (H / 2 + ih / 2 - S) + 2), col[0])
    if not c:
        h += '<div style="position:absolute;left:52px;top:%dpx;font-weight:600;font-size:17px">9:41</div>' % (D["su"] - 32)
        h += '<div style="position:absolute;right:34px;top:%dpx;width:26px;height:13px;border-radius:4px;background:#141414"></div>' % (D["su"] - 28)
        h += '<div style="position:absolute;left:50%%;margin-left:-70px;bottom:8px;width:140px;height:5px;border-radius:3px;background:#141414;z-index:9"></div>'.replace("%%", "%")
    else:
        h += '<div style="position:absolute;left:0;right:0;top:2px;text-align:center;font-weight:600;font-size:12px">9:41</div>'
    yd = D["su"] + (4 if c else 12)
    h += '<div class="passi" style="top:%gpx">%s</div>' % (yd, "".join('<i class="%s"></i>' % ("si" if i < max(n, 1) else "") for i in range(5 if n == 0 else 7)))
    if n <= 2:
        h += '<div style="position:absolute;right:22px;top:%gpx;font-size:15px;font-weight:600;color:#6f675c">Salta</div>' % (yd - 6)
    corpo = '<p style="font-size:%gpx;margin-top:%dpx">%s</p>' % (fs, 5 if c else 8, sub)
    if n == 0:
        corpo = ('<p style="font-size:17px;margin-top:8px;color:#141414">Ti guido io, solo per questa prima volta: poche schermate per conoscerci.</p>'
                 '<div style="border-top:2px dashed #E2D6BE;margin:8px -3px"></div><p style="font-size:14px">Obiettivo, serie e storico restano come sono.</p>')
    h += '<div class="carta" id="f" style="left:%dpx;right:%dpx;bottom:%gpx;border-radius:26px;padding:%dpx %dpx %dpx"><h1 style="font-size:%dpx">%s</h1>%s%s</div>' % (
        mx, mx, H - fb, pad, 15 if c else 18, pad, ft, tit, corpo, CODA % coda)
    box = 'left:%dpx;right:%dpx;top:%gpx;height:%gpx;border-radius:%dpx' % (mx, mx, alto_blocco or 0, hc, 24)
    if n == 1:
        h += '<div class="carta" style="%s;border-radius:30px;padding-left:20px;line-height:%dpx;font-size:24px;font-weight:800">William<span style="color:#D21A12;font-weight:300">|</span></div>' % (box, hc - 6)
        h += '<svg style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1">%s%s</svg>' % (pc.DF, pc.rosso(W - mx - 6 - 24, alto_blocco + hc / 2 - 1.5, 1))
        if kb:
            righe = ["qwertyuiop", "asdfghjkl", "⇧zxcvbnm⌫"]
            h += '<div class="kb" style="height:%dpx">%s<div class="r"><div class="k" style="width:24%%;font-size:16px">123</div><div class="k" style="width:46%%;font-size:16px">spazio</div><div class="k" style="width:24%%;font-size:16px">fine</div></div></div>' % (
                D["kb"], '<div style="height:%dpx"></div>' % (30 if not c else 34) + "".join('<div class="r">%s</div>' % "".join('<div class="k">%s</div>' % x for x in r) for r in righe))
    if n == 2:
        h += '<div class="carta" style="%s">%s</div>' % (box, "".join('<div class="opz" style="height:%gpx"><div class="o %s"></div><div><div class="t">%s</div><div class="e">Slo: «%s»</div></div></div>' % (
            (hc - 5) / 3, "si" if i == 0 and not spento else "", a, b) for i, (a, b) in enumerate((("Al maschile", "Sei arrivato!"), ("Al femminile", "Sei arrivata!"), ("Senza genere", "Ce l'hai fatta!")))))
    if n == 4:
        h += '<div class="carta" style="%s;display:flex;align-items:center;gap:14px;padding:0 14px"><div style="width:44px;height:44px;border:2px solid #141414;border-radius:11px;color:#D21A12;font-size:26px;text-align:center;line-height:42px">♥</div><div><div class="t">Passi, distanza e allenamenti</div><div class="e">solo lettura · niente in rete</div></div></div>' % box
        nx = X(xs + 60 * sc)
        h += '<div class="nota" style="left:%gpx;top:%gpx;font-size:%gpx;transform:rotate(-4deg)">poi te lo<br>chiede l\'iPhone</div>' % (nx + 2, fb + 9, 16 if c else 17 * k)
    if n == 5:
        r = hc - 138
        h += '<div class="carta" style="%s">%s<div style="text-align:center;font-weight:800;font-size:38px;line-height:1;padding-top:%dpx">7.000</div><div class="e" style="text-align:center;font-weight:700">passi al giorno</div></div>' % (box, '<svg style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1">%s%s%s%s</svg>' % (pc.DF, pc.tondo(37, 36 + r / 2, 48, pc.minus), pc.tondo(W - 2 * mx - 42, 36 + r / 2, 48, pc.plus),
            "".join(pc.small((W - 2 * mx - 5) / 2 + dx, hc - 5 - 11 - r / 2 - 36, w, t, True) for dx, w, t in ((-123, 75, "5.000"), (-38, 75, "7.000"), (47, 80, "10.000")))), 10 + r / 2)
    if n == 6:
        a, b = (50, 66) if c else (56, 74)
        h += '<div class="carta" style="left:%dpx;right:%dpx;top:%gpx;height:%dpx;border-radius:22px;display:flex;align-items:center;justify-content:space-between;padding:0 18px"><span class="t">Ogni sera alle</span><span style="background:#e8e1d5;border-radius:16px;padding:5px 12px;font-size:17px">20:30</span></div>' % (mx, mx, alto_blocco, a)
        h += '<div class="carta" style="left:%dpx;right:%dpx;top:%gpx;height:%dpx;border-radius:20px;border-width:2px;display:flex;align-items:center;gap:12px;padding:0 13px"><img src="file://%s" style="width:38px;height:38px;border-radius:9px"><div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:13px"><b>NEAT</b><span class="e" style="font-size:13px">20:30</span></div><div style="font-size:%gpx;font-weight:500;line-height:1.2">Slo: mancano 1.800 passi, William. Un giretto dopo cena e ci siamo!</div></div></div>' % (
            mx, mx, alto_blocco + hc - b, b, T + "icona.png", 13.5 if c else 14.5)
        h += '<div style="position:absolute;left:0;right:0;top:%gpx;text-align:center;font-weight:800;font-size:16px;color:#5f574c">No, grazie</div>' % (y_btn + posto + 5)
    if n == 3:
        h += '<div class="nota" style="left:%gpx;top:%gpx;font-size:%gpx;transform:rotate(-4deg)">una tappa<br>a 2.500 passi</div>' % (X(207), Y(478) - S, 18 * k)      # tra la linea della collina e la panchina: nessuna riga dietro
        h += '<svg style="position:absolute;left:0;top:0" width="%d" height="%d"><g fill="none" stroke="#D21A12" stroke-width="2.8" stroke-linecap="round"><path d="M%g,%g q-15,3 -19,22 m-7,-8 l7,8 l8,-7"/><path d="M%g,%g q14,-14 12,-44 m-9,8 l9,-8 l8,9"/></g></svg>' % (
            W, H, X(202), Y(510) - S, X(330), Y(676) - S)
        h += '<div class="nota" style="left:%gpx;top:%gpx;font-size:%gpx;transform:rotate(3deg)">la bandierina:<br>il tuo obiettivo</div>' % (X(196), Y(662) - S + (4 if c else 14), 20 * k)
    if btn:
        h += guscio(btn, "spento" if spento else "riposo", W - 48, posto, 24, y_btn, "notte" if notte else "giorno")
    out = "%sfermi/%s-%d%s.png" % (T, tel, n, "-notte" if notte else "-spento" if spento else "") if (n != 1 or kb) else "%sfermi/%s-1-senza-tastiera.png" % (T, tel)
    os.makedirs(T + "fermi", exist_ok=True)
    scatta(h, out, W, H, 2)
    r = lambda v: round(v, 1)
    if n == 3:
        note = {"nota_tappa": [r(X(207)), r(Y(478) - S)], "nota_tappa_corpo": r(18 * k)}
    else:
        note = {}
    return dict(**note, S=r(S), testa_y=r(testa), testa_x=[r(X(xs - 44.4 * sc)), r(X(xs + 56.3 * sc))], bocca=[r(bocca[0]), r(bocca[1])], fumetto_fondo=r(fb), fumetto_x=[mx, W - mx], fumetto_max=r(fb - yd - 7 - 8),
                coda_x=r(coda), comandi=None if not hc else [r(alto_blocco), r(alto_blocco + hc)], posto_bottone=None if not btn else [r(y_btn), r(y_btn + posto)])


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    lav = [(n, t, True) for t in TEL for n in range(8)] + [(1, t, False) for t in TEL]
    with ThreadPoolExecutor(5) as ex:
        ris = list(ex.map(lambda l: fermo(l[0], l[1], tastiera=l[2]), lav))
    for t in ("iphone", "se"):                                   # solo per la tavola D3-guscio
        fermo(4, t, notte=True); fermo(3, t, notte=True); fermo(2, t, spento=True)
    M = {"%s-%d%s" % (t, n, "" if kb else "-senza-tastiera"): r for (n, t, kb), r in zip(lav, ris)}
    json.dump(M, open(T + "misure.json", "w"), indent=1)
    for a, b in M.items():
        print(a, b)
