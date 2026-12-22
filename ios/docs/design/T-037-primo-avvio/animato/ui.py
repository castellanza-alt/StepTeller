"""L'interfaccia del primo avvio animato (T-037, secondo giro): uno strato trasparente per ogni pezzo che si muove.

Ogni strato e' una pagina 393x852 col fondo trasparente, scattata da Chrome senza finestra a 2x. Lo stile viene
dal mondo di Slo: carta crema col contorno nero dello stesso peso, ombra morbida sotto, rossi lucidi come il guscio.
Uso: python ui.py <cartella>   (scrive i PNG e ui.json con i centri dei pezzi che si premono)
"""
import json, os, subprocess, sys, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SCALA = 2
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:393px;height:852px;overflow:hidden;background:transparent}
body{--ink:#141414;--red:#E5231B;--mute:#6f675c;--carta:#FFFBF1;position:relative;color:var(--ink);
 font-family:"Arial Rounded MT Bold","Helvetica Neue",Helvetica,Arial,sans-serif}
.st{position:absolute;top:0;left:0;right:0;height:54px;display:flex;justify-content:space-between;align-items:flex-end;
 padding:0 34px 8px;font:600 16px "Helvetica Neue",Helvetica,Arial,sans-serif}
.st i{display:inline-block;width:25px;height:12px;border:1.5px solid var(--ink);border-radius:4px;position:relative;opacity:.9}
.st i:after{content:"";position:absolute;inset:1.5px;background:var(--ink);border-radius:2px}
.home{position:absolute;bottom:8px;left:50%;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:var(--ink);opacity:.85}
.salta{position:absolute;top:61px;right:22px;font-size:15px;color:var(--mute)}
.passi{position:absolute;top:66px;left:22px;display:flex;gap:6px}
.passi i{width:19px;height:7px;border-radius:4px;background:#F3EAD6;border:1.6px solid var(--ink)}
.passi i.si{background:linear-gradient(#F2564E,#C81B14);}
.carta{background:radial-gradient(120% 90% at 30% 20%,#FFFEF9 0%,#FFF8EA 60%,#F6ECD8 100%);border:2.5px solid var(--ink);
 box-shadow:0 7px 0 -2px rgba(60,40,20,.10),0 10px 22px rgba(80,50,20,.13)}
.bolla{position:absolute;left:18px;right:18px;top:90px;border-radius:26px;padding:15px 18px 16px}
.bolla h1{font-size:25px;line-height:1.17;font-weight:800;letter-spacing:-.01em}
.bolla h1 b{color:var(--red)}
.bolla p{margin-top:8px;font-size:15.5px;line-height:1.33;color:var(--mute)}
.coda{position:absolute;bottom:-17px;width:30px;height:19px}
.campo{position:absolute;left:18px;right:18px;top:250px;height:60px;border-radius:30px;display:flex;align-items:center;
 padding:0 20px;font-size:27px;font-weight:800}
.campo.fuoco{border-color:var(--ink)}
.campo .seg{color:#b2a894;font-weight:700;font-size:22px}
.campo .cur{display:inline-block;width:3px;height:30px;border-radius:2px;background:var(--red);margin-left:2px}
.lucido{background:radial-gradient(70% 70% at 32% 25%,#FF6A5E 0%,#E5231B 45%,#B5150F 100%);border:2.5px solid var(--ink);
 box-shadow:0 4px 0 var(--ink);position:absolute;color:#FFF8EC}
.lucido:before{content:"";position:absolute;left:12%;top:9%;width:38%;height:30%;border-radius:50%;
 background:radial-gradient(closest-side,rgba(255,255,255,.75),rgba(255,255,255,0));}
.vai{width:48px;height:48px;border-radius:50%;display:grid;place-items:center}
.vai svg{position:relative}
.btn{left:24px;right:24px;top:734px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;
 font-size:19px;font-weight:800;letter-spacing:.01em;text-shadow:0 1px 0 rgba(100,0,0,.35)}
.btn:before{left:7%;top:10%;width:30%;height:34%}
.scelte{position:absolute;left:18px;right:18px;top:262px;border-radius:24px;padding:4px 0}
.opz{display:flex;align-items:center;gap:13px;padding:10px 16px;height:56px}
.opz+.opz{border-top:2px dashed #E2D6BE}
.opz .o{width:26px;height:26px;border-radius:50%;border:2.5px solid var(--ink);flex:none;position:relative;
 background:radial-gradient(circle at 35% 30%,#fff,#F1E6D0)}
.opz .t{font-size:17px;font-weight:800}
.opz .e{font-size:14px;color:var(--mute);margin-top:2px}
.pallino{position:absolute;width:16px;height:16px;border-radius:50%;border:0;box-shadow:none}
.pallino:before{left:18%;top:12%;width:42%;height:38%}
.nota{position:absolute;font-family:"Bradley Hand","Chalkboard SE",cursive;font-weight:700;color:var(--red);font-size:20px;
 line-height:1.05;white-space:nowrap}
.nota{text-shadow:0 0 2px #FFF8EA,0 0 4px #FFF8EA,0 0 6px #FFF8EA,0 0 9px #FFF8EA,0 0 12px #FFF8EA,0 0 14px rgba(255,248,234,.9)}
.card{position:absolute;left:18px;right:18px;border-radius:24px}
.riga{display:flex;gap:14px;align-items:center;padding:14px 16px}
.riga .t{font-size:17px;font-weight:800}.riga .e{font-size:14.5px;color:var(--mute);margin-top:2px}
.stepper{display:flex;align-items:center;justify-content:space-between;padding:16px 16px 10px}
.pm{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;font-size:30px;font-weight:800;position:absolute}
.pm.chiaro{background:radial-gradient(circle at 35% 30%,#fff,#F1E6D0);border:2.5px solid var(--ink);box-shadow:0 3px 0 var(--ink);color:var(--ink)}
.num{position:absolute;left:0;right:0;text-align:center;font-size:40px;font-weight:800;letter-spacing:-.01em}
.num small{display:block;font-size:14px;color:var(--mute);font-weight:700;letter-spacing:0;margin-top:-2px}
.media{position:absolute;left:0;right:0;text-align:center;font-size:14.5px;color:var(--mute)}
.chips{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:10px}
.chip{padding:7px 14px;border-radius:16px;border:2px solid var(--ink);font-size:15px;font-weight:800;background:#FFF8EA}
.chip.si{background:linear-gradient(#F2564E,#C81B14);color:#FFF8EC}
.ora{font-size:30px;font-weight:800;color:var(--red);border-bottom:3px dashed var(--red);padding-bottom:2px}
.notif{position:absolute;left:18px;right:18px;border-radius:20px;padding:11px 13px;display:flex;gap:11px;
 background:rgba(255,252,245,.97);border:2px solid var(--ink);box-shadow:0 8px 20px rgba(60,40,20,.16)}
.notif .ic{width:38px;height:38px;border-radius:9px;background:linear-gradient(#F2564E,#C81B14);color:#FFF8EC;display:grid;
 place-items:center;font-weight:800;font-size:20px;border:2px solid var(--ink);flex:none}
.notif .h{font-size:13px;font-weight:800;display:flex;justify-content:space-between;color:#3a342c}
.notif .h span{font-weight:600;color:var(--mute)}
.notif .b{font-size:14.5px;line-height:1.3;margin-top:2px}
.btn2{position:absolute;left:0;right:0;top:798px;text-align:center;font-size:16px;font-weight:800;color:var(--mute)}
.notte .st,.notte .salta{color:#F3ECDD}.notte .st i{border-color:#F3ECDD}.notte .st i:after{background:#F3ECDD}
.notte .home{background:#F3ECDD}
.kb{position:absolute;left:0;right:0;bottom:0;height:336px;background:#d3d5db;padding:8px 3px 0}
.kb .r{display:flex;justify-content:center;gap:6px;margin-bottom:11px}
.kb .k{height:42px;width:33px;border-radius:5px;background:#fff;color:#141414;display:grid;place-items:center;
 font:400 22px "Helvetica Neue",Helvetica,Arial,sans-serif;box-shadow:0 1px 0 rgba(0,0,0,.3)}
.kb .k.g{background:#acb0ba;width:45px;font-size:16px}
.kb .k.sp{width:186px;font-size:16px}
.kb .k.inv{width:90px;font-size:16px;background:#0a84ff;color:#fff}
.kb .sug{height:38px;display:flex;justify-content:space-around;align-items:center;font:400 16px "Helvetica Neue",Helvetica,Arial,sans-serif;margin-bottom:6px}
"""
CODA = ('<svg class="coda" style="left:%dpx" viewBox="0 0 30 19"><path d="M1,0 C6,8 4,14 2,18 C12,15 20,9 27,0" '
        'fill="#F8EEDB" stroke="#141414" stroke-width="2.5" stroke-linejoin="round"/><rect x="0" y="-3" width="30" height="4.2" fill="#F8EEDB"/></svg>')
FRECCIA = ('<svg viewBox="0 0 24 24" width="24" height="24"><path d="M4,12 H19 M13,6 L19,12 L13,18" fill="none" stroke="#FFF8EC" '
           'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def pagina(corpo):
    classe = ""
    if corpo.startswith("<!--notte-->"):
        classe = ' class="notte"'
    return '<!doctype html><meta charset="utf-8"><style>%s</style><body%s>%s</body>' % (CSS, classe, corpo)


def passi(n):
    return '<div class="passi">' + ''.join('<i class="si"></i>' if i < n else '<i></i>' for i in range(7)) + '</div>'


def bolla(titolo, sotto, coda_x=96):
    return '<div class="bolla carta"><h1>%s</h1><p>%s</p>%s</div>' % (titolo, sotto, CODA % coda_x)


def bottone(t):
    return '<div class="lucido btn">%s</div>' % t


STRATI = {
    "cornice": '<div class="st"><span>9:41</span><i></i></div><div class="home"></div>',
    "passi1": passi(1) + '<div class="salta">Salta</div>',
    "passi2": passi(2) + '<div class="salta">Salta</div>',
    "passi3": passi(3),
    "bolla1": bolla('Ciao, sono <b>Slo</b>.<br>E tu come ti chiami?', 'Ti chiamo così quando camminiamo insieme.', 150),
    "bolla2": bolla('Piacere, <b>Marta</b>!<br>Come preferisci che ti parli?', 'Così so come dirti le cose.', 150),
    "bolla3": bolla('Tu cammini, io vado avanti.', 'Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina.', 70),
    "vai": '<div class="lucido vai" style="left:315px;top:256px">%s</div>' % FRECCIA,
    "btn_avanti": '<div class="lucido btn">Avanti</div>',
    "btn_capito": '<div class="lucido btn">Ho capito</div>',
    "pallino": '<div class="lucido pallino" style="left:41px;top:%dpx"></div>',
    "nota1": '<div class="nota" style="left:206px;top:402px;transform:rotate(-4deg)">una tappa<br>a 2.500 passi</div>',
    "freccia1": '<svg style="position:absolute;left:206px;top:446px" width="60" height="100" viewBox="0 0 60 100"><path d="M42,2 C46,34 36,60 20,86 M20,86 l0,-15 M20,86 l14,-6" fill="none" stroke="#E5231B" stroke-width="2.8" stroke-linecap="round"/></svg>',
    "nota2": '<div class="nota" style="left:218px;top:676px;transform:rotate(3deg)">la bandierina:<br>il tuo obiettivo</div>',
    "freccia2": '<svg style="position:absolute;left:316px;top:612px" width="40" height="58" viewBox="0 0 40 58"><path d="M10,56 C22,40 26,22 24,4 M24,4 l-9,9 M24,4 l9,8" fill="none" stroke="#E5231B" stroke-width="2.8" stroke-linecap="round"/></svg>',
    "tastiera": ('<div class="kb"><div class="sug"><span>Marta</span><span>Martina</span><span>Marco</span></div>'
                 + ''.join('<div class="r">%s</div>' % ''.join('<div class="k">%s</div>' % k for k in riga) for riga in ("qwertyuiop", "asdfghjkl"))
                 + '<div class="r"><div class="k g">⇧</div>' + ''.join('<div class="k">%s</div>' % k for k in "zxcvbnm")
                 + '<div class="k g">⌫</div></div><div class="r"><div class="k g">123</div><div class="k g">☺</div>'
                 '<div class="k sp">spazio</div><div class="k inv">invio</div></div></div>'),
}
STRATI.update({
    "cornice_notte": '<!--notte--><div class="st"><span>9:41</span><i></i></div><div class="home"></div>',
    "passi1_notte": '<!--notte-->' + passi(1) + '<div class="salta">Salta</div>',
    "passi3_notte": '<!--notte-->' + passi(3),
    "passi4": passi(4), "passi5": passi(5), "passi6": passi(6), "passi7": passi(7),
    "passi7_notte": '<!--notte-->' + passi(7),
    "bolla4": bolla('Mi fai vedere<br>i tuoi passi?', 'Li leggo da Salute per sapere quanta strada fare. <b>Leggo e basta</b>: '
                    'non scrivo niente e i dati restano nel tuo account Apple.', 130),
    "card4": ('<div class="card carta riga" style="top:318px"><svg width="44" height="44" viewBox="0 0 44 44">'
              '<rect x="1.5" y="1.5" width="41" height="41" rx="11" fill="#FFF8EA" stroke="#141414" stroke-width="3"/>'
              '<path d="M22 33s-10-6-10-13a5.5 5.5 0 0 1 10-3 5.5 5.5 0 0 1 10 3c0 7-10 13-10 13z" fill="#E5231B"/></svg>'
              '<div><div class="t">Passi</div><div class="e">solo lettura · niente in rete</div></div></div>'),
    "nota4": '<div class="nota" style="left:250px;top:404px;font-size:19px;transform:rotate(-4deg)">poi te lo<br>chiede l\'iPhone</div>',
    "btn_vabene": bottone("Va bene"),
    "bolla5": bolla('Di solito fai <b>6.200</b> passi.<br>Partiamo da <b>7.000</b>?',
                    'Un po\' più di adesso: la strada si allunga piano piano.', 130),
    "bolla5_senza": bolla('Quanti passi al giorno<br>proviamo a fare?', 'Scegli tu da dove partire. Lo cambi quando vuoi.', 130),
    "card5": '<div class="card carta" style="top:262px;height:150px"><div class="media" style="top:112px">la tua media degli ultimi 30 giorni: 6.200</div></div>',
    "card5_senza": ('<div class="card carta" style="top:262px;height:150px"><div class="chips" style="top:104px">'
                    '<span class="chip">5.000</span><span class="chip">7.000</span><span class="chip">10.000</span></div></div>'),
    "chip_si": ('<div class="card" style="top:262px;height:150px;border:2.5px solid transparent"><div class="chips" style="top:104px">'
                '<span class="chip" style="visibility:hidden">5.000</span><span class="chip si">7.000</span>'
                '<span class="chip" style="visibility:hidden">10.000</span></div></div>'),
    "meno": '<div class="pm chiaro" style="left:38px;top:282px">−</div>',
    "piu": '<div class="pm chiaro" style="left:307px;top:282px">+</div>',
    "n7000": '<div class="num" style="top:278px">7.000<small>passi al giorno</small></div>',
    "n7500": '<div class="num" style="top:278px">7.500<small>passi al giorno</small></div>',
    "btn_7000": bottone("Partiamo da 7.000"),
    "btn_7500": bottone("Partiamo da 7.500"),
    "btn_cosi": bottone("Va bene così"),
    "bolla6": bolla('La sera ti dico<br>quanto manca?', 'Una notifica sola, all\'ora che vuoi tu. Se hai già fatto, festeggiamo. '
                    'Se no, ti dico quanto manca.', 130),
    "card6": ('<div class="card carta" style="top:282px;padding:12px 16px;display:flex;justify-content:space-between;align-items:center">'
              '<span style="font-size:17px;font-weight:800">Ogni sera alle</span><span class="ora">20:30</span></div>'),
    "notifica": ('<div class="notif" style="top:356px"><div class="ic">N</div><div style="flex:1"><div class="h">NEAT<span>20:30</span></div>'
                 '<div class="b"><b>Slo:</b> mancano 1.800 passi, Marta. Un giretto dopo cena e ci siamo!</div></div></div>'),
    "btn_avvisami": '<div class="lucido btn" style="top:722px">Sì, avvisami</div>',
    "no_grazie": '<div class="btn2">No, grazie</div>',
    "bolla7": bolla('Pronta, <b>Marta</b>?<br>Si parte!', 'La prima tappa è a 2.500 passi. Io sono già sulla strada.', 130),
    "btn_andiamo": bottone("Andiamo!"),
})
OPZ = (('Al maschile', 'Slo: «Sei arrivato!»'), ('Al femminile', 'Slo: «Sei arrivata!»'), ('Senza genere', 'Slo: «Ce l\'hai fatta!»'))
STRATI["scelte"] = '<div class="scelte carta">' + ''.join(
    '<div class="opz"><span class="o"></span><div><div class="t">%s</div><div class="e">%s</div></div></div>' % o for o in OPZ) + '</div>'
for i, t in enumerate(["", "M", "Ma", "Mar", "Mart", "Marta"]):
    testo = t or '<span class="seg">Il tuo nome</span>'
    STRATI["campo_%d" % i] = '<div class="campo carta">%s</div>' % testo
    STRATI["campo_%d_cur" % i] = '<div class="campo carta fuoco">%s<span class="cur"></span>%s</div>' % (
        t, '' if t else '<span class="seg" style="margin-left:4px">Il tuo nome</span>')
# il pallino rosso della scelta: centro del cerchio della seconda opzione (calcolato sulla misura delle righe)
PALLINO_Y = 262 + 2.5 + 4 + 56 + 2 + 28 - 8
STRATI["pallino"] = STRATI["pallino"] % PALLINO_Y
CENTRI = {"vai": (339, 280), "btn_avanti": (196.5, 763), "btn_capito": (196.5, 763), "pallino": (49, PALLINO_Y + 8),
          "scelte": (196.5, 352), "bolla": (196.5, 150),
          "opz_femminile": (196.5, 262 + 2.5 + 4 + 56 + 2 + 28),
          "meno": (62, 306), "piu": (331, 306), "btn_avvisami": (196.5, 751), "no_grazie": (196.5, 808), "card4": (196.5, 355),
          "notifica": (196.5, 400), "card5": (196.5, 337), "card6": (196.5, 311), "num": (196.5, 305)}


def scatta(cart, nome, html, tmp):
    f = os.path.join(tmp, nome + ".html")
    open(f, "w").write(pagina(html))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    "--user-data-dir=" + os.path.join(tmp, "p_" + nome), "--default-background-color=00000000",
                    "--force-device-scale-factor=%d" % SCALA, "--window-size=393,852",
                    "--screenshot=" + os.path.join(cart, nome + ".png"), "file://" + f],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def fai(cart):
    os.makedirs(cart, exist_ok=True)
    tmp = tempfile.mkdtemp(dir="/Volumes/SSD/Temp/NEAT/t037-animato")
    try:
        with ThreadPoolExecutor(6) as ex:
            list(ex.map(lambda kv: scatta(cart, kv[0], kv[1], tmp), STRATI.items()))
    finally:
        shutil.rmtree(tmp)
    json.dump({"centri": CENTRI, "strati": sorted(STRATI)}, open(os.path.join(cart, "ui.json"), "w"), indent=1)


if __name__ == "__main__":
    fai(sys.argv[1] if len(sys.argv) > 1 else "/Volumes/SSD/Temp/NEAT/t037-animato/ui")
