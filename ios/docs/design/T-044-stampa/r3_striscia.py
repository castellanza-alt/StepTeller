"""T-044, la strada della R3 in una striscia sola: sopra i sei schermi dell'anello, sotto dieci punti della giornata con Slo.   python r3_striscia.py uscita.jpg [prove]
Con «prove» rifa' anche i dieci fermi; senza, usa quelli gia' fatti."""
import json, os, subprocess, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
QUI = os.path.dirname(os.path.abspath(__file__)); P = "/Volumes/SSD/Temp/NEAT/t044/pezzi/"; G = "/Volumes/SSD/Temp/NEAT/t044/giro/"
AN = lambda c: ImageFont.truetype(os.path.normpath(QUI + "/../../../App/Fonts/Anton-Regular.ttf"), c); CREMA, NOTTE, MEDIO, ROSSO, SABBIA = "#FBEBCF", "#0C1C2E", "#2F6690", "#D4180E", "#E8C89A"
PASSI = (0, 950, 1900, 2850, 3800, 4700, 5600, 6500, 7500, 8480); GIRO, CASA, VIA = 2400, 1143, 1890              # la giornata: dal letto (anello a 0) al giardino dell'acero (anello a 1890)


def prove():
    for i, p in enumerate(PASSI):
        m = round(-CASA + p / 8500 * VIA); st = dict(corsa=round((m + CASA) * 1.3636, 1), mondo=m, passi=p, treno=i * 47 - 60, tv=0, entra=0, foglie=-250, cicli=9.02 + i * .13, fase=round((.02 + i * .13) % 1, 2))
        subprocess.run([sys.executable, QUI + "/pagina.py", "A:R3", G + "pu%d.png" % i, "3"], env=dict(os.environ, STATO=json.dumps(st)), check=True)


def strada():
    """I piani uno sull'altro, fermi, da y = 170 a y = 616 punti."""
    o = Image.new("RGB", (GIRO * 3, 446 * 3), CREMA); ap = lambda n: Image.open(P + n + ".png").convert("RGBA"); y0 = 170; met = lambda i, x, y: o.paste(i, (round(x * 3), round((y - y0) * 3)), i)
    c = ap("sobrio/cielo-R3"); [met(c, k * 786, 0) for k in range(4)]; met(ap("R3m/monte"), CASA - 194, 212); q = ap("R3m/colline"); [met(q, k * 624 - 176 + 205 - 624, 338) for k in range(6)]
    v = ap("R3m/viadotto"); [met(v, k * 154 - 40, 290) for k in range(17)]; met(ap("R3m/treno"), 760, 299); met(ap("R3m/vicino"), 0, 287); d = ImageDraw.Draw(o)
    for a, b, c in ((552, 606, NOTTE), (554, 569, CREMA), (569, 576, SABBIA), (580, 602, MEDIO)): d.rectangle([0, (a - y0) * 3, GIRO * 3, (b - y0) * 3 - 1], fill=c)
    for x in range(0, GIRO, 44): d.line([((x + 7) * 3, 384 * 3), (x * 3, 399 * 3), (x * 3, 406 * 3)], fill=NOTTE, width=5)
    return o


if __name__ == "__main__":
    if "prove" in sys.argv: prove()
    L, m = 3600, 40; w = (L - 6 * m) // 5; h = round(w * 1290 / 1179); s = strada(); s = s.resize((L - 2 * m, round(s.height * (L - 2 * m) / s.width)), Image.LANCZOS); T = Image.new("RGB", (L, 150 + s.height + 130 + 2 * (h + 96) + 20), CREMA); d = ImageDraw.Draw(T)
    d.text((m, 34), "LA STRADA INTERA: SEI SCHERMI, POI SI RICHIUDE SULLA CASA", font=AN(64), fill=NOTTE); T.paste(s, (m, 140)); y = 140 + s.height; d.rectangle([m, 140, L - m - 1, y], outline=NOTTE, width=5); d.text((m, y + 32), "DIECI PUNTI DELLA GIORNATA, DAL LETTO ALL'OBIETTIVO", font=AN(64), fill=NOTTE); y += 136
    for i, p in enumerate(PASSI):
        z = Image.open(G + "pu%d.png" % i).convert("RGB").crop((0, 640, 1179, 1840)).resize((w, round(w * 1200 / 1179)), Image.LANCZOS); x, v = m + (i % 5) * (w + m), y + (i // 5) * (h + 96); T.paste(z, (x, v)); d.rectangle([x, v, x + w - 1, v + z.height - 1], outline=NOTTE, width=5); d.text((x + 4, v + z.height + 8), f"{p:,}".replace(",", ".") + " PASSI", font=AN(46), fill=ROSSO)
    T.save(sys.argv[1], quality=93, subsampling=0); print(T.size)
