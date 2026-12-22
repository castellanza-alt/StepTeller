# T-037 — Primo avvio con Slo (schermate ferme)

Designer · ramo `design/T-037-primo-avvio`, aperto da `design/T-036-concetto` (lì ci sono i sorgenti di Slo) · 22/12/2026

## Perché
William ha mandato in chat dieci fotogrammi di un video che mostra il primo avvio di Gentler Streak: «Molto bello e da
replicare.» Poi: «Noi abbiamo il nostro di personaggio, quindi direi di usare Slo. E poi chiaramente prima di questo
deve chiedere nome e genere, così sa se usare il maschile o il femminile.» → D-057.

Si replica **la struttura**, non la grafica: niente fagiolo arancione, niente palme e nuvole loro, niente testi loro.

## Cosa prendere da lì
- È il personaggio che parla, in prima persona; i bottoni sono la risposta di chi legge.
- Un'idea per schermata: titolo corto, una o due righe, un bottone grande in basso.
- La scena resta ferma sotto e cambiano testo ed espressione: sembra una conversazione, non pagine da sfogliare.
- Si spiega con un pezzo vero dell'app e due note scritte a mano.
- I permessi arrivano dopo la presentazione, con il motivo.

## Le schermate
I testi sono una bozza del Director: migliorali, ma restano da approvare da William.
1. **Nome.** «Ciao, sono Slo. E tu?» Campo per il nome, tastiera aperta, «Salta» discreto. Il nome è facoltativo.
2. **Genere.** «Piacere, Marta! Come preferisci che ti parli?» Tre scelte, ognuna con un esempio detto da Slo:
   al maschile («Sei arrivato!»), al femminile («Sei arrivata!»), senza genere («Ce l'hai fatta!»).
3. **La strada.** «Tu cammini, io vado avanti.» La strada della Home (D-053) con una tappa e la bandierina, due note.
4. **Salute.** «Mi fai vedere i tuoi passi?» Solo lettura, i dati non lasciano l'account Apple. Un solo bottone, che
   apre la richiesta di iOS. Non imitare la schermata di sistema con gli interruttori già accesi.
5. **Obiettivo, con i dati veri.** «Di solito fai 6.200 passi. Partiamo da 7.000?» con meno e più. Disegna anche la
   variante **senza dati**: si sceglie e basta, senza dire che il permesso è stato negato (iOS non lo fa sapere).
6. **Promemoria.** «La sera ti dico quanto manca?» Ora modificabile, una notifica d'esempio firmata Slo, «No, grazie».
7. **Si parte.** «Andiamo, Marta?» Slo sulla strada, pronta al primo passo.

Fino alla scelta del genere, e per chi sceglie «senza genere», ogni testo è neutro.
La pagina «Voce» di oggi (parolacce comprese) non c'è: proposta del Director, per il tono morbido di D-049.

## Aspetto
Slo è quella di D-056, presa dall'immagine di William senza ridisegnarla. Rosso e nero (D-051), nessuno stile piatto,
manga o fumetto. Espressioni: ne servono due o tre (bocca chiusa, bocca aperta, felice); se una non viene bene,
meglio una in meno, e scrivilo. Scritte che reggono testi più lunghi del 40% e nomi lunghi.

## Consegna
In `/Volumes/SSD/Temp/NEAT/t037/`, da mostrare in chat sul telefono: un PNG per schermata (formato iPhone, giorno), le
schermate 1, 3 e 7 anche di notte, e un'immagine unica con tutte in fila. Sorgenti in
`docs/design/T-037-primo-avvio/`. Schermate ferme: nessuna animazione, nessun codice dell'app.
Commit e push del ramo, PR in bozza, Esito onesto qui sotto.

**Divieti:** nessuna spesa né crediti; niente `rive login`, `--publish`, `--rev`, `push`, `rive update`; niente sul
disco interno; nessun processo lasciato acceso.

## Secondo giro: tutto nello stile di Slo, tutto animato (22/12/2026)

William sulle schermate ferme: «Mi piace moltissimo. Ma sia chiaro: tutto da fare con lo stile di Slo e tutto animato.
Deve essere come un cartone animato fluidissimo (60 fps).» → D-058. Struttura, ordine e testi restano quelli.

**Il metro di giudizio.** Guardando il video si deve pensare a un cartone animato, non a un'app con una figurina che si
muove. Valgono ancora le sue bocciature: niente pezzi visibili, niente effetto gomma, niente disegno piatto.

**1. Il mondo come Slo.** Casa, colline, panchina, fiori, alberi, strada, bandierina, cielo e nuvole con lo stesso
aspetto della sua immagine: volume morbido, luce dalla stessa parte, contorno nero dello stesso peso, forme gonfie e
tenere. Rosso, nero e crema dominanti. Strada consigliata, da superare se trovi di meglio: modellare gli oggetti in
Blender (è installato, gratis), renderli con luce morbida e contorno, ed esportarli a strati trasparenti per Rive.
Anche campi, bottoni e fumetti di testo devono appartenere a quel mondo, restando leggibili.
Notte: luce sua (luna, finestra accesa), anche su Slo, non la scena di giorno scurita.

**2. Slo che recita.** Parti dalla scena Rive dell'ottavo giro e correggi quello che si vede lì: quando batte gli occhi
la faccia resta vuota; movimenti timidi (braccio solo fino all'orizzontale, gambe di pochi gradi); scheggia tra braccio
lontano e guancia (esulta 45/115, saluto 49/136); bocca sempre uguale. Servono bocca chiusa, aperta e felice, sguardo
che segue campo e bottoni, movimenti più ampi con anticipazione, peso e code (testa, coda, braccia in ritardo).

**3. Tutto si muove, con misura.** La scena non è mai ferma: nuvole, erba, bandierina, luce, profondità quando la
strada scorre. Niente tagli tra le schermate: è una sola scena continua. Cosa fa Slo in ciascuna:
1 entra camminando e saluta; 2 reagisce al nome e alla scelta; 3 la strada scorre fino alla tappa e alla bandierina;
4 si avvicina curiosa; 5 reagisce a più e meno; 6 cala la sera e la finestra si accende; 7 parte verso destra.
Il testo resta sempre leggibile e i bottoni rispondono subito: nessuna animazione fa aspettare chi legge.

**4. 60 fps veri.** Animazione e video a 60 fotogrammi distinti al secondo, non 30 raddoppiati: contali. Tieni leggeri
file e strati e scrivi il peso del `.riv`. La prova su iPhone la farà il Developer: tu non dichiararla fatta.

**Difetti da correggere:** nella 3 la freccia della tappa non arriva alla panchina e il tratteggio tocca «la bandierina».

**Due consegne.**
- **A, prima di fare il resto:** schermate 1, 2 e 3 in un solo video continuo, più un fermo immagine del mondo accanto
  all'immagine di William. Fermati e consegna: William la vede prima che il resto venga costruito.
- **B, dopo il via del Director:** tutte e sette in un video continuo di giorno, 1, 3 e 7 di notte, 5 senza dati.

In `/Volumes/SSD/Temp/NEAT/t037-animato/`, video verticali formato iPhone a 60 fps, H.264, leggeri abbastanza per la
chat (sotto i 25 MB). Sorgenti in `docs/design/T-037-primo-avvio/animato/`, senza file pesanti nel repo.
Prima di consegnare guarda i fotogrammi in sequenza e ingranditi: tagli, buchi, scatti, salti nel ciclo.

**Via alla consegna B (22/12/2026).** William sul video della A: «Sì, avanti». Il mondo e la recitazione restano così;
da correggere, visti dal Director nei fotogrammi:
- **Camminata:** è il punto più debole. Le gambe si spostano di poco e Slo dondola invece di camminare: passo più
  ampio, piede che si alza e si appoggia, peso che passa da una gamba all'altra. Lavora di tre quarti; l'immagine di
  profilo è stata chiesta a William e può arrivare: tieni la camminata separata, così si sostituisce senza rifare il resto.
- **Battito d'occhi:** a metà chiusura gli occhi si schiacciano e sembra arrabbiata. Palpebra che scende, non occhio
  schiacciato; chiusura in pochissimi fotogrammi.
- **Saluto:** il braccio arriva all'orizzontale; se più su non viene pulito, dagli vita con polso e corpo.
- **Salto della 2:** la testa copre «Ce l'hai fatta!». Slo non copre mai testo o bottoni, in nessuna schermata.
- **Scheda della 2:** mentre compare, le nuvole si vedono attraverso le scritte.
- **Nota «una tappa» della 3:** la linea della collina passa dentro la scritta.
- **Colline e prato:** più spenti e semplici di Slo; più volume e un colore meno smorto.
- **Rive:** la A era composta in Python. La B deve girare davvero in Rive (macchina a stati, ingressi per le
  reazioni) e i video si riprendono da lì. Se qualcosa in Rive non regge, dillo e mostra la differenza.

**Correzioni alla consegna B (22/12/2026).** William: «Sì, procedi». Visti dal Director nei fotogrammi:
- **Battito d'occhi, non risolto:** a palpebra a metà Slo ha uno sguardo cattivo (giorno, secondo 20; notte 1, verso il
  secondo 5,7). Il bordo della palpebra è dritto e scende verso il naso. Deve essere un arco che segue l'occhio, più
  alto al centro, oppure si passa da aperto a chiuso senza la posa a metà. Nessun fotogramma deve sembrare arrabbiato.
- **Notte:** Slo è tutta azzurra, pancia compresa, e sembra un altro personaggio. Deve restare chiara, con pancia
  crema, guance e guscio rosso riconoscibili: luna sui bordi e ombre fredde, non una tinta uniforme.
- **Schermata 5:** a 7.500 il bottone dice ancora «Partiamo da 7.000». Il bottone segue il numero.
- **Schermata 3:** la freccia della tappa finisce a destra della panchina, nel prato; deve indicarla.
- Slo resta di tre quarti: l'immagine di profilo non c'è.

Consegna leggera: niente video intero da capo. Un confronto fermo di Slo di giorno e di notte accanto all'immagine di
William, un clip corto del battito a velocità normale e rallentato, le clip di notte 1 e 7, un fermo della 3 e della 5, il
nuovo `.riv`. Non toccare nomi della tavola, della macchina a stati e degli ingressi: li usa T-038.

**Se non arrivi all'altezza** (bocche, posa di lato, oggetti dipinti), non consegnare un ripiego: scrivi nell'Esito
cosa manca e prepara il testo preciso con cui William può farsi generare l'immagine, come ha fatto con Slo.

**Divieti invariati:** nessuna spesa né crediti; niente `rive login`, `--publish`, `--rev`, `push`, `rive update`;
niente sul disco interno; nessun processo lasciato acceso; nessun codice dell'app.

## Terzo giro: l'apertura per chi usa già NEAT (22/12/2026)

William, dopo aver visto la scena dal vivo sul suo iPhone: «Sì, è molto fluida.» E chiede l'apertura per chi usa già
l'app: parole sue in D-059. Aspetto, recitazione e resto della scena sono approvati: non si toccano.

**1. Schermata 0, solo per chi ha già NEAT.** Una scena continua in due tempi, senza tagli, che finisce dove comincia la 1:
- **Annuncio.** «Dalla versione 2.0 NEAT cambia faccia.» poi «La nuova faccia si chiama Slo.» Slo non si vede ancora.
- **Esce Slo.** È il momento della sorpresa: esce davvero da qualcosa (da dietro la scritta NEAT, dalla casa, dal
  guscio: scegli tu l'idea più tenera), saluta e parla: «Ciao, sono Slo! Ti guido io, solo per questa prima volta: poche
  schermate per conoscerci.» Riga piccola: «Obiettivo, serie e storico restano come sono.» Bottone «Conosciamoci»,
  più «Salta» discreto.
- Niente genere di chi legge: non lo sappiamo ancora. **Testi della schermata 0 approvati da William il 22/12/2026** («Sì, vanno bene»): si usano così, parola per parola.

**2. Il percorso di chi ha già NEAT:** 0, 1, 2, 3, 7. Niente Salute, obiettivo e promemoria. La 1 cambia testo, perché Slo
si è già presentata («E tu, come ti chiami?»), i trattini in alto sono cinque, dalla 3 si passa alla 7 senza salti di
luce o posizione. Il percorso di chi installa NEAT per la prima volta resta quello di oggi, identico.
Serve un ingresso nuovo nella scena (proposta: `gia_utente`, sì o no); i nomi esistenti non cambiano.

**3. Da correggere nella scena** (trovati in T-038):
- un «avanti» dato nei 0,3 secondi dopo la fine di una schermata si perde: nessun tocco va perso, mai, neanche a metà
  animazione o con due tocchi veloci;
- memoria: sull'iPhone di William l'app passa da 75 a 241 MB con la scena aperta. Guarda misure e numero delle
  immagini (mondo e Slo in tre luci) e riducile senza perdita visibile sullo schermo; scrivi prima e dopo quanto
  occupano le immagini aperte (larghezza × altezza × 4). La misura vera la rifà il Developer;
- un puntino nero sotto la nuvola piccola a destra, visibile nella 3 di giorno.

**Consegna**, in `/Volumes/SSD/Temp/NEAT/t037-animato/`: un video a 60 fps della schermata 0 fino all'inizio della 1, di
giorno; un video breve o due fermi del passaggio dalla 3 alla 7; il nuovo `.riv`. Le riprese sono lente: niente
video completi da capo. Guarda i fotogrammi in sequenza e ingranditi prima di consegnare. Push del ramo, Esito qui sotto.
Divieti dei giri precedenti invariati.

## Esito
### Esito (22/12/2026, Designer)
Sette schermate ferme del primo avvio, con Slo che parla e la strada della Home ferma sotto. Nessuna animazione,
nessun codice dell'app, nessuna spesa.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t037/`)
- `primo-avvio-tutte.png`: tutte in fila. Sopra le sette di giorno; sotto 1, 3 e 7 di notte, la 5 senza dati di
  Salute e una prova con nome e testi lunghi.
- Un PNG per schermata (1179 × 2556, iPhone): `1-nome`, `2-genere`, `3-strada`, `4-salute`, `5-obiettivo`,
  `5-obiettivo-senza-dati`, `6-promemoria`, `7-si-parte`, le tre `-notte` e `2-genere-prova-lunghi`.

**Come è fatto**
- Struttura di Gentler Streak: Slo parla in prima persona in alto, un'idea per schermata, un bottone rosso grande in
  basso. Sotto c'è sempre la stessa scena: la strada della Home con la casa, Slo davanti. Cambiano il testo e la posa.
- La 3 spiega la strada con due note scritte a mano: la tappa e la bandierina, cioè l'obiettivo.
- **Salute (4):** un bottone solo, «Va bene», e una nota scritta a mano: poi te lo chiede l'iPhone. Nessuna imitazione
  della schermata di sistema.
- **Obiettivo (5):** con i dati c'è la media vera e la proposta un po' più alta. Senza dati si sceglie e basta, con
  tre scelte rapide, e non si dice che il permesso manca.
- **Promemoria (6):** ora modificabile, una notifica d'esempio firmata Slo, «No, grazie» sotto.
- **Testi:** neutri fino alla scelta del genere. Dopo, nell'esempio con Marta al femminile, «Pronta, Marta?» (7); per
  «senza genere» la 7 direbbe «Si parte, Marta?». La pagina «Voce» non c'è. I testi sono da approvare da William.
- **Prova testi lunghi:** con «Maria Vittoria» e frasi più lunghe del 40% nella 2, tutto sta in pagina, senza tagli.

**Cosa non regge o manca**
- **Espressioni:** Slo ha tre pose (ferma, saluta, braccio alzato), prese dalla scena Rive dell'ottavo giro di T-036
  senza ridisegnarla. **La bocca è sempre la stessa**, il sorriso chiuso dell'immagine di William: bocca aperta e
  «felice» non le ho fatte, perché andrebbero dipinte sopra l'immagine e non verrebbero all'altezza. Le pose «saluta» e
  «braccio alzato» si somigliano.
- Slo è sempre di tre quarti, ferma: non c'è una posa di lato che cammina (il passo di Rive, ripreso fermo, porta con
  sé i segni del terreno).
- Di notte Slo è solo un po' più scura: non c'è una versione dipinta per la notte.
- La tastiera della 1 e la notifica della 6 sono disegnate da me, simili a quelle di iOS ma non uguali.

**Sorgenti** in `docs/design/T-037-primo-avvio/`: `build_avvio.py` (scrive `schermate/*.html`; usa la strada di
`../T-036-concetto/build_strada.py`), `scatta.sh` (Chrome senza finestra), `asset/slo-*.png` (le tre pose). I
fotogrammi di Gentler Streak li ho solo guardati: non sono nel repo. Nessun processo acceso.

### Esito del secondo giro, consegna A (22/12/2026, Designer)
Schermate 1, 2 e 3 in un solo video continuo, nel mondo nuovo. Mi fermo qui in attesa del via per la consegna B.
Nessuna spesa né crediti, niente codice dell'app, niente Rive caricato da nessuna parte.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t037-animato/`)
- `primo-avvio-123.mp4`: 21,4 s, 786 × 1704 (iPhone a 2x), H.264, 3,6 MB. **1284 fotogrammi, tutti diversi dal
  precedente** (contati a piena risoluzione con `controlla.py`): 60 veri al secondo, non 30 raddoppiati.
- `fermo-mondo-accanto-a-william.png`: l'immagine di William accanto a due fermi del video (schermata 1 e 3).

**Cosa succede.** 1: Slo entra camminando da sinistra parlando, si ferma, saluta sporgendosi verso la mano e sorride
a bocca aperta; si tocca il campo, sale la tastiera e il mondo sale con lei, Slo guarda in su verso il campo e segue le
lettere di «Marta», poi esclama. 2: il fumetto cambia, Slo fa due salti di gioia con gli occhi chiusi felici e passa
davanti al riquadro delle scelte; alla scelta «Al femminile» il pallino rosso entra con un rimbalzo e Slo fa un
saltello e un inchino. 3: la strada scorre (colline e nuvole più lente, parallasse), Slo passa dal passo alla corsetta a
saltelli e torna al passo, si ferma davanti alla panchina e guarda la bandierina; le note si scrivono da sinistra a
destra e le frecce si disegnano. Nuvole, fiori e bandiere non stanno mai fermi. Il testo compare subito: nessuna
animazione fa aspettare.

**Come è fatto** (sorgenti in `docs/design/T-037-primo-avvio/animato/`, vedi il suo `LEGGIMI.md`)
- **Il mondo** è modellato in Blender (`mondo.py`): luce dall'alto a sinistra come su Slo, colore morbido a poche
  tinte che scurisce verso i bordi, rossi lucidi come il guscio, contorno nero Freestyle dello stesso peso del suo.
  Reso in strati trasparenti con la loro posizione: sono già i pezzi da mettere in Rive.
- **Slo** usa i pezzi e i perni dell'ottavo giro, montati in Python con le stesse trasformazioni di Rive (`slo.py`).
  Nuovo nel volto (`volto.py`): la bocca chiusa di William staccata dalla testa (pelle ridipinta sotto), tre bocche
  aperte (parla, aperta, felice), occhi chiusi e chiusi felici disegnati con lo stesso inchiostro. **Il battito
  d'occhi non svuota più la faccia**: a metà chiusura l'occhio diventa un arco nero pieno con le ciglia.
- **Movimenti più ampi** dove le giunture non soffrono: tutta la figura si sporge (fino a 6 gradi) nel saluto, nella
  corsa e nell'inchino; i salti di gioia sono 2,4 volte più alti dell'ottavo giro; la corsetta ha saltelli veri.
  Testa, coda e braccia arrivano in ritardo (molla smorzata). **I piedi a terra vanno alla velocità del terreno**:
  la fase del passo avanza della strada fatta, quindi niente pattinare anche quando la strada scorre.
- **Interfaccia** (`ui.py`): fumetto crema col contorno nero e la punta verso Slo, campo e scelte della stessa carta,
  bottoni rossi lucidi come il guscio con la base nera. Scattata da Chrome a strati trasparenti.
- **Difetti della 3 corretti**: la freccia della tappa arriva alla panchina; il tratteggio non c'è più, la nota
  della bandierina sta sotto la strada senza toccare nulla.

**Cosa regge.** Nei fogli di fotogrammi in sequenza (entrata, saluto, salto, scelta, corsa) non ho visto pezzi, tagli
o buchi; le schegge tra braccio lontano e guancia dell'ottavo giro, ingrandite nei fotogrammi del video in cui
cadevano, non si vedono a questa scala. Gli unici salti tra fotogrammi vicini sono quelli voluti (una lettera che
compare, il cursore, occhi che si riaprono, cambio di bocca).

**Cosa non regge o manca** (nessun ripiego messo al suo posto)
- **Braccio sopra la testa.** Il braccio che saluta arriva all'orizzontale e non oltre: più su la mano finisce dietro
  la guancia; messo davanti alla faccia sembra attaccato alla guancia (provato, scartato). Il saluto sembra più ampio
  perché si sporge tutta la figura, ma il braccio è quello. Serve un disegno nuovo (testo sotto, 1).
- **Bocche e occhi chiusi** sono disegnati da me a tinte piene con l'inchiostro di Slo: si leggono bene e stanno sul
  volto, ma non hanno la pittura morbida del resto della faccia. Testo per un foglio di espressioni sotto (2).
- **Slo è sempre di tre quarti**: cammina e corre di fronte, non di profilo. In un cartone la camminata lunga si fa di
  lato (testo sotto, 3).
- **Il mondo** ha lo stesso contorno e la stessa luce, ma è fatto di forme semplici (scatole smussate, sfere fuse):
  accanto a Slo resta un po' più «modellato» e meno dipinto di lei. Lo giudica William dal fermo.
- **Non è ancora in Rive.** Il video è composto in Python dagli stessi pezzi; la scena Rive del primo avvio e il peso
  del `.riv` vengono con la consegna B. La prova su iPhone resta al Developer.
- La tastiera è disegnata piatta come quella di sistema (è di iOS, non del mondo).

**Testi per generare le immagini che mancano** (da usare con l'immagine di Slo di William come riferimento; in
inglese perché i generatori lo seguono meglio):
1. *«Same character as the reference image: cute chibi white turtle with a red shell, cream plastron, big glossy
   black eyes with lashes, pink cheeks, thick black outline, soft painted shading, light from the upper left. Same
   three-quarter view, standing, waving happily with the far arm raised high above the head, hand open, mouth open
   in a smile. Plain white background, full body, nothing cut off, same proportions and line weight.»*
2. *«Expression sheet of the same character, same three-quarter view and lighting: six heads in a row on a plain
   white background — mouth closed smiling, mouth slightly open talking, mouth wide open laughing, eyes closed
   blinking, eyes closed happy (upside-down arcs), surprised. Same eyes, cheeks, outline and painted shading as the
   reference, only the face changes.»*
3. *«Walk cycle of the same character seen exactly from the side, facing right: eight frames in a row on a plain
   white background, same height and line weight as the reference, small steps, shell visible on the back, tail
   behind, soft painted shading, light from the upper left.»*

**Sorgenti** in `docs/design/T-037-primo-avvio/animato/` (`mondo.py`, `volto.py`, `slo.py`, `regia.py`, `ui.py`,
`film.py`, `controlla.py`, `LEGGIMI.md`); nessun file pesante nel repo. Strati, volto, interfaccia e l'ambiente
Python restano in `/Volumes/SSD/Temp/NEAT/t037-animato/` per la consegna B; prove e file di lavoro cancellati.
Nessun processo acceso.

### Esito del secondo giro, consegna B (22/12/2026, Designer)
Tutte e sette le schermate girano in **una scena Rive vera**, con la macchina a stati; i video sono **ripresi da Rive**
(uno scatto della riga di comando di Rive per fotogramma), non composti in Python. Nessuna spesa né crediti, niente
codice dell'app, niente caricato su Rive.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t037-animato/`)
- `primo-avvio-giorno.mp4`: le sette schermate di fila, 41 s, 786 × 1704, H.264, 60 fps, 7,8 MB. **2461 fotogrammi
  ripresi da Rive, tutti diversi dal precedente** a piena risoluzione.
- `primo-avvio-notte-1.mp4`, `-notte-3.mp4`, `-notte-7.mp4`: le stesse schermate di notte (luna, stelle, finestre accese
  col bagliore, Slo in luce di luna: le parti in luce prendono il colore della luna, le ombre il blu del cielo, filo di
  luce calda sui bordi). Non è la scena di giorno scurita: il mondo è reso di nuovo in Blender con la luce di notte.
- `primo-avvio-5-senza-dati.mp4`: la 5 senza dati di Salute («Quanti passi al giorno proviamo a fare?», scelte
  5.000 / 7.000 / 10.000, «Va bene così»), con le reazioni di Slo al più e al meno.
- `primo-avvio.riv`: **1,65 MB** (1,15 MB sono immagini WebP: mondo in tre luci, Slo in tre luci, interfaccia).

**La scena Rive** (tavola `PrimoAvvio`, macchina a stati `PrimoAvvio`). Ingressi nel modello di dati: `schermata`
(1-7, da dove partire), `avanti` (scatto), `notte`, `senza_dati`, `esulta` e `annuisce` (scatti per le reazioni),
`interfaccia` (no nell'app, dove testi e bottoni sono nativi). Ogni schermata è un'animazione che parte dove finisce
la precedente e poi un ciclo d'attesa (respiro, palpebre); a parte girano sempre fiori, stoffa delle bandiere (rete di
vertici), stelle, finestre e tre nuvole. Verificata con `rive --verify`: 0 errori, 0 avvisi.

**Le correzioni chieste**
- **Camminata** (`camminata.py`, separata: se arriva Slo di profilo si cambia solo quella): passo più ampio,
  il piede si stacca di punta, si alza e si appoggia di tacco; il corpo scende sull'appoggio e sale a metà passo, il
  peso passa da una gamba all'altra (busto e figura si spostano e si inclinano sulla gamba che regge), braccia
  opposte alle gambe. Piedi fermi sul terreno anche quando la strada scorre.
- **Battito d'occhi:** ora è una **palpebra che scende** (tre passi più l'occhio chiuso), con la riga d'inchiostro e le
  ciglia sul bordo; l'occhio non si schiaccia più. Si chiude in 3 fotogrammi, resta chiuso 2, si riapre in 5.
- **Saluto:** il braccio arriva all'orizzontale e lì oscilla; la vita gliela danno il corpo che ondeggia col braccio e
  la figura che si sporge. Più su non viene pulito (vedi sotto).
- **Slo non copre mai testo o bottoni:** nella scena l'interfaccia sta sempre davanti a Slo, quindi non può succedere in
  nessuna schermata; il salto della 2 resta sotto il riquadro delle scelte.
- **Scheda della 2:** diventa opaca in 3 fotogrammi mentre si ingrandisce; le nuvole non si vedono più attraverso.
- **Note scritte a mano:** hanno un alone crema; la linea della collina non passa più dentro «una tappa».
- **Colline e prato:** più volume (bordo in luce, ombra verde, un lucido leggero, un rigonfiamento in più) e verdi
  più vivi; anche chiome e cespugli.
- Nella 4 Slo si avvicina e si fa più grande, nella 5 esulta al più e annuisce al meno, nella 6 cala la sera, si
  accende la finestra e Slo la guarda, nella 7 parte di corsa verso destra.

**Cosa regge.** Controllati ingranditi e in sequenza: camminata, battito, saluto, salto e scheda della 2, note della 3,
schermate 4-7 di giorno, di notte e senza dati. Non ho visto pezzi, tagli o buchi. Rive regge mondo, Slo e interfaccia
insieme senza problemi.

**Cosa non regge o manca** (nessun ripiego)
- **Braccio sopra la testa:** come nella A, con questi pezzi il braccio non sale oltre l'orizzontale senza finire
  dietro la guancia. Serve il disegno nuovo (testo 1 della consegna A, qui sopra).
- **Palpebre, bocche e occhi chiusi** sono disegnati da me con l'inchiostro di Slo: si leggono bene, ma non hanno la
  pittura morbida del resto del volto (testo 2 della consegna A).
- **Slo cammina di tre quarti.** La camminata ora è vera, ma una camminata lunga da cartone si fa di lato (testo 3 della
  consegna A); quando arriva l'immagine di profilo si sostituisce `camminata.py`.
- **Le riprese da Rive sono lente:** ogni fotogramma riparte dall'inizio, circa 20 minuti per il video di giorno. Non
  riguarda l'app, dove Rive gira dal vivo.
- **Peso:** 1,65 MB è sopra un'animazione normale, perché il mondo e Slo ci sono in tre luci. Se pesa troppo, la sera si
  può fare con un velo di colore invece che con un terzo giro di immagini.
- **Non provato su iPhone:** la prova del `.riv` nell'app resta al Developer.

**Sorgenti** in `docs/design/T-037-primo-avvio/animato/` (vedi `LEGGIMI.md`): `rive_avvio.py` (scena), `riprendi_b.py`
(riprese), `regia_b.py`, `camminata.py`, `luci_slo.py`, più `mondo.py`, `volto.py`, `ui.py` aggiornati. Nessun file
pesante nel repo.

### Esito delle correzioni alla consegna B (22/12/2026, Designer)
Le quattro correzioni sono fatte, nella stessa scena Rive e riprese da Rive. Nomi della tavola, della macchina a stati e
degli ingressi invariati. Nessuna spesa. **Il `.riv` in uso per T-038 va sostituito con quello nuovo.**

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t037-animato/`)
- `confronto-slo-william-giorno-notte.png`: l'immagine di William, Slo di giorno, Slo di notte.
- `battito-normale-e-rallentato.mp4`: lo stesso battito (giorno, secondo 20) due volte normale, poi rallentato 8 volte.
- `primo-avvio-notte-1.mp4`, `primo-avvio-notte-7.mp4`: rifatte.
- `fermo-3-freccia.png`, `fermo-5-bottone.png`.
- `primo-avvio.riv`: 1,63 MB, `rive --verify` 0 errori e 0 avvisi.

**Cosa è cambiato**
- **Battito d'occhi:** niente più posa a metà. Ho provato la palpebra ad arco, più alta al centro e senza pendenza verso
  il naso: tagliando la pupilla nera lo sguardo restava cattivo, quindi l'ho scartata. Ora si passa da aperto a chiuso
  (6 fotogrammi, un decimo di secondo; due battiti del saluto durano 9 e 11) e di nuovo ad aperto, in tutte le schermate e nell'attesa. Guardati ingranditi,
  uno per uno, il battito del secondo 20 di giorno e quello della notte 1: solo occhi aperti o chiusi.
- **Notte:** Slo tiene i suoi colori (pelle chiara, pancia crema, guance e guscio rossi). La luce è calcolata sulla
  figura intera: ombra fredda dal lato opposto alla luna, filo chiaro sul bordo verso la luna, filo caldo più debole
  verso la casa.
- **Schermata 5:** il bottone segue il numero (7.000 / 7.500). Senza dati resta «Va bene così».
- **Schermata 3:** la freccia della tappa punta alla panchina.

**Da sapere**
- `primo-avvio-giorno.mp4`, `primo-avvio-notte-3.mp4` e `primo-avvio-5-senza-dati.mp4` sono ancora quelli di prima: non
  li ho rifatti, come chiesto, e mostrano il vecchio battito.
- Nella scena il bottone della 5 conosce solo 7.000 e 7.500, i due numeri dell'animazione. Nell'app testo e bottone sono
  nativi: lì il testo deve seguire il numero vero.
- Restano aperti, come nella consegna B, il braccio sopra la testa e la vista di profilo. Prova su iPhone in T-038.

### Esito del terzo giro (22/12/2026, Designer)

**Fatto: chi usa già NEAT ha la sua apertura, nessun tocco si perde, le immagini aperte passano da 78,4 a 46,6 MB, il
puntino nero non c'è più.** Provato con la riga di comando di Rive, non su iPhone.

**1. Schermata 0 (12,6 secondi, si può saltare).** Quattro tessere giocattolo rosse, N E A T, cadono sulla strada una per
una: «Dalla versione 2.0 NEAT cambia faccia», e saltellano in fila. «La nuova faccia si chiama Slo»: le tessere tremano,
Slo sbircia da dietro la A, si guarda intorno, si nasconde, poi salta fuori sopra la scritta e atterra davanti. Le tessere
se ne vanno a saltelli, lei saluta e parla; arrivano «Conosciamoci» e, dall'inizio, «Salta». Finisce nella posa e nel
punto in cui comincia la 1. Funziona anche di notte. Le tessere sono modellate in Blender come il resto del mondo.
- Testi della 0 approvati da William («Sì, vanno bene»), usati parola per parola; stanno tutti in `TESTI_0`, in `ui.py`.

**2. Percorso corto: 0, 1, 2, 3, 7.** Ingresso nuovo `gia_utente` (sì/no), **da dare insieme a `schermata` = 0**; gli altri
nomi non cambiano. La 1 chiede solo il nome, i trattini sono cinque. La 7 dopo la 3 è un'animazione sua: parte da dove
Slo si è fermata, con la luce di giorno. Il percorso lungo l'ho confrontato con quello di prima su 16 fotogrammi, dalla
1 alla 7: stessi movimenti e testi; cambiano solo il puntino tolto e differenze di compressione che a occhio non si vedono.

**3. Correzioni.**
- **Tocchi:** la sfumatura di 0,3 secondi a fine schermata ora si può interrompere. `prova_tocchi.py` manda «avanti» in ogni
  fotogramma attorno alla fine, a metà animazione e due o più volte di fila: 51 prove, 0 persi. Sulla scena di prima, 28 di
  quelle prove ne perdono 17. **Attenzione per l'app:** se nessun tocco si perde, due tocchi veloci avanzano di due
  schermate; un doppio tocco per sbaglio va filtrato nel bottone nativo.
- **Memoria** (larghezza × altezza × 4):

| | Prima | Dopo | Senza interfaccia disegnata |
| --- | --- | --- | --- |
| Mondo | 37,8 MB | 18,4 MB (con le tessere) | 18,4 MB |
| Slo | 4,6 MB | 4,6 MB | 4,6 MB |
| Testi e bottoni | 36,0 MB | 23,6 MB (con quelli nuovi) | 0 |
| **Totale** | **78,4 MB** | **46,6 MB** | **23,0 MB** |

  Tolte le parti vuote e quelle che non entrano mai nello schermo, rimpiccioliti solo i pezzi lisci, carta del campo e
  bottone rosso tenuti una volta sola. **Per l'app conviene `primo-avvio-app.riv`:** stessa scena e stessi ingressi, senza
  testi e bottoni, che lì saranno nativi. Quanto scende la memoria vera sull'iPhone lo dice solo la misura del Developer.
- **Puntino nero:** era un segno del contorno dentro l'immagine della nuvola piccola; tolto in tutte le luci.
- In più: prima del primo passo la scena teneva accesi tutti i testi insieme; ora partono spenti.

**File** in `/Volumes/SSD/Temp/NEAT/t037-animato/`: `apertura-gia-utente.mp4` (schermata 0 e inizio della 1), `passaggio-3-7.mp4`,
`primo-avvio.riv` (1,9 MB), `primo-avvio-app.riv` (1,2 MB). `rive --verify`: 0 errori e 0 avvisi su tutti e due.

**Aperto:** la prova su iPhone (memoria, fluidità della 0). Nessuna spesa, nessun processo acceso.
