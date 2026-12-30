# Changelog

Registro interno di NEAT per iOS, in italiano, anche tecnico. Una sezione per versione, la più recente in cima; la prima
sezione è sempre la versione di `project.yml` e il suo stato dice la verità sul codice: `in lavorazione`,
`su TestFlight, build N`, `inviata ad Apple il D mese AAAA, build N`, `pubblicata il D mese AAAA, build N`,
`ritirata il D mese AAAA, build N` (mai uscita). Ogni PR che
tocca il codice aggiunge la sua riga alla sezione in cima (lo controlla la CI con `scripts/registro.py`). Regola dei
numeri, Novità per lo store e procedura in `RILASCIO.md`. Prima della 1.0 le sezioni portano solo la data della build.

## 2.3 — inviata ad Apple il 30 dicembre 2026, build 1.280.1
- Slo si addormenta nel guscio (T-085, D-094, D-098), solo nella Home: alle 22, o alle 20:30 con l'obiettivo raggiunto, si sdraia, tira dentro zampe e
  coda e dorme con le «z»; dalle 6:30 si sveglia, sbadiglia e si alza. Ogni scena una volta a notte; la notte porta la data della sua sera (`Bedtime`).
- Dopo mezzanotte dorme fino alle 6:30 e dice «Buonanotte» (`slo.night`), non più «Oggi sono 10.000 passi». I widget restano com'erano.
- Mentre dorme i passi nuovi cambiano solo il numero; al mattino cammina quando è in piedi. Per una festa o una carta si alza. Toccata, si muove nel sonno.
- Senza i dati di Salute resta sveglia; la notte di Capodanno si sdraia alle 3. Con «Riduci movimento» niente scene: dorme, ferma.
- `slo.riv` nuovo con l'ingresso `guscio` e nove immagini `guscio_*.webp`. Le memorie del sonno (`stepteller.slo.bed`, `stepteller.slo.lacking`)
  restano su questo iPhone, fuori da iCloud e dal Backup.
- «Anteprima», solo in TestFlight: «Slo si addormenta», la prima voce e quella scelta in partenza, a qualunque ora. Da togliere nella 2.4.
- Difetti minori di T-086: fuochi visibili anche sui telefoni piccoli col testo molto grande, vignette del riassunto che seguono il testo grande, un punto
  di troppo per VoiceOver, 月 più aperto sul calendario, attesa più breve dei fuochi quando iOS tarda sulle notifiche.
- Icona nuova: la Slo dell'app, con la sciarpa (T-089, D-101), in chiaro, scuro, colorata e trasparente; la stessa anche dentro l'app.
- Nei giorni di festa cambiano anche le case davanti e c'è un monumento grande e lento (T-089, T-090): la torre a Parigi, il campanile a Venezia, il
  monte con la torre alla Muraglia, dove Slo cammina sopra. `piani.json` ha una forma nuova (`Scenery`); la vecchia vale ancora.
- Il monumento si legge e cambia di luce insieme agli altri piani. Se manca o non si legge anche un solo pezzo resta tutta la strada di sempre.
- Nelle tre città treno e ruscello sono spenti; tornano a festa finita. A San Valentino, fra i cuori che scendono, due sono grandi.
- «Anteprima», solo in TestFlight: le tre città si scelgono a qualunque data, anche a festa finita e col telefono in italiano. Una scelta lasciata
  accesa da prima finisce con la festa.

## 2.2 — pubblicata il 29 dicembre 2026, build 1.277.1
- Feste dell'inverno 2027 (T-078, D-089), accese e spente da sole secondo la data del telefono e la lingua dell'app: Carnevale dal 23 gennaio al 9
  febbraio e San Valentino dal 10 al 24; in cinese e coreano, al loro posto, l'anno della Capra dal 5 al 20.
- Slo parla della festa alla prima apertura e nei giorni che contano, al massimo una volta al giorno, nelle dieci lingue (T-079); negli altri giorni le
  frasi di sempre.
- Nei giorni di festa Slo indossa la mascherina o il cappuccio della Capra (T-077, T-078): ingresso `accessorio` dei due file Rive e 36 immagini ferme, che
  stanno solo nell'app e non nei widget.
- Nei giorni di festa montagne e città lontane possono essere altre (T-078): Venezia, Muraglia, Parigi, una cartella ciascuna in `App/Strada`. Se
  una manca o non si legge, resta il paesaggio di sempre.
- A Carnevale scendono stelle filanti, a San Valentino cuori (T-077), al posto della neve.
- Impostazioni, solo in TestFlight: «Anteprima» (T-082, D-093), la prima sezione. Un interruttore che resta acceso anche chiudendo l'app e l'elenco delle
  novità in arrivo col loro periodo, preso dalla tabella delle feste; in italiano, in inglese per tutte le altre lingue.
- Capodanno (T-086): fuochi d'artificio nel cielo della Home dalle 21 del 31 dicembre alle 3 del 1° gennaio, uno spettacolo di 12,65 secondi a ogni
  apertura e poi uno ogni 2-4 secondi; in quelle ore la Home è di notte con qualunque tema e Slo resta sveglia. Con «Riduci movimento» sono fermi.
- «Il tuo 2026» (T-086): dalle 21 del 31 dicembre a tutto il 6 gennaio, cinque vignette con passi, distanza, mese e giorno migliori e giorni con
  l'obiettivo di oggi. Lo propone Slo e resta una targhetta nella Home. Solo dati di Salute, contati al momento; sotto i 30 giorni non compare.
- «Capodanno» in «Anteprima» dal 1° dicembre al 6 gennaio (T-086); testi nelle dieci lingue, font dei titoli asiatici rigenerati.
- Slo dice una sola frase di festa al giorno anche con «Anteprima» accesa (T-084).

## 2.1 — pubblicata il 28 dicembre 2026, build 1.273.1
- Home (T-068, D-083): al posto della strada in basso i passi di oggi ora per ora, una capsula per ora, letti da Salute e tenuti solo in
  memoria; «su 10.000» si riempie di giallo e i minuti stanno su un cartellino lì accanto; prato nuovo.
- Primo avvio (T-070, D-084): una schermata in più, dopo l'obiettivo, spiega serie e Jolly con la fiamma e la carta della Home; anche in
  «Rivedi la presentazione di Slo», non per chi aggiorna.
- Primo avvio (T-072, D-085): nella schermata «Tu cammini, io vado avanti.» il nastro dell'obiettivo e le capsule di una mattina d'esempio,
  che crescono mentre Slo cammina, al posto della vecchia strada.
- Primo avvio (T-071): la schermata su serie e Jolly è tradotta nelle altre nove lingue.
- Home (T-076): con l'orologio a 12 ore gli angoli dello schermo non tagliano più la prima e l'ultima ora sotto le capsule.

## 2.0 — pubblicata il 26 dicembre 2026, build 1.267.1
- L'app intera nello stile di Slo (T-039, D-060): primo avvio e apertura per chi usa già NEAT, Home come strada
  (casa, tappe, bandierina), Storico, Impostazioni, feste, avvio, widget e notifiche; motore Rive 6.32.1 per le
  animazioni di Slo. Nome e modo di rivolgersi salvati solo sul telefono. Via la voce NASTY (anche dalle notifiche già
  programmate), il tema e l'icona di Natale; il Jolly in regalo del 25 dicembre resta. Obiettivo, serie, Jolly,
  storico, iCloud e Backup invariati. Testi nuovi solo in italiano, per ora.
- Apertura (T-039): la schermata di lancio ha già il mondo, chiaro o scuro; la Home compare subito con Slo ferma e l'ultimo
  numero noto, poi Slo si anima (Rive parte dopo il primo fotogramma). Via le lettere NEAT dall'apertura normale. Mai
  «0 passi» o «0 giorni» finché non c'è un numero vero.
- Collaudo indipendente (T-039): il Jolly usato dice il giorno vero, non sempre «Ieri»; «Fine» sulla tastiera è un bottone
  di carta e il campo dell'obiettivo sale sopra la tastiera; con il testo molto grande le carte non coprono più Slo; senza
  dati, la strada per il permesso è quella di Impostazioni; schermata 4 e permesso nominano passi, distanza e
  allenamenti; Storico a obiettivo raggiunto; nomi dei giorni per VoiceOver; «No, grazie» leggibile di notte.
- Slo in primo piano, prima parte (T-040, D-061): nel primo avvio il fumetto sta appena sopra la testa di Slo, con la coda
  verso la bocca, e la segue quando cammina o salta; nome, scelte, obiettivo e ora stanno sotto la strada e la scena sale
  quanto serve, anche con la tastiera aperta; la scritta a mano della 4 non copre più la scheda. Prima che la scena sia
  disegnata resta il mondo della schermata di lancio. In Home la frase della tappa si dice una volta sola. Workflow TestFlight: scelta del Mac e tre tentativi.
- Dal collaudo (T-040): in Home, e nel primo avvio, Slo ferma o il mondo della schermata di lancio restano finché Rive non ha
  disegnato davvero un fotogramma (alla prima apertura Slo poteva sparire per quasi un secondo); «Un giretto prima di
  cena?» solo fino alle 20; due tocchi vicini su «Salta» valgono uno.
- L'entrata di Slo (T-040, D2): al primo avvio della 2.0 spunta dal basso in primo piano e indietreggia fino alla strada, una volta
  sola, per chi installa, per chi aggiorna e per chi aveva già finito l'introduzione su una build precedente della 2.0 (percorso di chi
  aggiorna, dati invariati); un tocco la chiude; con «Riduci movimento» non c'è. Le sue immagini si liberano alla fine. Il fumetto
  segue la testa; bottone alla stessa altezza in tutte le schermate, tranne quella con «No, grazie». Dopo mezzanotte Slo non dice più
  «Domani strada nuova».
- Attesa prima dell'entrata (T-040): si vede già il mondo della scena, vuoto, invece di quello della schermata di lancio, e lo scambio
  con Rive non si nota; le due scene si preparano insieme, circa un quarto di secondo in meno.
- Dal secondo collaudo (T-040): le battute della 1.3 ancora programmate si tolgono anche se iOS, appena acceso, risponde in ritardo (per
  identificativo, senza chiedere la lista; controllo ripetuto per una settimana; ciò che scrive Slo ha un segno e non si tocca); chi
  lascia l'app prima che Slo spunti ritrova l'entrata intera; se il motore delle animazioni non risponde, dopo 10 secondi
  l'introduzione va avanti con Slo ferma; dopo mezzanotte Slo è sveglia, dorme solo dalle 22 (20:30 a obiettivo raggiunto) a mezzanotte.
- La Home nuova (T-042, D-062, D-063, D-064): Slo cammina in un mondo illustrato (casa, ferrovia, ponte, tempio, bandierina), di
  giorno, di sera e di notte, con acqua, treno, petali, lanterne e lucciole; giorni, Jolly, passi e minuti in stile fumetto, e in
  basso la strada della giornata a onde larghe che si riempie mentre cammina. Le tappe sono sempre tre, a un quarto, metà e tre
  quarti; niente nomi di posti: Slo dice quanta strada è fatta. Via il bottone «Guarda avanti» (resta per VoiceOver). In secondo
  piano le immagini si liberano; con «Riduci movimento» tutto fermo. Calcolo, serie, Jolly e storico non cambiano. Slo fa tutta la strada dall'ultimo posto visto,
  in 5 secondi al massimo, e parla solo quando è arrivata; schermata di lancio blu, senza disegni, che si dissolve nella Home.
  I giorni di fila salgono quando Slo arriva alla bandierina; quando dorme dice solo le frasi della notte. La festa
  non va più persa se si chiude NEAT mentre Slo cammina. «Torna da Slo» la segue anche mentre corre; la
  bandiera sventola quando arriva; le frasi sulle tappe dicono sempre la stessa cosa della riga rossa.
- Il pulsante a targa (T-041 M4, D-065): una targa rossa storta, a fumetto, al posto della pillola lucida nelle feste, nella scheda
  di Salute e nel primo avvio; premuto, spento, testo grande e «Aumenta contrasto» hanno il loro disegno.
- La festa e le carte dei Jolly (T-041 M4, D-065): il grido «BANDIERINA!» vola in alto e diventa il titolo, Slo salta fino all'asta, il
  mondo si avvicina coi raggi; il Jolly arriva come una carta e chiudendo vola nel biglietto. Un'esultanza sola. Ordine: usati,
  regalo, bandierina, Jolly guadagnato oggi, che non si perde più se si chiude NEAT prima di vederlo.
- Il resto dell'app nel mondo illustrato (T-041 M4, D-065). Primo avvio: Slo sta nello stesso mondo della Home, una vignetta alla volta;
  chi esce prima che l'entrata finisca la rivede da capo, chi copre lo schermo la riprende. Storico: testata col monte, strada dei
  giorni a passi interi (il più vecchio si vede sempre intero), carte e barre a fumetto. Impostazioni: stessa carta, stessi segni.
- Widget nuovi (T-041 M4): il tratto di strada dell'ultima tappa, di giorno, di sera e di notte come l'app, con Slo e i passi grandi; versione
  semplice per icone colorate o trasparenti, StandBy e «Aumenta contrasto»; schermata di blocco con bandierina e tappe. A mezzanotte
  e al cambio di luce si aggiornano da soli. Trenta sfondi piccoli, 2,3 MB in tutto; via 2,4 MB di disegni della prima versione.
- Dal collaudo e dalle prove a schermo (T-041 M4): la carta «Un Jolly per te!» dice i giorni di fila del giorno in cui il Jolly è arrivato, non
  quelli di oggi; per chi aggiorna, «Salta» su «Conosciamoci» porta dritto alla Home; l'ultima schermata del primo avvio non dice più «La prima
  tappa è a…» a chi ha già camminato; su iPhone SE e con il testo grande Slo si fa più piccola e il fumetto si legge intero (la misura era
  sbagliata); lo Storico si apre su oggi; tastiera chiara di giorno; il prato ha i puntini fino in fondo. Widget: dopo mezzanotte resta a 0 anche
  a telefono bloccato; a dati nascosti anche il paesaggio non dice più a che punto si è.
- Icona nuova (T-043, scelta da William il 23/12): il volto deciso di Slo col guscio rosso e le linee di velocità su blu notte, a vettori, con le
  versioni scura, colorata e trasparente di iOS (Icon Composer).
- «Obiettivo» al posto di «bandierina», e niente più «tappe» (T-045, D-067): in Home, feste, Storico, widget, notifiche, primo avvio e VoiceOver; le
  notifiche già in attesa cambiano parole quando si apre NEAT. La strada piccola va dal letto al traguardo: via treno, ponte, tempio e stelle, restano le orme,
  Slo e tre tacche sui quarti, anche nella schermata di blocco. L'ultima schermata del primo avvio ha due frasi: quanto è l'obiettivo di oggi, o che è già raggiunto.
- Dal collaudo di M4 (T-045): la carta e la notifica del Jolly usato dicono la serie del giorno salvato, senza l'obiettivo di oggi, e non compaiono se la serie
  si è persa comunque; alla fine del primo avvio
  la Home non mostra più «0 passi» né un fumetto che sparisce, numero e parole arrivano con Slo; nella festa VoiceOver legge il pulsante per ultimo; il foglio del
  permesso di Salute segue la luce, chiaro di giorno.
- Inverno nella 2.0 (T-047, D-070 e D-071): nel mondo di Slo nevica, pochi fiocchi lenti, piccoli e morbidi, di tre grandezze, tutti dietro Slo (T-048), mai
  sopra scritte e pulsanti; niente petali né lucciole; con «Riduci movimento» nessun fiocco. Una stagione è un pacchetto di file che si sostituisce:
  `mondo.json` dice anche che cosa scende (neve, foglie, niente). Tolte le date e la regola dei temi stagionali di prima; il Jolly in regalo non cambia.
- Il tuo solito (T-049, D-072, D-073): Slo sa com'è di solito la giornata di chi cammina, ora per ora (ultimi 56 giorni di Salute,
  feriali e fine settimana separati), e dice se è avanti, in linea o indietro; via la regola uguale per tutti dalle 7 alle 21. Dalle
  20 alle 22, se manca l'obiettivo, spinge comunque. Frasi di Slo e avviso della sera nuovi (T-048-testi). Nessun permesso in più,
  niente da vedere; i dati del solito restano sul telefono, fuori da iCloud e dai backup.
- Tutti i testi nei cataloghi, pronti per nove lingue (T-048): Slo, Home, Storico, Impostazioni, primo avvio, feste, widget, notifiche e VoiceOver, una
  frase una voce, con plurali, forme col genere e parti in rosso. Italiano invariato; nelle altre lingue i testi nuovi restano in italiano finché non sono
  tradotti. Tolte le chiavi non più usate; una prova ferma ogni testo rimasto fuori o senza una lingua.
- La 2.0 in nove lingue (T-048): 263 testi nuovi tradotti e riletti, compreso il permesso di Salute. Glossario aggiornato con Slo.
- Le nove lingue viste nell'app (T-048): l'esempio dell'avviso nel primo avvio è l'avviso vero; la scelta femminile, maschile o senza genere c'è solo
  dove cambia le parole (D-074); titoli giapponesi, coreani e cinesi con tutti i segni nel loro carattere, e una prova che nessuno manchi; percorso di
  Impostazioni come lo scrive iOS. Corretti: i numeri della schermata dell'obiettivo, scritti all'italiana in ogni lingua; «Iniziata il», tagliata in tedesco,
  spagnolo e portoghese; «passi» troppo sottile nel widget in giapponese, coreano e cinese; «Schritte» per intero nello Storico in tedesco.
- Difetti minori del collaudo (T-051): vista la festa, la notifica «Obiettivo raggiunto!» di quel giorno si toglie; «passi meno del solito» non chiede mai
  più passi di quanti ne mancano all'obiettivo; numero e parola restano insieme a fine riga in ogni lingua, e in giapponese si va a capo tra le parole. Col
  testo ingrandito: nel primo avvio la domanda è sempre intera e il resto scorre a righe intere, con una freccia che dice che c'è altro; in Storico,
  Impostazioni e Home niente puntini né parole spezzate. Storico: senza i dati di Salute Slo dice che non vede i passi, e finché i dati non sono arrivati
  c'è un trattino al posto dello 0.
- La città d'inverno e la sciarpa (T-052, D-070 e D-071): la strada della giornata passa per una città con la neve, dalla casa gialla al
  ponte, alla piazza con l'orologio e al parco del traguardo, di giorno, di sera e di notte; il treno passa dietro i palazzi e l'acqua sotto il ponte. Slo ha la
  sciarpa, che si muove con lei, anche nel primo piano dell'avvio. La città è anche in primo avvio, Storico, Impostazioni, feste e widget: del
  paesaggio giapponese non resta niente. Solo file nuovi, 996 KB in meno. `scripts/strada.py` si ferma, senza toccare
  la cartella, se un pezzo non è alto un numero intero di punti.
- Primo avvio, due minori dal collaudo (T-054): con l'obiettivo di oggi già raggiunto la festa parte da sola appena Slo arriva alla
  bandiera, una volta sola e mai sopra la presentazione; su SE la spiegazione dell'avviso serale si legge intera anche arrivando
  dall'obiettivo, e cambiando la grandezza del testo a schermata aperta niente resta tagliato o fuori schermo.
- Ritocchi, prima parte (T-057, D-076): la fascetta con i minuti in basso manca
  quando Slo dice già i minuti all'obiettivo. Il solito è leggibile dal widget, sul telefono e fuori dai backup. Corretto un difetto presente dalla 1.2: toccando una notifica con l'app chiusa, l'app poteva chiudersi mentre partiva.
- Ritocchi, seconda parte (T-057, D-076, Home B e widget 2 di T-056): in alto nella Home una fiamma coi giorni di fila e una carta coi Jolly,
  senza parole, grigie a zero; via targa, bandiera e fascetta. In basso «N minuti di camminata all'obiettivo». Widget piccolo e medio su
  fondo blu, blu notte col telefono scuro: passi, una riga («700 meno del solito», «Obiettivo raggiunto!») e Slo da vicino; via i paesaggi
  dei widget, 1,9 MB. Quattro testi nuovi in dieci lingue.
- Ritocchi, terza parte (T-057): il confronto col solito resta sul widget anche a telefono bloccato, per 2 ore al massimo e mai oltre
  mezzanotte: accanto all'ultimo conteggio si salva solo il risultato, il solito ora per ora resta protetto. Francese più corto nel widget.
- Il faccione di Slo a ogni avvio da zero (T-059): dal blu si passa alla sua faccia, ride, indietreggia e in meno di 2 secondi è al suo posto
  nella Home; un tocco lo chiude. Non compare da widget o notifica, al ritorno nell'app, con Riduci movimento, con VoiceOver o se non è pronto
  in tempo: 0,35 s al massimo, 1 s al primo avvio dopo un'installazione o un aggiornamento. In TestFlight come nello store: apertura intera
  solo la prima volta (D-078). «Siamo a metà!» e le altre due tappe solo entro il 5% dell'obiettivo oltre la tappa.
- Widget piccolo (T-063): il numero dei passi sta a 14 punti dal bordo in alto, prima 3, senza rimpicciolirsi; la riga scende con lui e Slo è un
  decimo più piccola per farle posto. Medio, schermata di blocco e StandBy invariati. Descrizione nuova nella galleria, in dieci lingue: i passi
  di oggi e il confronto col solito. In giapponese, coreano e cinese accanto al numero c'è «passi», non «numero di passi».
- Difetto noto (T-064, D-082): dopo l'aggiornamento dalla 1.x iOS può mostrare l'icona vecchia nelle notifiche fino al riavvio del telefono. La
  correzione provata nella build 1.268.1 è stata tolta: lasciava la vecchia icona di Natale sulla Home (T-066).
- Testi dello store e della privacy per la 2.0 (T-048): Novità, frase in cima e descrizione in dieci lingue, con Slo al posto della voce della 1.3; pagina
  della privacy, in italiano e inglese, con il tuo solito, il nome e le correzioni approvate (backup, iCloud, notifiche, accesso a Salute);
  pagina di supporto con Slo, notifiche, Jolly di Natale e cambio di iPhone della 2.0.
- Uscita (T-065, D-081): note per il revisore riscritte per la 2.0; età di nuovo 4+, il 13+ era solo della 1.3; sessanta immagini nuove
  nella scheda; la 1.3 nel registro è «ritirata» (mai uscita, D-049) e non ferma più l'invio della versione dopo.

## 1.3 — ritirata l'11 dicembre 2026, build 1.212.1
- NASTY, nucleo (T-024, D-044, D-046): un catalogo delle battute per lingua (`NastyCatalog`, `NastyLibrary`),
  generato da `docs/design/T-021-nasty/catalogo/` (catalogo approvato per lingua e `vincoli.json` con ore ed evento per
  id) con `scripts/battute.py`, che scrive anche `neat/nasty/<lingua>/battute.json` per il sito; controllo di ogni
  catalogo (formato, versione, edizione, segnaposti, lunghezze, livelli, situazioni, ore, eventi; le altre lingue
  contro l'italiano: stessi id e segnaposti), un file rifiutato non sostituisce quello buono e una lingua senza
  catalogo non offre Piccante e NASTY. Situazione dai dati dell'app (`NastyMoment`), scelta della battuta senza
  ripetere le ultime 20, mai «zero passi», ore e eventi rispettati (`NastyPicker`), piano delle notifiche roast tra le
  10 e le 20 con seme (`RoastPlan`), livello della voce e frequenza salvati anche in iCloud e nel Backup (campi nuovi
  `voiceLevel`, `roastFrequency`). Solo logica, con test: nessuna interfaccia e nessuna rete.
- NASTY, l'app (T-027, D-047): di serie la voce è Senza pietà per tutti, anche per chi aggiorna; cuore (Piccante,
  Senza pietà, giorno e notte, livelli vettoriali) e fumetto in Home con le animazioni di T-023 (battito, quando parla,
  reazioni al tocco con rabbia crescente, «Riduci movimento», aptica, VoiceOver); battute nel fumetto, sotto
  l'obiettivo, nei pop-up dei Jolly e nel titolo della festa; prima battuta dopo l'aggiornamento, una volta;
  introduzione con la pagina della voce; Impostazioni › Voce con «Notifiche di NEAT» (2·4–5·7 e 1·1–2·3 al giorno);
  notifiche roast programmate con `RoastPlan` e ritirate a obiettivo raggiunto (anche dal widget), promemoria serale e
  avvisi con la voce del livello; catalogo scaricato una volta al giorno da `neat/nasty/<lingua>/battute.json`
  (GET di un file pubblico, senza cookie né dati) e usato solo se passa il controllo; privacy italiana
  (T-026 §2) e inglese (T-028) pronta a parte (PR #57, online con la pubblicazione della 1.3). Testi nuovi nel foglio, tradotti in T-028. Catalogo a bordo nelle 10 lingue:
  `scripts/battute.py` legge anche `catalogo/lingue/<lingua>.json` (T-025) e scrive un file per lingua sul sito; il
  conteggio delle parole non conta più la punteggiatura isolata (il francese « ? »); font asiatici ridotti anche ai
  caratteri delle battute (`scripts/font_asia.py`).
- Correzioni dal collaudo (T-031, T-029): la voce legge `AppClock` (con `-stepteller.debugNow` le ore della voce si
  provano sul Simulatore; le animazioni restano sull'ora vera); le battute non ripetono quello che il posto dice già
  (titolo e targhetta dei pop-up, minuti e passi mancanti del promemoria, titolo degli avvisi: `excluding` e
  `notSaying` di `NastyPicker`; le battute che ripetono un titolo si trovano sull'italiano e si escludono per id in
  tutte le lingue); le battute di un evento vengono prima delle generiche, il più raro per primo (record, doppio,
  ultimo Jolly), anche se l'evento arriva dopo nella stessa situazione; la battuta del tocco resta 6 s e non diventa quella della Home; senza passi letti da Salute
  promemoria con il testo di sempre e le roast non si ripianificano.
- Promemoria serale sbagliato a obiettivo raggiunto (T-033, William 5/12, build 1.204.1: «mancano 10.000» con
  12.957 passi). Una lettura di Salute fallita o vuota con i dati protetti ancora «disponibili» (pochi secondi dopo il
  blocco, risveglio in sottofondo) metteva lo stato in «nessun dato»: la copia salvata di oggi veniva ignorata
  (`origin == .health`) e il promemoria di oggi si riscriveva con 0 passi. Ora i numeri del promemoria e le roast
  vengono solo da un conteggio di oggi conosciuto (`ReminderPlanner.knownSteps`: lettura di oggi con passi o copia
  salvata oggi, la più alta); senza, il promemoria di oggi resta com'è (`ReminderPlanner.plan`, `keep`) e i giorni
  dopo si programmano come sempre. Il difetto c'era anche nella 1.2.

## 1.2.1 — pubblicata il 6 dicembre 2026, build 1.216.1
- Correzione urgente dal ramo `uscita/1.2.1` (D-048, T-034), fuori da `main`: sul codice della 1.2 la sola regola di
  T-033. Il promemoria serale usa un conteggio di oggi conosciuto e non riscrive più «mancano 10.000» dopo una lettura
  di Salute fallita a obiettivo raggiunto.

## 1.2 — pubblicata il 19 novembre 2026, build 1.162.1
- Notifiche e pop-up di obiettivo e Jolly (T-006, D-038). Una notifica quando chiudi l'obiettivo (una al giorno, mai
  tra le 22 e le 8, toglie il promemoria serale di quel giorno), una quando guadagni un Jolly e una quando un Jolly
  salva la serie (di notte aspetta le 8; tolta se i passi del giorno arrivano tardi e il Jolly non serviva più). Alla prima apertura dopo un evento Jolly un pop-up, mai ripetuto (più
  eventi insieme: uno per tipo, con il numero). Gli eventi si ricavano dalla streak (`StreakEvents` nel nucleo, con
  test); si salva solo quali sono già stati annunciati (`EventLedger` nel Gruppo App, condiviso da app e widget),
  per giorno di calendario, così un cambio di fuso non li ripete e dopo una reinstallazione il passato non torna.
  Chi se ne accorge prima li manda: il widget per l'obiettivo e il Jolly che porta (`WidgetEvents`), l'app per tutto
  (aperta, consegna in sottofondo di Salute, risveglio prima del promemoria), solo dopo una lettura vera di Salute.
  Interruttore «Avvisi di obiettivo e Jolly» in Impostazioni, acceso di serie, salvato anche in iCloud e nel Backup
  (campo nuovo `eventNotificationsOn`). Pop-up e testi provvisori: forma e parole finali da T-005; nel foglio le
  righe nuove (`n.goal.*`, `n.earned.*`, `n.used.*`, `pop.*`, `events.toggle`, `set.events.note`) hanno l'italiano
  in tutte le lingue, da tradurre dopo l'ok di William.
- Tema di Natale (T-010, D-037, specifica `docs/design/T-004-natale.md`): dal 1° dicembre al 6 gennaio, ora locale,
  neve che cade in Home (ferma con «Riduci movimento»), 14 luci lampeggianti lungo la strada sotto la gamba, cappello
  sul pomello della velocità, sulla vignetta «FATTO!», sulla fiamma dello Storico (con neve ferma) e sulla stella
  della festa (scintille anche verdi e oro), cappello che cade con la scarpa nello splash, neve ferma nei widget
  piccolo e medio, icona di Natale (`AppIconNatale.icon`, cambiata con `setAlternateIconName` dopo lo splash, con
  l'avviso di iOS; torna normale a fine periodo o a interruttore spento). Un solo meccanismo per le stagioni:
  `Season` nel nucleo (date, con test), `SeasonPalette` (token `snow`, `gold`, `pine` giorno/notte) e `SeasonLook`
  nell'app. Interruttore «Temi stagionali» nella sezione Tema, acceso di serie, in iCloud e nel Backup (campo nuovo
  `seasonalThemes`); testi `set.season.*` in bozza. Debug: `-stepteller.season christmas|none`.
- Pop-up e notifiche di obiettivo e Jolly nella forma finale (T-011, specifica `docs/design/T-005-popup-jolly.md`):
  vignetta inclinata con la fiamma del Jolly e «+N» / «−N», raggi e scintille per il Jolly guadagnato, fiamma che
  trema per quello usato, aptica, cappello a Natale; resta finché si tocca «OK» o lo schermo. Ordine: Jolly usato,
  Jolly guadagnato, poi la festa dell'obiettivo, 0,3 s tra l'uno e l'altro. Notifiche con i testi della specifica
  (streak nel corpo dell'obiettivo, «Jolly finiti» quando non ne restano); tra le 22 e le 8 ogni notifica, anche
  quella dell'obiettivo, aspetta le 8 (Director). Toccando una notifica si apre la Home (`NotificationRouter`).
  Sezione «Notifiche» in Impostazioni (già «Promemoria serale»: cambiato l'italiano, le altre lingue da ritradurre).
  I testi della specifica al posto delle bozze di T-006 (23 righe: il corpo dell'obiettivo è diviso in
  `notif.goal.body` + `notif.goal.streak` per il plurale), italiano in tutte le lingue in attesa dell'ok di William
  e della traduzione; il widget prende streak e Jolly dopo l'obiettivo dall'app (`StreakEvents.Reach`), senza
  quei numeri la notifica dell'obiettivo non dice la streak.
- Correzioni dal collaudo T-012 (T-013). Dopo «OK» sull'ultimo pop-up Jolly parte la festa dell'obiettivo, se
  dovuta (la lettura che ha messo in coda i pop-up vale anche per la festa: niente nuovi controlli di tempo). Il titolo
  dei pop-up non esce più dalla vignetta (16 pt di margine sopra; italiano e giapponese verificati). L'avviso di iOS
  per il cambio d'icona aspetta che non ci siano festa né pop-up in corso o in arrivo: parte 0,6 s dopo che lo
  schermo è libero, dopo lo splash, al ritorno in primo piano e a fine introduzione. Debug: `-stepteller.debugPopupClose
  N` chiude i pop-up da soli, `-stepteller.debugIcon 1` lascia cambiare l'icona anche con i passi finti.
- Natale rifatto (T-016, D-040, specifica `docs/design/T-015-natale.md`), al posto delle decorazioni di T-010: via
  cappelli, neve che cade, luci sulla strada, neve ferma in Storico e widget e cappello nello splash (via
  `SeasonDecor.swift`, `SeasonPalette`, `SplashHat`); Storico, splash, festa e widget a Natale sono come il resto
  dell'anno. In Home illustrazioni innevate giorno/notte e la gamba con lo stivale di Babbo Natale nella stessa
  parallasse; la slitta con le renne corre sulla strada al posto del pomello (guarda dove va la strada, inclinata al
  massimo 25°, specchiata sull'ultima curva; torna il pomello con `slider: .knob` in `SeasonLook`). Icona di Natale
  nuova con lo stivale. **Jolly regalo**: +1 Jolly alla prima apertura dal 25/12 al 6/1, una volta per stagione,
  ogni anno, anche a interruttore spento, con il pop-up «JOLLY IN REGALO!» primo nella coda; nel nucleo
  `JollyGift` (date, con test) e `StreakEngine.compute(gifts:)` (il Jolly entra all'inizio del giorno in cui è
  ricevuto e vale come gli altri); salvato il fatto «regalo della stagione ricevuto il giorno D» in UserDefaults,
  App Group, iCloud (unito, vince il giorno più vecchio) e Backup (campo nuovo `jollyGifts`); dopo una reinstallazione
  aspetta iCloud (al massimo 15 s). Testi `jolly.gift.*` nuovi e `set.season.note` cambiato, italiano in tutte le
  lingue in attesa dell'ok di William e del Traduttore. Debug: `-stepteller.debugNow 2026-12-25T00:00`.
- Velocità massima 10 km/h (6 mph) in tutta l'app (D-042, T-016): il cursore va da 3 a 10 km/h o da 2 a 6 mph sulla
  stessa strada, `SpeedTrack.maxSpeed` 10, `DistanceUnit` e `Plan` di conseguenza (test aggiornati); una velocità
  salvata più alta (telefono, iCloud, Backup) scende a 10 km/h o 6 mph e si salva così. La taratura (`CadenceModel`,
  `AutoCalibration`, 3–12 km/h) non cambia: gli allenamenti più veloci danno ancora forma alla curva della corsa. A
  Natale la slitta è più grande del 35% e il blocco «minuti mancanti» sale di 46 pt, così la slitta non lo copre;
  «MINUTI MANCANTI» ha un alone `paper`, solo a Natale, per leggersi sulla pelliccia dello stivale.
- Correzioni dal collaudo del Natale (T-018, collaudo T-017): l'icona di Natale non è più ingrandita (i livelli PNG
  da 2048 px erano letti come 2048 pt su una tela da 1024: ora livelli SVG del Designer, come l'icona normale, #46); sui telefoni bassi (SE) le bande ai lati della Home di Natale
  sono riempite con la stessa scena allargata e sfumata dietro quella vera (strada e cursore invariati); nella coda dei
  pop-up ogni pop-up mostra i Jolly a quel punto della coda (`StreakEvents.stepCounts`, con test: regalo 3 → guadagnato
  4); a 10 km/h il pomello non copre più i km (blocco dei minuti 22 pt più in alto anche fuori stagione); «SALUTE →
  CONDIVISIONE…» con l'alone `paper`, leggibile sulla luna di notte; la slitta a 3 km/h resta tutta dentro lo schermo;
  illustrazione del regalo senza bordo quadrato (asset del Designer, #45).
- La Home di Natale arriva fino ai bordi dello schermo (T-019, prova di William della 1.147.2): niente più striscia
  bianca tra la barra di stato e il cielo. Dietro la tela la stessa scena, ferma e sfumata, allargata a tutto lo schermo e
  ripetuta a specchio sopra e sotto l'illustrazione (dietro la barra di stato, in basso e ai lati dell'SE); il bordo
  alto dell'illustrazione sfuma nei primi 20 pt. Strada e cursore invariati; fuori stagione nessun cambiamento.
- Icona di Natale nuova (T-019, scelta da William il 18/11): stessa composizione dell'icona normale (suola vista da
  sotto, fianco a destra, scie in basso a sinistra), con suola da scarpone e tacco staccato, stivale nero senza lacci,
  risvolto di pelliccia e pantalone rosso; la gamba entra nello stivale sopra il tallone. Solo i due livelli SVG di
  `App/AppIconNatale.icon` (e la copia in `docs/design/T-015-natale/`), `icon.json` invariato.
- Testi nuovi della 1.2 tradotti nelle 9 lingue (T-014, italiano approvato da William il 19/11): sezione «Notifiche»,
  interruttore e nota degli avvisi di obiettivo e Jolly, temi stagionali, pop-up del Jolly guadagnato, usato e in
  regalo, notifiche di obiettivo e Jolly. Testi dei pop-up tenuti vicini alla lunghezza dell'italiano perché stiano
  nel riquadro. Glossario delle lingue in `localizzazione/GLOSSARIO.md`. Cataloghi rigenerati con `scripts/cataloghi.py`.
- Nessuna parola fuori dai riquadri, in tutte le lingue (T-020): nei pop-up del Jolly titolo e targhetta su una riga
  si riducono fino a stare nel pannello inclinato (in giapponese il titolo del regalo usciva a destra), le frasi vanno
  a capo fino a 3 righe; nella festa dell'obiettivo titolo, targhetta e serie si riducono se servisse. Nelle
  Impostazioni, con il testo più grande di Accessibilità, l'ora del promemoria va sotto la sua etichetta (non più
  «Heur/e» spezzato) e Tema e Unità diventano un menu invece dei segmenti tagliati. Testi invariati.

## 1.1 — pubblicata il 18 novembre 2026, build 1.97.1
- Copia in iCloud: inizio della streak, storico degli obiettivi, obiettivo, velocità, unità, promemoria (acceso e
  orario), taratura e tema giorno/notte si salvano anche nell'iCloud dell'utente (archivio chiave-valore di Apple,
  `CloudBackup`). Disinstallando e reinstallando, o su un iPhone nuovo con lo stesso account, tornano da soli e la
  streak riparte dal giorno giusto (vale il più vecchio tra telefono e iCloud). L'introduzione si rivede comunque,
  perché i permessi di Salute e notifiche vanno richiesti di nuovo. Mai dati di Salute in iCloud, nessun server
  nostro. Capacità iCloud (solo chiave-valore) nell'App ID; pagina privacy da aggiornare alla pubblicazione.
- Impostazioni → «Backup»: «Esporta backup» crea il file `NEAT-backup-AAAA-MM-GG.json` (inizio streak, storico
  obiettivi, impostazioni, taratura; mai dati di Salute) da salvare in File, AirDrop, Mail…; «Importa backup» lo
  rilegge dopo una conferma con la data del backup. I valori del file sostituiscono quelli attuali, l'inizio della
  streak tiene il più vecchio. File non validi o di una versione più nuova vengono rifiutati con un avviso. Formato
  e regole in `BackupFile` (core, con test). Testi nuovi in 10 lingue nel foglio, confermati da ChatGPT (27 ottobre;
  in spagnolo «copia de seguridad» per esteso).
- Promemoria serale aggiornato all'ultimo momento. Il testo della notifica lo scrive l'app in anticipo e iOS la
  sveglia in sottofondo al massimo una volta all'ora, mai a telefono bloccato: sabato 24 alle 20:30 diceva «mancano
  497» con 13.096 passi già fatti. Due rimedi che si sommano: (1) il widget, che iOS aggiorna molto più spesso e legge
  Salute da solo, 10 minuti prima del promemoria controlla la notifica di stasera e, con un conteggio fresco, la
  cancella se l'obiettivo è chiuso o ne riscrive i numeri (`WidgetReminder`; verificato che un'estensione può
  modificare le notifiche in attesa dell'app); (2) l'app chiede a iOS un risveglio in sottofondo 25 minuti prima
  del promemoria per rifare il conto (`ReminderRefreshTask`, BGAppRefreshTask, modalità «fetch»). Nessuna garanzia
  da iOS, ma il caso si riduce a chi non dà all'app né al widget alcuna occasione per ore. I testi delle notifiche
  passano nella tabella «Widget», condivisa da app ed estensione (`ReminderText`); nel Gruppo App ora ci sono anche
  orario e stato del promemoria e l'avviso streak/Jolly di stasera. Diagnostica in Console: sottosistema
  `it.castellanza.stepteller`, categoria `reminder`.
- Promemoria serale: non arriva più «mancano 10.000» quando i passi sono già chiusi. Col telefono bloccato Salute non
  si può leggere e la lettura fallita in background veniva presa per 0 passi, rimettendo il promemoria già tolto. Ora
  una lettura fallita a telefono bloccato non cambia nulla, e il promemoria non usa mai meno passi dell'ultimo
  conteggio letto oggi.
- Introduzione, pagina Salute: «Non scrive niente e nessun dato esce dal telefono» diventa «I tuoi dati non lasciano
  mai il tuo account Apple», vero anche con la copia in iCloud. In ogni lingua il nome ufficiale dell'account
  Apple (Apple Account, cuenta de Apple, compte Apple…).
- Tolto l'inserimento dei passi a mano (scelta di Will): il numero dei passi in Home non si tocca più, niente finestra
  «Passi di oggi» e niente bottone «USA SALUTE». I passi arrivano solo da Salute; senza dati restano 0 con l'avviso
  e il bottone per le Impostazioni. Tolta anche la correzione manuale dal core (`StepsState`, origine `.unavailable`
  al posto di `.manual`). Tolti dal foglio i 7 testi della finestra e del bottone. Nella pagina Salute
  dell'introduzione la nota «…l'app funziona lo stesso: inserisci i passi a mano» diventa «Se scegli di non
  condividerli, puoi cambiare idea quando vuoi da Impostazioni» (approvata da Will, tradotta da ChatGPT).

## 1.0 — pubblicata il 26 ottobre 2026, build 1.88.1
- Miglia: con il telefono impostato su USA o Regno Unito distanze in miglia (MI) e velocità in mph, ovunque (Home,
  cursore, Storico con la scheda MI, widget, blocco schermo, promemoria, VoiceOver); negli altri paesi km e km/h come
  prima. Impostazioni → «Unità di misura»: Automatiche (predefinito), Chilometri, Miglia. Il cursore in miglia va da
  2 a 10 mph a scatti di 0,5 sulla stessa strada; cambiando unità la velocità passa allo scatto più vicino. I calcoli
  restano in km/h. Testi nuovi in tutte le 10 lingue nel foglio delle traduzioni.
- Preparazione per l'App Store, nessuna modifica visibile: privacy manifest (`PrivacyInfo.xcprivacy`) nell'app e
  nel widget, avvisi del compilatore azzerati, tolto codice non più usato (colori del vecchio tappeto illustrato,
  funzioni senza chiamanti).
- Introduzione al primo avvio (benvenuto, Salute, obiettivo, promemoria serale), nello stile «Dan Dan Dan»: i
  permessi di Salute e notifiche si chiedono lì, al momento giusto, e non più all'apertura. Se Salute viene negata si
  va avanti lo stesso (passi a mano). Chi aveva già l'app non la vede; si rivede da Impostazioni → Informazioni →
  «Rivedi l'introduzione».
- Promemoria serale generico: «Apri NEAT…» invece del vecchio nome «Step Teller».
- Tolta la Live Activity del tappeto, non più raggiungibile dalla 0.6.0. I widget restano tutti; l'estensione
  mantiene nome e bundle ID (`StepTellerLiveActivity`, `it.castellanza.stepteller.liveactivity`).
- Lingue: oltre all'italiano, inglese, spagnolo, francese, tedesco, portoghese (Brasile), giapponese, coreano,
  cinese semplificato e tradizionale, secondo la lingua del telefono. Testi di app, widget, promemoria e permessi di
  Salute dal foglio approvato `localizzazione/NEAT_testi_tradotti.xlsx` (String Catalog generati con
  `scripts/cataloghi.py`). Numeri, date, nomi dei mesi e iniziali dei giorni nella lingua del telefono; in italiano
  tutto come prima. Il permesso di scrittura in Salute ora dice «si limita a leggere i dati» (legge anche gli
  allenamenti).
- Lingua di riserva inglese: con il telefono in una lingua non tradotta (es. olandese) l'app è in inglese, non in italiano.
- Home a obiettivo raggiunto: «OBIETTIVO RAGGIUNTO / FATTO! / +729 PASSI» sta in una vignetta storta col bordo, come
  quelle dello Storico, e non finisce più sopra gamba e lacci della scarpa (si legge in tutte le lingue). Il blocco
  dei minuti, il cursore nascosto e VoiceOver restano come prima.
- Titoli in giapponese, coreano e cinese nello stile manga: i caratteri che Anton non ha li disegna un font OFL spesso
  (Dela Gothic One, Black Han Sans, Noto Sans SC Black e TC Black), ridotto ai soli caratteri usati dall'app
  (`scripts/font_asia.py`, da rilanciare quando cambiano le traduzioni); cifre e lettere restano Anton. Nelle
  quattro lingue la spaziatura larga delle maiuscole di Anton è ridotta. Anche i numeri con contorno (festa,
  record) usano il font giusto. Italiano e le altre lingue invariati. L'app cresce di circa 0,5 MB (268 KB di font
  nell'app e altrettanti nel widget).
- Nuova icona: suola rossa e scarpa bianca su fondo nero, vettoriale, in Liquid Glass (Icon Composer).
- Animazione di apertura «Pestone» (1,2 s, solo all'apertura a freddo): sul nero dell'icona la scarpa cade e pesta
  (stella rossa dietro la scarpa, linee cinetiche, vibrazione leggera), «NEAT» sbatte giù con l'ombra rossa, poi un
  taglio rosso sale e scopre la Home o l'introduzione. Salute e storico si caricano intanto sotto; si salta con un
  tocco; con «Riduci movimento» è una dissolvenza di 0,7 s. La schermata di avvio fissa di iOS ora è nera come
  l'icona (prima era bianca o nera secondo il tema), identica al primo fotogramma.
- Apertura senza «0»: la Home mostra subito gli ultimi passi di oggi e la serie salvati, poi si aggiorna con Salute
  (prima compariva 0 per qualche secondo, anche nel widget).

## 0.6.3 — 19 ottobre 2026
- Home di notte: la luna non ha più i raggi (restano solo intorno al sole di giorno).
- Swipe tra le schermate: verso sinistra dalla Home allo Storico, verso destra per tornare. Il cursore della
  velocità sulla strada non fa cambiare schermata.
- Parallasse: scarpa e gamba si spostano leggermente rispetto allo sfondo inclinando il telefono (al massimo 8 pt,
  tornano al centro a telefono fermo; spenta con «Riduci movimento»). Livelli ricavati con `scripts/arte/`.
- Festa «Obiettivo raggiunto»: aspetta lo storico riletto da Salute, così mostra la serie giusta invece di
  «1 giorno di fila».
- Storico: scorrendo in giù non compare più la scritta «STORICO» in alto.

## 0.6.2 — 18 ottobre 2026
- Stesso contenuto della 0.6.0 (NEAT, stile «Dan Dan Dan», icona e widget nuovi), con un numero di versione più
  alto della 0.6.1 caricata dal Mac: TestFlight mostra in cima la versione più alta, quindi la 0.6.0 restava nascosta.

## 0.6.0 — 18 ottobre 2026
- L'app si chiama **NEAT** (nome sotto l'icona, Salute e widget). Bundle ID, dati salvati e link `stepteller://`
  restano quelli di prima.
- Home sugli iPhone bassi (es. SE, 375 × 667): la tela si adatta all'altezza, strada e cursore restano visibili.
- Nuovo stile «Dan Dan Dan» (handoff Home + Storico): inchiostro, rosso come unico accento, font Anton, linee
  cinetiche, vignette storte. Tema **giorno** e **notte** con palette e illustrazioni proprie; in Impostazioni → Tema:
  Sistema (predefinito), Orario (giorno 7–19), Giorno, Notte.
- Home: illustrazione a tutto schermo, passi di oggi, minuti mancanti e cursore della velocità che scorre sulla strada
  disegnata (3–16 km/h a scatti di 0,5, tocco aptico a ogni scatto). I minuti restano quelli del modello di cadenza
  tarato. A obiettivo chiuso: «FATTO!» e niente cursore. Tocco sul numero per correggere i passi; «USA SALUTE» e
  avviso senza dati restano.
- Navigazione con il bottone rosso in alto a sinistra (Home ↔ Storico); niente più barra in basso.
- Storico: serie con fiamma, Jolly pronti, serie più lunga, prossimo Jolly (15 tacche), istogrammi a parallelogrammi
  (Settimana = somma, Mese/Anno/Sempre = media giornaliera; Anno e Sempre ora mostrano medie giornaliere, non totali),
  Passi · Km, record con la nuova scheda «Serie» (con le date).
- Medie giornaliere: contano i giorni conclusi (oggi escluso), dal primo giorno con dati.
- Tolti: tapis roulant illustrato e relativa opzione, calendario, dettagli Jolly maturati/usati.
- Festa dell'obiettivo ridisegnata nello stesso stile.
- Nuova icona Liquid Glass fatta con Icon Composer (`App/AppIcon.icon`): la suola rossa in primo piano su raggi manga,
  con varianti giorno, notte, colorata e trasparente.
- Widget nello stesso stile: piccolo e nuovo **medio** (passi, serie, Jolly, minuti e km che mancano alla velocità scelta
  in Home), tondo e rettangolare sul blocco schermo; giorno/notte secondo l'aspetto del telefono; un tocco apre la Home.

## 0.5.4 — 10 ottobre 2026
- Nuova icona dell'app (impronte e percorso tratteggiato, scelta da Will).
- Tappeto nascosto: la card non lascia più il vuoto a destra; passi mancanti e distanza diventano numeri a destra
  dei minuti.

## 0.5.3 — 9 ottobre 2026
- Storico e Streak senza riquadri: periodi e Passi/Km come testo, grafico libero, totale in evidenza con distanza,
  media e giorni a obiettivo affiancati, record e righe della streak separati da linee sottili.
- Barra del giorno in corso piena e tenue invece che contornata.

## 0.5.2 — 9 ottobre 2026
- Tapis roulant di nuovo a destra nella card; minuti e passi a sinistra.
- Impostazioni → Aspetto: «Mostra il tapis roulant» (acceso di default).
- Widget sul blocco schermo: tondo (arco con i passi), rettangolare (anello con l'omino e i passi) e in linea.

## 0.5.1 — 9 ottobre 2026
- Arco dei passi sempre di 270°: a obiettivo chiuso arriva a fondo scala e si ferma (niente anello), anche nel widget.
- Numero dei passi centrato nell'arco e ridotto quando serve: «10.729» non viene più troncato in «10.7…».
- Streak e Jolly senza pillole, solo icona e numero; la fiamma è colorata solo con streak > 0.
- La streak scatta appena Salute supera l'obiettivo, senza aspettare la rilettura dello storico.
- A obiettivo chiuso la card del tappeto sparisce (niente più «Fatto», anche nel widget): resta l'arco a fondo scala.
- Festa «Obiettivo raggiunto» alla prima apertura dopo aver chiuso l'obiettivo del giorno (una volta al giorno,
  solo con i passi di Salute): l'arco si riempie, spunta, scintille e vibrazione; si chiude da sola o con un tocco.

## 0.5.0 — 8 ottobre 2026
- Nuova struttura: **Oggi** (passi nell'arco, minuti sul tappeto con foto a sinistra, selettore di velocità) e **Storico**
  con selettore Storico | Streak e barra in basso con sfondo sfumato.
- Storico: settimana/mese/anno/sempre (passi o km), totali, media, giorni a obiettivo, calendario del mese,
  record personali (giorno, settimana, mese, anno). Dati da Salute, niente archivio proprio.
- Streak e Jolly: parte da 0 con 3 Jolly al primo avvio; 1 Jolly ogni 15 giorni riusciti; il Jolly si spende da solo
  e salva la streak senza farla crescere (il conto dei 15 giorni riparte da 0). Nessun Jolly se la streak è a 0.
- Obiettivo nelle Impostazioni (default 10.000), vale da oggi; lo storico degli obiettivi è conservato.
- Il promemoria serale avvisa se stasera si usa un Jolly o se la streak si interrompe.
- Il tappeto è ora l'illustrazione scelta da Will (senza sfondo né ombra), con il nastro animato riallineato.

## 0.4.0 — 8 ottobre 2026
- Widget piccolo «Passi di oggi» (tema scuro): arco di 270° con i passi, avanzamento e, nell'apertura, i minuti a piedi
  che mancano stimati a 4 km/h; stato «Fatto» a obiettivo chiuso. Legge Salute direttamente; a telefono bloccato usa
  l'ultimo valore salvato dall'app (App Group `group.it.castellanza.stepteller`, anche per obiettivo e taratura).

## 0.2.0 — 8 ottobre 2026
- Foto del Technogym di Will al posto del disegno, con il nastro animato sopra.
- Taratura automatica da Salute: allenamenti di camminata/corsa degli ultimi 90 giorni (≥ 10 min, scarto degli anomali,
  punti per fascia di velocità). Se non ci sono abbastanza allenamenti resta la taratura manuale in `Calibration`.
- Promemoria serale (default 20:30, modificabile dalla campanella): minuti reali se l'obiettivo non è chiuso,
  aggiornati da Salute anche in background (consegna oraria).
- Permessi Salute estesi: passi, distanza, allenamenti (sempre sola lettura).

## 0.1.0 — 8 ottobre 2026 (prima build, non ancora provata su iPhone)
- App SwiftUI con lo stesso modello della web app v4.0 e lo stesso aspetto (tappeto, orb, pannello in vetro, cursore).
- Passi di oggi da Apple Salute (sola lettura), aggiornamento in primo piano e al cambio di giorno.
- Correzione manuale dei passi con «Usa Salute»; obiettivo e velocità persistiti.
- Nucleo `StepTellerCore` con test golden; CI iOS e distribuzione TestFlight.
