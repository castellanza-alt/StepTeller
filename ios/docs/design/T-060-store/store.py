"""T-060: le sei immagini dello store per la 2.0 in dieci lingue, 1320 x 2868 (440 x 956 punti, 3 pixel per punto). Italiano approvato (D-079).
python store.py [lingua ...]       -> t060/definitive/<lingua>/1.png ... 6.png e t060/T-060-<lingua>.jpg     (senza lingue: tutte e dieci; lingua:15 = solo la 1 e la 5)
python store.py prova              -> t060/prova/<lingua>/N.jpg: i titoli tradotti montati sulle schermate italiane, piu' i fogli T-060-titoli-*.jpg e le misure
python store.py scegli LINGUA NOME -> dalla raffica t060/raffica/NOME-*.png sceglie lo scatto con Slo come in quello italiano approvato (lo chiama scatta.sh)
python store.py confronta [lingua] -> la fascia bassa della 1, disegnata, contro la Home vera di quella lingua: t060/T-060-fascia.jpg
Usa i disegni gia' fatti: citta' e Slo con la sciarpa (T-046), scritte della Home (T-042), widget (T-056). Dentro i telefoni ci sono solo schermate vere: scatta.sh le mette
in t060/schermate/<lingua>/. I titoli sono in localizzazione/T-062-titoli.json; i segni di tutte le lingue li controlla caratteri.py.
SORGENTI: la cartella docs/design che contiene T-036 ... T-056 (finche' quei rami non sono uniti, una copia in t060/sorgenti)."""
import glob, json, os, shutil, subprocess, sys, time
sys.dont_write_bytecode = True
OUT = "/Volumes/SSD/Temp/NEAT/t060/"; QUI = os.path.dirname(os.path.abspath(__file__))
SORG = os.path.join(QUI, "..") if os.path.isdir(os.path.join(QUI, "../T-056-ritocchi")) else OUT + "sorgenti/ios/docs/design"
sys.path[:0] = [os.path.join(SORG, d) for d in ("T-056-ritocchi", "T-046-citta", "T-041-mondo", "T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image, ImageFont
import home as M, widget as WG
from home import S, F, V, I, FC, INK
import m4 as A, sciarpa as SC
for d in ("lavoro/", "definitive/"):
    os.makedirs(OUT + d, exist_ok=True)
I.L = OUT + "lavoro/"; P, W, H = 3, 440, 956
T = "/Volumes/SSD/Temp/NEAT/"
VERE = OUT + "schermate/"                                  # le schermate vere, 1320 x 2868, una cartella per lingua (scatta.sh); fuori dalle cartelle quelle italiane approvate, di 61856bb
CARATTERI = OUT + "caratteri/"                             # interi: quelli dell'app hanno solo i segni dell'app (caratteri.py)
ASIA = {"ja": ("JI", "DelaGothicOne-Regular.ttf"), "ko": ("KI", "BlackHanSans-Regular.ttf"), "zh-Hans": ("SI", "NotoSansSC.ttf"), "zh-Hant": ("TI", "NotoSansTC.ttf")}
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

IOS = os.path.normpath(os.path.join(QUI, "../../.."))
LINGUE = ("it", "en", "es", "fr", "de", "pt-BR", "ja", "ko", "zh-Hans", "zh-Hant"); LINGUA = "it"
PROVA = False                                              # True: dentro i telefoni le schermate italiane, per guardare i titoli prima degli scatti


def testi_dei_titoli():
    """Il file del Traduttore; finche' il suo ramo non e' unito, si legge da li'."""
    f = "localizzazione/T-062-titoli.json"
    d = json.load(open(IOS + "/" + f)) if os.path.exists(IOS + "/" + f) else json.loads(subprocess.run(["git", "-C", IOS, "show", "origin/lang/T-062-testi:ios/" + f], check=True, capture_output=True, text=True).stdout)
    assert all(set(d["titoli"][l]) == set("123456") and len(d["etichette"][l]) == 3 for l in LINGUE); return d["titoli"], d["etichette"]


TITOLI, ETICHETTE = testi_dei_titoli()
# L'ora come la scrive l'iPhone in ogni paese (da DateFormatter): 24 ore con o senza zero, 12 ore in inglese, coreano e cinese tradizionale. La stessa tabella e' in scatta.sh.
ORE = {l: "09:41" if l in ("it", "es", "fr", "de", "pt-BR", "zh-Hans") else "9:41" for l in LINGUE}


# --- scritte --------------------------------------------------------------------------------------------------------------
SP = .07                                                  # un po' d'aria in piu' fra le parole: il bordo grosso le attacca


def famiglia():
    return "font-family:AN%s;font-weight:900;font-synthesis:none;" % "".join("," + v[0] for k, v in ASIA.items() if k == LINGUA)


_fonti = {}


def largo(s, c):
    """Al posto di F.largo: le lettere sono di Anton, i segni della lingua del suo carattere intero (cinese: Noto variabile a 900)."""
    def f(n):
        if n not in _fonti:
            _fonti[n] = ImageFont.truetype(n, 200)
            if "NotoSans" in n:
                _fonti[n].set_variation_by_axes([900])
        return _fonti[n]
    b = CARATTERI + ASIA[LINGUA][1] if LINGUA in ASIA else F.ANTON
    return sum(f(b if ord(z) > 0x2E7F else F.ANTON).getlength(z) for z in str(s)) * c / 200


F.largo = largo


def titolo(righe, sotto, y=112, corpo=76, largo=388):
    """Come i titoli delle feste: prima riga d'oro, seconda bianca, retino, bordo e ombra dura; sotto, la targa rossa."""
    righe = [r.upper() for r in righe]; lg = lambda r, c: F.largo(r, c) + SP * c * r.count(" "); c = min(corpo, *(corpo * largo / lg(r, corpo) for r in righe)); s = ""; al = 'style="%sword-spacing:%gpx"' % (famiglia(), SP * c); passo = c * (1.13 + .15 * any(z in "ÀÁÂÃÄÅÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜ" for z in righe[-1])); giu = c * (.30 + .17 * ("Ç" in righe[-1]))      # posto per gli accenti della seconda riga e, sotto, per la cediglia
    y -= max(0, y + (len(righe) - 1) * passo + giu + 37 - 260)      # con gli accenti la targa toccherebbe il telefono: tutto un po' piu' su
    for giro in (0, 1):                                    # prima tutte le ombre, poi le lettere: nessuna riga copre l'altra
        for i, r in enumerate(righe):
            yy = y + i * passo
            if not giro:
                s += F.testo(5, yy + 7, r, c, INK, c * .20, altro=al) + F.testo(0, yy, r, c, INK, c * .20, altro=al)
            else:
                q = "o" if i == 0 and len(righe) > 1 else "b"
                s += '<defs>%s</defs>' % F.retino("r%d" % i, "#F08A12" if q == "o" else "#A9ACB8", c * 1.05, yy - c, 4.6, forza=.46) + F.testo(0, yy, r, c, "url(#oro)" if q == "o" else "#fff", altro=al) + '<clipPath id="t%d"><rect x="-20" y="%g" width="480" height="%g"/></clipPath><g clip-path="url(#t%d)">%s</g>' % (i, yy - c, c * 1.4, i, F.testo(0, yy, r, c, "url(#r%d)" % i, altro=al))      # sopra le maiuscole il retino ricomincerebbe: gli accenti restano lisci
    y2 = y + (len(righe) - 1) * passo + giu; cs = min(23, 23 * (largo - 46) / F.largo(sotto, 23)); w = F.largo(sotto, cs) + 34; h = cs * 1.62; p = [(4, 2), (w, 0), (w - 6, h - 1), (-4, h + 1)]
    s += '<g transform="translate(0,%g)">%s</g>' % (y2, F.poli(p, INK, 3, 'transform="translate(3,5)"') + F.poli(p, F.ROSSO_S, 3) + F.testo(w / 2 - 1, h * .74, sotto, cs, "#fff", 0, "middle"))
    return '<g transform="translate(24,0) rotate(-4 200 %g) skewX(-5) translate(%g,0)">%s</g>' % (y, y * .087, s)


_prato = I.prato
I.prato = lambda luce: _prato(luce).replace('fill="url(#rp)"', 'fill="url(#rp)" clip-path="url(#giu)"') + '<clipPath id="giu"><rect y="722" width="393" height="150"/></clipPath>'      # sul ciglio restavano due trattini


def defs(luce):
    return A.DEFS + F.retino("rp", F.LUCI[luce]["punti"], 200, 0, 6, forza=.30)


# --- la fascia bassa della Home, nella lingua ---------------------------------------------------------------------------------
def testo_app(chiave, quale="other"):
    """Una frase dell'app nella lingua, dai suoi cataloghi (plurale: «other»)."""
    for f in ("App/Localizable.xcstrings", "Shared/Widget.xcstrings"):
        v = json.load(open(IOS + "/" + f))["strings"].get(chiave)
        if v:
            v = v["localizations"][LINGUA]; return v["substitutions"]["n"]["variations"]["plural"][quale]["stringUnit"]["value"] if "substitutions" in v else v["stringUnit"]["value"]
    raise KeyError(chiave)


def numero(n):
    """Come LocalFormat: lo spagnolo separa solo da 10.000 in su, il francese con lo spazio."""
    return "%d" % n if LINGUA == "es" and n < 10000 else "{:,}".format(n).replace(",", {"it": ".", "es": ".", "de": ".", "pt-BR": ".", "fr": "\u00a0"}.get(LINGUA, ","))


def fascia(luce, passi, minuti):
    """La striscia bassa della Home (ComicPieces.number, ComicPlaces.ribbon): prato, passi, strada, minuti. Stesse misure e stessi rimpicciolimenti dell'app."""
    t, parola = numero(passi), testo_app("unit.steps").upper(); c = min(80, 80 * 200 / F.largo(t, 80)); w = F.largo(t, c); x = w + 14; cp = min(27, 27 * (393 - 22 - 16 - x) / F.largo(parola, 27)); al = 'letter-spacing="1"'
    def filo(s, q, b):                                     # gli ideogrammi hanno il filo piu' sottile
        return min(b, q * .16) if any(ord(z) > 0x2E7F for z in s) else b
    def nastro(x, y, s, q, rot, most=340):
        k = min(1, max(.75, most / (F.largo(s, q) + 24 + 20))); r = F.nastro(0, 0, s, q, rot=0)
        if q < 20 and LINGUA in ASIA:                      # sotto i 20 punti l'app usa il carattere di sistema
            r = r.replace("<text ", '<text style="font-family:AN,%s;font-weight:900" ' % {"ja": "'Hiragino Sans'", "ko": "'Apple SD Gothic Neo'", "zh-Hans": "'PingFang SC'", "zh-Hant": "'PingFang TC'"}[LINGUA])
        return '<g transform="translate(%g,%g) rotate(%g) scale(%g)">%s</g>' % (x, y, rot, k, r)
    s = F.testo(3, 5, t, c, INK, 10, altro=al) + F.testo(0, 0, t, c, "#fff", 9, altro=al) + F.testo(0, 0, t, c, "url(#rn)", altro=al) + F.testo(x + 2, -31, parola, cp, INK, filo(parola, cp, 7)) + F.testo(x, -34, parola, cp, "#fff", filo(parola, cp, 6.5))
    s = '<g transform="translate(22,729) rotate(-4) skewX(-6)">%s</g>' % s + nastro(22 + x + 7, 729 - (x + 40) * .07 - 24, testo_app("w.of").replace("%1$@", numero(M.META)), 14.5, -4, 393 - 16 - (22 + x + 7))
    s = I.prato(luce) + I.strada(passi / M.META, luce) + s + nastro(24, 812, testo_app("home.togo.walk").replace("%1$@", str(minuti)), 12.5, -1.5); h = round(I.BASSO * P * W / 393) / (P * W / 393)
    s = '<style>%s</style>%s<svg style="position:absolute;left:0;top:0" width="393" height="%.6f" viewBox="0 %g 393 %.6f">%s</svg>' % (caratteri_css(), I.defs(luce), h, I.BASSO0, h, s)
    return I.premolt(I.scatta(s, "basso", 393, int(np.ceil(h)), P * W / 393)[:, :W * P])


def fascia_vera(luce, passi, minuti):
    """Quella che va nella 1: i pixel della Home vera, col contorno di quella disegnata (la cifra e la parola escono sopra il prato, sulla strada). La vera sta 7 pixel piu' in basso.
    Se le due non si somigliano si ferma: o la disegnata sbaglia una parola, o lo scatto e' un altro."""
    b = fascia(luce, passi, minuti)[:-7]
    if PROVA:
        return b
    v = leggi("giorno")[-b.shape[0]:]; m = cv2.erode(b[..., 3], np.ones((7, 7), np.uint8))[..., None]; m[-3:] = m[-4]; m[:, :3], m[:, -3:] = m[:, 3:4], m[:, -4:-3]; d = float((np.abs(v - b[..., :3]) * m).sum() / m.sum() / 3 * 255)
    print("   fascia: disegnata e vera differiscono in media di %.1f su 255" % d); assert d < 9, "la fascia bassa disegnata non e' quella della Home vera: guardare con store.py confronta " + LINGUA
    return np.dstack([v * m + b[..., :3] * (1 - m), b[..., 3:]])


def caratteri_css():
    return "".join("@font-face{font-family:%s;src:url('file://%s');font-weight:100 900} " % (v[0], CARATTERI + v[1]) for k, v in ASIA.items() if k == LINGUA) + "svg text{%s}" % famiglia()


def strato(o, corpo, luce="giorno"):
    s = '<style>%s</style><svg style="position:absolute;left:0;top:0" width="%d" height="%d"><defs>%s</defs>%s</svg>' % (caratteri_css(), W, H, defs(luce), M.DEFS[M.DEFS.index("<defs>"):M.DEFS.index("</svg>")] + corpo)
    z = I.scatta(s, "strato", W, H, P)[:, :W * P]; V.sopra(o, I.premolt(z if z.shape[2] == 4 else np.dstack([z, np.full(z.shape[:2], 255, np.uint8)])), 0, 0)      # tutto pieno: Chrome salva senza trasparenza


# --- telefono ---------------------------------------------------------------------------------------------------------------
def leggi(n):
    """La schermata vera della lingua, intera: 1320 x 2868."""
    f = VERE + ("" if PROVA else LINGUA + "/") + n + ".png"; a = cv2.imread(f); assert a is not None and a.shape[:2] == (H * P, W * P), "manca o e' della grandezza sbagliata: " + f
    return a[..., ::-1].astype(np.float32) / 255


def grafico():
    """Il grafico, ritagliato dentro il bordo della sua carta: dalla riga scura sotto i pulsanti (passi, chilometri) a quella in fondo alla carta. Le altezze cambiano con la lingua."""
    a = leggi("grafico"); y = np.where((a[:, 120:1200].max(2) < .35).mean(1) > .9)[0]; g = np.diff(y); i = g.argmax(); assert 1000 < g[i] < 1300, ("grafico.png: la carta non e' intera", y[i], y[i + 1])
    return a[y[i] + 4:y[i + 1] - 12, 58:1262]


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
    pezzi_grandi(); prima, SC.mento = SC.mento, lambda *a: np.full((2, 2), -9999.0)       # il filo del mento e' gia' nella testa
    ww, hh = round(300 * k) * P, round(330 * k) * P; f = FC.SloCitta(GRANDE, .1375 * 1.06 * k * P, "giorno" if luce == "sera" else luce, ss=1).rendi(posa, ww, hh, ww // 2, round(290 * k * P), SC.capo("fermo", 0) if capo is None else capo)
    SC.mento = prima
    if filo:
        n = round(filo * P); a = np.pad(f, ((n, n), (n, n), (0, 0))); y, x_ = np.mgrid[-n:n + 1, -n:n + 1]; m = cv2.GaussianBlur(cv2.dilate((a[..., 3] > .75).astype(np.float32), (np.hypot(y, x_) <= n - 1).astype(np.uint8)), (0, 0), 1.1)[..., None]
        f = a + np.dstack([np.repeat(m, 3, 2), m]) * (1 - a[..., 3:])
    gira(o, f, x, piedi - (290 - 165) * k, gradi); return o


MARGINE = 33.8                                            # margine sinistro del fumetto grande: cosi' copre quello piccolo, punta compresa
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


def fumetto(a, x, punta, gradi):
    """Il fumetto vero, ritagliato dalla schermata: stesse parole, stesso a capo, in qualunque lingua. A grandezza naturale e' gia' una volta e mezza quello nel telefono.
    Restituisce (immagine, cx, cy, gradi) per gira: x = margine sinistro (il fumetto dell'app parte sempre da li'; se e' troppo largo si mette in mezzo), punta = dove arriva la punta, in punti."""
    m = ((a[..., 0] > .78) & (a[..., 1] > .72) & (a[..., 2] > .62) & (a[..., 0] - a[..., 2] > .05)).astype(np.uint8); m[:900] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    c, _ = cv2.findContours((l == 1 + st[1:, 2].argmax()).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), c, -1, 1, -1)       # dentro, lettere comprese
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .8)      # col filo d'inchiostro
    y0, y1 = np.where(m.max(1) > .5)[0][[0, -1]]; x0, x1 = np.where(m.max(0) > .5)[0][[0, -1]]; b = 40; m = np.pad(m[y0:y1 + 1, x0:x1 + 1], b); z = np.pad(a[y0:y1 + 1, x0:x1 + 1], ((b, b), (b, b), (0, 0)))
    om = .30 * cv2.GaussianBlur(np.roll(m, (14, 4), (0, 1)), (0, 0), 9)[..., None]; m = m[..., None]; f = np.dstack([z * m, m + om * (1 - m)])
    w = (x1 - x0) / P; return f, min(x + w / 2, max(W / 2 + 6, W - 8 - w / 2)), punta - (y1 - y0) / 2 / P, gradi


def aria(a, x=36, y=22):
    """Un po' di carta in piu' attorno al grafico: nell'app il margine e' quello della carta, tagliato qui dal riquadro."""
    c = a[24, 42].copy(); a = a.copy(); a[-30:, :30] = a[-30:, -30:] = c; o = np.zeros((a.shape[0] + 2 * y, a.shape[1] + 2 * x, 3), np.float32) + c; o[y:y + a.shape[0], x:x + a.shape[1]] = a; return o


def targhe(voci, x1, y, c=25, passo=47):
    """Le tre etichette dei dati: carta bianca storta, allineate a destra e un po' a scala."""
    s = ""
    for i, t in enumerate(voci):
        w = F.largo(t, c) + 32; h = c * 1.58; p = [(4, 1), (w + 2, -1), (w - 5, h), (-4, h + 2)]
        s += '<g transform="translate(%g,%g) rotate(-3)">%s</g>' % (x1 - w - i * 9, y + i * passo, F.poli(p, INK, 3, 'transform="translate(4,6)"') + F.poli(p, "#FFFEF9", 3.2) + F.testo(w / 2, h * .76, t, c, INK, 0, "middle"))
    return s


# --- le sei -----------------------------------------------------------------------------------------------------------------------
LUCE = {"1": ("giorno", .02), "2": ("notte", .30), "3": ("giorno", .50), "4": ("sera", 1.0), "5": ("giorno", .74), "6": ("notte", .02)}


def sotto_al_titolo(q):
    """Tutto tranne il titolo."""
    luce, t = LUCE[q]
    if q == "1":                                           # solo il faccione; i passi, come nella Home, vanno sopra al titolo e cambiano con la lingua
        o = sfondo(luce, t, 800, 1.3, (220, 470)); slo(o, luce, 196, 930, 3.55, PARLA)
    elif q == "2":                                         # il fumetto vero esce dallo schermo, stesso posto
        o = sfondo(luce, t, 800, 1.3); a = leggi("notte"); telefono(o, a, 220, 612, 292, -2.5); gira(o, *fumetto(a, MARGINE, 637, -2.5))
    elif q == "3":                                         # i widget veri su uno sfondo nostro, e Slo che saluta
        o = sfondo(luce, t, 800, 1.3, (220, 560)); telefono(o, schermata_widget(), 220, 706, 372, 2); slo(o, luce, 350, 940, .92, ESULTA)
    elif q == "4":
        o = sfondo(luce, t, 800, 1.3, (220, 520)); telefono(o, leggi("festa"), 212, 612, 292, -2.5)
    elif q == "5":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("storico"), 206, 612, 292, 2.5); stacca(o, aria(grafico()), 309, 831, 220, -3)
    elif q == "6":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("salute"), 206, 612, 292, -2.5)
    return o


def col_titolo(o, q):
    luce = LUCE[q][0]; s = {"4": A.carta_jolly(349, 470, .92, 12), "6": targhe(ETICHETTE[LINGUA], 428, 338, passo=42)}.get(q, ""); strato(o, s + titolo(*TITOLI[LINGUA][q]), "giorno" if q == "1" else luce)
    if q == "1":
        b = fascia_vera(luce, 6240, 38); V.sopra(o, b, 0, H * P - b.shape[0])
    return o


def salva(o, f, *a):
    os.makedirs(os.path.dirname(f), exist_ok=True); assert cv2.imwrite(f, (np.clip(o, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8) if o.dtype != np.uint8 else o, *a), f


# --- immagine 3 ---------------------------------------------------------------------------------------------------------------------
def trova(a):
    """I due widget sulla pagina di prova dell'app (o sulla schermata Home): i due riquadri del nostro blu piu' grandi. Restituisce (x, y, w, h), prima il piccolo."""
    m = ((a[..., 2] > .55) & (a[..., 2] - a[..., 0] > .45) & (a[..., 1] < .62)).astype(np.uint8); n, _, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))
    r = sorted(sorted((tuple(int(v) for v in q[:4]) for q in st[1:]), key=lambda q: -q[2] * q[3])[:2], key=lambda q: q[2])
    assert len(r) == 2 and abs(r[0][2] / r[0][3] - 1) < .03 and abs(r[1][2] / r[1][3] - 338 / 158) < .05, r; return r


def blocco(a, k, x, y):
    """I widget del blocco schermo, dalla pagina di prova dell'app: li' sono bianchi trasparenti su una targhetta scura. Resta solo il bianco, con la sua trasparenza.
    k = pixel per punto; x, y = angolo della targhetta (294 x 108)."""
    z = a[round(y):round(y + 108 * k), round(x):round(x + 294 * k)]; f = np.median(z[round(8 * k):-round(8 * k), round(12 * k):-round(12 * k)].reshape(-1, 3), 0); m = np.clip(((z - f) / (1 - f)).min(2), 0, 1)
    m = np.clip((m - .03) / .97, 0, 1); b = round(9 * k); m[:b] = m[-b:] = 0; m[:, :b] = m[:, -b:] = 0; return m


def neve():
    """Lo sfondo del telefono: le colline della Home sotto la neve, chiare perche' i widget blu si stacchino, col traguardo in fondo. Punti 440 x 956."""
    lontana = "M-5,628 Q60,592 150,612 Q250,634 330,604 Q392,582 446,592 V960 H-5 Z"; colle = "M-5,676 Q90,630 200,652 Q300,672 446,640 V960 H-5 Z"; vicina = "M-5,742 Q120,700 236,722 Q340,740 446,706 V960 H-5 Z"; g = np.random.default_rng(5); s = ""
    for _ in range(46):
        x, y, q = g.uniform(0, 440), g.uniform(60, 600), g.uniform(1.4, 4.6); s += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" stroke="#8DB9E8" stroke-width=".8" stroke-opacity=".55"/>' % (x, y, q)
    d = '<linearGradient id="ci" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D2FF"/><stop offset=".62" stop-color="#EAF5FF"/></linearGradient>' + F.retino("ne", "#8FBBE8", 320, 640, 6, forza=.42)
    onda = lambda p, c: '<path d="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (p, c, INK)
    return '<defs>%s</defs><rect width="440" height="956" fill="url(#ci)"/>%s' % (d, s) + onda(lontana, "#C6DDF6") + F.bandiera(66, 652, 62, 40, 26, sp=2.6) + onda(colle, "#E3F0FD") + onda(vicina, "#FFFFFF") + '<path d="%s" fill="url(#ne)"/>' % vicina


def schermata_widget():
    """Solo i widget di NEAT, com'erano disposti nell'immagine approvata della 1.3: piccolo, medio, blocco schermo. Misure di iOS sul telefono grande: 170 e 364 x 170 punti.
    widget.png: la schermata Home coi due widget; blocco.png: la pagina di prova dell'app (debugWidget), da cui viene solo il blocco schermo."""
    a = leggi("widget"); b = 4; piccolo, medio = [a[y + b:y + h - b, x + b:x + w - b] for x, y, w, h in trova(a)]      # senza il filo di luce che iOS mette sul bordo
    oro = [float(((z[..., 0] > .9) & (z[..., 1] > .6) & (z[..., 1] < .85) & (z[..., 2] < .4)).mean() * 100) for z in (piccolo, medio)]
    assert min(oro) > .3, "nei widget manca la riga del solito (oro %.2f%% e %.2f%%): rifare gli scatti widget di %s" % (*oro, LINGUA)
    a = leggi("blocco"); m = trova(a)[1]; k = m[2] / 338; x, y = m[0] + m[2] / 2 - 147 * k, m[1] + m[3] + 28 * k
    o = np.zeros((H * P, W * P, 3), np.float32); strato(o, neve()); alto = 76
    def posa(z, y, w, h, r=27):
        z = cv2.resize(np.clip(z, 0, 1), (w * P, h * P), interpolation=cv2.INTER_CUBIC); f = WG.forma(h * P, w * P, r * P); x0, y0 = (W - w) * P // 2, y * P; c = np.zeros((H * P, W * P), np.float32); c[y0 + 8 * P:y0 + 8 * P + h * P, x0:x0 + w * P] = f[..., 0]
        om = cv2.GaussianBlur(c, (0, 0), 9 * P)[..., None] * .26; o[:] = o * (1 - om) + WG.hx("#0B1B3A") * om; t = o[y0:y0 + h * P, x0:x0 + w * P]; t[:] = np.clip(z, 0, 1) * f + t * (1 - f)
    posa(piccolo, alto, 170, 170, 33); posa(medio, alto + 192, 364, 170, 33);      # piu' tondi del ritaglio di iOS: agli angoli non resta lo sfondo della Home
    b = cv2.resize(blocco(a, k, x, y), (316 * P, 116 * P), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); posa(WG.hx("#26406B") * (1 - b) + b, alto + 384, 316, 116)
    strato(o, '<g transform="scale(%g)">%s</g>' % (W / 393, F.stato(ORE[LINGUA]).replace("#fff", INK))); return o


def fila(file, w, m=26, colonne=6):
    """Le immagini, rimpicciolite a larghezza w, su carta grigia."""
    h = round(w * 2868 / 1320); righe = -(-len(file) // colonne); o = np.full((righe * (h + m) + m, colonne * (w + m) + m, 3), 243, np.uint8)
    for i, f in enumerate(file):
        y, x = m + (i // colonne) * (h + m), m + (i % colonne) * (w + m); o[y:y + h, x:x + w] = cv2.resize(cv2.imread(f), (w, h), interpolation=cv2.INTER_AREA)
    return o


def jpg(n, o):
    salva(o, OUT + n, [cv2.IMWRITE_JPEG_QUALITY, 90]); print(n, o.shape, os.path.getsize(OUT + n) // 1024, "KB", flush=True)


def definitive(l, quali):
    global LINGUA
    LINGUA = l; d = OUT + "definitive/%s/" % l
    for q in quali:
        salva(col_titolo(sotto_al_titolo(q), q), d + q + ".png"); print(l, q, flush=True)
    if all(os.path.exists(d + q + ".png") for q in "123456"):
        jpg("T-060-%s.jpg" % l, fila([d + q + ".png" for q in "123456"], 660, colonne=3))


NOMI = dict(zip(LINGUE, ("italiano", "inglese", "spagnolo", "francese", "tedesco", "portoghese (Brasile)", "giapponese", "coreano", "cinese semplificato", "cinese tradizionale")))


def tutte():
    """Il foglio unico, da guardare sul telefono: una riga per lingua, sei immagini, col nome della lingua sopra."""
    r = []
    for l in LINGUE:
        t = np.full((58, 6 * 366 + 26, 3), 243, np.uint8); cv2.putText(t, NOMI[l], (26, 46), cv2.FONT_HERSHEY_DUPLEX, 1.2, (24, 24, 24), 2, cv2.LINE_AA); r += [t, fila([OUT + "definitive/%s/%s.png" % (l, q) for q in "123456"], 340)[18:-8]]
    jpg("T-060-tutte.jpg", np.vstack(r))


def misure(righe, sotto, corpo=76, largo_=388):
    """Altezza delle lettere del titolo e della targa, in punti su 440: le stesse regole di titolo()."""
    righe = [r.upper() for r in righe]; return min(corpo, *(corpo * largo_ / (F.largo(r, corpo) + SP * corpo * r.count(" ")) for r in righe)), min(23, 23 * (largo_ - 46) / F.largo(sotto, 23))


def prova():
    """I titoli tradotti sulle schermate italiane: ingombro, a capo, segni, grandezza. Un foglio per immagine, dieci lingue, piu' le miniature come nella ricerca dell'App Store."""
    global LINGUA, PROVA
    PROVA = True; print("altezza delle lettere: titolo / targa, in punti su 440"); print("%-8s" % "" + "".join("%14s" % q for q in "123456"))
    for l in LINGUE:
        LINGUA = l; print("%-8s" % l + "".join("%14s" % ("%.0f / %.1f" % misure(*TITOLI[l][q])) for q in "123456"))
    for q in "123456":
        LINGUA = "it"; base = sotto_al_titolo(q)
        for l in LINGUE:
            LINGUA = l; salva(col_titolo(base.copy(), q), OUT + "prova/%s/%s.jpg" % (l, q), [cv2.IMWRITE_JPEG_QUALITY, 93])
        jpg("T-060-titoli-%s.jpg" % q, fila([OUT + "prova/%s/%s.jpg" % (l, q) for l in LINGUE], 440, colonne=5))
    jpg("T-060-titoli-miniature.jpg", fila([OUT + "prova/%s/%s.jpg" % (l, q) for l in LINGUE for q in "123456"], 230, 14, 12))


# --- dagli scatti ---------------------------------------------------------------------------------------------------------------------
SLO = dict(notte=(170, 1470, 650, 2180), festa=(240, 1330, 720, 2140), salute=(330, 1440, 800, 2080))      # x0, y0, x1, y1 di Slo in pixel: non cambia con la lingua


def scegli(l, nome):
    """Dalla raffica lo scatto con Slo piu' simile a quello italiano approvato: occhi aperti, stessa posa. Solo scatti freschi: quelli di un altro giro restano li'."""
    x0, y0, x1, y1 = SLO[nome]; pezzo = lambda f: cv2.resize(cv2.imread(f)[y0:y1, x0:x1], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).astype(np.float32); rif = pezzo(VERE + nome + ".png")
    d = sorted((float(np.abs(pezzo(f) - rif).mean()), f) for f in glob.glob(OUT + "raffica/%s-??.png" % nome) if time.time() - os.path.getmtime(f) < 600); os.makedirs(VERE + l, exist_ok=True); shutil.copy(d[0][1], VERE + "%s/%s.png" % (l, nome))
    print("   %s: scelto %s, differenza %.1f (le altre da %.1f a %.1f)" % (nome, os.path.basename(d[0][1]), d[0][0], d[1][0], d[-1][0]))


def confronta(lingue):
    """La fascia disegnata (sopra) contro la Home vera (sotto), una lingua per colonna. La vera sta 7 pixel piu' in basso, e cosi' la si posa nella 1."""
    global LINGUA, PROVA
    r = []
    for l in lingue:
        LINGUA, PROVA = l, not os.path.exists(VERE + l + "/giorno.png"); b = fascia("giorno", 6240, 38); v = leggi("giorno")[-b.shape[0]:]; m = b[..., 3:] > .99; d = [float((np.abs(np.roll(v, -k, 0) - b[..., :3]) * m)[:-20].mean() * 255) for k in range(16)]
        k = int(np.argmin(d)); print("%s: fascia disegnata %d pixel piu' in alto, differenza media %.1f%s" % (l, k, d[k], "   (Home italiana)" if PROVA else "")); r.append(np.vstack([b[..., :3] + (1 - b[..., 3:]), v]))
    jpg("T-060-fascia.jpg", (np.clip(np.hstack([cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for z in r]), 0, 1)[..., ::-1] * 255).astype(np.uint8))


if __name__ == "__main__":
    q = sys.argv[1:]
    if q[:1] == ["prova"]:
        prova()
    elif q[:1] == ["tutte"]:
        tutte()
    elif q[:1] == ["scegli"]:
        scegli(*q[1:])
    elif q[:1] == ["confronta"]:
        confronta(q[1:] or [l for l in LINGUE if os.path.exists(VERE + l + "/giorno.png")] or ["it"])
    else:
        for x in q or LINGUE:
            l, _, n = x.partition(":"); definitive(l, n or "123456")
