import sys
out=sys.argv[1]
def moods(n,labels):
    ks=['avanti','in-linea','indietro','fatto','riposo']
    t=['Avanti sul ritmo','In linea','Indietro','Obiettivo fatto','Giorno saltato']
    return '<div class="moods">'+''.join(f'<figure><img src="img/{n}-{k}.jpg" alt="{t[i]}"><figcaption><b>{t[i]}</b>{labels[i]}</figcaption></figure>' for i,k in enumerate(ks))+'</div>'
def stages(names):
    return '<ol class="stages">'+''.join(f'<li>{x}</li>' for x in names)+'</ol>'
def mascot(letter,n,name,what,why,stnames,moodl,phr,risk,cost,grow):
    return f'''<section class="card"><p class="eyebrow">Mascotte {letter}</p><h2>{name}</h2><p class="lead">{what}</p>
<img class="sheet" src="img/{n}-stadi.jpg" alt="I cinque stadi di {name}">{stages(stnames)}
<h3>Perché ci si affeziona</h3><p>{why}</p>
<h3>Come cresce e come cala</h3><p>{grow}</p>
<h3>Gli stati d'animo della giornata</h3>{moods(n,moodl)}
<h3>Come parla</h3><ul class="say">{''.join(f'<li>«{p}»</li>' for p in phr)}</ul>
<h3>Rischio di far sentire in colpa</h3><p>{risk}</p>
<h3>Costo di animazione</h3><p>{cost}</p></section>'''
def home(img,cls,time,steps,rhythm,bubble,foot,night=False):
    return f'''<div class="phone {cls} {'night' if night else ''}" style="background-image:url(img/{img}.jpg)"><div class="ui"><div class="time">{time}</div><div class="steps">{steps}</div><div class="goal">di 10.000 passi</div><div class="rhythm">{rhythm}</div><div class="bubble">{bubble}</div></div><div class="foot">{foot}</div></div>'''
def notif(time,text):
    return f'<div class="notif"><span class="ic">N</span><div><div class="nh"><b>NEAT</b><span>{time}</span></div><p>{text}</p></div></div>'
def moment(title,how,lead,h):
    return f'<div class="moment"><h3>{title}</h3><p class="how">{how}</p>{lead}{h}</div>'
A=mascot('A','fiamma','Vampa','Una fiammella con le scarpe da ginnastica. È la fiamma della serie, quella che l’app ha già, diventata un personaggio.',
 'Una fiamma si tiene viva: è un gesto che tutti conoscono, e non somiglia a un dovere. Ha una faccia tonda e due occhi grandi, ma non è un animale e non è una pianta, quindi quando cala non sembra soffrire: si abbassa, come un fuoco la sera.',
 ['Brace','Scintilla','Fiammella','Fiamma','Falò'],
 ['Corre, la fiamma si allunga','Cammina e saluta','Si ferma e indica la strada','Salta, scintille','Seduta, fiamma bassa, sbadiglia'],
 ['Che passo oggi! Guarda come brucio.','Dieci minuti a piedi e torno a scaldarmi. Andiamo?','Ieri ho riposato sotto la cenere. Oggi si riparte piano.'],
 '<b>Basso.</b> Il punto delicato è la parola «spegnersi»: non va mai usata e non va mai disegnata. Lo stadio minimo è una brace calda che dorme contenta, non un fuoco morto.',
 '<b>Il più basso dei tre.</b> Il corpo è una forma sola: crescere vuol dire ingrandirla e aggiungere lingue di fuoco, e il tremolio si ottiene muovendo il contorno. Occhi e bocca sono pezzi che si scambiano. Stima mia: 3–4 giorni di lavoro per stadi e umori con movimento leggero.',
 'Vale la regola comune qui sotto. Per Vampa crescere vuol dire fiamma più alta e più lingue di fuoco; calare vuol dire fiamma più bassa. Sotto la brace non scende.')
B=mascot('B','germoglio','Ciuffo','Un bulbo che cammina, con le foglie in testa. Ogni passo è acqua: da seme diventa un alberello in fiore.',
 'È la più tenera e la più calma delle tre. Far crescere una pianta è una soddisfazione lenta, che si accorda bene con due settimane di passi. I fiori rossi danno un premio visibile senza cambiare personaggio.',
 ['Seme','Germoglio','Bocciolo','Fiore','Alberello'],
 ['Corre, foglie al vento','Cammina e saluta','Foglie un po’ giù, indica la strada','Salta, il bocciolo si apre','Seduto, foglie a coperta, sbadiglia'],
 ['Ogni passo è acqua per me. Oggi piove bene.','Mi manca un po’ di sole. Facciamo il giro dell’isolato?','Ieri ho chiuso le foglie. Stamattina le riapro con te.'],
 '<b>Medio.</b> Una pianta che appassisce ricorda le piante lasciate morire in casa: è una colpa che molti conoscono. Per questo Ciuffo non appassisce mai: chiude le foglie e torna più piccolo, sempre verde e sempre sorridente.',
 '<b>Medio.</b> Il corpo è rigido e si muove tutto insieme, ma ogni stadio ha una testa diversa (ricciolo, due foglie, bocciolo, fiore, chioma) e sono cinque disegni da preparare e far oscillare a pezzi. Stima mia: 5–6 giorni.',
 'Vale la regola comune qui sotto. Per Ciuffo crescere vuol dire più foglie e poi i fiori; calare vuol dire tornare allo stadio prima. Sotto il seme non scende.')
C=mascot('C','bestiola','Zampa','Un cucciolo tondo e peloso, metà cane e metà piccolo yeti, che da batuffolo diventa un gigante con la sciarpa rossa.',
 'È quella con la faccia più forte: un cucciolo che aspetta col guinzaglio in bocca fa uscire di casa chiunque. Se si guarda solo all’affetto immediato, vince lei.',
 ['Batuffolo','Cucciolo','Cucciolone','Criniera','Gigante'],
 ['Corre con la lingua fuori','Trotta, scodinzola','Seduta col guinzaglio in bocca','Salta con le zampe in aria','Acciambellata, sbadiglia'],
 ['Oggi non ti sto dietro! Continua così.','Ho il guinzaglio in bocca. Usciamo cinque minuti?','Ieri abbiamo dormito. Oggi un giretto corto?'],
 '<b>Alto.</b> Un animale che rimpicciolisce perché non è stato portato fuori è il meccanismo del cucciolo virtuale da accudire: funziona, ma è quello che fa disinstallare. Con Zampa il calo andrebbe quasi nascosto, e allora la regola di William («cresce o decresce») si vede meno.',
 '<b>Il più alto.</b> Ha pelo, quattro zampe, coda e orecchie che si muovono ognuna per conto suo, e dallo stadio 4 cambia corporatura. Va disegnata posa per posa oppure montata su uno scheletro. Stima mia: almeno 10 giorni, cioè metà del tempo che abbiamo.',
 'Vale la regola comune qui sotto. Per Zampa crescere vuol dire diventare più grande e mettere la criniera; calare vuol dire tornare più piccola. Sotto il batuffolo non scende.')

def idea(n,name,what,why,cost):
    return f'''<section class="card"><p class="eyebrow">{what}</p><h2>{name}</h2><img class="sheet" src="img/r2-{n}.jpg" alt="{name}: cinque stadi, poi felice e giù di morale"><p class="cap">Sopra i cinque stadi. Sotto: felice, e giù di morale.</p><p>{why}</p><p class="note">{cost}</p></section>'''
R2=''.join([
 idea('pulcino','Pio','Un pulcino che nasce dall’uovo','Parte da un uovo con due occhi: è lo stadio più fragile di tutti, e viene voglia di covarlo. Poi fa i primi passi, come chi apre l’app. Quando cala non soffre: torna al caldo nel guscio.','Animazione: bassa, è una palla sola con ali e zampe piccole. Stima mia 4–5 giorni.'),
 idea('pandarosso','Momo','Un cucciolo di panda rosso','È rosso di suo, quindi nel manga rosso e nero sta meglio di tutti. Quando è giù abbraccia la coda come una coperta: è triste senza dare colpe.','Animazione: media, la coda a strisce si muove per conto suo. Stima mia 6–7 giorni.'),
 idea('batuffolo','Fiocco','Una creatura inventata, senza specie','Un batuffolo con il ricciolo e il fazzoletto rosso. Non somiglia a nessun’altra app e nessuno può dire «è il solito animaletto». Quando è giù si sgonfia un po’.','Animazione: la più bassa, è una forma sola che si gonfia e si sgonfia. Stima mia 3–4 giorni.'),
 idea('draghetto','Tizzo','Un draghetto appena nato','Nasce dall’uovo anche lui, con ali troppo piccole per volare e la pancia rossa. È il più «personaggio», adatto anche a storie e premi più avanti.','Animazione: medio-alta, ha ali, coda e corna. Stima mia 7–8 giorni.'),
 idea('riccio','Castagna','Un riccio','Timido: si arrotola quando è giù e si apre quando cammini. Crescendo porta in giro una foglia e poi una mela.','Animazione: media. Limite: ha poco rosso, nel manga è quasi tutto bianco e nero.'),
 idea('lumaca','Lemme','Una lumaca','L’ironia gentile della lentezza in un contapassi: va piano, ma va. Quando è giù rientra a metà nel guscio.','Animazione: bassa, scivola senza zampe. Limite: la lentezza può sembrare una presa in giro a chi cammina poco.'),
])
PAST='''<p class="big">Pio, anche in pastello</p><p>La stessa tavola di Pio, ridisegnata in pastello.</p><img class="sheet plain" src="img/r2-pulcino-pastello.jpg" alt="Pio in pastello">'''
def idea3(n,name,what,why,back,cost):
    return f"""<section class="card"><p class="eyebrow">{what}</p><h2>{name}</h2><img class="sheet" src="img/r3-{n}.jpg" alt="{name}: cinque stadi, poi felice e giù di morale"><p class="cap">Sopra i cinque stadi. Sotto: felice, e giù di morale.</p><p>{why}</p><p><b>Quando cala:</b> {back}</p><p class="note">{cost}</p></section>"""
R3=''.join([
 idea3('girino','Guizzo','Un girino che diventa rana','All’inizio non ha zampe e non può camminare. Poi spuntano le due dietro, poi le due davanti, poi la coda si accorcia, e alla fine cammina in piedi con il fazzoletto. È l’unica in cui crescere vuol dire, alla lettera, mettere le gambe.','torna a nuotare nello stagno. La coda ricresce e le zampe si ritirano: sta a mollo finché non riparti. È un riposo, non una perdita.','Animazione: media. Sono cinque corpi diversi, ma tutti tondi e semplici. Stima mia 7–8 giorni.'),
 idea3('pinguino','Pinco','Un pulcino di pinguino che diventa imperatore','Nasce come una palla grigia di piumino. Poi fa la muta: il piumino cade a ciuffi e sotto esce il pinguino lucido. Il legame con il camminare è la marcia dei pinguini.','si rimette il piumino, come un cappotto per il freddo. Funziona bene per uno o due stadi; tornare fino alla palla grigia è meno credibile.','Animazione: medio-bassa, la forma resta quasi la stessa e cambia il rivestimento. Stima mia 6–7 giorni. Limite: da adulto ha l’occhio piccolo ed è il meno tenero dei cinque.'),
 idea3('cerbiatto','Ramo','Un cerbiatto che diventa cervo','Prima è accucciato con le macchie sulla schiena, poi si alza su zampe che tremano, poi cammina e gli spuntano due bottoni di corna, che diventano il palco. Il rosso sta tutto nelle corna.','perde le corna, come fanno i cervi veri ogni anno: cadono e ricrescono. Dallo stadio 5 al 3 è la storia più naturale di tutte. Sotto lo stadio 3 tornerebbe cucciolo, e lì la storia non c’è.','Animazione: alta. Quattro zampe, e a ogni stadio cambiano corpo e corna. Stima mia 10–12 giorni.'),
 idea3('puledro','Trotto','Un puledro che diventa cavallo','Appena nato non sta in piedi. Poi ci prova su zampe lunghissime che tremano, poi fa i primi passi, poi trotta, e da adulto ha criniera e coda lunghe. È la storia più vicina al «primo passo».','qui la storia è debole: un cavallo che torna puledro è una perdita. Si può solo dire che «si sdraia a riposare», ma il corpo che rimpicciolisce resta.','Animazione: la più alta. Quattro zampe lunghe, criniera e coda che si muovono per conto loro. Stima mia 11–13 giorni.'),
 idea3('cane','Giro','Un cucciolo di cane che diventa cane','Nasce con gli occhi chiusi, poi li apre e striscia, poi fa i primi passi goffi, poi è un ragazzino con un orecchio su e uno giù, e da adulto ti porta lui il guinzaglio. Il cane è l’animale che ti chiede di uscire.','è il punto debole. Un cane adulto che torna cucciolo non ha una storia gentile, ed è il meccanismo del cucciolo da accudire che fa sentire in colpa.','Animazione: alta, per le quattro zampe e per orecchie e coda che cambiano. Stima mia 10–12 giorni.'),
])
PAST3="""<p class="big">Guizzo, anche in pastello</p><p>La stessa tavola di Guizzo, ridisegnata in pastello.</p><img class="sheet plain" src="img/r3-girino-pastello.jpg" alt="Guizzo in pastello">"""
foot=lambda s,e:f'<span>{s}</span><i><b style="width:{e}%"></b></i>'
styleM=home('home-manga','manga','17:30','7.950','Avanti di 1.050 sul ritmo','Che passo oggi! Guarda come brucio.',foot('Fiammella · stadio 3 di 5',62))
styleP=home('home-pastello','pastel','17:30','7.950','Avanti di 1.050 sul ritmo','Che passo oggi! Guarda come brucio.',foot('Fiammella · stadio 3 di 5',62))
widget='<div class="widget"><img src="img/fiamma-avanti.jpg" alt=""><div><b>7.950</b><span>+1.050 sul ritmo</span></div></div>'
day=''.join([
 moment('1 · Mattina, si parte','Ci arrivi da una notifica alle 7:30.',notif('07:30','Buongiorno. Oggi diecimila: si parte quando vuoi.'),home('home-mattina','manga','07:40','212','La giornata è appena cominciata','Buongiorno. Partiamo piano, poi vediamo.',foot('Fiammella · stadio 3 di 5',60))),
 moment('2 · Metà giornata, indietro sul ritmo','Ci arrivi da una notifica alle 13:00, che parte solo se il ritmo è sotto.',notif('13:00','Siamo un po’ indietro. Dieci minuti a piedi dopo pranzo?'),home('home-indietro','manga','13:10','2.840','Indietro di 1.260 sul ritmo','Con 1.260 passi torniamo in linea. Andiamo?',foot('Fiammella · stadio 3 di 5',60))),
 moment('3 · Pomeriggio, avanti','Ci arrivi dal widget in schermata Home del telefono: nessuna notifica quando va bene.',widget,home('home-manga','manga','17:30','7.950','Avanti di 1.050 sul ritmo','Che passo oggi! Guarda come brucio.',foot('Fiammella · stadio 3 di 5',62))),
 moment('4 · Obiettivo raggiunto','Ci arrivi da una notifica nel momento in cui passi i diecimila.',notif('19:45','Diecimila! Vieni a vedere che fiamma.'),home('home-fatto','manga','19:45','10.012','Obiettivo fatto','Ce l’abbiamo fatta. Stanotte cresco.',foot('Domattina: Fiamma · stadio 4 di 5',100))),
 moment('5 · Sera, obiettivo mancato (un altro giorno)','Ci arrivi da una notifica alle 21:30. È l’ultima della giornata e non chiede niente.',notif('21:30','Oggi è andata così. Mi tengo al caldo, a domani.'),home('home-sera','manga','21:40','6.480','Oggi 6.480 su 10.000','Sono comunque 6.480 passi di strada. Domani ripartiamo.',foot('Resta Fiammella · nessun calo stasera',58),night=True)),
])
html=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NEAT 2.0 · la lumaca nell’app</title>
<meta name="claude:search" content="Proposta di design per la mascotte di un contapassi: una lumaca super deformed in stile manga rosso, nero e bianco. In cima la lumaca da sola, poi montata sulla schermata principale del contapassi di giorno e di notte, e una variante a corpo nero. Sotto, per confronto, le versioni da giocattolo in tre dimensioni con i cinque stadi di crescita, il disegno piatto e i giri precedenti con altre mascotte. Pagina verticale da leggere sul telefono.">
<style>
:root{{color-scheme:light;--ink:#141414;--red:#E5231B;--mute:#6b6b6b;--line:#e6e3de;--bg:#f6f3ee}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
main{{max-width:600px;margin:0 auto;padding:20px 14px 60px}}
h1{{font-size:30px;line-height:1.1;margin:6px 0 10px;font-weight:900;letter-spacing:-.02em}}
h2{{font-size:26px;margin:0 0 6px;font-weight:900;letter-spacing:-.02em}}h3{{font-size:13px;text-transform:uppercase;letter-spacing:.07em;margin:22px 0 6px;color:var(--red)}}
p{{margin:0 0 10px}}.eyebrow{{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--red);margin:0}}
.lead{{font-size:17px}}.card{{background:#fff;border:2px solid var(--ink);border-radius:18px;padding:18px 16px;margin:18px 0;box-shadow:5px 5px 0 var(--ink)}}
.sheet{{display:block;width:100%;height:auto;margin:10px 0 0}}
.stages{{display:grid;grid-template-columns:.7fr .8fr 1fr 1.1fr 1.3fr;gap:2px;list-style:none;margin:2px 0 0;padding:6px 0 0;border-top:2px solid var(--ink);font-size:11px;font-weight:700;text-align:center;counter-reset:s}}
.stages li{{counter-increment:s}}.stages li:before{{content:counter(s);display:block;color:var(--red);font-size:13px}}
.moods{{display:grid;grid-template-columns:repeat(6,1fr);gap:8px}}.moods figure{{margin:0;grid-column:span 2}}.moods figure:nth-child(4){{grid-column:2/span 2}}
.moods img{{width:100%;height:auto;display:block;border:1.5px solid var(--line);border-radius:12px}}figcaption{{font-size:11.5px;line-height:1.3;color:var(--mute);margin-top:4px}}figcaption b{{display:block;color:var(--ink);font-size:12.5px}}
.say{{list-style:none;padding:0;margin:0}}.say li{{background:var(--bg);border-radius:14px 14px 14px 3px;padding:9px 13px;margin:0 0 7px;font-weight:600;display:table}}
.rule{{background:var(--ink);color:#fff;border-radius:18px;padding:18px 16px;margin:18px 0}}.rule h2{{color:#fff}}.rule h3{{color:#ff8a84}}.rule li{{margin-bottom:6px}}.rule ul{{padding-left:20px;margin:0 0 8px}}
.ask{{border:2px dashed var(--red);border-radius:16px;padding:14px 16px;margin:18px 0;background:#fff}}.ask b.q{{display:block;font-size:18px;line-height:1.25;margin-bottom:6px}}.ask p{{margin:0;color:#333}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.pair p{{text-align:center;font-weight:800;font-size:13px;margin:6px 0 0}}
.phone{{position:relative;aspect-ratio:9/16;background-size:cover;background-position:center;border:2px solid var(--ink);border-radius:9% / 5%;overflow:hidden;container-type:inline-size;color:var(--ink)}}
.ui{{position:absolute;inset:0 0 auto 0;padding:7cqw 6cqw 0;text-align:center}}
.time{{font-size:3.6cqw;font-weight:700;opacity:.6}}.steps{{font-size:23cqw;line-height:1;font-weight:900;font-style:italic;letter-spacing:-.04em;margin-top:1cqw;text-shadow:0 0 3cqw #fff,0 0 3cqw #fff}}
.goal{{font-size:4.2cqw;font-weight:700}}.rhythm{{display:inline-block;margin-top:2.5cqw;background:var(--red);color:#fff;font-weight:800;font-size:4cqw;padding:1cqw 3.2cqw;border-radius:99px;transform:rotate(-2deg)}}
.bubble{{margin:4cqw auto 0;max-width:80cqw;background:#fff;border:.7cqw solid var(--ink);border-radius:5cqw 5cqw 5cqw 1cqw;padding:2.2cqw 3.5cqw;font-size:4.3cqw;font-weight:700;line-height:1.25;box-shadow:1cqw 1cqw 0 var(--ink)}}
.foot{{position:absolute;left:5cqw;right:5cqw;bottom:5cqw;background:#fff;border:.7cqw solid var(--ink);border-radius:4cqw;padding:2.2cqw 3.5cqw;font-size:3.5cqw;font-weight:800}}
.foot i{{display:block;height:2cqw;background:#e9e6e1;border-radius:9px;margin-top:1.4cqw;overflow:hidden}}.foot i b{{display:block;height:100%;background:var(--red)}}
.phone.night{{color:#E2EAFF}}.night .steps{{text-shadow:none}}.night .bubble,.night .foot{{background:#0E1430;border-color:#E2EAFF;box-shadow:none;color:#E2EAFF}}.night .rhythm{{background:#FF3B30}}.night .foot i{{background:#2a3358}}.night .foot i b{{background:#FF3B30}}
.pastel{{color:#5a4350;font-family:ui-rounded,"SF Pro Rounded",-apple-system,sans-serif}}.pastel .steps{{font-style:normal;text-shadow:0 0 3cqw #fff6ee,0 0 3cqw #fff6ee}}.pastel .rhythm{{background:#f08a6c;transform:none}}
.pastel .bubble,.pastel .foot{{border:none;box-shadow:0 1cqw 4cqw rgba(120,70,60,.18);background:#fffaf5}}.pastel .foot i{{background:#f4e3d8}}.pastel .foot i b{{background:#f08a6c}}.phone.pastel{{border-color:#e7cfc2}}
.moment{{margin:26px 0}}.moment h3{{font-size:17px;text-transform:none;letter-spacing:0;color:var(--ink);margin:0 0 2px}}.how{{color:var(--mute);font-size:14px}}.moment .phone{{max-width:340px;margin:10px auto 0}}
.notif{{display:flex;gap:10px;background:rgba(255,255,255,.92);border:1px solid var(--line);border-radius:18px;padding:11px 13px;box-shadow:0 6px 18px rgba(0,0,0,.08);max-width:380px;margin:0 auto}}
.ic{{flex:none;width:36px;height:36px;border-radius:9px;background:var(--red);color:#fff;font-weight:900;display:grid;place-items:center;font-style:italic}}.nh{{display:flex;justify-content:space-between;font-size:13px;gap:10px}}.nh span{{color:var(--mute)}}.notif p{{margin:1px 0 0;font-size:14.5px;line-height:1.3}}.notif>div{{flex:1}}
.widget{{width:150px;height:150px;margin:0 auto;background:#fff;border-radius:26px;box-shadow:0 6px 18px rgba(0,0,0,.12);padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}}.widget img{{width:86px;height:86px;object-fit:contain}}.widget b{{font-size:22px;font-weight:900;font-style:italic;display:block;line-height:1;text-align:center}}.widget span{{font-size:11px;font-weight:800;color:var(--red)}}
table{{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 12px}}th,td{{text-align:left;padding:7px 6px;border-bottom:1px solid var(--line);vertical-align:top}}th{{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mute)}}
.two{{display:grid;gap:12px}}.two>div{{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px 16px}}.two h3{{margin-top:0}}.two ul{{margin:0;padding-left:19px}}.two li{{margin-bottom:5px}}
.cap{{font-size:12.5px;color:var(--mute);text-align:center;margin:4px 0 12px}}.sheet.plain{{border-radius:16px;border:2px solid #ead9cc}}.note{{font-size:13.5px;color:var(--mute)}}.big{{font-size:22px;font-weight:900;margin:34px 0 0;letter-spacing:-.01em}}
</style></head><body><main>
<p class="eyebrow">NEAT 2.0 · T-035 · proposta del Designer</p>
<h1>La lumaca come verrebbe nell’app</h1>
<p class="lead">La lumaca nello stile dell’app: rosso, nero e bianco carta, contorno a inchiostro, retini. Testa più grande di tutto il resto, occhi enormi. Sotto è sulla Home vera, di giorno e di notte, al posto del cuore.</p>
<img class="sheet" src="img/r6-lumaca-manga.jpg" alt="La lumaca in stile manga: guscio rosso con spirale nera, testa bianca enorme, occhi grandi">
<p class="cap">La lumaca da sola, stadio 3.</p>
<div class="pair"><div><img class="sheet plain" src="img/r6-home-giorno.jpg" alt="La Home di giorno con la lumaca al posto del cuore"><p>Home di giorno</p></div><div><img class="sheet plain" src="img/r6-home-notte.jpg" alt="La Home di notte con la lumaca al posto del cuore"><p>Home di notte</p></div></div>
<p class="cap">La schermata è quella vera dell’app; lumaca, fumetto e scia sono montati sopra. La frase è un esempio di tono.</p>
<div class="ask"><b class="q">È questa la lumaca?</b><p>Io direi di sì: si legge bene di giorno e di notte, e il guscio rosso si riconosce anche piccolo. Sotto c’è una variante a corpo nero, se la preferisci più scura.</p></div>
<section class="card"><p class="eyebrow">Variante</p><h2>A corpo nero</h2><img class="sheet" src="img/r6-lumaca-manga-nera.jpg" alt="La lumaca in stile manga con il corpo nero e il guscio rosso"><p>La stessa lumaca con testa e corpo neri, occhi bianchi e antenne rosse. È più «rosso e nero» e ha più carattere.</p><p class="note">Di notte la Home è blu scuro: il nero ha bisogno del bordo chiaro per staccarsi. Non l’ho montata sulla Home.</p></section>
<p class="big">Il quinto giro: le versioni 3D da giocattolo</p>
<p>Le tre versioni in plastica e argilla su fondo bianco, e i cinque stadi. La trasformazione dei cinque stadi resta valida; va ridisegnata in questo stile.</p>
<p class="big" style="font-size:19px">La lumaca in 3D, rosso e nero</p>

<p class="lead">Tre versioni della lumaca allo stadio 3, con l’aspetto di un giocattolo in tre dimensioni: testa enorme, volumi tondi, luce e ombra vere. Sono diverse per materiale e proporzioni. Tutte sono viste di tre quarti, ferme, come serve a Rive.</p>
<section class="card"><p class="eyebrow">Versione A</p><h2>Vinile lucido, corpo bianco</h2><img class="sheet" src="img/r5-lumaca-a-vinile.jpg" alt="La lumaca in vinile lucido: guscio rosso con spirale nera, corpo bianco"><p>Guscio rosso con la spirale nera incisa, corpo bianco, antenne con la pallina nera. Ha quattro piedini: è una lumaca che cammina davvero.</p><p class="note">Rosso, nero e bianco sono tutti e tre ben visibili. Il bianco si legge bene sia sulla Home di giorno sia su quella di notte.</p></section>
<section class="card"><p class="eyebrow">Versione B</p><h2>Argilla opaca, fatta a mano</h2><img class="sheet" src="img/r5-lumaca-b-argilla.jpg" alt="La lumaca in argilla: guscio rosso a rotolo, corpo bianco, antenne rosse"><p>Sembra modellata con le dita: guscio a rotolo, corpo lungo che striscia, antenne con la pallina rossa. È la più calda e la più «artigianale».</p><p class="note">Di nero ha solo gli occhi: è rossa e bianca più che rossa e nera. La superficie ruvida è più difficile da tenere uguale tra un pezzo e l’altro.</p></section>
<section class="card"><p class="eyebrow">Versione C</p><h2>Corpo nero, guscio lucido</h2><img class="sheet" src="img/r5-lumaca-c-nera.jpg" alt="La lumaca con il corpo nero opaco e il guscio rosso lucido"><p>Corpo nero opaco, guscio rosso a caramella grande come uno zaino, occhi bianchi enormi, antenne lunghe. È la più «rosso e nero» delle tre e la più riconoscibile.</p><p class="note">Sulla Home di notte, che è blu scuro, il corpo nero rischia di sparire: servirebbe un bordo di luce. Ha anche due braccine, che una lumaca non ha.</p></section>

<section class="card"><p class="eyebrow">La versione A da neonata ad adulta</p><h2>I cinque stadi</h2><img class="sheet" src="img/r5-lumaca-a-stadi.jpg" alt="La lumaca in vinile nei cinque stadi, in fila"><p class="cap">Da sinistra: neonata, piccola, ragazzina, giovane, adulta.</p>
<table><tr><th>Stadio</th><th>Che cosa cambia nel corpo</th></tr>
<tr><td>1</td><td>Neonata: guscio a bolla, rosa e trasparente come una perla. Niente antenne, occhi socchiusi, sta sdraiata sulla pancia.</td></tr>
<tr><td>2</td><td>Il guscio diventa rosso e duro, ma è ancora una cupola liscia senza spirale. Spuntano due antenne corte e apre gli occhi. Striscia, non ha piedi.</td></tr>
<tr><td>3</td><td>Compare la spirale nera sul guscio, le antenne si allungano, spuntano i piedini: si alza e cammina.</td></tr>
<tr><td>4</td><td>Il guscio cambia forma: sale a punta, a più piani. Spunta la coda, le antenne sono lunghe.</td></tr>
<tr><td>5</td><td>Adulta: guscio grande con il bordo nero e i puntini bianchi, collo lungo, antenne alte. Resta con la testa grande e gli occhi lucidi.</td></tr>
</table></section>
<p class="note">Sono immagini fatte con il generatore, per scegliere l’aspetto. Dopo la scelta la lumaca va rifatta in pezzi separati (guscio, corpo, testa, antenne, occhi, palpebre, bocca) per Rive. Il nome nuovo arriva dal Director: qui è «la lumaca».</p>
<p class="big">Il quarto giro: il disegno piatto</p>
<p>La stessa lumaca in vettoriale piatto, con la tabella di che cosa farà da animata. Il disegno piatto non si sviluppa più; la scia e gli stati restano validi.</p>
<p class="big" style="font-size:19px">La lumaca che fa strada</p>

<p class="lead">William ha scelto la lumaca e la vuole animata. Qui sotto è già disegnata in pezzi separati, pronti per essere animati, e si muove: respira, batte le ciglia, muove le antenne.</p>
<div class="pair"><div><img class="sheet plain" src="lemme/svg/lemme-s3-manga-anteprima.svg" alt="La lumaca allo stadio 3 in manga rosso e nero, in movimento"><p>Manga rosso e nero</p></div><div><img class="sheet plain" src="lemme/svg/lemme-s3-pastello-anteprima.svg" alt="La lumaca allo stadio 3 in pastello, in movimento"><p>Pastello</p></div></div>
<p class="cap">Lo stesso stadio, la stessa posa, nei due stili. È solo lo stato di riposo: gli altri sono descritti sotto.</p>
<div class="ask"><b class="q">Manga o pastello? (domanda superata: lo stile è rosso e nero)</b><p>Consiglio il <b>manga</b>: il guscio rosso si riconosce da lontano, anche piccolo nel widget, ed è lo stile che l’app ha già. Il pastello è più dolce, ma somiglia a molte altre app.</p></div>
<section class="card"><p class="eyebrow">Da neonata ad adulta</p><h2>I cinque stadi</h2><img class="sheet" src="img/r4-lemme-stadi-manga.jpg" alt="La lumaca nei cinque stadi, manga"><p class="cap">Sopra: neonata, piccola, ragazzina. Sotto: giovane, adulta.</p>
<table><tr><th>Stadio</th><th>Che cosa cambia nel corpo</th></tr>
<tr><td>1</td><td>Guscio piccolo e ancora molle, antenne non spuntate, niente coda. La testa è più grande del guscio.</td></tr>
<tr><td>2</td><td>Il guscio si indurisce e fa il primo giro. Spuntano le antenne e la coda.</td></tr>
<tr><td>3</td><td>Quasi due giri di guscio, antenne più lunghe, corpo più lungo.</td></tr>
<tr><td>4</td><td>Due giri e mezzo, puntini chiari sul guscio, orlo ondulato al piede.</td></tr>
<tr><td>5</td><td>Più di tre giri, guscio con il bordo spesso, antenne lunghe. È adulta, ma resta tonda e con gli occhi grandi.</td></tr></table>
<img class="sheet plain" src="img/r4-lemme-stadi-pastello.jpg" alt="La lumaca nei cinque stadi, pastello"><p class="cap">Gli stessi cinque stadi in pastello.</p></section>
<section class="card"><p class="eyebrow">Il legame con il camminare</p><h2>La scia è la strada di oggi</h2><p>Sotto la lumaca c’è una linea, dal bordo sinistro a una bandierina a destra. La lumaca sta nel punto in cui sei arrivato con i passi: dietro di lei la scia è piena, davanti è tratteggiata. Quando arrivano passi nuovi, fa strada davvero. All’obiettivo tocca la bandierina e fa festa.</p><p class="note">La scia prende il posto della barra di avanzamento: sulla schermata non si aggiunge niente.</p><p><b>Quando cala:</b> «Ha posato un giro di guscio per viaggiare leggera: lo rifà camminando.» Rientra nel guscio e ne esce più piccola e serena. Le lumache si ritirano davvero quando riposano: è un gesto loro, non una punizione.</p></section>
<section class="card"><p class="eyebrow">Per l’animazione</p><h2>Che cosa farà la lumaca</h2>
<table><tr><th>Stato</th><th>Che cosa si vede</th><th>Quando</th></tr>
<tr><td>Riposo</td><td>Respira, batte le ciglia, muove le antenne</td><td>Sempre, di base</td></tr>
<tr><td>Contenta</td><td>Antenne dritte, sorriso largo, piccoli rimbalzi</td><td>Sei avanti</td></tr>
<tr><td>Giù di morale</td><td>Antenne piegate, sospiro. Niente lacrime, ti guarda</td><td>Sei indietro</td></tr>
<tr><td>Saluto</td><td>Esce dal guscio e fa un cenno con l’antenna</td><td>Apri l’app</td></tr>
<tr><td>Cammina</td><td>Avanza sulla scia con l’onda del corpo</td><td>Arrivano passi nuovi</td></tr>
<tr><td>Festa</td><td>Salta, il guscio fa un giro, scintille</td><td>Obiettivo raggiunto</td></tr>
<tr><td>Dorme</td><td>Mezza dentro il guscio, respiro lento</td><td>Di notte</td></tr>
<tr><td>Cresce</td><td>Rientra, il guscio fa un giro in più, esce cambiata</td><td>La mattina, se sale di stadio</td></tr>
<tr><td>Cala</td><td>Sbadiglia, rientra piano, esce più piccola</td><td>La mattina, se scende</td></tr></table>
<p class="note">Durate, pezzi che si muovono e passaggi sono scritti per il Developer nel file <code>lemme/ANIMAZIONE.md</code> del ramo. I disegni sono in <code>lemme/svg/</code>: un file per stadio e per stile, con gli stessi pezzi e gli stessi nomi.</p></section>
<p class="big">Il terzo giro, fermato</p>
<p>Cinque animali che si trasformano da neonato ad adulto. Restano qui per confronto: non si va avanti con queste.</p>
{R3}
{PAST3}

<p class="big">Il secondo giro, per confronto</p><p>Sei cuccioli che crescono restando uguali, solo più grandi.</p>
{R2}
{PAST}

<p class="big">Il primo giro, per confronto</p><p>Vampa, Ciuffo e Zampa, con la regola di crescita, lo stile a confronto e la giornata tipo (disegnata con Vampa: la struttura vale per qualsiasi mascotte).</p>
{A}{B}{C}
<section class="rule"><p class="eyebrow" style="color:#ff8a84">Vale per tutte e tre</p><h2>La regola che la fa crescere</h2>
<p>La mascotte guarda <b>le ultime due settimane</b>, non la giornata di oggi.</p>
<ul><li>Ogni giorno vale da 0 a 1: i passi fatti divisi per l’obiettivo, e oltre l’obiettivo conta sempre 1.</li>
<li>Si sommano gli ultimi 14 giorni. Con meno di 3 è allo stadio 1, da 3 allo stadio 2, da 6 al 3, da 9 al 4, da 12 al 5.</li>
<li>Lo stadio cambia una volta sola al giorno, la mattina alla prima apertura. Quando cresce c’è una piccola festa; quando cala non c’è nessun avviso.</li>
<li>Un giorno coperto dal Jolly vale come un giorno pieno.</li>
<li>Non scende mai sotto lo stadio 1 e non «muore» mai.</li></ul>
<h3>Che cosa succede con i dati veri</h3>
<ul><li><b>Un giorno storto</b> toglie al massimo 1 punto su 14. Chi è al massimo deve saltare tre giorni in due settimane prima di scendere di uno stadio.</li>
<li><b>Chi si ferma del tutto</b> scende di uno stadio ogni tre giorni circa e in dodici giorni arriva al minimo, dove resta.</li>
<li><b>Chi riparte da zero</b> sale di uno stadio ogni tre giorni pieni: dodici giorni per arrivare in cima.</li>
<li><b>Chi aggiorna l’app</b> non parte da zero: le giornate sono già in Salute, quindi la mascotte nasce già allo stadio giusto.</li></ul>
<p class="note" style="color:#c9c9c9">Le soglie sono una mia proposta e non le ho provate su dati veri. Un caso da decidere: chi fa sempre il 60% dell’obiettivo resta fermo allo stadio 3; l’app dovrebbe proporre un obiettivo più adatto, invece di lasciarlo lì.</p></section>
<div class="ask"><b class="q">Scelta 1 · Quale mascotte: Vampa, Ciuffo o Zampa?</b><p>Consiglio <b>Vampa</b>: cresce e cala in modo naturale senza sembrare un animale trascurato, è già nel rosso dell’app, è la fiamma della serie che gli utenti conoscono, e costa meno della metà di Zampa da animare. Zampa ha la faccia più forte, ma è la più rischiosa sulla colpa e non ci sta in tre settimane.</p></div>

<p class="big">Lo stile, a confronto</p><p>La stessa Home, con la stessa composizione e gli stessi numeri. Cambia solo lo stile.</p>
<div class="pair"><div>{styleM}<p>Manga rosso e nero</p></div><div>{styleP}<p>Pastello</p></div></div>
<div class="ask"><b class="q">Scelta 2 · Quale stile: manga o pastello?</b><p>Consiglio il <b>manga</b>: con un personaggio tondo e un tono gentile smette di essere aggressivo e resta riconoscibile a colpo d’occhio, mentre il pastello somiglia a molte altre app. Non ho dati che dicano quale dei due fa scaricare di più: è un giudizio di design, non una misura.</p></div>

<p class="big">La giornata tipo con Vampa</p><p>Cinque momenti. Per ognuno: che cosa ti ha portato lì, e la Home che trovi. Al massimo tre notifiche al giorno, tutte locali, nessun dato esce dal telefono.</p>
{day}
<div class="ask"><b class="q">Scelta 3 · La giornata va bene così?</b><p>In particolare: tre notifiche al massimo (mattina, metà giornata solo se sei indietro, sera), nessuna notifica quando va bene, e la sera mancata senza rimprovero e senza calo immediato.</p></div>

<p class="big">Che cosa ci sta in tre settimane</p><p>Con Natale in mezzo i giorni di lavoro veri sono circa dieci o dodici. Le stime di animazione sono mie e vanno confermate dallo Sviluppatore.</p>
<table><tr><th>Mascotte</th><th>Animazione</th><th>Ci sta?</th></tr>
<tr><td><b>Vampa</b></td><td>3–4 giorni</td><td>Sì, con margine</td></tr><tr><td><b>Ciuffo</b></td><td>5–6 giorni</td><td>Sì, ma stretta</td></tr><tr><td><b>Zampa</b></td><td>10 giorni o più</td><td>No: uscirebbe ferma, o a gennaio inoltrato</td></tr></table>
<div class="two"><div><h3>Primo tempo · l’uscita</h3><ul><li>La mascotte con cinque stadi e cinque umori, con movimento leggero: respira, sbatte gli occhi, cambia posa.</li><li>La Home nuova: passi, ritmo della giornata, fumetto.</li><li>Il ritmo calcolato in modo semplice, uguale per tutti, tra le 7 e le 22.</li><li>La regola delle due settimane e la festa del mattino quando cresce.</li><li>Tre notifiche al giorno e il widget piccolo.</li><li>Le frasi in dieci lingue: è la voce che pesa di più dopo l’animazione.</li></ul></div>
<div><h3>Secondo tempo · dopo</h3><ul><li>Il passaggio animato da uno stadio all’altro.</li><li>Il ritmo imparato dalle abitudini di ciascuno, ora per ora.</li><li>Premi a sorpresa e il viaggio a tappe.</li><li>Apple Watch e schermata di blocco.</li><li>Accessori e varianti della mascotte.</li></ul></div></div>
</main></body></html>'''
open(out,'w').write(html)
