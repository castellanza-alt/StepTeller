"""T-043: quattro proposte per l'icona, a livelli per Icon Composer.  python icone.py [A B C D]
Scrive /Volumes/SSD/Temp/NEAT/t043/<nome>.icon e le rese di Apple (ictool) in t043/rese/. Solo la testa di oggi e disegno vettoriale."""
import json, math, os, subprocess, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(QUI, "../T-041-mondo"), os.path.join(QUI, "../T-042-interfaccia")]
import cv2, numpy as np
from PIL import Image
import comandi as ui
from figura import Figura
from fermo import D
OUT = "/Volumes/SSD/Temp/NEAT/t043/"; N = 1024
ICT = "/Applications/Xcode.app/Contents/Applications/Icon Composer.app/Contents/Executables/ictool"
INK, CREMA = "#141414", "#FFF3DA"
RESE = ("Default", "Dark", "TintedDark", "TintedLight", "ClearLight", "ClearDark")
VOLTO = {"testa", "bocca_chiusa", "bocca_parla", "bocca_aperta", "bocca_felice", "occhio_s", "occhio_d", "felice_s", "felice_d", "chiuso_s", "chiuso_d"}


def slo(k, cx, cy, pose, solo_testa=True, rot=0, orlo=13):
    """Slo a k pixel per punto dell'immagine: (cx, cy) = centro della testa, oppure i piedi se intera. orlo: contorno nero in piu', perche' regga a 29 punti."""
    f = Figura(D + "slo/oggi", k, "giorno", ss=2)
    if solo_testa:
        for n in f.img:
            if n not in VOLTO:
                a = f.img[n]; f.img[n] = (a[0] * 0, *a[1:])
        x, y = cx + (480 - 521.5) * k, cy + (1280 - 380) * k
    else:
        x, y = cx, cy
    M = 300; a = f.rendi({**pose, ("ombra", "op"): 0}, N + 2 * M, N + 2 * M, round(x + M), round(y + M))
    if solo_testa:                                        # il mento: via l'attacco del collo, il contorno si chiude liscio
        from scipy.interpolate import splprep, splev
        c = max(cv2.findContours((a[..., 3] > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float)
        X = lambda v: x + M + (v - 480) * k; sotto = (c[:, 0] > X(330)) & (c[:, 0] < X(730)) & (c[:, 1] > cy + M)
        i = np.flatnonzero(sotto); i = int(i[np.argmax(np.diff(np.append(i, i[0] + len(c))) > 1)]) + 1       # si parte subito dopo il collo
        q = np.roll(c, -i, 0)[:int((~sotto).sum())]; t, _ = splprep(np.vstack([q[::9], q[:1]]).T, s=len(q) * .15, per=True); q = np.array(splev(np.linspace(0, 1, 3000), t)).T
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        pelle = np.array([.86, .83, .77, 1], np.float32); giu = np.zeros_like(m); giu[round(cy + M + 285 * k):, round(X(385)):round(X(690))] = 1
        a = a + pelle * (1 - a[..., 3:]) * giu[..., None]                      # quel poco che manca sotto, dentro il contorno nuovo
        li = np.zeros_like(m); cv2.polylines(li, [np.round(q * 16).astype(np.int32)], True, 255, round(15 * k), cv2.LINE_AA, 4); li = li[..., None] / 255.0 * giu[..., None]
        a = a * (1 - li) + np.array([.078, .078, .078, 1]) * li; a = (a * (m[..., None] / 255.0)).astype(np.float32)
    if rot:
        a = cv2.warpAffine(a, cv2.getRotationMatrix2D((cx + M, cy + M), rot, 1), a.shape[1::-1], flags=cv2.INTER_CUBIC)
    a = np.clip(a, 0, 1)
    if orlo:
        d = cv2.dilate((a[..., 3] > .5).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * orlo + 1,) * 2))
        al = np.maximum(cv2.GaussianBlur(d, (0, 0), 1.6).astype(np.float32) / 255, a[..., 3])[..., None]
        a = np.concatenate([a[..., :3] + .078 * (al - a[..., 3:]), al], 2)
    a = a[M:M + N, M:M + N]; al = np.maximum(a[..., 3:], 1e-4)
    return Image.fromarray((np.clip(np.concatenate([a[..., :3] / al, a[..., 3:]], 2), 0, 1) * 255 + .5).astype(np.uint8))


def svg(c, defs=""):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">%s%s</svg>' % ("<defs>%s</defs>" % defs if defs else "", c)


poli = lambda p, col, sp=0, al="": '<path d="M%s Z" fill="%s" %s %s/>' % (" L".join("%.1f,%.1f" % tuple(q) for q in p), col, 'stroke="%s" stroke-width="%g" stroke-linejoin="round"' % (INK, sp) if sp else "", al)


def raggi(cx, cy, n, col, fase=0):
    s = ""
    for i in range(n):
        a = 2 * math.pi * i / n + fase; b = a + math.pi / n
        s += poli([(cx, cy), (cx + 1500 * math.cos(a), cy + 1500 * math.sin(a)), (cx + 1500 * math.cos(b), cy + 1500 * math.sin(b))], col)
    return svg(s)


def puntini(col, y0, passo=44, forza=.46):
    """Il retino della Home, in grande: cresce verso il basso."""
    s = ""; r = 0; y = y0
    while y < N + passo:
        t = min(1, (y - y0) / (N - y0)); q = passo * forza * t ** .8
        s += "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x * passo + (r % 2) * passo / 2, y, q, col) for x in range(-1, N // passo + 2) if q > 2)
        y += passo / 2; r += 1
    return svg(s)


def rgb(h, a=1):
    return "srgb:%.5f,%.5f,%.5f,%.5f" % (*[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], a)


def sfuma(a, b):
    return {"linear-gradient": [rgb(a), rgb(b)], "orientation": {"start": {"x": .5, "y": 0}, "stop": {"x": .5, "y": 1}}}


def scrivi(nome, chiaro, scuro, gruppi):
    """gruppi, dal davanti al fondo: (nome, [(file, contenuto, {aspetto: opacita'})], ombra)."""
    c = OUT + nome + ".icon/"; os.makedirs(c + "Assets", exist_ok=True); g = []
    for n, livelli, ombra in gruppi:
        l = []
        for f, x, op in livelli:
            if isinstance(x, str):
                open(c + "Assets/" + f, "w").write(x)
            else:
                x.save(c + "Assets/" + f, optimize=True)
            v = {"name": f.split(".")[0], "image-name": f, "glass": False}
            if op:
                v["opacity-specializations"] = [{"value": op.get("", 1)}] + [{"appearance": k, "value": q} for k, q in op.items() if k]
            l.append(v)
        g.append({"name": n, "layers": l, "specular": False, "shadow": {"kind": "neutral", "opacity": ombra}, "translucency": {"enabled": False, "value": 0}})
    json.dump({"fill-specializations": [{"value": sfuma(*chiaro)}, {"appearance": "dark", "value": sfuma(*scuro)}], "groups": g, "supported-platforms": {"squares": "shared"}}, open(c + "icon.json", "w"), indent=1)
    os.makedirs(OUT + "rese", exist_ok=True)
    for r in RESE:
        p = subprocess.run([ICT, OUT + nome + ".icon", "--export-image", "--output-file", OUT + "rese/%s-%s.png" % (nome, r), "--platform", "iOS", "--rendition", r, "--width", "1024", "--height", "1024", "--scale", "1"], capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
    print(nome, flush=True)


def muso():
    t = slo(1.19, 508, 520, {("bocca", "forma"): 3.0, ("bocca", "y"): -6}, rot=6, orlo=16)
    scrivi("A-muso", ("#F5382A", "#D3170F"), ("#7E0F0A", "#2E0403"), [("Slo", [("slo.png", t, None)], .4), ("Raggi", [("raggi.svg", raggi(508, 520, 9, "#A80F09", .1), {"": .55, "dark": .5, "tinted": .25})], 0)])


def spunta():
    k = 1.22; t = slo(k, 500, 1024 - (496 - 380) * k, {("occhio_s", "y"): -14, ("occhio_d", "y"): -14, ("occhio_s", "x"): -4, ("occhio_d", "x"): -4}, orlo=16)
    scrivi("B-spunta", ("#0A4FD8", "#55B8FF"), ("#081338", "#24439A"), [("Slo", [("slo.png", t, None)], .4), ("Retino", [("retino.svg", puntini("#FFFFFF", 330), {"": .35, "dark": .12, "tinted": .15})], 0)])


def monte():
    s = poli([(-330, 1000), (395, 150), (512, 112), (629, 150), (1354, 1000)], "#1F4FB8", 30)
    neve = [(395, 150), (512, 112), (629, 150), (862, 423), (770, 400), (716, 500), (628, 392), (512, 560), (396, 392), (308, 500), (254, 400), (162, 423)]
    s += poli(neve, "#FFFFFF", 26)
    prato = '<path d="M-40,850 Q512,740 1064,850 V1064 H-40 Z" fill="#7FBF69" stroke="%s" stroke-width="30"/>' % INK
    t = slo(.50, 512, 962, {("bocca", "forma"): 2.0}, solo_testa=False, orlo=16)
    scrivi("C-mondo", ("#3F9DF5", "#A9DCFF"), ("#0A1540", "#2C4C9C"), [("Slo", [("slo.png", t, None)], .3), ("Prato", [("prato.svg", svg(prato), {"": 1, "dark": .8, "tinted": .35})], 0), ("Monte", [("monte.svg", svg(s), {"": 1, "dark": .85, "tinted": .4})], 0)])


def bandierina():
    """La bandierina della Home, in grande: quattro per tre, un'onda sola, l'ombra dura delle targhe."""
    x0, y0, w, h = 262, 200, 580, 400
    f = lambda u, v: (x0 + u * w, y0 + v * h - 40 * math.sin(u * 5.4) * min(1, u * 2.2) + 10 * u)
    U = lambda a, b: [a + (b - a) * i / 14 for i in range(15)]
    pezzo = lambda a, b, c, d: [f(u, c) for u in U(a, b)] + [f(u, d) for u in reversed(U(a, b))]
    s = "".join(poli(pezzo(i / 4, (i + 1) / 4, j / 3, (j + 1) / 3), "url(#r)" if (i + j) % 2 == 0 else CREMA) for i in range(4) for j in range(3))
    asta = lambda sp, c: '<path d="M%g,164 V880" stroke="%s" stroke-width="%g" stroke-linecap="round"/>' % (x0 - 14, c, sp)
    o = 'transform="rotate(-5 512 512) translate(-22,-4)"'
    d = '<linearGradient id="r" gradientUnits="userSpaceOnUse" x1="0" y1="160" x2="0" y2="640"><stop offset="0" stop-color="#F0372B"/><stop offset="1" stop-color="#CF1C14"/></linearGradient>'
    b = "<g %s>%s%s%s%s</g>" % (o, s, poli(pezzo(0, 1, 0, 1), "none", 40), asta(88, INK), asta(30, "#F3D9A4"))
    ombra = '<g transform="translate(20,34)"><g %s>%s%s</g></g>' % (o, poli(pezzo(0, 1, 0, 1), INK, 40), asta(88, INK))
    scrivi("D-bandierina", ("#FFE06A", "#FFA91A"), ("#2A2F55", "#0D1130"), [("Bandierina", [("bandierina.svg", svg(b, d), None), ("ombra.svg", svg(ombra), {"": 1, "dark": 1, "tinted": 0})], .3), ("Retino", [("retino.svg", puntini("#F08A12", 330), {"": .75, "dark": .10, "tinted": .15})], 0)])


if __name__ == "__main__":
    for k, f in dict(A=muso, B=spunta, C=monte, D=bandierina).items():
        if len(sys.argv) < 2 or k in sys.argv[1:]:
            f()
