"""T-060: le sei immagini dello store per la 2.0, 1320 x 2868 (440 x 956 punti, 3 pixel per punto). Bozza in italiano.
python store.py [1 1B 2 ...]  -> t060/pezzi/NN.png     |  python store.py foglio  -> t060/T-060-*.jpg     |  python store.py lingue -> t060/T-060-titoli-lingue.png
Usa i disegni gia' fatti: citta' e Slo con la sciarpa (T-046), scritte della Home (T-042), widget (T-056). Dentro i telefoni ci sono schermate vere, vedi SCHERMATE.
SORGENTI: la cartella docs/design che contiene T-036 ... T-056 (finche' quei rami non sono uniti, una copia in t060/sorgenti)."""
import json, os, shutil, sys
sys.dont_write_bytecode = True
OUT = "/Volumes/SSD/Temp/NEAT/t060/"; QUI = os.path.dirname(os.path.abspath(__file__))
SORG = os.path.join(QUI, "..") if os.path.isdir(os.path.join(QUI, "../T-056-ritocchi")) else OUT + "sorgenti/ios/docs/design"
sys.path[:0] = [os.path.join(SORG, d) for d in ("T-056-ritocchi", "T-046-citta", "T-041-mondo", "T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image
import home as M, widget as WG
from home import S, F, V, I, FC, INK
import m4 as A, sciarpa as SC
for d in ("lavoro/", "pezzi/"):
    os.makedirs(OUT + d, exist_ok=True)
I.L = OUT + "lavoro/"; P, W, H = 3, 440, 956
T = "/Volumes/SSD/Temp/NEAT/"
GRANDE = OUT + "slo-grande"                                # i pezzi di Slo 3,6 volte piu' grandi, quelli dell'entrata, col mento chiuso


def pezzi_grandi():
    """Copia i pezzi dell'entrata; la testa col filo del mento intero, come nell'app quando Slo e' in primo piano (sciarpa.testa_chiusa)."""
    if os.path.exists(GRANDE + "/pezzi.json"):
        return
    os.makedirs(GRANDE, exist_ok=True); da = T + "t040/slo/"; pz = json.load(open(da + "pezzi.json"))
    for n in os.listdir(da):
        if n.endswith(".webp") and not n.startswith("testa"):
            shutil.copy(da + n, GRANDE)
    for suf in ("", "_notte"):
        a = np.asarray(Image.open(da + "testa%s.webp" % suf).convert("RGBA")).astype(np.float32) / 255; k = pz["testa"]["scala"]; b = SC.testa_chiusa(a, k)
        Image.fromarray((b.clip(0, 1) * 255 + .5).astype(np.uint8)).save(GRANDE + "/testa%s.webp" % suf, lossless=True)
    pz["testa"]["cy"] += (b.shape[0] - a.shape[0]) / 2 * k; json.dump(pz, open(GRANDE + "/pezzi.json", "w"), indent=1)

# Schermate vere: file, riquadro (x, y, w, h) in pixel. Tutte provvisorie: ritagli piccoli da fogli di prova, da rifare a 1320 x 2868.
SCHERMATE = dict(
    giorno=(T + "t057/T-057-home.jpg", (28, 64, 620, 1348)), sera=(T + "t057/T-057-home.jpg", (676, 64, 620, 1348)),
    storico=(T + "t052/iphone-pagine-feste.png", (0, 0, 361, 783)), jolly=(T + "t052/iphone-pagine-feste.png", (1098, 789, 361, 783)),
    festa=(T + "t052/iphone-pagine-feste.png", (732, 789, 361, 783)), salute=(T + "t052/iphone-primo-avvio.png", (1464, 1577, 361, 783)))
LINGUA = "it"
TITOLI = {
    "it": {"1": (("Tu cammini,", "Slo va avanti"), "Il contapassi che cammina con te"), "2": (("Quanti te ne", "mancano?"), "Te lo dice Slo, in minuti di camminata"),
           "3": (("Sempre sotto", "gli occhi"), "Widget per Home e blocco schermo"), "4": (("Ogni giorno", "allunga la serie"), "Ogni 15 giorni di fila arriva un Jolly"),
           "5": (("Guarda quanta", "strada hai fatto"), "Settimane, mesi, anni e record"), "6": (("I tuoi dati", "sono solo tuoi"), "Nessuno li vede, nemmeno noi")},
    # Solo per provare le lunghezze: approvati quelli gia' nello store (2, 3, 4, 6), parole dell'app dove c'erano (1), il resto da rifare dal Traduttore.
    "fr": {"1": (("Tu marches,", "Slo avance"), "Le podomètre qui marche avec toi"), "2": (("Combien", "t’en reste-t-il ?"), "Slo te le dit, en minutes de marche"),
           "3": (("Toujours", "en vue"), "Widgets : accueil et verrouillage"), "4": (("Prolonge ta série", "chaque jour"), "Un Joker tous les 15 jours de suite"),
           "5": (("Regarde tout le", "chemin parcouru"), "Semaines, mois, années et records"), "6": (("Tes données,", "rien qu’à toi"), "Personne ne les voit, nous inclus")},
    "de": {"1": (("Du gehst,", "Slo kommt voran"), "Der Schrittzähler, der mit dir geht"), "2": (("Wie viele", "fehlen noch?"), "Slo sagt es dir, in Gehminuten"),
           "3": (("Immer", "im Blick"), "Widgets: Home- und Sperrbildschirm"), "4": (("Verlängere deine", "Serie täglich"), "Ein Joker alle 15 Tage in Folge"),
           "5": (("Schau, wie weit", "du gekommen bist"), "Wochen, Monate, Jahre und Rekorde"), "6": (("Deine Daten", "gehören nur dir"), "Keiner sieht sie, auch wir nicht")},
    "ja": {"1": (("あなたが歩くと、", "Sloが進む"), "いっしょに歩く歩数計"), "2": (("あと", "何歩？"), "Sloが歩く時間で教えてくれる"),
           "3": (("いつでも", "目に入る"), "ホーム画面とロック画面のウィジェット"), "4": (("毎日伸ばそう", "連続記録"), "15日連続達成でおまもりを獲得"),
           "5": (("歩いてきた道を", "見てみよう"), "週・月・年と自己ベスト"), "6": (("あなたのデータは、", "あなただけのもの"), "誰も見ません。私たち開発者も")}}


# --- scritte --------------------------------------------------------------------------------------------------------------
SP = .07                                                  # un po' d'aria in piu' fra le parole: il bordo grosso le attacca


def titolo(righe, sotto, y=112, corpo=76, largo=388):
    """Come i titoli delle feste: prima riga d'oro, seconda bianca, retino, bordo e ombra dura; sotto, la targa rossa."""
    righe = [r.upper() for r in righe]; lg = lambda r, c: F.largo(r, c) + SP * c * r.count(" "); c = min(corpo, *(corpo * largo / lg(r, corpo) for r in righe)); s = ""; al = 'style="font-family:AN,JA,KO,Hiragino Sans;word-spacing:%gpx"' % (SP * c); passo = c * 1.13
    for giro in (0, 1):                                    # prima tutte le ombre, poi le lettere: nessuna riga copre l'altra
        for i, r in enumerate(righe):
            yy = y + i * passo
            if not giro:
                s += F.testo(5, yy + 7, r, c, INK, c * .20, altro=al) + F.testo(0, yy, r, c, INK, c * .20, altro=al)
            else:
                q = "o" if i == 0 and len(righe) > 1 else "b"
                s += '<defs>%s</defs>' % F.retino("r%d" % i, "#F08A12" if q == "o" else "#A9ACB8", c * 1.05, yy - c, 4.6, forza=.46) + F.testo(0, yy, r, c, "url(#oro)" if q == "o" else "#fff", altro=al) + F.testo(0, yy, r, c, "url(#r%d)" % i, altro=al)
    y2 = y + (len(righe) - 1) * passo + c * .30; cs = min(23, 23 * (largo - 46) / F.largo(sotto, 23)); w = F.largo(sotto, cs) + 34; h = cs * 1.62; p = [(4, 2), (w, 0), (w - 6, h - 1), (-4, h + 1)]
    s += '<g transform="translate(0,%g)">%s</g>' % (y2, F.poli(p, INK, 3, 'transform="translate(3,5)"') + F.poli(p, F.ROSSO_S, 3) + F.testo(w / 2 - 1, h * .74, sotto, cs, "#fff", 0, "middle"))
    return '<g transform="translate(24,0) rotate(-4 200 %g) skewX(-5) translate(%g,0)">%s</g>' % (y, y * .087, s)


def defs(luce):
    return A.DEFS + F.retino("rp", F.LUCI[luce]["punti"], 200, 0, 6, forza=.30)


def strato(o, corpo, luce="giorno"):
    s = '<svg style="position:absolute;left:0;top:0" width="%d" height="%d"><defs>%s</defs>%s</svg>' % (W, H, defs(luce), M.DEFS[M.DEFS.index("<defs>"):M.DEFS.index("</svg>")] + corpo)
    V.sopra(o, I.premolt(I.scatta(s, "strato", W, H, P)[:, :W * P]), 0, 0)


# --- telefono ---------------------------------------------------------------------------------------------------------------
def leggi(n):
    f, (x, y, w, h) = SCHERMATE[n]; a = cv2.imread(f)[y:y + h, x:x + w, ::-1].astype(np.float32) / 255; return a


def telefono(o, a, cx, cy, w, gradi, isola=True):
    """Lo schermo `a` in una cornice nera col filo bianco e l'ombra dura, come le carte dell'app. cx, cy = centro, w = larghezza dello schermo, in punti."""
    k = 2; h = w * a.shape[0] / a.shape[1]; b, filo, m = w * .030, w * .013, 30; WW, HH = [round((q + 2 * (b + filo + m)) * P) for q in (w, h)]; r = w * .150
    f = np.zeros((HH, WW, 4), np.float32)
    def tondo(x, y, w_, h_, r_, col):
        m_ = np.zeros((HH * k, WW * k), np.uint8); x0, y0, x1, y1, q = [round(v * P * k) for v in (x, y, x + w_, y + h_, r_)]
        cv2.rectangle(m_, (x0 + q, y0), (x1 - q, y1), 255, -1); cv2.rectangle(m_, (x0, y0 + q), (x1, y1 - q), 255, -1)
        for c in ((x0 + q, y0 + q), (x1 - q, y0 + q), (x0 + q, y1 - q), (x1 - q, y1 - q)):
            cv2.circle(m_, c, q, 255, -1)
        m_ = (cv2.resize(m_, (WW, HH), interpolation=cv2.INTER_AREA) / 255.0).astype(np.float32)[..., None]
        if isinstance(col, str):
            f[:] = np.dstack([WG.hx(col) * m_, m_]) + f * (1 - m_)
        else:
            f[:] = np.dstack([col * m_, m_]) + f * (1 - m_)
    e = b + filo; tondo(m - e + w * .030 + e, m + w * .040 + e, w, h + 0, r, INK)
    tondo(m + w * .03, m + w * .04, w + 2 * e, h + 2 * e, r + e, INK); tondo(m, m, w + 2 * e, h + 2 * e, r + e, "#FFFFFF"); tondo(m + filo, m + filo, w + 2 * b, h + 2 * b, r + b, INK)
    z = cv2.resize(a, (round(w * P), round(h * P)), interpolation=cv2.INTER_AREA if a.shape[1] > w * P else cv2.INTER_LANCZOS4); q = np.zeros((HH, WW, 3), np.float32); x0 = round((m + e) * P); q[x0:x0 + z.shape[0], x0:x0 + z.shape[1]] = np.clip(z, 0, 1)[:HH - x0, :WW - x0]; tondo(m + e, m + e, w, h, r, q)
    if isola:
        iw, ih = w * .305, w * .088; tondo(m + e + (w - iw) / 2, m + e + w * .031, iw, ih, ih / 2, "#000000")
    gira(o, f, cx, cy, gradi)


def gira(o, f, cx, cy, gradi, k=1.0):
    """Posa f (premoltiplicata) col centro in cx, cy (punti), girata."""
    hh, ww = f.shape[:2]; m = cv2.getRotationMatrix2D((ww / 2, hh / 2), gradi, k); m[0, 2] += cx * P - ww / 2; m[1, 2] += cy * P - hh / 2
    q = np.clip(cv2.warpAffine(f, m, (W * P, H * P), flags=cv2.INTER_AREA if k < .6 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT), 0, 1); o[:] = q[..., :3] + o * (1 - q[..., 3:])


# --- sfondo e Slo ---------------------------------------------------------------------------------------------------------------
def sfondo(luce, t, piedi=760, z=1.24, raggi=None, forza=.30):
    o = S._mondo(luce, t, W, H, piedi, z, velo=False, luna=False)
    V.cam, V.U, V.W, V.H = lambda _: S.mappa["road"] * t, P, o.shape[1], o.shape[0]; V.fiocchi(o, 41.3, luce)
    if raggi:
        strato(o, A.raggi(*raggi, luce, forza=forza).replace('r="430"', 'r="620"'))
    return o


def slo(o, luce, x, piedi, k, posa, gradi=0, capo=None, filo=5):
    """Slo grande, dai pezzi dell'entrata, con un filo bianco attorno come un adesivo. k = 1: alta come nella Home."""
    pezzi_grandi(); SC.mento = lambda *a: np.full((2, 2), -9999.0)       # il filo del mento e' gia' nella testa
    ww, hh = round(300 * k) * P, round(330 * k) * P; f = FC.SloCitta(GRANDE, .1375 * 1.06 * k * P, "giorno" if luce == "sera" else luce, ss=1).rendi(posa, ww, hh, ww // 2, round(290 * k * P), SC.capo("fermo", 0) if capo is None else capo)
    if filo:
        n = round(filo * P); a = np.pad(f, ((n, n), (n, n), (0, 0))); y, x_ = np.mgrid[-n:n + 1, -n:n + 1]; m = cv2.GaussianBlur(cv2.dilate((a[..., 3] > .75).astype(np.float32), (np.hypot(y, x_) <= n - 1).astype(np.uint8)), (0, 0), 1.1)[..., None]
        f = a + np.dstack([np.repeat(m, 3, 2), m]) * (1 - a[..., 3:])
    gira(o, f, x, piedi - (290 - 165) * k, gradi); return o


PARLA, FERMA = A.PARLA, FC.per_figura(FC.canali("fermo", 0)); ESULTA = A.ESULTA


# --- i pezzi che escono dal telefono -----------------------------------------------------------------------------------------------
def stacca(o, a, cx, cy, w, gradi, r=12):
    """Un pezzo di schermata ingrandito, con bordo d'inchiostro e ombra dura, come le carte dell'app."""
    h = w * a.shape[0] / a.shape[1]; e, m, k = 3.2, 16, 2; WW, HH = round((w + 2 * m) * P), round((h + 2 * m) * P); f = np.zeros((HH, WW, 4), np.float32)
    z = np.zeros((HH, WW, 3), np.float32); q = cv2.resize(a, (round(w * P), round(h * P)), interpolation=cv2.INTER_AREA if a.shape[1] > w * P else cv2.INTER_LANCZOS4); z[m * P:m * P + q.shape[0], m * P:m * P + q.shape[1]] = np.clip(q, 0, 1)
    for x, y, d, col in ((m + 4, m + 7, e, WG.hx(INK)), (m, m, e, WG.hx(INK)), (m, m, 0, z)):
        c = np.zeros((HH * k, WW * k), np.uint8); x0, y0, x1, y1, t = [round(v * P * k) for v in (x - d, y - d, x + w + d, y + h + d, r + d)]
        cv2.rectangle(c, (x0 + t, y0), (x1 - t, y1), 255, -1); cv2.rectangle(c, (x0, y0 + t), (x1, y1 - t), 255, -1)
        for v in ((x0 + t, y0 + t), (x1 - t, y0 + t), (x0 + t, y1 - t), (x1 - t, y1 - t)):
            cv2.circle(c, v, t, 255, -1)
        c = (cv2.resize(c, (WW, HH), interpolation=cv2.INTER_AREA) / 255.0).astype(np.float32)[..., None]; f = np.dstack([col * c, c]) + f * (1 - c)
    gira(o, f, cx, cy, gradi)


def targhe(voci, x1, y, c=25, passo=47):
    """Le tre etichette dei dati: carta bianca storta, allineate a destra e un po' a scala."""
    s = ""
    for i, t in enumerate(voci):
        w = F.largo(t, c) + 32; h = c * 1.58; p = [(4, 1), (w + 2, -1), (w - 5, h), (-4, h + 2)]
        s += '<g transform="translate(%g,%g) rotate(-3)">%s</g>' % (x1 - w - i * 9, y + i * passo, F.poli(p, INK, 3, 'transform="translate(4,6)"') + F.poli(p, "#FFFEF9", 3.2) + F.testo(w / 2, h * .76, t, c, INK, 0, "middle"))
    return s


ETICHETTE = {"it": ("NIENTE ACCOUNT", "NIENTE PUBBLICITÀ", "NIENTE TRACCIAMENTO")}
DETTO = {"it": "Dai, ti mancano <b>2.700</b> passi,<br>bastano <b>27</b> minuti."}


# --- le sei -----------------------------------------------------------------------------------------------------------------------
def una(q):
    luce, t = {"1": ("giorno", .02), "1B": ("giorno", .02), "2": ("notte", .30), "3": ("giorno", .50), "4": ("sera", 1.0), "5": ("giorno", .74), "6": ("notte", .02)}[q]
    tit = titolo(*TITOLI[LINGUA][q[0]])
    if q == "1":                                           # solo il faccione, coi passi come nella Home
        o = sfondo(luce, t, 800, 1.3, (220, 470)); slo(o, luce, 196, 930, 3.55, PARLA); strato(o, tit)
        b = M.basso(luce, 6240, "38 minuti di camminata all'obiettivo"); b = cv2.resize(b, (W * P, round(b.shape[0] * W / 393)), interpolation=cv2.INTER_CUBIC); V.sopra(o, b, 0, H * P - b.shape[0])
    elif q == "1B":                                        # il faccione dietro il telefono, la Home intera
        o = sfondo(luce, t, 800, 1.3, (220, 380)); z = slo(o.copy(), luce, 212, 700, 2.45, PARLA); y = 476 * P; o[:y] = z[:y]; telefono(o, leggi("giorno"), 220, 732, 252, 2); strato(o, tit)
    elif q == "2":                                         # il fumetto esce dallo schermo, stesso posto e stesse parole
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("sera"), 220, 612, 292, -2.5); u = P * 1.3; f = I.fumetto(DETTO[LINGUA], luce, u, round(393 * u)); gira(o, f, 20 + 393 * .65, 506 + 120 * .65, -2.5); strato(o, tit, luce)
    elif q == "3":                                         # i widget veri da vicino, e Slo che saluta
        o = sfondo(luce, t, 800, 1.3, (220, 560)); telefono(o, schermata_widget(), 220, 712, 372, 2); slo(o, luce, 338, 946, 1.22, ESULTA); strato(o, tit)
    elif q == "4":
        o = sfondo(luce, t, 800, 1.3, (220, 520)); telefono(o, leggi("festa"), 212, 612, 292, -2.5); strato(o, A.carta_jolly(349, 470, .92, 12) + tit, luce)
    elif q == "5":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("storico"), 206, 612, 292, 2.5); stacca(o, cv2.imread(OUT + "lavoro/grafico.png")[226:612, 26:414, ::-1].astype(np.float32) / 255, 312, 833, 212, -3); strato(o, tit)
    elif q == "6":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("salute"), 206, 612, 292, -2.5); strato(o, targhe(ETICHETTE[LINGUA], 434, 338, passo=42) + tit, luce)
    cv2.imwrite(OUT + "pezzi/%s.png" % q, (np.clip(o, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)); print(q, o.shape, flush=True)


def schermata_widget():
    """La schermata Home vera coi widget nuovi (t057, solo la parte alta) sopra la stessa schermata intera di t052: stesso telefono, stesso sfondo."""
    b = cv2.imread(T + "t052/iphone-widget-veri.png")[:, 1216:1216 + 594, ::-1].astype(np.float32) / 255; a = cv2.imread(T + "t057/T-057-widget.jpg")[64:64 + 633, 28:648, ::-1].astype(np.float32) / 255
    k = 602 / 620; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); y = 111; o = b.copy(); o[y:y + a.shape[0]] = a[:, 4:598]; return o


def riga(nomi, w, m=26, colonne=6):
    h = round(w * 2868 / 1320); righe = -(-len(nomi) // colonne); o = np.full((righe * (h + m) + m, colonne * (w + m) + m, 3), 243, np.uint8)
    for i, n in enumerate(nomi):
        y, x = m + (i // colonne) * (h + m), m + (i % colonne) * (w + m); o[y:y + h, x:x + w] = cv2.resize(cv2.imread(OUT + "pezzi/%s.png" % n), (w, h), interpolation=cv2.INTER_AREA)
    return o


def foglio():
    jpg = lambda n, o: (cv2.imwrite(OUT + n, o, [cv2.IMWRITE_JPEG_QUALITY, 90]), print(n, o.shape, os.path.getsize(OUT + n) // 1024, "KB"))
    jpg("T-060-store.jpg", riga("123456", 660, 26, 3)); jpg("T-060-store-in-fila.jpg", riga("123456", 520, 22)); jpg("T-060-prima.jpg", cv2.imread(OUT + "pezzi/1.png")); jpg("T-060-prima-A-B.jpg", riga(("1", "1B"), 880, 30, 2))


def lingue():
    """Solo i titoli, su blu, nelle tre lingue piu' difficili: quanto si rimpiccioliscono e se escono dal bordo."""
    r = []
    for l in ("fr", "de", "ja"):
        F.LINGUA = l if l in F.ALTRI else "it"; z = []
        for n in "123456":
            o = np.zeros((H * P, W * P, 3), np.float32) + WG.hx("#1767DE"); strato(o, titolo(*TITOLI[l][n])); z.append(cv2.resize(o[:300 * P], (560, round(300 * 560 / 440)), interpolation=cv2.INTER_AREA))
        r.append(np.hstack([np.pad(q, ((6, 6), (6, 6), (0, 0)), constant_values=1) for q in z]))
    F.LINGUA = "it"; cv2.imwrite(OUT + "T-060-titoli-lingue.png", (np.clip(np.vstack(r), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8))


if __name__ == "__main__":
    q = sys.argv[1:] or ["1", "1B", *"23456"]
    if q[0] in ("foglio", "lingue"):
        globals()[q[0]]()
    else:
        for n in q:
            una(n)
