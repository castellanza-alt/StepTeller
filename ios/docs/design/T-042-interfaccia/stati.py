"""I2 di T-042: la Home a fumetto nei suoi stati, sui tre telefoni, nel mondo di T-041 M3.
python stati.py [nomi]     Scrive /Volumes/SSD/Temp/NEAT/t042/I2-*.png, 3 pixel per punto."""
import math, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-041-mondo")]
import cv2, numpy as np
from PIL import Image
import comandi as ui, fumetto as F, strada as M3
from figura import Figura
from fermo import carica, sopra, D
from fermi import testina, OUT
P, Z, PIEDI = 3, 1.06, 637
POSTI = ["LA CASA", "LA FERROVIA", "IL PONTE", "IL TEMPIO", "LA BANDIERINA"]
TEL = {"16": (393, 852, 59, -6), "SE": (375, 667, 20, 5), "PM": (440, 956, 62, -6)}       # largo, alto, zona sicura in alto, quanto scende il pannello
FELICE = {("occhi", "ap"): 0.0, ("occhi", "felice"): 1.0, ("bocca", "forma"): 3.0, ("braccio_l", "rot"): -80, ("braccio_v", "rot"): 40}
PARLA = {("bocca", "forma"): 2.0, ("testa", "rot"): -1.5, ("occhio_s", "x"): 5, ("occhio_d", "x"): 4}
DORME = {("occhi", "ap"): 0.0, ("testa", "rot"): 2.5, ("testa", "y"): 3}
pt = lambda n: "{:,}".format(n).replace(",", ".")
_p = {}


def scena(luce, t, largo, alto, piedi, u, barra):
    if luce not in _p:
        _p.clear(); _p[luce] = M3.piani(luce, treno=300)
    _p[luce]["luna"] = luce == "notte" and piedi > 600 * u      # dove Slo sta piu' in alto (SE, testo grande) il monte sale: niente luna
    a = M3.scena(_p[luce], t)[..., :3]; z = u * Z
    m = np.float32([[z, 0, (112 * u - 112 * z) * P], [0, z, (piedi - 601 * z) * P]])
    b = cv2.warpAffine(a, m, (largo * P, alto * P), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    y = np.arange(alto * P)[:, None, None] / P; k = np.clip(1 - (y - barra) / 46, 0, 1) * .58      # piena dietro l'ora, poi sfuma
    return (np.clip(b, 0, 1) * (1 - k) + np.array([.02, .07, .2]) * k).astype(np.float32)


def grande(q, luce, passi, ob, sotto, av, posti, t):
    """Testo grande (da AX1): scritte dritte, SF Rounded, su carta; niente retino, niente inclinazione. Numero e strada restano."""
    r = 'style="font-family:R;font-weight:800"'
    s = '<path d="M-5,548 H398 V870 H-5 Z" fill="%s"/><path d="M-5,548 H398" stroke="%s" stroke-width="10"/><path d="M-5,548 H398" stroke="#fff" stroke-width="5"/>' % (q["prato"], F.INK)
    c = min(76, 76 * 215 / F.largo(passi, 76)); s += F.testo(20, 625, passi, c, "#fff", 9) + F.testo(20 + F.largo(passi, c) + 14, 623, "passi", 30, "#fff", 7, altro=r)
    s += '<rect x="16" y="636" width="361" height="88" rx="16" fill="%s" stroke="%s" stroke-width="2.6"/>' % (F.CARTA, F.INK) + F.testo(30, 671, ob, 28, altro=r, col=F.INK) + F.testo(30, 709, sotto, 28, altro=r, col=F.INK)
    s += '<g transform="translate(0,12)">%s</g>' % F.strada("B", av, luce, t, posti)
    for x, w, n, col in ((16, 104, "22", "#FFB01F"), (130, 92, "3", "#FFB52E")):
        s += '<rect x="%g" y="64" width="%g" height="50" rx="12" fill="%s" stroke="%s" stroke-width="2.8"/>' % (x, w, col, F.INK) + F.testo(x + 48, 100, n, 32, F.INK, altro=r)
    s += F.poli([(32, 76), (50, 82), (32, 90)], F.ROSSO, 2.2) + '<path d="M32,74 V104" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % F.INK
    return s + '<rect x="141" y="72" width="24" height="34" rx="4" fill="%s" stroke="%s" stroke-width="2.6"/>' % (F.ROSSO, F.INK) + F.stella(153, 89, 7.6, F.GIALLO, 1.8) + F.tondi()


def fai(nome, luce, ora, passi, obiettivo, frase, giorni="22 GIORNI", n_jolly=3, pose=PARLA, tel="16", mondo=None, largo=236, sotto=None, cap=None, su="su", festa=False, dorme=False, via=False, ax=False, righe=2):
    W, H, sicura, giu = TEL[tel]; u = W / 393; q = F.LUCI[luce]; posti = F.tappe(obiettivo); av = min(1, passi / obiettivo); fatto = passi >= obiettivo
    k = sum(av >= f - 1e-9 for _, f in posti); cap = cap or "CAPITOLO %d · %s" % (k, POSTI[posti[k - 1][0]])
    sotto = sotto or ("Obiettivo raggiunto!" if fatto else "%d min alla bandierina" % math.ceil((obiettivo - passi) / 85.5))
    base = H - 852 * u + giu * u; piedi = (PIEDI if not ax else 532) * u + base; testa = piedi - 187 * u; su_ = (sicura - 59 * u if tel != "SE" else -36)
    b = scena(luce, av if mondo is None else mondo, W, H, piedi, u, max(20, sicura - 12))
    lin = np.where(b[90:135] <= .04045, b[90:135] / 12.92, ((b[90:135] + .055) / 1.055) ** 2.4); cielo = 1.05 / (np.percentile((lin * [.2126, .7152, .0722]).sum(2), 99.5) + .05)
    fig = Figura(D + "slo/oggi", .1375 * Z * u * P, luce, ss=2)
    ui.CSS = ui.CSS if "AN" in ui.CSS else ui.CSS + F.CSS; t = OUT + "giro/testina.png"
    defs = '<linearGradient id="oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFDB57"/><stop offset="1" stop-color="#FFB01F"/></linearGradient><linearGradient id="arancio" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF8A3C"/><stop offset="1" stop-color="#FFB52E"/></linearGradient>'
    defs += F.retino("rn", "#A9ACB8", 84, -80) + F.retino("rg", "#F08A12", 40, 0, 4, forza=.42) + F.retino("rp", q["punti"], 130, 722, 6, forza=.30) + F.retino("rb", "#D9D6CE", 90, 340, 5, forza=.35)
    svg = lambda c: '<svg style="left:0;top:0" width="%g" height="%g"><defs>%s</defs>%s</svg>' % (W, H, defs, c)
    ob = "%s %s" % (su, pt(obiettivo))
    if ax:
        c = '<g transform="translate(0,%g) scale(%g)">%s</g>' % (base, u, grande(q, luce, pt(passi), ob, sotto, av, posti, t))
    else:
        n = F.nastro(24, 818, sotto, 12.5, *((F.ROSSO_S, "#fff") if fatto else ()), rot=-1.5)
        c = '<g transform="translate(0,%g) scale(%g)">%s</g>' % (base, u, F.pannello(luce) + F.strada("B", av, luce, t, posti) + n + F.numero(pt(passi), ob))
        c += '<g transform="translate(0,%g) scale(%g)">%s</g>' % (su_, u, F.titolo(giorni, cap) + F.jolly(n_jolly) + F.tondi())
    if tel != "SE":
        c += '<g transform="scale(%g)">%s</g><rect x="%g" y="%g" width="139" height="5" rx="2.5" fill="%s"/>' % (u, F.stato(ora), W / 2 - 69.5, H - 13, F.INK if luce != "notte" else "#fff")
    if festa:
        c += '<g transform="scale(%g)">%s</g>' % (u, F.coriandoli() + F.nuvola_esclamazione(128, 392, 178, 62, "BANDIERINA!", 27, (124, 446)))
        ui.png(svg('<g transform="translate(0,%g) scale(%g)">%s</g>' % (base, u, F.bandiera(262, 636, 176, 112, 74, sp=3.2))), OUT + "giro/d.png", P, W, H); sopra(b, carica(OUT + "giro/d.png")[:H * P, :W * P])
    if dorme:
        c += '<g transform="translate(0,%g) scale(%g)">%s</g>' % (base, u, F.zeta(200, 526))
    if via:                                                # si e' guardato altrove col dito: il bottone sta dove stava Slo
        c += '<g transform="translate(16,%g)"><rect x="0" y="4" width="184" height="50" rx="25" fill="%s"/><rect width="184" height="50" rx="25" fill="%s" stroke="%s" stroke-width="2.8"/><path d="M22,17 l-8,8 l8,8" fill="none" stroke="%s" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><image href="%s" x="30" y="9" width="32" height="32"/><text x="70" y="32" font-size="18" fill="%s">Torna da Slo</text></g>' % (piedi - 64, F.INK, F.CARTA, F.INK, F.INK, F.testina(t), F.INK)
    else:
        sopra(b, fig.rendi(pose, W * P, H * P, round(112 * u * P), round(piedi * P)))
    corpo = svg(c)
    if frase and not via and not festa:
        x = ui.fumetto(frase, largo=largo, fondo=852 - H + testa - 14, notte=luce == "notte"); corpo += x.replace("font:800 19px/1.22", "font:800 28px/1.18") if ax else x
    ui.png(corpo, OUT + "giro/u.png", P, W, H); sopra(b, carica(OUT + "giro/u.png")[:H * P, :W * P])
    Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT + "I2-" + nome + ".png"); print(nome, "bianco sul cielo dietro l'ora, punto peggiore: %.1f" % cielo, flush=True)


T = "Obiettivo raggiunto"
STATI = [
    ("01-zero", dict(luce="giorno", ora="8:10", passi=0, obiettivo=10000, frase="Strada nuova, oggi. Quando vuoi, <b>io ci sono</b>.", largo=262)),
    ("02-tra-due-tappe", dict(luce="giorno", ora="11:05", passi=3800, obiettivo=10000, frase="Il ponte: mancano <b>1.200</b> passi.", largo=220)),
    ("03-tappa-presa", dict(luce="giorno", ora="12:40", passi=5053, obiettivo=10000, frase="<b>Il ponte!</b> Siamo a metà strada.", largo=212)),
    ("07-obiettivo-3000", dict(luce="giorno", ora="16:20", passi=2010, obiettivo=3000, frase="<b>Il tempio!</b> Due terzi: manca solo la bandierina.", largo=258)),
    ("08-sei-cifre", dict(luce="giorno", ora="17:10", passi=100240, obiettivo=20000, frase="<b>80.240</b> passi in più della bandierina. Io ti seguo!", largo=262)),
    ("09-SE", dict(luce="giorno", ora="", passi=8120, obiettivo=10000, frase="Ultimo tratto: <b>1.880</b> passi alla bandierina.", tel="SE", largo=244)),
    ("10-ProMax", dict(luce="giorno", ora="12:40", passi=15230, obiettivo=20000, frase="<b>Il tempio!</b> Manca solo la bandierina.", tel="PM", largo=244)),
    ("11-testo-grande", dict(luce="giorno", ora="11:05", passi=3800, obiettivo=10000, frase="Il ponte: mancano <b>1.200</b> passi.", ax=True, largo=290)),
    ("12-torna-da-Slo", dict(luce="giorno", ora="11:05", passi=3800, obiettivo=10000, frase="", mondo=.68, via=True)),
    ("13-tedesco", dict(luce="giorno", ora="11:05", passi=12480, obiettivo=20000, frase="Der Tempel: noch <b>2.520</b> Schritte.", giorni="365 TAGE", cap="KAPITEL 3 · DIE BRÜCKE", su="von", sotto="88 Minuten bis zur Zielfahne", lingua="de")),
    ("14-giapponese", dict(luce="giorno", ora="11:05", passi=12480, obiettivo=20000, frase="今日の歩数", giorni="365日連続", cap="今日の歩数", su="目標", sotto="目標達成", largo=150, lingua="ja")),
    ("04-obiettivo", dict(luce="sera", ora="18:52", passi=10240, obiettivo=10000, frase="", giorni="23 GIORNI", pose=FELICE, festa=True)),
    ("05-oltre", dict(luce="sera", ora="19:40", passi=12480, obiettivo=10000, frase="<b>2.480</b> passi in più della bandierina. Io ti seguo!", giorni="23 GIORNI", largo=262)),
    ("06-notte", dict(luce="notte", ora="22:30", passi=6500, obiettivo=10000, frase="Io dormo qui. Domani <b>strada nuova</b>.", pose=DORME, dorme=True, largo=252)),
]
PAROLE = dict(it=("PASSI", "JOLLY"), de=("SCHRITTE", "JOKER"), ja=("歩数", "おまもり"))

if __name__ == "__main__":
    ui.LAVORO = OUT + "giro/pagina"; testina()
    for n, a in STATI:
        if len(sys.argv) < 2 or n[:2] in sys.argv[1:]:
            a = dict(a); F.LINGUA = a.pop("lingua", "it"); F.PASSI, F.JOLLY = PAROLE[F.LINGUA]; fai(n, **a)
