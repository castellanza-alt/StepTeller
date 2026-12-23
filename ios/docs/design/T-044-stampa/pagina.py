"""T-044: prepara la pagina di una versione e la fotografa.  python pagina.py A|B|C uscita.png [scala] [t]"""
import os, subprocess, sys
QUI = os.path.dirname(os.path.abspath(__file__)); G = "/Volumes/SSD/Temp/NEAT/t044/giro/"
CSS = "@font-face{font-family:AN;src:url('file://%s')}@font-face{font-family:R;src:url('file:///System/Library/Fonts/SFNSRounded.ttf');font-weight:100 1000}@font-face{font-family:T;src:url('file:///System/Library/Fonts/SFNS.ttf');font-weight:100 1000}*{margin:0}body{width:393px;height:852px;overflow:hidden}" % os.path.normpath(QUI + "/../../../App/Fonts/Anton-Regular.ttf")


def pagina(v, altro=""):
    f = G + "p%s%s.html" % (v, "r" if altro else "")
    open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s</style><svg id="scena" width="393" height="852" viewBox="0 0 393 852" style="display:block"></svg><script src="%s/slo.js"></script><script src="../pezzi/misure.js"></script><script src="%s/stampa.js"></script>%s<script>avvia("%s")</script>' % (CSS, QUI, QUI, altro, v)); return f


if __name__ == "__main__":
    if sys.argv[1] == "video":                                # python pagina.py video cartella/ [scala] [t = un quadro solo]
        f = pagina("B", '<script src="%s/regia.js"></script>' % QUI); k = sys.argv[3] if len(sys.argv) > 3 else "3"
        sys.exit(subprocess.run(["node", QUI + "/scatta.mjs", f, sys.argv[2], "393", "852", k] + (sys.argv[4:5] or ["--video", "60", "7.5"])).returncode)
    v, out = sys.argv[1:3]; k = sys.argv[3] if len(sys.argv) > 3 else "3"
    sys.exit(subprocess.run(["node", QUI + "/scatta.mjs", pagina(v), out, "393", "852", k] + sys.argv[4:5]).returncode)
