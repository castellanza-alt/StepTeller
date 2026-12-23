"""T-044: prepara la pagina di una versione e la fotografa.  python pagina.py A|B|C|B:01..B:09 uscita.png [scala] [t]      STATO='{...}' cambia passi e frase"""
import os, subprocess, sys
QUI = os.path.dirname(os.path.abspath(__file__)); G = "/Volumes/SSD/Temp/NEAT/t044/giro/"
CSS = "@font-face{font-family:AN;src:url('file://%s')}@font-face{font-family:R;src:url('file:///System/Library/Fonts/SFNSRounded.ttf');font-weight:100 1000}@font-face{font-family:T;src:url('file:///System/Library/Fonts/SFNS.ttf');font-weight:100 1000}*{margin:0}body{width:393px;height:852px;overflow:hidden}" % os.path.normpath(QUI + "/../../../App/Fonts/Anton-Regular.ttf")


def pagina(v, altro="", stato="null"):                       # v: A, B, C oppure B:05 (la B nello stile 05)
    v, _, st = v.partition(":"); f = G + "p%s%s%s%s.html" % (v, st, "r" if altro else "", "s" if stato != "null" else "")
    open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s</style><svg id="scena" width="393" height="852" viewBox="0 0 393 852" style="display:block"></svg><script src="%s/slo.js"></script><script src="../pezzi/misure.js"></script><script src="%s/stampa.js"></script>%s%s<script>avvia("%s","%s",%s)</script>' % (CSS, QUI, QUI, '<script src="%s/stili.js"></script><script src="%s/pop.js"></script><script src="%s/passo.js"></script><script src="%s/monte-r4.js"></script><script src="%s/r4.js"></script><script src="%s/sobrio.js"></script>' % (QUI, QUI, QUI, QUI, QUI, QUI) if st else "", altro, v, st, stato)); return f


if __name__ == "__main__":
    if sys.argv[1] == "video":                                # python pagina.py video film.mp4 [scala] [t = un quadro solo]
        f = pagina("A:" + os.environ.get("STILE", "P2"), '<script src="%s/regia-pop.js"></script>' % QUI); k = sys.argv[3] if len(sys.argv) > 3 else "3"
        sys.exit(subprocess.run(["node", QUI + "/scatta.mjs", f, sys.argv[2], "393", "852", k] + (sys.argv[4:5] or ["--video", "60", os.environ.get("SECONDI", "9")])).returncode)
    v, out = sys.argv[1:3]; k = sys.argv[3] if len(sys.argv) > 3 else "3"; stato = os.environ.get("STATO", "null")
    sys.exit(subprocess.run(["node", QUI + "/scatta.mjs", pagina(v, stato=stato), out, "393", "852", k] + sys.argv[4:5]).returncode)
