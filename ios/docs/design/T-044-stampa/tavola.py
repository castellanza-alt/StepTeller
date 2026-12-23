"""T-044: la tavola di confronto (oggi, A, B, C) e i contrasti misurati.  python tavola.py"""
import os
from PIL import Image, ImageDraw, ImageFont
O = "/Volumes/SSD/Temp/NEAT/t044/"; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../App/Fonts/Anton-Regular.ttf")
an = lambda c: ImageFont.truetype(A, c)
def r(c):
    f = ImageFont.truetype("/System/Library/Fonts/SFNSRounded.ttf", c); f.set_variation_by_axes([700 if a["name"] in (b"Weight", "Weight") else a["default"] for a in f.get_variation_axes()]); return f
lum = lambda c: sum(k * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for k, v in zip((.2126, .7152, .0722), (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))))
con = lambda a, b: (max(lum(a), lum(b)) + .05) / (min(lum(a), lum(b)) + .05)
if __name__ == "__main__":
    W, m, g = 1500, 50, 40; w = (W - 2 * m - g) // 2; h = round(w * 2556 / 1179); alto = 150
    T = Image.new("RGB", (W, 2 * (h + alto) + 210), "#FFFDF7"); d = ImageDraw.Draw(T); d.text((m, 40), "LA HOME IN STILE STAMPA", font=an(84), fill="#090707")
    for i, (f, t, s) in enumerate((("1-home-giorno.jpg", "OGGI", "La Home che stiamo costruendo"), ("A-home-giorno.png", "A", "Calma, vicina al tuo esempio"), ("B-home-giorno.png", "B", "Tutto in salita (consigliata)"), ("C-home-giorno.png", "C", "Al massimo: onda e corsa"))):
        x, y = m + (i % 2) * (w + g), 190 + (i // 2) * (h + alto); q = Image.open(O + f).convert("RGB").resize((w, h), Image.LANCZOS); k = Image.new("L", (w, h), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w - 1, h - 1), 70, fill=255); T.paste(q, (x, y), k); ImageDraw.Draw(T).rounded_rectangle((x, y, x + w - 1, y + h - 1), 70, outline="#090707", width=5)
        F = an(62); L = F.getlength(t); d.text((x + 8, y + h + 4), t, font=F, fill="#C81B14" if i == 2 else "#090707"); d.text((x + 28 + L, y + h + 36), s, font=r(37), fill="#090707")
    T.save(O + "T-044-tavola.jpg", quality=92); print(T.size)
    for n, a, b in (("nero su crema: numero", "090707", "FAE8C9"), ("nero su carta: fumetto, targhe", "090707", "FDF0DB"), ("cifre rosse nel fumetto", "C01509", "FDF0DB"), ("carta su rosso: riga rossa", "FDF0DB", "E61B10"), ("strada fatta su crema", "E61B10", "FAE8C9"), ("tratteggio blu su crema", "0A2C43", "FAE8C9")):
        print("%-34s %.1f" % (n, con(a, b)))
