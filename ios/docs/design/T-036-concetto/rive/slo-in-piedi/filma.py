"""Riprende le animazioni di Slo dalla scena Rive: fotogrammi, video, fogli di controllo.

Uso: python filma.py scatta [nome ...]     fotogrammi a piena misura, su bianco e su scuro (cartella temporanea)
     python filma.py video  [nome ...]     un mp4 per animazione e per fondo, 900x1170, 60 fotogrammi al secondo
     python filma.py foglio <nome> <passo> [scala] [fondo]   provini: un fotogramma ogni <passo>
Le riprese passano dalla macchina a stati vera (ingressi cammina, saluta, esulta), come fara' l'app.
"""
import subprocess
import sys
from PIL import Image, ImageDraw
from base import *
import anima
import riprendi

FONDI = ("bianco", "scuro")
FOT = TMP + "/fot"
TANTO = 10 ** 6
D_SALUTO, D_ESULTA = anima.saluto().D, anima.esulta().D
# nome -> (passi, fotogrammi ripresi, ripetizioni nel video)
SEQ = {
    "respiro": ([("avanza", TANTO)], 432, 2),
    "passo": ([("dato", "cammina=true"), ("avanza", TANTO)], 192, 3),
    "saluto": ([("avanza", 24), ("dato", "saluta=1"), ("avanza", TANTO)], 24 + 1 + D_SALUTO + 50, 1),
    "esulta": ([("avanza", 24), ("dato", "esulta=1"), ("avanza", TANTO)], 24 + 1 + D_ESULTA + 50, 1),
    "passaggi": ([("avanza", 50), ("dato", "cammina=true"), ("avanza", 170), ("dato", "saluta=1"), ("avanza", 230),
                  ("dato", "cammina=false"), ("avanza", 60), ("dato", "esulta=1"), ("avanza", TANTO)],
                 50 + 1 + 170 + 1 + 230 + 1 + 60 + 1 + D_ESULTA + 70, 1),
}


def cartella(nome, fondo):
    return f"{FOT}/{nome}-{fondo}"


def file(nome, fondo, k):
    return f"{cartella(nome, fondo)}/f{k:04d}.png"


def scatta(nomi):
    for nome in nomi:
        passi, n, _ = SEQ[nome]
        for fondo in FONDI:
            riprendi.serie(f"{TMP}/scena-{fondo}", cartella(nome, fondo), passi, range(1, n + 1))
        print(nome, n, "fotogrammi per fondo")


def video(nomi, larg=900):
    for nome in nomi:
        _, n, giri = SEQ[nome]
        for fondo in FONDI:
            out = f"{TMP}/slo-{nome}-{fondo}.mp4"
            cmd = ["ffmpeg", "-y", "-loglevel", "error"]
            if giri > 1:
                cmd += ["-stream_loop", str(giri - 1)]
            cmd += ["-framerate", "60", "-start_number", "1", "-i", f"{cartella(nome, fondo)}/f%04d.png", "-frames:v", str(n * giri),
                    "-vf", f"scale={larg}:-2:flags=lanczos", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
                    "-preset", "slow", "-movflags", "+faststart", out]
            subprocess.run(cmd, check=True)
            print(out, "%.0f kB" % (os.path.getsize(out) / 1024))


def foglio(nome, passo, scala=0.2, fondo="bianco", primo=1, ultimo=None, colonne=8, box=None, dest=None):
    _, n, _ = SEQ[nome]
    ks = list(range(primo, (ultimo or n) + 1, passo))
    tess = []
    for k in ks:
        im = Image.open(file(nome, fondo, k)).convert("RGB")
        if box:
            im = im.crop(box)
        im = im.resize((max(1, int(im.width * scala)), max(1, int(im.height * scala))), Image.LANCZOS if scala < 1 else Image.BICUBIC)
        ImageDraw.Draw(im).text((4, 2), str(k), fill=(230, 40, 160))
        tess.append(im)
    w, h = tess[0].size
    righe = -(-len(tess) // colonne)
    out = Image.new("RGB", (colonne * (w + 3) + 3, righe * (h + 3) + 3), (90, 90, 90))
    for i, im in enumerate(tess):
        out.paste(im, (3 + (i % colonne) * (w + 3), 3 + (i // colonne) * (h + 3)))
    f = dest or f"{TMP}/prove/provini-{nome}-{fondo}.png"
    out.save(f)
    print(f, out.size)


def tessere(lista, colonne, dest, fondo_foglio=(90, 90, 90)):
    """Foglio di ritagli ingranditi: lista di (nome, fotogramma, riquadro sulla tavola, ingrandimento, fondo[, scritta])."""
    tess = []
    for nome, k, box, zoom, fondo, *scritta in lista:
        im = Image.open(file(nome, fondo, k)).convert("RGB").crop(box)
        im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.LANCZOS if zoom < 1 else Image.BICUBIC)
        ImageDraw.Draw(im).text((5, 3), scritta[0] if scritta else "%s %d" % (nome, k), fill=(230, 40, 160))
        tess.append(im)
    w = max(t.width for t in tess); h = max(t.height for t in tess)
    righe = -(-len(tess) // colonne)
    out = Image.new("RGB", (colonne * (w + 6) + 6, righe * (h + 6) + 6), fondo_foglio)
    for i, im in enumerate(tess):
        out.paste(im, (6 + (i % colonne) * (w + 6), 6 + (i // colonne) * (h + 6)))
    out.save(dest)
    print(dest, out.size)


if __name__ == "__main__":
    cosa, resto = sys.argv[1], sys.argv[2:]
    if cosa == "scatta":
        scatta(resto or list(SEQ))
    elif cosa == "video":
        video(resto or list(SEQ))
    else:
        foglio(resto[0], int(resto[1]), float(resto[2]) if len(resto) > 2 else 0.2, resto[3] if len(resto) > 3 else "bianco")
