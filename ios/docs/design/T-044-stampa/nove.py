"""T-044: rende la A in piano, i nove stili sulla A e la riga «uno stile, tre intensita'», poi le due tavole, i contrasti e i pesi.  python nove.py [solo tavole: --tavole]"""
import io, json, os, re, subprocess, sys
from PIL import Image, ImageDraw
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); O = "/Volumes/SSD/Temp/NEAT/t044/"; sys.path.insert(0, QUI)
from tavola import an, con, r
STILI = (("01", "Cyber ukiyo-e"), ("02", "Sumi-e a pennello"), ("03", "Street graffiti"), ("04", "Pop psichedelico"), ("05", "Shonen impact"), ("06", "Mecha industriale"), ("07", "Noir a inchiostro"), ("08", "Costruttivista"), ("09", "Risograph glitch"))
ARRIVO = dict(t=0, tv=0, passi=8500, giorni=23, riga="OBIETTIVO RAGGIUNTO", frase="arrivo", fw=236, corsa=0, bocca=1, fase=.02)
nome = lambda n, t: "stile-%s-%s.png" % (n, re.sub(r"[^a-z]+", "-", t.lower()))
RIGA = (("A-home-giorno.png", "In cammino", "stampa crema"), ("intensita-2-arrivo.png", "All'arrivo", "05, Shonen impact"), ("intensita-3-notte.png", "Di notte", "07, Noir"))


def rendi(v, out, stato=None):
    subprocess.run([sys.executable, QUI + "/pagina.py", v, O + out, "3"], env=dict(os.environ, **({"STATO": json.dumps(stato)} if stato else {})), check=True)


def tavola(titolo, voci, colonne, out, W=2160, m=60, g=48, alto=130, testa=210):
    w = (W - 2 * m - (colonne - 1) * g) // colonne; h = round(w * 2556 / 1179); righe = -(-len(voci) // colonne); T = Image.new("RGB", (W, testa + righe * (h + alto) + 30), "#FFFDF7"); d = ImageDraw.Draw(T); d.text((m, 40), titolo, font=an(112), fill="#090707")
    for i, (f, a, b) in enumerate(voci):
        x, y = m + (i % colonne) * (w + g), testa + (i // colonne) * (h + alto); q = Image.open(O + f).convert("RGB").resize((w, h), Image.LANCZOS); k = Image.new("L", (w, h), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w - 1, h - 1), 88, fill=255); T.paste(q, (x, y), k); d.rounded_rectangle((x, y, x + w - 1, y + h - 1), 88, outline="#090707", width=6)
        F = an(66); L = F.getlength(a); d.text((x + 10, y + h + 8), a, font=F, fill="#C81B14"); d.text((x + 30 + L, y + h + 36), b, font=r(42), fill="#090707")
    T.save(O + out, quality=90); print(out, T.size, os.path.getsize(O + out) // 1024, "KB")


if __name__ == "__main__":
    if "--tavole" not in sys.argv:
        rendi("A", "A-home-giorno.png")
        for n, t in STILI: rendi("A:" + n, nome(n, t))
        rendi("A:05", RIGA[1][0], ARRIVO); rendi("A:07N", RIGA[2][0])
    tavola("NOVE STILI, LA STESSA HOME", [(nome(n, t), n, t) for n, t in STILI], 3, "T-044-nove-stili.jpg")
    tavola("UNO STILE, TRE INTENSITÀ", RIGA, 3, "T-044-tre-intensita.jpg")
    #       numero, fondo; testo e cifre del fumetto, fondo; riga rossa: testo, fondo; strada fatta, il colore accanto
    K = {"01": ("F2FFFC", "061729", "04101E", "B8202F", "EAF8F4", "EAF8F4", "D42F45", "FF4F58", "0B3048"), "02": ("16151A", "F7F0E2", "16151A", "C01509", "FCF8EE", "FCF8EE", "D6281A", "D6281A", "F7F0E2"), "03": ("121519", "FBF6EA", "121519", "C01509", "FBF6EA", "FBF6EA", "E2231A", "E2231A", "121519"),
         "04": ("1C0F3A", "FFF8E8", "1C0F3A", "C01509", "FFF8E8", "FFF8E8", "E61B10", "E61B10", "FFF3DC"), "05": ("090707", "FDF3DF", "090707", "C01509", "FFF9EC", "FFF9EC", "E61B10", "E61B10", "FDF3DF"), "06": ("14181B", "C3CBCD", "14181B", "C01509", "F1F3F1", "F1F3F1", "A92416", "C8301F", "C3CBCD"),
         "07": ("F6EBD6", "090707", "090707", "C01509", "FDF6E8", "FDF6E8", "E61B10", "E61B10", "F6EBD6"), "08": ("0A1D2B", "FAE8C9", "0A1D2B", "C01509", "FDF0DB", "FDF0DB", "E61B10", "E61B10", "FAE8C9"), "09": ("1B2F66", "F8F2EA", "1B2F66", "C81F3C", "FFFCF7", "FFFCF7", "DD2C48", "FF4B5C", "F8F2EA")}
    print("stile  numero  fumetto  cifre  riga rossa  strada   paesaggio (WebP)")
    for n, _ in STILI:
        a = K[n]; p = 0; D = O + "pezzi/" + n + "/"
        for f in sorted(os.listdir(D)) if os.path.isdir(D) else ():
            b = io.BytesIO(); Image.open(D + f).save(b, "WEBP", quality=82, method=4); p += len(b.getvalue())
        print("%s     %5.1f   %5.1f    %4.1f   %4.1f        %4.1f     %.1f MB" % (n, con(a[0], a[1]), con(a[2], a[4]), con(a[3], a[4]), con(a[5], a[6]), con(a[7], a[8]), p / 1048576))
