"""T-043: le due tavole per William.  python tavole.py   Scrive t043/3-proposte-decisa.png e t043/4-decisa-a-grandezza-vera.png."""
import base64, io, os, sys
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [QUI, os.path.join(QUI, "../T-042-interfaccia"), os.path.join(QUI, "../T-041-mondo")]
from PIL import Image, ImageCms
import comandi as ui
OUT = "/Volumes/SSD/Temp/NEAT/t043/"
NOMI = [("A", "Cammina", "A-cammina"), ("B", "Muso", "B-muso"), ("C", "Insieme", "C-insieme"), ("B2", "B con le ciglia", "B-muso-ciglia")]


def ico(n, resa="Default", px=512):
    a = Image.open(OUT + "rese/%s-%s.png" % (n, resa)); icc = a.info.get("icc_profile"); al = a.convert("RGBA").getchannel("A"); a = a.convert("RGB")
    if icc:                                               # Apple rende in P3: qui serve sRGB
        a = ImageCms.profileToProfile(a, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
    a.putalpha(al); f = io.BytesIO(); a.resize((px, px), Image.LANCZOS).save(f, "PNG"); return "data:image/png;base64," + base64.b64encode(f.getvalue()).decode()


img = lambda n, x, y, l, resa="Default": '<img src="%s" style="position:absolute;left:%gpx;top:%gpx;width:%gpx;height:%gpx">' % (ico(n, resa, min(1024, round(l * 3))), x, y, l, l)
txt = lambda t, x, y, c, col="#141414", w=600, al="left", l=0: '<div style="position:absolute;left:%gpx;top:%gpx;font:%d %gpx/1.2 R;color:%s;text-align:%s;width:%s;white-space:nowrap">%s</div>' % (x, y, w, c, col, al, "%gpx" % l if l else "auto", t)


def taglia(n):
    a = Image.open(OUT + n).convert("RGB"); a.crop((0, 0, 1179, a.height)).save(OUT + n)


def prima():
    W, H = 393, 560; s = '<div style="position:absolute;inset:0;background:#FFF6E3"></div>' + txt("Quale icona ti piace?", 0, 16, 24, w=900, al="center", l=W)
    for i, (k, n, f) in enumerate(NOMI):
        x, y = 22 + (i % 2) * 182, 62 + (i // 2) * 246
        s += img(f, x, y, 167) + '<div style="position:absolute;left:%gpx;top:%gpx;width:34px;height:34px;border-radius:17px;background:#C81B14;border:2.5px solid #141414;box-sizing:border-box;color:#fff;font:900 %dpx/29px R;text-align:center">%s</div>' % (x + 2, y + 178, 19 if len(k) < 2 else 16, k) + txt(n, x + 43, y + (182 if len(n) < 9 else 185), 21 if len(n) < 9 else 17, w=850)
    ui.png(s, OUT + "3-proposte-decisa.png", 3, W, H); taglia("3-proposte-decisa.png")


def segno(i, col):
    """Icone vicine inventate: forme semplici, nessun marchio."""
    return ['<circle cx="30" cy="30" r="13" fill="none" stroke="%s" stroke-width="5"/>', '<path d="M17,38 L27,22 L35,33 L43,20" fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>', '<rect x="17" y="19" width="26" height="22" rx="4" fill="none" stroke="%s" stroke-width="5"/>',
            '<path d="M18,22 H42 M18,30 H42 M18,38 H33" stroke="%s" stroke-width="5" stroke-linecap="round"/>', '<path d="M30,16 L43,41 H17 Z" fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round"/>', '<path d="M30,43 C10,30 18,16 30,24 C42,16 50,30 30,43 Z" fill="%s"/>',
            '<circle cx="24" cy="30" r="8" fill="%s"/><circle cx="38" cy="30" r="5" fill="%s"/>', '<path d="M20,20 L40,40 M40,20 L20,40" stroke="%s" stroke-width="5" stroke-linecap="round"/>'][i % 8].replace("%s", col)


def telefono(x0, scuro):
    resa = "Dark" if scuro else "Default"; tc = "#fff"; col = ["#3E7BD6", "#E9EDF3", "#2FA36B", "#F2A33C", "#7A5BD0", "#E9EDF3", "#D8577E", "#33B0B8"]
    s = '<div style="position:absolute;left:%gpx;top:0;width:393px;height:520px;overflow:hidden;background:%s">' % (x0, "linear-gradient(160deg,#101B33,#2B2347 60%,#152B3E)" if scuro else "linear-gradient(160deg,#8FBBD9,#C9B7D8 55%,#F0C9A8)")
    s += txt("In scuro" if scuro else "In chiaro", 0, 14, 17, tc, 800, "center", 393); posto = {1: 0, 6: 1, 8: 2, 15: 3}; j = 0
    for q in range(16):
        x, y = 27 + (q % 4) * 93, 50 + (q // 4) * 94
        if q in posto:
            k, n, f = NOMI[posto[q]]; s += img(f, x, y, 60, resa) + txt(k, x - 10, y + 63, 15, tc, 900, "center", 80)
        else:
            c = col[(j * 3 + 1) % 8]; b, g = ("#1B1E26", c) if scuro else (c, "#fff" if c != "#E9EDF3" else "#4A5263")
            s += '<svg style="position:absolute;left:%gpx;top:%gpx" width="60" height="60"><rect width="60" height="60" rx="14" fill="%s"/>%s</svg>' % (x, y, b, segno(j, g)) + '<div style="position:absolute;left:%gpx;top:%gpx;width:34px;height:5px;border-radius:3px;background:#fff;opacity:.55"></div>' % (x + 13, y + 69); j += 1
    s += '<div style="position:absolute;left:14px;top:430px;width:365px;height:78px;border-radius:20px;background:%s"></div>' % ("rgba(255,255,255,.12)" if scuro else "rgba(255,255,255,.62)") + txt("A 29 punti", 28, 459, 15, tc if scuro else "#141414", 750)
    for i, (k, n, f) in enumerate(NOMI):
        s += img(f, 132 + i * 60, 442, 29, resa) + txt(k, 116.5 + i * 60, 476, 14, tc if scuro else "#141414", 850, "center", 60)
    return s + "</div>"


def seconda():
    W = 393; s = '<div style="position:absolute;left:0;top:0">%s</div><div style="position:absolute;left:0;top:520px">%s</div>' % (telefono(0, False), telefono(0, True))
    s += '<div style="position:absolute;left:0;top:1040px;width:393px;height:452px;background:#5F6F8A">' + txt("Colorata e trasparente", 0, 14, 17, "#fff", 800, "center", W)
    for i, (k, n, f) in enumerate(NOMI):
        s += txt(k, 14, 66 + i * 98, 20, "#fff", 900) + "".join(img(f, 44 + j * 87, 46 + i * 98, 76, r) for j, r in enumerate(("TintedLight", "TintedDark", "ClearLight", "ClearDark")))
    ui.png(s + "</div>", OUT + "4-decisa-a-grandezza-vera.png", 3, W, 1492); taglia("4-decisa-a-grandezza-vera.png")


if __name__ == "__main__":
    ui.LAVORO = OUT + "prove/pagina"
    prima(); seconda()
