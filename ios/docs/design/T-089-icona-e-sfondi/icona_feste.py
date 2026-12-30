"""Le icone delle feste (T-089): python icona_feste.py -> carnevale.icon e san-valentino.icon, qui accanto.
Stessa Slo e stessa posa di `icona.py`: cambiano solo quello che indossa (addosso) e lo sfondo (blu o rosa, e le figure dietro). Prima va lanciato icona.py."""
import json, os, shutil, subprocess, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI)
import numpy as np, cv2
from PIL import Image
import icona as I, mascherina_t077 as G
T = I.T; CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; INK = "#0d0d0f"


def svg_png(corpo, nome, lato=2048):
    """Un SVG da 1024 reso trasparente; RGB premoltiplicato, alla misura della tela di icona.py."""
    f, o = T + nome + ".html", T + nome + "-r.png"; open(f, "w").write('<!doctype html><style>body{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 1024 1024">%s</svg>' % (lato, lato, corpo))
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--user-data-dir=" + T + "chrome", "--default-background-color=00000000", "--window-size=%d,%d" % (lato, lato), "--screenshot=" + o, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    a = np.asarray(Image.open(o).convert("RGBA"), np.float32) / 255; a = a.copy(); a[..., :3] *= a[..., 3:]; return cv2.resize(a, (I.N, I.N), interpolation=cv2.INTER_CUBIC).clip(0, 1)


def mascherina():
    """La mascherina di T-077 sulla fronte, col tratto dell'icona e piu' alta, perche' resti una maschera anche a 29 punti."""
    P = G.PIUME; G.PIUME = lambda b: '<g transform="translate(%.1f %.1f) rotate(-8) scale(.92 .74) translate(%.1f %.1f)">%s</g>' % (b[0], b[1], -b[0], -b[1], P(b))      # piu' corte e indietro: non toccano il bordo
    G.FILO = 14.0; s = G.mascherina("viola", alto=39.0, cala=11.0); cx, cy = 521 - I.UX, 172 - I.UY
    return svg_png('<g transform="translate(%.1f %.1f) scale(1 1.24) translate(%.1f %.1f)"><g transform="translate(%.1f %.1f)">%s</g></g>' % (cx, cy, -cx, -cy, -I.UX, -I.UY, s), "mascherina")


def cuore(x, y, r, gira, col): return '<path d="M0 34C-46 2 -50 -30 -27 -39C-12 -44 -3 -35 0 -24C3 -35 12 -44 27 -39C50 -30 46 2 0 34Z" transform="translate(%d %d) rotate(%d) scale(%.2f)" fill="%s"/>' % (x, y, gira, r / 40, col)


def stella_filante(x0, y0, x1, y1, onde, ampia, largo, col, scuro):
    """Un nastro di carta che si arriccia: i tratti che tornano indietro sono piu' scuri. Solo forme piene, senza filtri."""
    a, b = np.array((x0, y0), float), np.array((x1, y1), float); t = np.linspace(0, 1, onde * 40 + 1); n = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a)); v = (b - a) / np.hypot(*(b - a)); f = 2 * np.pi * onde * t
    p = a + (b - a) * t[:, None] + n * (ampia * np.sin(f))[:, None] + v * (ampia * .55 * np.cos(f))[:, None]; q = np.gradient(p, axis=0); q /= np.hypot(*q.T)[:, None]; m = np.stack([-q[:, 1], q[:, 0]], 1); l = largo * (.45 + .55 * np.abs(np.cos(f / 2 + .5)))[:, None] / 2
    z = lambda k, g: "M" + "L".join("%.1f %.1f" % tuple(e) for e in np.r_[p[k] + m[k] * (l[k] + g), (p[k] - m[k] * (l[k] + g))[::-1]]) + "Z"; tutto = slice(0, len(p)); o = '<path d="%s" fill="%s"/>' % (z(tutto, 9), INK); giu = np.cos(f) < 0; i = 0
    while i < len(p) - 1:
        j = i
        while j < len(p) - 1 and giu[j] == giu[i]: j += 1
        o += '<path d="%s" fill="%s"/>' % (z(slice(i, j + 1), 0), scuro if giu[i] else col); i = j
    return o


def carnevale():
    s = stella_filante(-40, 420, 330, -40, 4, 44, 46, "#FFC62B", "#D98A10") + stella_filante(-50, 700, 210, 470, 3, 34, 38, "#FF5C8A", "#C92F60") + stella_filante(790, -40, 1070, 200, 3, 36, 40, "#22C7A5", "#0F8A72")
    for x, y, r, c in ((92, 96, 17, "#FF5C8A"), (262, 236, 15, "#22C7A5"), (420, 40, 15, "#FFF1DA"), (196, 420, 14, "#FFF1DA"), (690, 38, 13, "#FFC62B"), (978, 262, 15, "#FFC62B"), (60, 560, 13, "#22C7A5"), (984, 470, 13, "#FF5C8A"), (962, 640, 14, "#FFF1DA")): s += '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, c)
    return s


def san_valentino():
    """Pochi e grandi: devono leggersi anche a 60 punti."""
    return "".join(cuore(*q) for q in ((112, 184, 124, -18, "#FFF4EC"), (318, 44, 66, 14, "#FFD0DA"), (74, 456, 82, 12, "#FFD0DA"), (930, 110, 104, 16, "#FFF4EC"), (978, 660, 72, -12, "#FFF4EC")))


def introduzione(nome, figure, colori):
    """<nome>-icona.webp: la stessa icona chiara, quadrata, 152 px, per `Shared/Mondo/icona.webp` (l'introduzione)."""
    y = np.linspace(0, 1, 1024)[:, None, None]; g = np.array(colori[0]) * (1 - y) + np.array(colori[1]) * y; i = Image.fromarray(np.repeat(g, 1024, 1).round().astype(np.uint8)).convert("RGBA"); a = cv2.resize(svg_png(figure, nome + "-figure"), (1024, 1024), interpolation=cv2.INTER_AREA)
    i.alpha_composite(Image.fromarray((np.dstack([a[..., :3] / np.maximum(a[..., 3:], 1e-4), a[..., 3]]).clip(0, 1) * 255).astype(np.uint8)))
    for n in ("slo", "addosso"): i.alpha_composite(Image.open(os.path.join(QUI, nome + ".icon/Assets", n + ".png")).convert("RGBA"))
    i.convert("RGB").resize((152, 152), Image.LANCZOS).save(os.path.join(QUI, nome + "-icona.webp"), quality=88, method=6)


def pacco(nome, addosso, figure, chiaro_, scuro_):
    A = os.path.join(QUI, nome + ".icon/"); os.makedirs(A + "Assets", exist_ok=True); base = os.path.join(QUI, "../../../App/AppIcon.icon/"); d = json.load(open(base + "icon.json"))
    for n in ("slo.png", "slo-mono.png"): shutil.copy(base + "Assets/" + n, A + "Assets/" + n)
    for n, o in (("addosso", addosso), ("addosso-mono", I.chiaro(addosso))): I.salva(o, nome + "-" + n); shutil.copy(T + nome + "-" + n + ".png", A + "Assets/" + n + ".png")
    open(A + "Assets/figure.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">%s</svg>' % figure); l = d["groups"][1]; l["name"] = "Figure"; l["layers"][0].update({"name": "figure", "image-name": "figure.svg"})
    for i, c in ((0, chiaro_), (1, scuro_)): d["fill-specializations"][i]["value"]["linear-gradient"] = ["srgb:%.5f,%.5f,%.5f,1.00000" % tuple(v / 255 for v in q) for q in c]
    json.dump(d, open(A + "icon.json", "w"), indent=1); introduzione(nome, figure, chiaro_); print(nome, sum(os.path.getsize(A + "Assets/" + f) for f in os.listdir(A + "Assets")) // 1024, "KB")


if __name__ == "__main__":
    s = I.sciarpa(I.giro_testa()); m = mascherina(); pacco("carnevale", I.sopra(s.copy(), m), carnevale(), I.BLU, ((10, 18, 56), (5, 8, 24))); pacco("san-valentino", s, san_valentino(), ((255, 128, 158), (214, 40, 92)), ((74, 14, 40), (32, 5, 18)))
