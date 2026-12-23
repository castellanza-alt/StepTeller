# T-040 — NEAT 2.0: Slo in primo piano, bottoni meno noiosi, fumetto vicino al volto

Director · 23/12/2026 · parte dalla build 1.261.1 (codice `45063ef`) · decisione D-061

## Perché
William, dopo aver provato la 2.0 (scritto nella chat del QA, 23/12): «Guardavo la nuova app: molto bene, facciamo solo
qualche cambiamento.»
1. «Vorrei che all'avvio, per la prima volta che uno installa la versione 2.0, si trovi davanti Slow che spunta magari dal
   basso in primo piano con la testa e poi indietreggia e va nello sfondo, cioè vorrei un po' un effetto wow, che quando
   l'utente entra e non lo sa e non se l'aspetta se lo trova proprio in primo piano, grande.»
2. «Mi piacerebbe che i pulsanti sotto fossero un pochino meno noiosi con quella pillola regolare così, che va bene, però
   insomma, che palle, un po' noiosetta con la pillola un po' in basso.»
3. «I fumetti sono su in alto, disconnessi dalla mascotte. Invece se la mascotte parla, come succede nei fumetti, il
   fumetto deve essere vicino al volto della mascotte.»

Il resto è approvato («molto bene»): non si ridisegna altro. I testi non cambiano.

## 1. L'entrata di Slo
- Vale per **chi installa** e per **chi aggiorna**, una volta sola.
- Il mondo è fermo e vuoto per un attimo, senza Slo e senza scritte. Poi la testa spunta dal bordo in basso, grande: il
  volto riempie quasi la larghezza dello schermo. Guarda chi legge, batte gli occhi, sorride. Poi indietreggia fino al
  suo posto sulla strada, sempre più piccola, e lì parla.
- Deve sembrare che si allontani davvero: passi all'indietro, peso, ombra che la segue. Non una figurina che si riduce.
  Valgono le bocciature di sempre: niente pezzi visibili, niente gomma. 60 fps.
- Durata consigliata 3-4 secondi in tutto. Un tocco porta subito alla fine; «Salta» resta.
- **Chi aggiorna:** la sorpresa viene prima. Proposta: Slo spunta, indietreggia, poi le frasi già approvate della schermata 0,
  nello stesso ordine e parola per parola. Se così «La nuova faccia si chiama Slo» funziona peggio che con l'annuncio
  prima, il Designer lo mostra e il Director decide. Le lettere NEAT che cadono si tolgono se rubano la sorpresa.
- La schermata di lancio non deve mostrare Slo prima del tempo.
- Con «Riduci movimento»: Slo compare al suo posto con una dissolvenza.
- **Nitidezza:** l'immagine di William è larga 1188 punti per la figura intera; il volto a tutto schermo la ingrandisce.
  Guardarlo a grandezza vera. Se è sfocato, non consegnare un ripiego: scrivere cosa manca e il testo preciso con cui
  William può farsi generare il primo piano. Memoria: le immagini del primo piano si liberano dopo l'entrata.

## 2. I bottoni
- Riguarda il bottone rosso grande, ovunque sia (primo avvio, feste, Impostazioni), e di conseguenza i piccoli di carta.
- Tre proposte davvero diverse nella forma, non tre pillole ritoccate, che appartengano al mondo di Slo (per esempio il
  cartello di legno della strada, il guscio, una forma disegnata a mano e un po' storta). Da vedere sulla stessa
  schermata vera, a riposo e premute. Con vita propria: come entrano, cosa fanno al tocco.
- La posizione: William nota la pillola «un po' in basso». Provare a legarla alla scena invece di lasciarla sola nel prato.
- Sempre: testo leggibile, zona di tocco di almeno 44 punti, testi più lunghi del 40%, spento riconoscibile, tre luci.
- **Sceglie William**, su un'immagine in chat. Il Developer non le costruisce prima.

## 3. Il fumetto
- In **tutte** le schermate del primo avvio il fumetto sta accanto al volto, come in Home: bordo a circa 16-24 punti dalla
  testa, coda che punta alla bocca. Segue Slo se lei si sposta tra una schermata e l'altra. Mai sopra il volto.
- I comandi (nome, scelte, obiettivo, ora) escono dallo spazio tra fumetto e testa. Proposta del Director: come in Home,
  vanno sotto la strada, sopra il bottone, e la scena sale quanto serve. Schermata 1: tastiera aperta, con fumetto,
  volto e campo tutti visibili.
- Controllare anche feste, Storico e avvisi: dove Slo parla, il fumetto è suo.
- iPhone SE, Pro Max e testo grande compresi. Nella 4 su SE la scritta a mano oggi copre la scheda: si corregge qui.

## Chi fa cosa
**Designer** (`design/T-040-primo-piano`, da `design/T-039-neat-2`), consegne in `/Volumes/SSD/Temp/NEAT/t040/`:
- **D1, prima di tutto il resto:** (a) un'immagine unica con le tre proposte di bottone, leggibile sul telefono; (b) le
  misure del fumetto e dei comandi per ogni schermata, con un fermo ciascuna, su iPhone normale e SE; (c) tre o quattro
  fermi dell'entrata, compreso il primo piano a grandezza vera. Avvisare il Director e proseguire con D2.
- **D2:** la scena Rive con l'entrata, per chi installa e per chi aggiorna, e un video a 60 fps, giorno e notte, sotto i 25 MB.
  I nomi della tavola, della macchina a stati e degli ingressi esistenti non cambiano.

**Developer** (`task/T-040-primo-piano`, da `task/T-039-neat-2`):
- subito, senza aspettare: il fumetto ancorato alla testa di Slo con la coda verso la bocca, i comandi fuori dallo spazio in
  mezzo; la frase della tappa che oggi si ripete a ogni apertura; da `uscita/2.0-prova` le modifiche a
  `.github/workflows/ios-testflight.yml` (scelta del Mac, tre tentativi);
- poi le misure di D1, la scena di D2, i bottoni **dopo la scelta di William**.
- Dati, chiavi salvate, serie e Jolly non si toccano. Prova dell'aggiornamento dalla 1.3 e dalla 1.261.1.

**QA:** finisce il giro su `45063ef`; poi collauda T-040 quando il Director dà il commit.

## Regole
- Prima di una nuova build TestFlight il Director chiede a William, mostrandogli video e immagini in chat. Niente `main`.
- Commit `[skip ci]`. File pesanti solo su `/Volumes/SSD/Temp/NEAT/t040/`. A fine turno niente resta acceso.
- Nessuna spesa né crediti; niente `rive login`, `--publish`, `--rev`, `push`, `rive update`.

## Esito

### Developer, 23/12/2026 — prima parte (punti 1-4), ramo `task/T-040-primo-piano`
**Fatto**
- Fumetto a 20 punti dalla testa (14 su iPhone SE, misura di D1), coda verso la bocca, in tutte le schermate; segue Slo quando
  cammina e quando salta. La posizione viene da una tabella sola: `IntroView.stands` (x, piedi, grandezza, bordo della strada).
- Comandi sotto la strada, sopra il bottone; la scena sale quanto serve. Tastiera aperta: fumetto, volto e campo visibili, anche su SE.
- Scritta a mano della 4 accanto alla testa: non copre più la scheda su SE.
- Home: la frase della tappa una volta sola; se l'app viene lasciata mentre Slo sta arrivando, la dice alla riapertura.
- `ios-testflight.yml` uguale a `uscita/2.0-prova`.
- Posto per l'entrata: un tocco la chiude, «Salta», niente con «Riduci movimento», una volta sola per chi installa e per chi
  aggiorna (chiave nuova `stepteller.slo.entered`). Si accende dando la durata in `IntroScene.entrance`; ora è spento.
- Prima che Rive disegni resta il mondo della schermata di lancio, invece del cielo vuoto.

**Aggiunte del 23/12, dal collaudo su `45063ef`**
- Slo che manca in Home: causa dimostrata ritardando apposta il primo disegno di Rive (`-stepteller.debugLateSlo 4`, solo Debug). Lo
  scambio toglieva l'immagine ferma a tempo fisso, ma Rive disegna su un altro thread. Ora aspetta che sulla superficie ci siano pixel;
  se non arrivano mai, resta l'immagine. Stessi passi del QA, filmati: 12 prime aperture dopo l'installazione, 6 con il Mac sotto
  carico: Slo non sparisce mai (0 su 12). Riserva: se la superficie esiste e il motore risponde per oltre 3 secondi, ma i pixel non si
  leggono, lo scambio avviene comunque.
- Primo avvio: stesso controllo, al massimo 15 secondi; nessun fumetto prima che la scena sia disegnata.
- «Un giretto prima di cena?» solo fino alle 20, con test. Due tocchi vicini su «Salta»: avanza di una sola schermata (provato).
- Schermata 3: la nota della tappa sta sotto la linea della collina.

**`primo-avvio.riv` rigenerato** dagli script T-037 del Designer (`e3370d3`) con una sola modifica, `KB_SU` da 112 a 0 in `regia.py`:
la scena non si alza più da sola nella schermata 1, la alza l'app. La scena D2 lo sostituisce e deve tenere la stessa regola.

**Provato sul Simulatore:** tutte le schermate su iPhone normale, SE e Pro Max; notte; testo molto grande; «Riduci movimento»; percorso
completo al tocco fino alla Home; percorso di chi aggiorna; entrata finta (tocco, «Salta», seconda apertura, uscita e ritorno);
frase della tappa. Test del nucleo, Debug, Release, Release per dispositivo senza firma, `registro.py`.

**Revisione indipendente** (sola lettura): 12 rilievi, nessun blocco. Corretti: fumetto che appariva prima dell'entrata, entrata lasciata
a metà, scena che non si carica, VoiceOver nell'entrata, bottoni vicini al bordo con lo zoom dello schermo, scena che scendeva un attimo
tra due schermate, frase della tappa persa se interrotta, cambio di giorno con l'app aperta.

**Deciso dal Director il 23/12:** chi ha già finito l'introduzione sulla 1.261.1 vede l'entrata una volta (seconda parte, qui sotto).

**Dopo la revisione** sono arrivate le aggiunte qui sopra: provate, non riviste da un altro agente.

**Limiti:** su SE con il testo più grande le schede coprono i piedi di Slo, mai il volto. Non provato: iPhone vero, zoom dello schermo,
aggiornamento dalla 1.3 e dalla 1.261.1 (previsto con D2). Bottoni nuovi non costruiti: li sceglie William.

### Developer, 23/12/2026 — seconda parte (entrata, D2 `69373e9`), stesso ramo
Sostituisce, della prima parte: l'entrata «spenta» e il `primo-avvio.riv` rigenerato da me.

**Fatto**
- `slo-entrata.riv` sopra `primo-avvio.riv` (il `primo-avvio-app.riv` del Designer), file identici alla consegna. Partono insieme, quando
  hanno disegnato tutti e due e l'app è davvero davanti; a 3,87 s il primo piano si toglie. Un tocco, «Salta» o VoiceOver acceso durante
  l'entrata: via in 0,15 s e un solo `avanti`; «Salta» chiude solo l'entrata, la schermata dopo resta da leggere.
- Il fumetto segue la testa con `volto.json` (sale solo in 0, 2 e 7; nella 6 per la gioia dell'obiettivo). I due annunci della 0 stanno al
  posto del fumetto, senza coda. Nota e freccia della 3 con le misure nuove. Se l'app viene coperta, si ferma anche il tempo del fumetto.
- **Chi ha già finito l'introduzione (1.261.1):** se manca `stepteller.slo.entered` si riapre 0, 1, 2, 3, 7 con l'entrata davanti, nome e
  genere già compilati, «Salta» disponibile; poi mai più. La chiave si scrive alla fine dell'entrata, quindi anche uscendo a metà il
  percorso non torna; si scrive anche se la scena non si carica. Con «Riduci movimento»: chiave segnata e subito Home.
- **Dopo mezzanotte** (fino a mezzogiorno, se la scena è notte) Slo dice «Strada nuova, oggi. Quando vuoi, io ci sono.»; a obiettivo già
  raggiunto «Ci siamo! Da qui in poi è tutto regalo.». Frasi che esistevano già, con test.
- **Bottone alla stessa altezza** in 0, 2, 3, 4, 5 e 7. D1 non dà un motivo funzionale per tenerlo più alto nella 0 e nella 7 (solo
  «piantato nel prato, appena sotto la strada»). Eccezione: nella 6 sta 32 punti più su, perché sotto c'è «No, grazie». La 1 non ha bottone.
- Bottoni nuovi non costruiti: lo stile si cambia in un punto solo, `GlossStyle` in `App/Slo/SloComponents.swift`.

**Provato sul Simulatore**
- Aggiornamento dalla 1.261.1 (iPhone, coi bottoni) e dalla 1.3 (SE, con «Salta»), fino alla Home, chiavi salvate confrontate prima e
  dopo: obiettivo, storico, inizio serie, Jolly, ora e scelta del promemoria, velocità, unità, nome e genere identici. Nuove solo
  `slo.entered` e, dalla 1.3, `slo.met` e `slo.oldVoiceRetired`. Nella copia per il widget `reminderOn` passa da no a sì: si allinea
  alla scelta già salvata. Nel percorso nessun permesso chiesto. Il foglio di Salute compare in Home solo perché nel Simulatore non era mai stato concesso.
- Installazione nuova su iPhone e Pro Max (notte); tutte le schermate su iPhone, SE e Pro Max, giorno e notte; tocco e doppio tocco su
  «Salta» durante l'entrata; uscita e ritorno a metà entrata e a metà della camminata della 3; «Riduci movimento» (nuovo e già finito).
- **Tastiera nella 1**, guardata a schermo su iPhone e SE: la scena la alza solo l'app; fumetto, volto e campo tutti visibili.
- **Memoria** (processo grafico del Simulatore, installazione nuova): prima 172-183 MB; durante l'entrata 351 al massimo; circa 3 s dopo la
  fine 222 e ferma. Senza entrata, stesso punto: 216. Le immagini si liberano. L'app da sola resta sui 41 MB.
- 166 test, Debug, Release, Release per dispositivo senza firma, `registro.py`.

**Revisione indipendente** (sola lettura, anche sulle aggiunte della prima parte): 9 rilievi, nessun blocco. Corretti: primo piano che poteva
restare se si accendeva «Riduci movimento» durante il caricamento; in Home, scambio troppo presto se l'app veniva coperta un attimo;
`avanti` perso negli ultimi 0,13 s dell'entrata; luce cambiata durante il caricamento; fumetto fuori tempo dopo un'interruzione; VoiceOver
acceso durante l'entrata; percorso ripetuto se la scena non si carica. Le correzioni sono provate, non riviste da un altro agente; quelle
che dipendono da tempi rari (le prime quattro) e VoiceOver sono verificate solo leggendo il codice.

**Da sapere**
- Con **VoiceOver** acceso all'avvio, chi ha già finito l'introduzione va in Home come con «Riduci movimento» (scelta mia: l'entrata è solo da vedere).
- L'attesa prima dell'entrata: vedi la terza parte.
- Non provato: iPhone vero, Zoom schermo.
- Video e schermate: `/Volumes/SSD/Temp/NEAT/t040/app/` (`T-040-entrata-app-*.mp4`, `T-040-schermate*.png`).

### Developer, 23/12/2026 — terza parte: l'attesa prima dell'entrata
**Il mondo non cambia più sotto gli occhi.** Mentre la scena si carica si vede il suo stesso primo fotogramma, vuoto (`IntroWorldDay`,
`IntroWorldNight`, presi dalla scena, 150 KB l'uno), invece del mondo della schermata di lancio. Un'immagine sola per tutti i formati: la scena
riempie lo schermo allo stesso modo. Nelle riprese a 60 fps lo scambio con Rive non si vede (nessun punto cambia in modo visibile). Il
passaggio dalla schermata di lancio avviene al primo fotogramma dell'app. Schermata di lancio e Home invariate. Con «Riduci movimento»
Slo compare in dissolvenza sullo stesso mondo. **Se cambia il mondo di `primo-avvio.riv`, le due immagini vanno rifatte.**

**L'attesa.** Release, Simulatore, installazione nuova a ogni apertura, build vecchia e nuova alternate, 6 aperture ciascuna; mediane in secondi:

| Tratto | iPhone prima | iPhone dopo | SE prima | SE dopo |
|---|---|---|---|---|
| apertura → parte il codice dell'app (il mondo di lancio) | 1,65 | 1,59 | 1,59 | 1,64 |
| → compare l'introduzione | 0,15 | 0,16 | 0,16 | 0,17 |
| → motore e file pronti | 0,52 | 0,54 | 0,53 | 0,56 |
| → tutte e due le scene disegnate, si parte | 1,04 | 0,74 | 1,07 | 0,80 |
| **dal codice dell'app alla partenza** | **1,72** | **1,45** | **1,81** | **1,58** |
| minimo – massimo | 1,60 – 1,87 | 1,35 – 1,75 | 1,67 – 2,40 | 1,45 – 1,94 |

Poi 0,4 s di mondo vuoto, voluti dal disegno. (I totali sono mediane a sé, non la somma delle righe.)
- Il guadagno, circa 0,25 s, viene dall'aspettare insieme il primo disegno delle due scene. Caricare i due file insieme, e prima della
  vista, da solo non fa guadagnare: i due motori di Rive si contendono l'avvio. Un motore solo per i due file è più lento: scartato.
- La parte più lunga, 1,6 s, è prima del nostro codice: l'avvio del processo. Un campione mostra il Simulatore che carica librerie sue.
- Il primo disegno (0,75 s) passa dalla grafica del Simulatore: quanto duri su un iPhone vero non si può dire da qui.

**Provato:** nuova installazione (iPhone, Pro Max di notte, SE con il telefono scuro), chi aggiorna (iPhone e SE, con dati salvati come quelli della 1.3, non
reinstallando la 1.3), «Riduci movimento», memoria (348 MB al massimo, 222 dopo: come prima), 166 test, Debug, Release, Release per dispositivo.

**Da guardare su un iPhone vero:** in circa metà delle riprese su iPhone, prima e dopo questa modifica, la testa di Slo salta fuori di colpo invece di
salire in un decimo di secondo. Succede quando le immagini grandi si disegnano la prima volta. Su SE e Pro Max non si è visto. Può essere solo il Simulatore.

**Revisione indipendente** (sola lettura): 2 rilievi minori, nessun blocco. Corretto quello vero: se si accende «Riduci movimento» proprio durante
il caricamento, il primo piano già tolto non resta più in attesa (provato solo leggendo il codice). L'altro, che la lettura anticipata potesse non
partire, è smentito dalle misure sul Simulatore: comincia prima che la vista compaia.

### Developer, 23/12/2026 — quarta parte: le tre correzioni dal collaudo di `dd4107e`
**1. Battute della 1.3.** Causa confermata: appena acceso, iOS risponde tardi e con una lista vuota, che `OldVoice` prendeva per buona. Ora:
- le battute si tolgono per identificativo (giorno e minuto, dalle 10 alle 20, ieri-oggi-domani), senza chiedere la lista; lo fa anche il widget;
- il controllo si ripete all'apertura, dopo 20 secondi, a ogni uscita e rientro e ai risvegli, per 7 giorni: tanto durano i promemoria della 1.3;
- tutto ciò che scrive Slo porta un segno (`SloNote`) e non viene toccato; promemoria e avvisi della 1.3 tengono la loro ora e prendono le
  parole di Slo, o si tolgono se spenti in Impostazioni. Regola pura e testata: `OldVoicePlan`.

Aggiornamenti veri dalla 1.3 (`4fb2b82`), iPhone Simulatore riavviato ogni volta; ogni volta c'erano 4 battute e 7 promemoria vecchi:

| Prova | Battute rimaste | Promemoria con parole vecchie |
|---|---|---|
| `dd4107e`, dopo 40 s | 4, in 2 prove su 2 | 7, in 2 su 2 |
| nuova, dopo 40 s | **0, in 8 su 8** | 0 in 8 su 8 (7 su 7 conservati) |
| nuova, chiusa a forza dopo 3 s e riaperta | 0, in 2 su 2 | 0 in 2 su 2 |

Dopo altre 3 riaperture i 7 promemoria di Slo sono sempre lì, invariati. La pulizia si vede tra 5 e 40 s dall'apertura (in 6 prove su 8 entro 15 s): prima iOS
non risponde. **Limite:** se l'app viene chiusa a forza in quei primi secondi, le battute restano fino alla riapertura o al widget. Nelle prove non
c'erano avvisi di Jolly in attesa: quella parte è coperta dai test e dalla lettura. I passi della 1.3 erano finti, scritti dalla sua build Debug.

**2. App lasciata nell'attesa.** Due cause nel codice, trovate prima di correggere:
- uscita tra la partenza e la testa (0-0,5 s): l'app arriva in secondo piano circa 0,8 s dopo e il codice dava l'entrata per vista. Succede sempre;
- raro (visto una volta su `dd4107e`): scena montata mentre l'app stava rientrando, che poi non partiva.

Ora, lasciata prima della testa, la scena si ferma subito e al ritorno si rifà da capo; si monta solo con l'app davanti. L'attesa ha un limite: 8 s per il
primo disegno, 10 s per il motore, poi la storia va avanti con Slo ferma (provato con un blocco finto, anche uscendo e rientrando).
- **Versione definitiva, SE: 12 prove filmate**, uscite da 0,3 a 5 s dall'apertura: 10 prima della testa, entrata intera in 10 su 10; 2 dopo, Slo già al suo posto.
- Stessa logica, iPhone, prima della revisione: 13 uscite tra 0,6 e 3,2 s e 8 assenze di 20 s, entrata intera in 21 su 21; 4 uscite subito dopo la partenza, 4 su 4.
- **Per il QA, sui filmati:** al rientro in un'app lo schermo del Simulatore si ferma circa 1,35 s, anche con un puntino animato da iOS e a introduzione finita. La salita può
  cadere lì dentro. In più gli orari dei fotogrammi nei film possono essere sbagliati: vanno letti in ordine di numero, non di tempo.

**3. Dopo mezzanotte.** Slo dorme dalle 22 (20:30 a obiettivo raggiunto) a mezzanotte; poi è sveglia, con la posa normale. Frasi invariate. A schermo: 00:10, 03:00 e
06:20 sveglia con «Quando vuoi, io ci sono»; 22:30 «Buonanotte» e dorme; 21:00 a obiettivo raggiunto dorme, senza no.

**Revisione indipendente** (sola lettura): 8 rilievi, nessun blocco. Corretti: avviso ritirato che poteva tornare mentre si riscriveva; attesa senza limite se il motore non
risponde; scena caricata in secondo piano ora rifatta; interruttori spenti ora rispettati; «Riduci movimento» cambiato durante il caricamento. Le correzioni non sono
state riviste da un altro agente; la prima e l'ultima sono verificate solo leggendo il codice.

**Verifiche:** 170 test, Debug, Release, Release per dispositivo senza firma, `registro.py`. Dopo gli 8 aggiornamenti e i 12 film è cambiata una riga sola, nel caso del
motore che non risponde. **Da guardare su un iPhone vero:** aggiornamento dalla 1.3 subito dopo l'accensione e la salita della testa al rientro.
Senza motore, su SE il fumetto copre la cima della testa di Slo ferma: caso d'emergenza, non toccato.

### Developer, 23/12/2026 — quinta parte: il guscio nell'introduzione (D3, `9039e5b`)
**Fatto.** `App/Slo/ShellButton.swift`, disegno nativo con i numeri di `guscio.json`, colori in `ShellColors` (`Shared/SloDesign.swift`). Disegno, riposo, premuto, spento,
entrata, uscita, accensione, scritte lunghe, «Riduci movimento». Sta nel posto già previsto (96 punti, 76 su SE): nessuna scheda si è spostata. Si tocca tutta la cornice.
Grigio solo nella 2 finché non si sceglie; mentre l'app lavora resta rosso e non risponde. Feste, «Apri Impostazioni», freccia del nome e bottoni piccoli: come prima.

**Due scelte mie, piccole**
- L'attesa di 0,6 s vale ora anche tra il guscio di una schermata e quello della successiva: prima ripartiva da zero e un doppio tocco sulla 5 poteva rispondere «Sì, avvisami».
- Nei primi 0,06 s dell'entrata il guscio non si disegna: allungato, la cima usciva già di un filo dalla riga del prato.

**Provato sul Simulatore**
- Tutte le schermate, giorno e notte, su iPhone, SE e Pro Max. SE con testo xxxLarge e con il più grande, schermate 2, 5 e 6: ci sta tutto. Nella 5 con il testo più grande la scheda copre i
  piedi di Slo, come prima del guscio.
- Scritte lunghe della specifica, su iPhone e SE: una riga, tranne il portoghese su iPhone, su due; anche con testo xxxLarge.
- Movimento guardato fotogramma per fotogramma: accensione, premuto, uscita, entrata. In Release circa 60 al secondo. «Riduci movimento»: velo e dissolvenze.
- In una prova l'app ha risposto con 12 secondi di ritardo a un tocco su «Salta»: il Mac era sovraccarico (carico 58) e l'app non si è chiusa. Ripetuto a Mac scarico: 1 secondo, lettura dello schermo compresa.
- 170 test, Debug, Release, Release per dispositivo senza firma, `registro.py`.

**Revisione indipendente** (sola lettura): 5 rilievi, nessun blocco. Corretti: doppio tocco tra due schermate, etichetta di VoiceOver esplicita, velo più scuro dove cupola e orlo si
sovrappongono. L'animazione dei colori, che temeva si interrompesse, nel film funziona. Lasciato: con VoiceOver, mentre l'app lavora, il guscio è annunciato come attivo ma non risponde.
Le correzioni non sono state riviste da un altro agente; quella del doppio tocco è verificata solo leggendo il codice.

**Non provato:** iPhone vero, VoiceOver acceso, scritta ingrandita di sistema tenendo premuto.

**Consegna**, in `/Volumes/SSD/Temp/NEAT/t040/app/`: `T-040-guscio-schermate.png`, `T-040-guscio-film.mp4` (60 fps, Release, entrata e tocco).
