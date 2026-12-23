"""Impaginazione delle prove di T-040 con Chrome senza finestra: html -> png."""
import os, subprocess, tempfile, shutil
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONT = "@font-face{font-family:NeatSF;src:url('file:///System/Library/Fonts/SFNS.ttf');font-weight:100 1000}" \
       "@font-face{font-family:NeatTondo;src:url('file:///System/Library/Fonts/SFNSRounded.ttf');font-weight:100 1000}"


def scatta(html, out, w, h, scala=1):
    d = tempfile.mkdtemp(dir=os.path.dirname(out))
    f = os.path.join(d, "p.html")
    open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s*{box-sizing:border-box;margin:0;padding:0}</style>%s' % (FONT, html))
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--user-data-dir=" + d + "/u",
                          "--force-device-scale-factor=%g" % scala, "--window-size=%d,%d" % (w, h), "--virtual-time-budget=2000", "--screenshot=" + out, "file://" + f],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        p.wait(40)
    except subprocess.TimeoutExpired:
        p.kill(); p.wait()
    shutil.rmtree(d, ignore_errors=True)
    assert os.path.exists(out), out
