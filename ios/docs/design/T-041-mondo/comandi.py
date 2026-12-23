"""Barra, numero, linea, bottone e fumetto della Home nel mondo illustrato (T-041). Tutto in punti su 393 x 852; esce un PNG trasparente."""
import os, subprocess
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LAVORO = "/Volumes/SSD/Temp/NEAT/t041/giro/pagina"        # sempre la stessa cartella: niente da cancellare
F = "file:///System/Library/Fonts/"
CSS = """@font-face{font-family:C;src:url('%sSFNSItalic.ttf');font-weight:100 1000;font-stretch:30%% 150%%}@font-face{font-family:T;src:url('%sSFNS.ttf');font-weight:100 1000}
@font-face{font-family:R;src:url('%sSFNSRounded.ttf');font-weight:100 1000}
*{box-sizing:border-box;margin:0;padding:0}html,body{background:transparent;overflow:hidden}body{width:393px;height:852px;position:relative;font-family:C;color:#FFF1D3}
div,svg{position:absolute}.p{white-space:nowrap}""" % (F, F, F)
CREMA, ROSSO, NOTTE = "#FFF1D3", "#EE2F38", "#0C1320"


def html(passi="5.080", su="su 10.000", manca="58 min alla bandierina", avanti=.508, tappe=(.25, .5, .75), ora="12:40", giorni="22 giorni", jolly="Jolly 3", bottone="Guarda avanti", premuto=0):
    h = '<div class="p" style="left:50px;top:17px;font:600 17px T;color:#fff">%s</div>' % ora
    h += '<svg style="left:300px;top:20px" width="70" height="16"><g fill="#fff"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="6" width="3" height="6" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/><rect x="42" y="0" width="24" height="12" rx="4"/></g><g fill="none" stroke="#fff" stroke-width="2.2"><path d="M23.5,4.4 a10,10 0 0 1 13,0"/><path d="M26,7.6 a6,6 0 0 1 8,0"/></g><circle cx="30" cy="10.6" r="1.6" fill="#fff"/></svg>'
    # barra: quattro zone, le due a destra di almeno 44 x 44
    h += '<div style="left:13px;top:52px;width:367px;height:46px;border-radius:15px;background:rgba(10,17,32,.90);border:1.2px solid rgba(255,241,211,.42)"></div>'
    h += '<svg style="left:28px;top:63px" width="16" height="24"><path d="M2,1 V23" stroke="%s" stroke-width="2" stroke-linecap="round"/><path d="M3,2 L15,6.5 L3,11 Z" fill="%s"/></svg>' % (CREMA, ROSSO)
    h += '<div class="p" style="left:49px;top:65px;font:800 16px C">%s</div>' % giorni
    h += '<svg style="left:144px;top:64px" width="22" height="22"><rect width="22" height="22" rx="5" fill="%s"/><path d="M11,4.2 l2.1,4.4 4.8,.6 -3.5,3.3 .9,4.8 -4.3,-2.4 -4.3,2.4 .9,-4.8 -3.5,-3.3 4.8,-.6 z" fill="#fff"/></svg>' % ROSSO
    h += '<div class="p" style="left:173px;top:65px;font:800 16px C">%s</div>' % jolly
    h += '<svg style="left:0;top:52px" width="393" height="46"><g stroke="rgba(255,241,211,.28)" stroke-width="1"><path d="M132,12 V34"/><path d="M276,12 V34"/><path d="M328,12 V34"/></g><g fill="#fff"><rect x="292" y="23" width="4.4" height="9" rx="1"/><rect x="298.4" y="16" width="4.4" height="16" rx="1"/><rect x="304.8" y="20" width="4.4" height="12" rx="1"/><rect x="311.2" y="13" width="4.4" height="19" rx="1"/></g>'
    h += '<g stroke="#fff" stroke-width="2" fill="#0C1320"><path d="M340,16 H368 M340,23 H368 M340,30 H368"/><circle cx="360" cy="16" r="2.7"/><circle cx="347" cy="23" r="2.7"/><circle cx="356" cy="30" r="2.7"/></g></svg>'
    # numero
    h += '<div class="p" style="left:26px;top:640px;line-height:76px;font-family:C;font-weight:1000;font-size:72px;letter-spacing:-.02em;paint-order:stroke fill;-webkit-text-stroke:7px %s">%s<span style="font-size:25px;font-weight:800;letter-spacing:0;margin-left:9px;-webkit-text-stroke:5px %s">passi</span></div>' % (NOTTE, passi, NOTTE)
    # linea
    x0, x1, y = 30, 356, 22
    X = lambda f: x0 + (x1 - x0) * f
    h += '<svg style="left:0;top:712px" width="393" height="40"><path d="M%g,%g H%g" stroke="%s" stroke-width="8" stroke-linecap="round"/><path d="M%g,%g H%g" stroke="%s" stroke-width="4" stroke-linecap="round"/><path d="M%g,%g H%g" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (x0, y, x1, NOTTE, x0, y, x1, CREMA, x0, y, X(avanti), ROSSO)
    for f in (0,) + tuple(tappe) + (1,):
        presa = avanti >= f - 1e-6
        h += '<circle cx="%g" cy="%g" r="6.4" fill="%s" stroke="%s" stroke-width="2.4"/>' % (X(f), y, ROSSO if presa else NOTTE, CREMA)
    h += '<path d="M%g,%g V1" stroke="%s" stroke-width="2.2"/><path d="M%g,1 l15,4.6 l-15,4.6 z" fill="%s"/></svg>' % (x1, y - 7, CREMA, x1, ROSSO if avanti >= 1 else CREMA)
    h += '<div class="p" style="left:26px;top:747px;font:700 16px C">%s</div><div class="p" style="right:26px;top:747px;font:700 16px C">%s</div>' % (su, manca)
    # bottone inclinato, alto 48
    d = 3 * premuto
    h += '<svg style="left:0;top:778px" width="393" height="56"><g transform="translate(%g,%g)"><path d="M34,2 H362 L343,50 H15 Z" fill="%s"/><path d="M367,2 h6 l-19,48 h-6 z M378,2 h6 l-19,48 h-6 z" fill="%s"/><path d="M294,18 l8,8 l-8,8" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g></svg>' % (-d * .4, d, "#EBD9B2" if premuto else CREMA, ROSSO, NOTTE)
    h += '<div class="p" style="left:0;width:370px;text-align:center;top:%gpx;font:900 21px C;color:%s">%s</div>' % (791 + d, NOTTE, bottone)
    return h + '<div style="left:127px;top:841px;width:139px;height:5px;border-radius:3px;background:rgba(255,255,255,.7)"></div>'


def fumetto(t, x=16, fondo=425, largo=258, coda=70, notte=False):
    """Carta piena, non trasparente: davanti a uno sfondo fitto si legge solo cosi'. `coda` dal bordo sinistro del fumetto."""
    a, b = ("#EFE4CF", "#DCCDB1") if notte else ("#FFFEF9", "#FBF1DE")
    return ('<div style="left:%gpx;bottom:%gpx;width:%gpx;background:linear-gradient(%s,%s);border:2.8px solid #141414;border-radius:21px;padding:11px 16px 12px;box-shadow:0 4px 0 rgba(8,14,30,.45);font:800 19px/1.22 R;color:#141414">%s'
            '<svg style="left:%gpx;bottom:-20px;overflow:visible" width="30" height="21" viewBox="0 -2 30 21"><path d="M1,.4 C6,8 4,14 2,18 C12,15 20,9 27,.4" fill="%s" stroke="#141414" stroke-width="2.8" stroke-linejoin="round"/><path d="M2.6,-1.4 H25.2 L23,3 H4.4 Z" fill="%s"/></svg></div>') % (
        x, 852 - fondo, largo, a, b, t.replace("<b>", '<b style="color:%s">' % ("#A8120C" if notte else "#C81B14")), coda, b, b)


def png(corpo, out, scala, w=393, h=852):
    d = LAVORO; os.makedirs(d, exist_ok=True); f = os.path.join(d, "p.html")
    open(f, "w").write('<!doctype html><meta charset="utf-8"><style>%s body{height:%dpx;width:%dpx}</style><body>%s' % (CSS, h, w, corpo))
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--default-background-color=00000000", "--user-data-dir=" + d + "/u",
                          "--force-device-scale-factor=%g" % scala, "--window-size=%d,%d" % (max(w, 500), h), "--virtual-time-budget=1500", "--screenshot=" + out, "file://" + f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        p.wait(40)
    except subprocess.TimeoutExpired:
        p.kill(); p.wait()
    assert os.path.exists(out), out
