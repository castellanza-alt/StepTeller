"""Pezzo 5 della specifica M4: il primo avvio sul mondo della Home. python m4_avvio.py [nomi]   Scrive .../t041/m4/consegna/6-avvio-*.png
Tutto si appoggia dal basso in su: pulsante, comandi, prato, piedi di Slo, fumetto (vedi `conti`)."""
import os, sys, base64
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import m4 as A, m4_pagine as G, m4_feste as E, m4_pezzi as Z, comandi as ui, fumetto as F
from stati import TEL
INK, P = F.INK, 3
SALUTA = {**A.PARLA, ("braccio_l", "rot"): -92}
ICONA = "/Volumes/SSD/Temp/NEAT/t043/rese/B-muso-Default.png"
SLO_X = 158                                             # sempre qui: e' dove finisce l'entrata


def conti(tel, alti, due=False, k=1.0, niente=False):
    """Le quote, dal basso. alti = altezza dei comandi (0 = non ci sono); due = sotto il pulsante rosso c'e' quello di carta."""
    w, h, sic, u, base, _, _ = E.misure(tel); q = {}; q["se"] = tel == "SE"; stretto = 8 if tel == "SE" else 14
    q["bottone"] = base + (700 if due else 762) * u; fine = q["bottone"] - stretto; q["comandi"] = fine - alti
    q["bordo"] = q["comandi"] - (16 if tel == "SE" else 18) if alti and not niente else base + 694 * u      # il prato, a sinistra
    if niente:
        q["comandi"] = q["bordo"] + 18
    q["piedi"] = q["bordo"] - 44 * u; q["testa"] = q["piedi"] - 187 * u * k; q["fumetto"] = q["testa"] - (14 if tel == "SE" else 20)
    q["su"] = max(sic - 59, -34); return q


def scheda(k, c, extra=""):
    return '<div class="c%s" style="%s">%s</div>' % (k, extra, c)


def comandi(n, tel, k, c, ax, nome, goal, media, scelta_):
    se = tel == "SE"; f = lambda a, b: b if ax else a
    if n == 1:
        t = '<span style="flex:1;font:%d 24px R;opacity:%g">%s</span>' % (850 if nome else 600, 1 if nome else .62, nome or "Il tuo nome")
        fr = '<svg width="48" height="52" viewBox="-24 -23 48 52" style="flex:none"><circle cy="3.5" r="21" fill="%s"/><circle r="21" fill="%s" stroke="%s" stroke-width="2.8"/><path d="M-7,0 H7 M1,-6 L7,0 L1,6" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>' % (INK, F.ROSSO_S, INK) if nome else ""
        return 60, scheda(k, t + fr, "display:flex;align-items:center;height:%dpx;padding:0 7px 0 18px" % (54.8 if not se else 49))
    if n == 2:
        return f(176, 262) if not se else f(172, 262), scheda(k, "".join(Z.scelta(a, i == scelta_, b) for i, (a, b) in enumerate((("Al maschile", "Slo: «Sei arrivato!»"), ("Al femminile", "Slo: «Sei arrivata!»"), ("Senza genere", "Slo: «Ce l'hai fatta!»")))))
    if n == 3:
        return (124 if se else 136), ""
    if n == 4:
        cu = '<svg width="46" height="46" viewBox="0 0 46 46" style="flex:none"><rect x="1.5" y="1.5" width="43" height="43" rx="10" fill="#fff" stroke="%s" stroke-width="2.6"/><path d="M23,34 C13,27 11,22 11,18.5 C11,12 19.5,10.5 23,17 C26.5,10.5 35,12 35,18.5 C35,22 33,27 23,34 Z" fill="%s"/></svg>' % (INK, F.ROSSO_S)
        return f(72, 162), scheda(k, cu + '<div><div style="font:800 %dpx/1.2 R">Passi, distanza e allenamenti</div><div style="font:600 %dpx/1.25 R;opacity:.75">solo lettura · niente in rete</div></div>' % (f(17, 28), f(14.5, 23)), "display:flex;gap:13px;align-items:center;height:%dpx;padding:0 14px" % f(66, 146))
    if n == 5:
        chip = "".join('<div style="flex:1;height:44px;border:2.6px solid %s;border-radius:10px;background:%s;color:%s;box-shadow:0 3px 0 %s;font:400 19px/39px AN;text-align:center">%s</div>' % (INK, F.ROSSO_S if v == goal else F.CARTA if not k else "#EFE4CF", "#fff" if v == goal else INK, INK, v) for v in ("5.000", "7.000", "10.000"))
        giu = '<div style="font:650 14.5px R;text-align:center;margin-top:10px;color:%s">la tua media degli ultimi 30 giorni: %s</div>' % (c["testo"], media) if media else '<div style="display:flex;gap:10px;margin-top:12px">%s</div>' % chip
        return (112 if media else 140), G.passo(goal, "passi al giorno", k, 40) + giu
    if n == 6:
        ic = "data:image/png;base64," + base64.b64encode(open(ICONA, "rb").read()).decode()
        a = scheda(k, '<span>Ogni sera alle</span><span style="background:%s;border-radius:8px;padding:5px 11px">21:30</span>' % ("#C9BBA0" if k else "#E9DFCB"), "display:flex;justify-content:space-between;align-items:center;height:46px;padding:0 13px 0 16px;font:800 17px R")
        return (136 if se else 138), a + scheda(k, '<img src="%s" width="38" height="38" style="flex:none;border-radius:9px;margin-top:1px"><div style="flex:1"><div style="display:flex;justify-content:space-between;font:800 13px R"><span>NEAT</span><span style="opacity:.75">21:30</span></div><div style="font:600 14.5px/1.22 R;margin-top:2px">Slo: mancano 1.800 passi, Marta. Un giretto dopo cena e ci siamo!</div></div>' % ic, "display:flex;gap:11px;padding:%dpx 13px;margin-top:%dpx" % ((7, 9) if se else (9, 10)))
    return 0, ""


TITOLI = {0: ("Ciao, sono <b>Slo</b>!", "Ti guido io, solo per questa prima volta: poche schermate per conoscerci."), 1: ("Ciao, sono <b>Slo</b>. E tu come ti chiami?", "Ti chiamo così quando camminiamo insieme."),
          2: ("Piacere, <b>Marta</b>! Come preferisci che ti parli?", "Così so come dirti le cose."), 3: ("Tu cammini, io vado avanti.", "Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina."),
          4: ("Mi fai vedere i tuoi passi?", "Li leggo da Salute per sapere quanta strada fare. <i>Leggo e basta</i>: non scrivo niente e i dati restano nel tuo account Apple."), 5: ("Quanti passi al giorno proviamo a fare?", "Scegli tu da dove partire. Lo cambi quando vuoi."),
          6: ("La sera ti dico quanto manca?", "Una notifica sola, all'ora che vuoi tu. Se hai già fatto, festeggiamo. Se no, ti dico quanto manca."), 7: ("Pronta, <b>Marta</b>? Si parte!", "La prima tappa è a 1.750 passi. Io sono già sulla strada.")}
BOTTONI = {0: "Conosciamoci", 2: "Avanti", 3: "Ho capito", 4: "Va bene", 5: "Va bene così", 6: "Sì, avvisami", 7: "Andiamo!"}
POSTI = {0: 0, 1: 0, 2: 0, 3: .25, 4: .25, 5: .25, 6: .5, 7: 0}         # dove siamo sulla strada


def schermata(nome, n, tel="16", luce="giorno", ax=False, k=1.0, testo=None, nm="Marta", goal="7.000", media=None, scelta_=1, tastiera=False, vecchio=False, frase=True, pose=None, bottone=None, ora="9:41", annuncio=False):
    w, h, sic, u, *_ = E.misure(tel); c = Z.PAG[luce]; kk = c["k"]; se = tel == "SE"; ax_ = "x" if ax else ""
    al, co = comandi(n, tel, kk, c, ax, nm, goal, media, scelta_); q = conti(tel, al, n == 6, k, n == 1)
    if tastiera:                                          # la tastiera sale: tutto sale con lei
        tasti = 260 if se else 336; d = q["comandi"] - (h - tasti - 12 - al)
        for i in ("comandi", "bordo", "piedi", "testa", "fumetto"):
            q[i] -= d
    b = A.mondo(luce, POSTI[n], w, h, q["piedi"], 1.06 * u, None, velo=False, luna=False); E.velo(b, tel)
    if pose is not False:
        A.slo(b, luce, SLO_X * u, q["piedi"], pose or (SALUTA if n in (0, 7) else A.PARLA), u * k)
    s = A.prato(luce, q["bordo"], h, w); tot = 5 if vecchio else 7; i = {0: 1, 1: 2, 2: 3, 3: 4, 7: 5}[n] if vecchio else n
    s += E.g(G.trattini(i, tot), q["su"]) if frase and not tastiera else ""
    if n <= 2 and not tastiera:
        s += '<text x="%g" y="%g" text-anchor="end" font-size="17" fill="#fff" stroke="%s" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="font-family:R;font-weight:800">Salta</text>' % (w - 20, 83 + q["su"], INK)
    if n in BOTTONI and frase and not tastiera and not annuncio:
        t = bottone or BOTTONI[n]
        s += E.grande_pulsante(w, h, t, q["bottone"] - (14 if se else 20)) if ax else E.g(A.pulsante(0, t, stato="spento" if n == 2 and scelta_ is None else ""), q["bottone"], u)
        s += E.g(A.pulsante(0, "No, grazie", h=42, corpo=19, stato="carta", macchie=False), q["bottone"] + 72 * u, u) if n == 6 else ""
    if n == 3:                                            # la stradina vera della Home, a un quarto
        y = q["comandi"] + (86 if se else 90) - 798 * u; s += E.g(F.strada("B", .25, luce, A.TESTA), y, u)
        p, _ = F.curva(F.TRACCIA["B"]); a = p[int(.25 * (len(p) - 1))]
        s += F.nastro(20 if se else 28, q["comandi"] + (102 if se else 113), "una tappa a 2.500 passi".upper(), 12 if se else 13, rot=-1.5, coda=7) + F.nastro(w - (182 if se else 198), q["comandi"] + (99 if se else 108), "la bandierina: il tuo obiettivo".upper(), 12 if se else 13, F.ROSSO_S, "#fff", rot=-1.5, coda=7)
    s += E.bordi(tel, luce, ora)
    t1, t2 = testo or TITOLI[n]; ct, cs = (31, 23) if ax else (22, 14) if se else (24, 16); f = ""
    if frase:
        v = '<div style="position:static;font:600 %gpx/1.27 R;margin-top:4px;color:#3B372F">%s</div>' % (cs, t2) if t2 else ""
        v += '<div style="position:static;border-top:2px dashed rgba(20,20,20,.2);margin-top:9px;padding-top:7px;font:600 %gpx R;color:#5F584C">Obiettivo, serie e storico restano come sono.</div>' % (14.5 if not se else 13.5) if n == 0 and t2 else ""
        bo = (SLO_X + 27 * k) * u; f = ui.fumetto('<div style="position:static;font:900 %dpx/1.12 R">%s</div>%s' % (ct, t1, v), x=16, fondo=q["fumetto"], largo=w - 32, coda=bo - 16 - 6, notte=luce == "notte")
        f = f.replace("<i>", '<span style="font-weight:850;color:%s">' % INK).replace("</i>", "</span>")
    m = '<div class="q %s" style="left:24px;top:%gpx;width:%gpx;color:%s">%s</div>' % ("", q["comandi"], w - 48, INK, co) if frase and co else ""
    if tastiera:
        m += '<div style="left:0;top:%gpx;width:%gpx;height:%gpx;background:#CDD0D6;border-radius:12px 12px 0 0;color:#6B6E75;font:600 15px T;text-align:center"><div style="position:static;margin-top:%dpx">tastiera di iOS</div></div>' % (h - tasti, w, tasti, tasti // 2 - 10)
    Z.png(b, A.svg(luce, s, w, h) + G.f_su(f, h) + m, w, h); Z.salva(b, nome); return b


def entrata():
    """Quattro momenti dell'entrata, sul mondo nuovo. Slo in primo piano qui e' disegnata a mano: nell'app e' `slo-entrata.riv`."""
    w, h = 393, 852
    for nome, x, piedi, k, pose in (("1-spunta", 150, 1375, 4.0, {}), ("2-primo-piano", 172, 973, 4.0, {("occhi", "ap"): 0.0, ("occhi", "felice"): 1.0, ("bocca", "forma"): 3.0}), ("3-indietreggia", 164, 775, 1.95, {}), ("4-al-suo-posto", 158, 650, 1.0, {})):
        b = A.mondo("giorno", 0, w, h, 650, 1.06, None, velo=False, luna=False); E.velo(b, "16")
        Z.png(b, A.svg("giorno", A.prato("giorno", 694), w, h), w, h); A.slo(b, "giorno", x, piedi, {**A.SORRIDE, **pose}, k)
        s = '<text x="373" y="83" text-anchor="end" font-size="17" fill="#fff" stroke="%s" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="font-family:R;font-weight:800">Salta</text>' % INK
        Z.png(b, A.svg("giorno", s + E.bordi("16", "giorno", "9:41")), w, h); Z.salva(b, "6-entrata-" + nome)


def vignetta():
    """Il cambio di posto: il bordo della Home, in piedi, attraversa lo schermo."""
    a, b = [np.asarray(Image.open(E.OUT + "6-avvio-%s.png" % n).convert("RGB")).astype(np.float32) / 255 for n in ("5-obiettivo", "6-sera")]
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]] / P; m = (x > 210 - (y - 426) * .17)[..., None]; q = (a * (1 - m) + b * m).astype(np.float32)
    f = lambda r: 210 - (r - 426) * .17; l = "M%g,-5 L%g,857" % (f(-5), f(857))
    Z.png(q, A.svg("giorno", '<path d="%s" stroke="%s" stroke-width="16"/><path d="%s" stroke="#fff" stroke-width="9"/>' % (l, INK, l)), 393, 852); Z.salva(q, "6-avvio-cambio-vignetta")


S = lambda n, i, **k: (n, lambda: schermata("6-avvio-" + n, i, **k))
FERMI = dict([("entrata", entrata), S("0-chi-aggiorna", 0, vecchio=True), S("0-annuncio", 0, vecchio=True, annuncio=True, testo=("La nuova faccia si chiama <b>Slo</b>.", "")), S("1-nome", 1, nm=""), S("1-nome-tastiera", 1, tastiera=True), S("2-come-ti-parlo", 2, scelta_=None),
              S("3-tu-cammini", 3), S("4-salute", 4), S("5-obiettivo", 5), S("5-obiettivo-media", 5, media="6.120", testo=("Di solito fai <b>6.120</b> passi. Partiamo da <b>7.000</b>?", "Un po' più di adesso: la strada si allunga piano piano."), bottone="Partiamo da 7.000"),
              S("6-sera", 6, luce="sera"), S("7-pronta", 7), S("0-chi-aggiorna-notte", 0, vecchio=True, luce="notte"), S("5-obiettivo-notte", 5, luce="notte"), S("6-notte", 6, luce="notte"),
              S("0-SE", 0, tel="SE", vecchio=True), S("1-tastiera-SE", 1, tel="SE", tastiera=True, k=.8), S("2-SE", 2, tel="SE", k=.9), S("3-SE", 3, tel="SE"), S("4-SE", 4, tel="SE"), S("5-SE", 5, tel="SE", k=.95), S("6-SE", 6, tel="SE", luce="sera", k=.8), S("7-SE", 7, tel="SE"),
              S("0-ProMax", 0, tel="PM", vecchio=True), S("3-ProMax", 3, tel="PM"), S("5-ProMax", 5, tel="PM"), S("6-ProMax", 6, tel="PM", luce="sera"),
              S("4-testo-grande", 4, ax=True, k=.62), S("cambio", 6, luce="sera")])
FERMI["cambio"] = vignetta

if __name__ == "__main__":
    ui.LAVORO = A.OUT + "giro/pagina"
    for n, f in FERMI.items():
        if len(sys.argv) < 2 or any(n.startswith(q) for q in sys.argv[1:]):
            f()
