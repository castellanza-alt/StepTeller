"""Il foglio delle pose ferme: python foglio.py <pezzi> <uscita.jpg>. Sopra ingrandite, sotto a grandezza di Home (stessi pixel di un iPhone da 1179), davanti alla strada vera."""
import os, sys
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/Volumes/SSD/Temp/NEAT/t077/sorgenti"]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pose as P
import scena as SCN

KH = .1375 * 1.06 * 3                                     # px di telefono per px di Slo nella Home
PX, PY = 112 * 3, SCN.m["feet"] * 1.06 * 3
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"; F = lambda q: ImageFont.truetype(FONT, q)


def grande(nome, luce, k, pezzi, box=(-162, -30, 1142, 1350)):
    t = P.Tela(k, *box, luce, pezzi, 2); P.POSE[nome](t); return t.fine()


if __name__ == "__main__":
    pezzi, out = sys.argv[1:3]; C = 600
    celle = [("sbadiglio", "1  Sbadiglio", "notte"), ("accovacciata", "2  Accovacciata", "notte"), ("mezza_dentro", "3  Mezza dentro", "notte"), ("addormentata", "4  Addormentata", "notte"), ("un_occhio", "5  Un occhio aperto", "notte"),
             ("stiracchiata", "6  Stiracchiata", "notte"), ("addormentata_mascherina", "7  Con la mascherina", "notte"), ("addormentata_cappuccio", "8  Col cappuccio", "notte"), ("senza_sciarpa", "9  Senza sciarpa (dal 20 marzo)", "notte"), ("stiracchiata", "10  Stiracchiata, di giorno", "giorno")]
    import scene_guscio as S; P.POSE["stiracchiata"] = lambda t: S.scena4(t, 1.2)      # la stiracchiata vera e' quella a terra, dalla scena 4
    P.POSE["senza_sciarpa"] = lambda t: P.addormentata(t, sciarpa=False); HG, HH = 690, 640; o = Image.new("RGB", (5 * C, 90 + 2 * HG + 90 + 2 * HH), (22, 28, 52)); d = ImageDraw.Draw(o)
    d.text((24, 22), "Slo si addormenta nel guscio · pose ferme · ingrandite", font=F(44), fill="white"); y1 = 90 + 2 * HG; d.text((24, y1 + 22), "Le stesse a grandezza di Home (pixel veri, iPhone da 6,1 pollici)", font=F(44), fill="white"); mondo = {}
    for i, (n, tit, l) in enumerate(celle):
        x, y = i % 5 * C, 90 + i // 5 * HG; im = grande(n, l, .455, pezzi); f = Image.new("RGBA", (C - 6, HG - 6), (74, 92, 128, 255) if l == "notte" else (150, 200, 224, 255)); f.alpha_composite(im, ((C - 6 - im.width) // 2, HG - 6 - im.height)); o.paste(f.convert("RGB"), (x + 3, y + 3)); d.text((x + 18, y + 14), tit, font=F(30), fill="white")
        if l not in mondo:
            mondo[l] = SCN.scena(1120, l, h=700).convert("RGBA")
        w = mondo[l].copy(); im = grande(n, l, KH, pezzi, (-280, -30, 1400, 1350)); w.alpha_composite(im, (round(PX - (480 + 280) * KH), round(PY - (1280 + 30) * KH))); a, b = 20, round(PY) - 600; y = y1 + 90 + i // 5 * HH; o.paste(w.crop((a, b, a + C - 6, b + HH - 6)).convert("RGB"), (x + 3, y + 3))
    o.save(out, quality=92); print(o.size, PX, PY)
