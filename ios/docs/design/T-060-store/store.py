"""T-060: le sei immagini dello store per la 2.0, 1320 x 2868 (440 x 956 punti, 3 pixel per punto). Definitive in italiano (D-078).
python store.py [1 2 ...]  -> t060/pezzi/N.png     |  python store.py foglio  -> t060/T-060-definitive*.jpg     |  python store.py lingue -> t060/T-060-titoli-lingue.png
Usa i disegni gia' fatti: citta' e Slo con la sciarpa (T-046), scritte della Home (T-042), widget (T-056). Dentro i telefoni ci sono schermate vere: scatta.sh le mette
in t060/schermate; finche' una manca si usa quella provvisoria di SCHERMATE, e lo si dice. I segni di tutte le lingue li controlla caratteri.py.
SORGENTI: la cartella docs/design che contiene T-036 ... T-056 (finche' quei rami non sono uniti, una copia in t060/sorgenti)."""
import json, os, shutil, sys
sys.dont_write_bytecode = True
OUT = "/Volumes/SSD/Temp/NEAT/t060/"; QUI = os.path.dirname(os.path.abspath(__file__))
SORG = os.path.join(QUI, "..") if os.path.isdir(os.path.join(QUI, "../T-056-ritocchi")) else OUT + "sorgenti/ios/docs/design"
sys.path[:0] = [os.path.join(SORG, d) for d in ("T-056-ritocchi", "T-046-citta", "T-041-mondo", "T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image, ImageFont
import home as M, widget as WG
from home import S, F, V, I, FC, INK
import m4 as A, sciarpa as SC
for d in ("lavoro/", "pezzi/"):
    os.makedirs(OUT + d, exist_ok=True)
I.L = OUT + "lavoro/"; P, W, H = 3, 440, 956
T = "/Volumes/SSD/Temp/NEAT/"
VERE = OUT + "schermate/"                                  # le schermate vere, 1320 x 2868 (scatta.sh)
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

# Schermate provvisorie: file, riquadro (x, y, w, h) in pixel. Ritagli piccoli da fogli di prova; quelle vere, intere, stanno in t060/schermate/NOME.png.
SCHERMATE = dict(
    notte=(T + "t057/T-057-home.jpg", (676, 64, 620, 1348)), festa=(T + "t052/iphone-pagine-feste.png", (732, 789, 361, 783)), storico=(T + "t052/iphone-pagine-feste.png", (0, 0, 361, 783)),
    grafico=(OUT + "lavoro/grafico.png", (26, 226, 388, 386)), salute=(T + "t052/iphone-primo-avvio.png", (1464, 1577, 361, 783)), blocco=(T + "t052/iphone-widget-anteprima.png", (733, 0, 360, 783)))
GRAFICO = (58, 1396, 1204, 1106)                           # riquadro del grafico in schermate/grafico.png (x, y, w, h in pixel), dentro il bordo della carta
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
           "5": (("歩いてきた道を", "見てみよう"), "週・月・年と自己ベスト"), "6": (("あなたのデータは、", "あなただけのもの"), "誰も見ません。私たち開発者も")},
    # coreano e cinese: solo i titoli gia' approvati, col loro sottotitolo della 1.3 (il 2 cambiera')
    "ko": {"2": (("몇 걸음", "남았나요?"), "남은 걷기 시간(분)과 거리(km)"), "3": (("언제나", "한눈에"), "홈 화면과 잠금 화면 위젯"), "4": (("매일 늘려요", "연속 기록"), "15일 연속 달성할 때마다 지킴이 획득"), "6": (("내 데이터는", "나만의 것"), "아무도 보지 않아요. 저희도요")},
    "zh-Hans": {"2": (("还差", "多少步？"), "换算成步行分钟数和公里数"), "3": (("随时", "一眼可见"), "主屏幕和锁定屏幕小组件"), "4": (("每天延续", "连续记录"), "每连续达标15天，获得一个护身符"), "6": (("你的数据", "只属于你"), "没人能看到，连我们也不能")},
    "zh-Hant": {"2": (("還差", "幾步？"), "換算成步行分鐘數和公里數"), "3": (("隨時", "一眼就看到"), "主畫面與鎖定畫面小工具"), "4": (("每天延續", "連續紀錄"), "每連續達標15天，獲得一個護身符"), "6": (("你的資料", "只屬於你"), "沒有人看得到，連我們也不行")}}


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
    righe = [r.upper() for r in righe]; lg = lambda r, c: F.largo(r, c) + SP * c * r.count(" "); c = min(corpo, *(corpo * largo / lg(r, corpo) for r in righe)); s = ""; al = 'style="%sword-spacing:%gpx"' % (famiglia(), SP * c); passo = c * (1.13 + .15 * any(z in "ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜ" for z in righe[-1]))      # posto per gli accenti della seconda riga
    for giro in (0, 1):                                    # prima tutte le ombre, poi le lettere: nessuna riga copre l'altra
        for i, r in enumerate(righe):
            yy = y + i * passo
            if not giro:
                s += F.testo(5, yy + 7, r, c, INK, c * .20, altro=al) + F.testo(0, yy, r, c, INK, c * .20, altro=al)
            else:
                q = "o" if i == 0 and len(righe) > 1 else "b"
                s += '<defs>%s</defs>' % F.retino("r%d" % i, "#F08A12" if q == "o" else "#A9ACB8", c * 1.05, yy - c, 4.6, forza=.46) + F.testo(0, yy, r, c, "url(#oro)" if q == "o" else "#fff", altro=al) + '<clipPath id="t%d"><rect x="-20" y="%g" width="480" height="%g"/></clipPath><g clip-path="url(#t%d)">%s</g>' % (i, yy - c, c * 1.4, i, F.testo(0, yy, r, c, "url(#r%d)" % i, altro=al))      # sopra le maiuscole il retino ricomincerebbe: gli accenti restano lisci
    y2 = y + (len(righe) - 1) * passo + c * .30; cs = min(23, 23 * (largo - 46) / F.largo(sotto, 23)); w = F.largo(sotto, cs) + 34; h = cs * 1.62; p = [(4, 2), (w, 0), (w - 6, h - 1), (-4, h + 1)]
    s += '<g transform="translate(0,%g)">%s</g>' % (y2, F.poli(p, INK, 3, 'transform="translate(3,5)"') + F.poli(p, F.ROSSO_S, 3) + F.testo(w / 2 - 1, h * .74, sotto, cs, "#fff", 0, "middle"))
    return '<g transform="translate(24,0) rotate(-4 200 %g) skewX(-5) translate(%g,0)">%s</g>' % (y, y * .087, s)


_prato = I.prato
I.prato = lambda luce: _prato(luce).replace('fill="url(#rp)"', 'fill="url(#rp)" clip-path="url(#giu)"') + '<clipPath id="giu"><rect y="722" width="393" height="150"/></clipPath>'      # sul ciglio restavano due trattini


def defs(luce):
    return A.DEFS + F.retino("rp", F.LUCI[luce]["punti"], 200, 0, 6, forza=.30)


def strato(o, corpo, luce="giorno"):
    s = "".join("@font-face{font-family:%s;src:url('file://%s');font-weight:100 900} " % (v[0], CARATTERI + v[1]) for k, v in ASIA.items() if k == LINGUA)
    s = '<style>%ssvg text{%s}</style><svg style="position:absolute;left:0;top:0" width="%d" height="%d"><defs>%s</defs>%s</svg>' % (s, famiglia(), W, H, defs(luce), M.DEFS[M.DEFS.index("<defs>"):M.DEFS.index("</svg>")] + corpo)
    z = I.scatta(s, "strato", W, H, P)[:, :W * P]; V.sopra(o, I.premolt(z if z.shape[2] == 4 else np.dstack([z, np.full(z.shape[:2], 255, np.uint8)])), 0, 0)      # tutto pieno: Chrome salva senza trasparenza


# --- telefono ---------------------------------------------------------------------------------------------------------------
def leggi(n):
    """La schermata vera se c'e', se no la provvisoria. Le vere sono intere: 1320 x 2868."""
    f = VERE + "%s.png" % n; vera = os.path.exists(f); print("   %s: %s" % (n, "schermata vera" if vera else "PROVVISORIA"))
    f, taglio = (f, GRAFICO if n == "grafico" else (0, 0, W * P, H * P)) if vera else SCHERMATE[n]; a = cv2.imread(f); assert not vera or a.shape[:2] == (H * P, W * P), (f, a.shape)
    assert taglio, "misura GRAFICO su " + f; x, y, w, h = taglio; return a[y:y + h, x:x + w, ::-1].astype(np.float32) / 255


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
    Restituisce (immagine, cx, cy, gradi) per gira: x = centro, punta = dove arriva la punta, in punti."""
    m = ((a[..., 0] > .78) & (a[..., 1] > .72) & (a[..., 2] > .62) & (a[..., 0] - a[..., 2] > .05)).astype(np.uint8); m[:900] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    c, _ = cv2.findContours((l == 1 + st[1:, 2].argmax()).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), c, -1, 1, -1)       # dentro, lettere comprese
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .8)      # col filo d'inchiostro
    y0, y1 = np.where(m.max(1) > .5)[0][[0, -1]]; x0, x1 = np.where(m.max(0) > .5)[0][[0, -1]]; b = 40; m = np.pad(m[y0:y1 + 1, x0:x1 + 1], b); z = np.pad(a[y0:y1 + 1, x0:x1 + 1], ((b, b), (b, b), (0, 0)))
    om = .30 * cv2.GaussianBlur(np.roll(m, (14, 4), (0, 1)), (0, 0), 9)[..., None]; m = m[..., None]; f = np.dstack([z * m, m + om * (1 - m)])
    return f, x, punta - (y1 - y0) / 2 / P, gradi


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


ETICHETTE = {"it": ("NIENTE ACCOUNT", "NIENTE PUBBLICITÀ", "NIENTE TRACCIAMENTO")}


# --- le sei -----------------------------------------------------------------------------------------------------------------------
def una(q):
    luce, t = {"1": ("giorno", .02), "2": ("notte", .30), "3": ("giorno", .50), "4": ("sera", 1.0), "5": ("giorno", .74), "6": ("notte", .02)}[q]
    tit = titolo(*TITOLI[LINGUA][q])
    if q == "1":                                           # solo il faccione, coi passi come nella Home
        o = sfondo(luce, t, 800, 1.3, (220, 470)); slo(o, luce, 196, 930, 3.55, PARLA); strato(o, tit)
        b = M.basso(luce, 6240, "38 minuti di camminata all'obiettivo"); b = cv2.resize(b, (W * P, round(b.shape[0] * W / 393)), interpolation=cv2.INTER_CUBIC); V.sopra(o, b, 0, H * P - b.shape[0])
    elif q == "2":                                         # il fumetto vero esce dallo schermo, stesso posto
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("notte"), 220, 612, 292, -2.5); gira(o, *fumetto(leggi("notte"), 226, 637, -2.5)); strato(o, tit, luce)
    elif q == "3":                                         # i widget veri su uno sfondo nostro, e Slo che saluta
        o = sfondo(luce, t, 800, 1.3, (220, 560)); telefono(o, schermata_widget(), 220, 706, 372, 2); slo(o, luce, 350, 940, .92, ESULTA); strato(o, tit)
    elif q == "4":
        o = sfondo(luce, t, 800, 1.3, (220, 520)); telefono(o, leggi("festa"), 212, 612, 292, -2.5); strato(o, A.carta_jolly(349, 470, .92, 12) + tit, luce)
    elif q == "5":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("storico"), 206, 612, 292, 2.5); stacca(o, aria(leggi("grafico")), 309, 831, 220, -3); strato(o, tit)
    elif q == "6":
        o = sfondo(luce, t, 800, 1.3); telefono(o, leggi("salute"), 206, 612, 292, -2.5); strato(o, targhe(ETICHETTE[LINGUA], 428, 338, passo=42) + tit, luce)
    cv2.imwrite(OUT + "pezzi/%s.png" % q, (np.clip(o, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)); print(q, o.shape, flush=True)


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
    schermate/widget.png: la schermata Home coi due widget; schermate/blocco.png: la pagina di prova dell'app (debugWidget), da cui viene solo il blocco schermo."""
    if os.path.exists(VERE + "widget.png"):
        a = leggi("widget"); b = 4; piccolo, medio = (a[y + b:y + h - b, x + b:x + w - b] for x, y, w, h in trova(a))      # senza il filo di luce che iOS mette sul bordo
    else:                                                  # i disegni di T-056, uguali all'app
        print("   widget: PROVVISORIA, disegnata"); st = ("6.240", ("800", "più", "del solito"), 0); piccolo, medio = WG.due(False, st), WG.due(True, st)
    a = leggi("blocco"); k, x, y = 360 / 402, 47, 521      # della provvisoria
    if os.path.exists(VERE + "blocco.png"):
        m = trova(a)[1]; k = m[2] / 338; x, y = m[0] + m[2] / 2 - 147 * k, m[1] + m[3] + 28 * k
    o = np.zeros((H * P, W * P, 3), np.float32); strato(o, neve()); alto = 76
    def posa(z, y, w, h, r=27):
        z = cv2.resize(np.clip(z, 0, 1), (w * P, h * P), interpolation=cv2.INTER_CUBIC); f = WG.forma(h * P, w * P, r * P); x0, y0 = (W - w) * P // 2, y * P; c = np.zeros((H * P, W * P), np.float32); c[y0 + 8 * P:y0 + 8 * P + h * P, x0:x0 + w * P] = f[..., 0]
        om = cv2.GaussianBlur(c, (0, 0), 9 * P)[..., None] * .26; o[:] = o * (1 - om) + WG.hx("#0B1B3A") * om; t = o[y0:y0 + h * P, x0:x0 + w * P]; t[:] = np.clip(z, 0, 1) * f + t * (1 - f)
    posa(piccolo, alto, 170, 170, 33); posa(medio, alto + 192, 364, 170, 33);      # piu' tondi del ritaglio di iOS: agli angoli non resta lo sfondo della Home
    b = cv2.resize(blocco(a, k, x, y), (316 * P, 116 * P), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); posa(WG.hx("#26406B") * (1 - b) + b, alto + 384, 316, 116)
    strato(o, '<g transform="scale(%g)">%s</g>' % (W / 393, F.stato("09:41").replace("#fff", INK))); return o


def riga(nomi, w, m=26, colonne=6):
    h = round(w * 2868 / 1320); righe = -(-len(nomi) // colonne); o = np.full((righe * (h + m) + m, colonne * (w + m) + m, 3), 243, np.uint8)
    for i, n in enumerate(nomi):
        y, x = m + (i // colonne) * (h + m), m + (i % colonne) * (w + m); o[y:y + h, x:x + w] = cv2.resize(cv2.imread(OUT + "pezzi/%s.png" % n), (w, h), interpolation=cv2.INTER_AREA)
    return o


def foglio():
    jpg = lambda n, o: (cv2.imwrite(OUT + n, o, [cv2.IMWRITE_JPEG_QUALITY, 90]), print(n, o.shape, os.path.getsize(OUT + n) // 1024, "KB"))
    jpg("T-060-definitive.jpg", riga("123456", 660, 26, 3)); jpg("T-060-definitive-in-fila.jpg", riga("123456", 520, 22)); jpg("T-060-prima.jpg", cv2.imread(OUT + "pezzi/1.png"))


def lingue():
    """Solo i titoli, su blu: quanto si rimpiccioliscono, se escono dal bordo, se tutti i segni sono del carattere giusto. Manca il titolo dove non e' ancora tradotto."""
    global LINGUA
    r = []
    for l in [k for k in TITOLI if k != "it"]:
        LINGUA = l; z = []
        for n in "123456":
            o = np.zeros((H * P, W * P, 3), np.float32) + WG.hx("#1767DE")
            if n in TITOLI[l]:
                strato(o, titolo(*TITOLI[l][n]))
            z.append(cv2.resize(o[:300 * P], (560, round(300 * 560 / 440)), interpolation=cv2.INTER_AREA))
        r.append(np.hstack([np.pad(q, ((6, 6), (6, 6), (0, 0)), constant_values=1) for q in z]))
    LINGUA = "it"; cv2.imwrite(OUT + "T-060-titoli-lingue.png", (np.clip(np.vstack(r), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8))


if __name__ == "__main__":
    q = sys.argv[1:] or [*"123456"]
    if q[0] in ("foglio", "lingue"):
        globals()[q[0]]()
    else:
        for n in q:
            una(n)
