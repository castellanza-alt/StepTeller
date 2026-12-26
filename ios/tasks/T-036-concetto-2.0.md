# T-036 — NEAT 2.0, l'app ripensata attorno a Slo (concetto)

Ruolo: **Designer**. Ramo `design/T-036-concetto`, worktree `/Volumes/SSD/Developer/neat-design`. Decisione: D-052.

## Perché
Vedendo Slo montata sulla Home di oggi, William: «No aspetta. L'interfaccia della app deve cambiare RADICALMENTE.
Ora deve cambiare proprio TUTTO. Niente piedi in primo piano. Lo slider dei passi via, sarà SLO a comunicare
all'utente queste info quando entra o tramite notifica. Devi proprio riconcettualizzare tutto.»
La 1.x è un cruscotto: numeri enormi, gamba in parallasse, manopola della velocità. La 2.0 è un **personaggio**: apri
l'app e c'è Slo, che ti dice com'è andata e cosa manca. L'ambizione dichiarata da William: un'app che potrebbe vincere
i premi di design dell'App Store.

## Cosa resta fermo
- **Slo**, la lumaca: rosso e nero (D-051), super deformed e tenera, base il sesto giro di T-035
  (`r6-lumaca-manga.jpg`, corpo bianco), animata con Rive. Cresce e decresce in cinque stadi con i passi (D-050).
- Tono morbido, mai senso di colpa (D-049). Nessuna parola che dia un genere a chi legge.
- I dati che l'app sa già calcolare: passi di oggi e obiettivo, minuti e chilometri che mancano, streak, Jolly,
  storico. Salute in sola lettura, niente rete, niente account.
- Notifiche durante il giorno (il «ritmo della giornata» di D-049).

## Cosa esce
- Gamba e scarpa in primo piano, parallasse, prospettive estreme come elemento portante.
- La manopola della velocità sulla Home. (Se la velocità del tapis roulant serve ancora, dove va o se si toglie è da
  proporre: dillo tu.)
- I numeri giganti come protagonisti: i numeri li **dice Slo** (fumetto, voce scritta, notifica). Possono restare in
  piccolo dove servono per controllare, ma non sono il centro.

## Cosa fare
1. **Due o tre concetti diversi tra loro**, non varianti di colore. Per ognuno: l'idea in tre righe e come cambia il
   rapporto con l'utente (per esempio: Slo in una stanza che si arreda; Slo su una strada che si allunga durante il
   giorno; Slo a tutto schermo come in una chat). Inventa tu; questi sono solo esempi.
2. Per ogni concetto, le schermate chiave, **a grandezza iPhone**:
   - apertura dell'app di mattina, a metà giornata indietro, a obiettivo raggiunto, di sera (cosa dice Slo, come);
   - storico (come si vede la crescita di Slo e i giorni passati);
   - impostazioni (cosa resta: obiettivo, orari delle notifiche, …);
   - tre notifiche sul blocco schermo con Slo;
   - widget piccolo e medio.
3. **Primo avvio** (in uno solo dei concetti, il tuo preferito): come si incontra Slo, il permesso di Salute, l'uovo
   o lo stadio 1.
4. Di' quale consigli e perché in due righe; segna cosa costa di più da costruire (al Developer chiederemo le stime).

## Come consegnare (regola di William)
Immagini singole per la chat, una per schermata, con i percorsi nel ramo; più una pagina unica che si apre
direttamente sul confronto. Niente «apri la tela, vai alla tavola 2».

## Non fare
- Niente codice dell'app, niente unioni. Niente testi definitivi: le frasi di Slo sono esempi di tono, in italiano.
- Spesa: 8 crediti del generatore rimasti, nessun acquisto (D-035). Le schermate componile senza generatore (HTML o
  SwiftUI di prova, con l'immagine di Slo del sesto giro); i crediti solo se servono pose nuove di Slo, e dimmelo prima.
- File pesanti in `/Volumes/SSD/Temp/NEAT/`, cancellati alla fine; nessun simulatore lasciato acceso.

## Secondo giro: la strada che scorre (11/12/2026)
William sceglie la strada, ma non tutta in una schermata (D-053): «La strada è un bel concetto, però eviterei di
farla tutta in un'unica schermata. Noi possiamo farlo camminare verso destra e mano a mano che procede scopriamo
nuovi elementi. Poi magari l'utente con il dito può andare a destra a vedere cosa lo aspetta e durante la giornata
possiamo mettere degli obiettivi intermedi.»
- **Mondo orizzontale.** Slo cammina verso destra; la schermata lo segue. Dietro resta la scia rossa (la strada già
  fatta oggi), davanti il paesaggio ancora da scoprire.
- **Si scopre strada facendo.** Proponi cosa si incontra e come cambia: elementi del paesaggio, incontri, il cielo
  che va dalla mattina alla sera. Il primo giorno e il centesimo non devono essere uguali: dimmi come varia (per
  stagione, per giorno della settimana, per stadio di Slo, a caso da un catalogo).
- **Guardare avanti col dito.** Trascinando verso destra si vede cosa aspetta, poi si torna da Slo (con un gesto o
  da sola). Decidi quanto si vede: tutto chiaro, oppure in nebbia o in sagoma per tenere la sorpresa.
- **Tappe intermedie.** Due, tre o quattro tappe prima della bandierina (per esempio una panchina, una fontana, un
  ponte), legate a una parte dell'obiettivo. Cosa succede quando Slo arriva a una tappa: festa piccola, frase,
  notifica. Di' come si calcolano (frazioni fisse dell'obiettivo o altro) e cosa succede quando l'obiettivo cambia.
- **Verso sinistra, i giorni passati?** Proposta mia da valutare: trascinando a sinistra oltre la casa si vedono le
  strade dei giorni prima, e lo storico diventa la stessa strada. Dimmi se regge o se lo storico resta a parte.
- **Cosa consegnare:** una striscia lunga della giornata intera (casa → tappe → bandierina) come immagine unica;
  poi le schermate a grandezza iPhone: mattina, a metà strada vicino a una tappa, arrivo a una tappa, il dito che
  guarda avanti, bandierina raggiunta, sera; e storico come lo proponi. Se fai un breve video del trascinamento
  (anche finto, da HTML), meglio: William deve sentire lo scorrimento.
- **Restano:** Slo del sesto giro come base (rosso e nero, tenera), frasi solo d'esempio, numeri detti da Slo,
  piccoli in basso solo come controllo. Le risposte da toccare di B: mettile se ti convincono, non sono decise.
- **Spesa:** 8 crediti, nessun acquisto; componi senza generatore e chiedimi prima di usarne. Video e file pesanti
  in `/Volumes/SSD/Temp/NEAT/`, cancellati alla fine; nel ramo solo un video corto e leggero se serve alla pagina.

## Terzo giro: Slo è una tartaruga (11/12/2026)
William ha approvato la strada che scorre («Il concetto è questo») ma non ritrovava «il look super deformato e
cute». Ha fatto dei tentativi suoi con un generatore e ha mandato un'immagine: «Cambio di idea. Facciamo che è una
tartaruga.» (D-054). **Il riferimento è quell'immagine**, su main:
`ios/docs/design/riferimenti/slo-tartaruga-william.jpg`. È il personaggio, non uno spunto: non reinterpretarlo.
- **Cosa tenere identico:** testa bianca enorme e liscia, più grande del guscio; occhi neri lucidi, grandi e bassi,
  con due riflessi; sorriso piccolo; guance rosse; guscio rosso a esagoni; quattro zampette tozze con le unghiette;
  codina; contorno nero pulito; ombra morbida e retino leggero. Rosso, nero, bianco caldo.
- **Scheda del personaggio**, sempre con l'immagine di William allegata come riferimento al generatore:
  1. **cinque stadi** da cucciolo ad adulta, con il corpo che cambia: uovo che si schiude, appena nata con il
     guscio molle e chiaro, cucciola (il riferimento è questo stadio, il 3), ragazza, adulta. Tenera a ogni stadio:
     la testa resta grande, mai collo lungo.
  2. **umori** dello stadio 3: contenta, fiera, assonnata, un po' giù (mai in colpa, niente lacrime), festa, saluto,
     e ritirata nel guscio.
  3. **di lato mentre cammina verso destra**, due o tre pose del passo: è la vista che serve sulla strada.
- **Sulla strada:** rifai la striscia della giornata e tre schermate (vicino a una tappa, arrivo a una tappa, sera)
  con la tartaruga al posto della lumaca. La scia rossa della lumaca non ha più senso così com'è: proponi cosa lascia
  dietro (impronte, strada colorata, altro). Sistema anche le sagome di notte e la schermata dello sguardo in avanti
  (il mulino era a colori, nel video in sagoma).
- **Spesa:** 8 crediti, nessun acquisto (D-035): bastano per circa quattro immagini. Ordine: stadi, vista di lato,
  umori. Se non bastano, fermati e dimmi cosa manca: William può generare lui le altre con lo stesso riferimento.
- La lumaca resta in pagina in fondo, come storia. Nome: ancora Slo.

## Quarto giro: prova di animazione con la Rive CLI (12/12/2026)
William: «Designer mi pare bloccato, possiamo usare un metodo diverso, come questo?» (video «I Made an Animated
Mascot Using Only Claude and FREE Tools», canale Flyke). Poi «Sì» a installare gli strumenti e far partire la prova.
L'accesso a Rive nel browser **non serve più** per la prova: non aspettarlo.
- **Metodo:** immagine → SVG a livelli con VectorCraft → animazione scritta dall'agente con la Rive CLI (`scene.rml`).
- **Strumenti, installati e verificati dal Director:** `rive` 1.8.0 (già sul Mac, `rive doctor` a posto; non
  aggiornarlo senza chiedere), VectorCraft 0.25.3 in `/Volumes/SSD/Strumenti/VectorCraft/` (app firmata e
  `cli/vectorcraft-cli`). Leggi `rive docs`, `rive samples` e l'`AGENTS.md` che `rive create` scrive.
- **Dove:** progetto Rive nel ramo, `ios/docs/design/T-036-concetto/rive/slo/` (solo sorgenti: `rive.yaml`,
  `scene.rml`, SVG; `build/` fuori dal repo). VectorCraft sempre senza finestra e confinato all'SSD
  (`--automation-read-root` / `--automation-write-root`): niente in `~/Documents`.
- **Cosa fare, in ordine, fermandoti al primo che non regge:**
  1. la cucciola (stadio 3, riferimento di William) di tre quarti in SVG a livelli con nomi (testa, occhi, guance,
     guscio, quattro zampe, coda) e sovrapposizioni, così nulla si stacca muovendosi;
  2. **respiro da ferma** in ciclo, con battito di ciglia;
  3. **passo verso destra** in ciclo, dalla vista di lato (`r3-lato-cammina.jpg`);
  4. se c'è tempo: saluto.
- **Il punto da giudicare:** quanto resta del look «3D super deformed e cute» (D-051) una volta in vettoriale. Prova
  con colori piatti più poche ombre e luci nette; se si perde troppo, prova i pezzi come immagini ritagliate dentro
  Rive e dì quale regge meglio. Metti a confronto fermo immagine Rive e riferimento.
- **Vietato:** `rive login`, `--publish`, `--rev`, `push` (serve l'account di William), piani a pagamento, crediti
  del generatore (sono 0, D-035). Per il file basta `rive <dir> --once` (non firmato).
- **Consegna:** un video corto per animazione (registrazione dell'anteprima o resa senza finestra), in
  `/Volumes/SSD/Temp/NEAT/`, più il confronto; dimmi i percorsi, li mando io a William in chat. Nell'Esito: tempo
  speso, cosa ha retto, cosa no, peso del `.riv`. A fine turno nessuna anteprima o processo acceso.

## Quinto giro: Slo ridisegnata piatta, ferma (12/12/2026)

William ha bocciato il quarto giro («quando si muove fa schifo perché si vedono i pezzi») e rifiutato l'immagine
deformata; vuole «la stessa cosa che fa Duolingo con la sua mascotte». Alla proposta di vederla ridisegnata piatta,
ferma, prima di animarla: «Sì». Decisioni: D-054 (tartaruga), D-055 (femmina, con le ciglia).

**Cosa fare.** Solo disegno fermo, nessuna animazione in questo giro.
- Slo cucciola ridisegnata come un personaggio di Duolingo: prospettiva piatta, poche forme arrotondate (testa e corpo
  una o due forme ciascuno), tinta unita, nessuna ombra dipinta né sfumatura, pochi colori (rosso, nero, bianco, il
  rosa delle guance). Deve restare lei: testa enorme, occhi neri lucidi e bassi, guance, guscio rosso a esagoni,
  quattro zampette. Femmina: ciglia.
- Disegnata per essere animata: ogni parte che si muoverà (testa, guscio, zampe, palpebre, ciglia, bocca) è una forma
  intera a tinta unita che si sovrappone alle vicine senza giunture visibili quando ruota. Zampe dello stesso colore
  piatto della parte a cui si attaccano, o attaccate dietro il guscio.
- Due o tre varianti a confronto, perché William scelga: almeno una con contorno nero e una senza; facoltativa una con
  il rilievo leggero della sfumatura vettoriale di Rive (feathering), se la CLI la permette.
- Ogni variante in tre pose ferme (tre quarti, di lato che cammina, saluto) per far vedere che regge il movimento.

**Consegna.** Una sola immagine di confronto (riferimento di William a sinistra, varianti a destra) e una per variante
con le tre pose, in `/Volumes/SSD/Temp/NEAT/t036-piatta/`; sorgenti in `docs/design/T-036-concetto/piatta/`. Esito in
questo file. Valgono i divieti del quarto giro (niente accesso, pubblicazione, spese).

## Sesto giro: Slo in stile manga, ferma (12/12/2026)

William ha visto le tre varianti piatte e non ne ha scelta nessuna: «E se proviamo a tenere lo stile manga tipo
Dandadan?» È lo stile dell'app di oggi (handoff «Dan Dan Dan», token in `App/Design/MangaTokens.swift`).

**Cosa fare.** Solo disegno fermo, nessuna animazione.
- Slo cucciola, femmina con le ciglia (D-055), disegnata come un personaggio di manga: linea a china nera di spessore
  variabile, bianco e nero con il rosso come unico colore (guscio, guance), ombre a retino o a tratteggio invece di
  sfumature, occhi grandi lucidi da manga. Super deformed e tenera: deve restare la tartaruga del riferimento di
  William, non diventare cupa o spigolosa.
- Colori dai token dell'app, giorno e notte.
- Resta la regola del quinto giro: ogni parte mobile è una forma intera con il suo contorno, che si sovrappone alle
  vicine senza giunture quando ruota. Il retino è una trama ferma dentro la forma, non un'ombra dipinta a cavallo di
  due pezzi.
- Due varianti: una pulita (linea e tinte piatte, retino minimo) e una più carica (retino, tratteggi, linee di
  movimento). Tre pose ciascuna come nel quinto giro, più una prova sulla strada della Home in giorno e in notte.

**Consegna.** In `/Volumes/SSD/Temp/NEAT/t036-manga/`: un confronto (riferimento di William, piatta con contorno del
quinto giro, le due manga), una immagine per variante con le tre pose, una sulla Home giorno e notte. Sorgenti in
`docs/design/T-036-concetto/manga/`. Esito in questo file. Divieti invariati.

## Settimo giro: Slo da fumetto, in piedi (12/12/2026)

William sul sesto giro: «Troppo piatto. Deve sembrare un fumetto. E forse la farei che sta in piedi.»

**Cosa fare.** Solo disegno fermo, nessuna animazione.
- Deve sembrare una vignetta di un manga stampato, non un'icona vettoriale: linea a china viva, con spessore che
  cambia e attacchi a punta; volume dato da ombre nere piene, tratteggio incrociato e retino che seguono la forma
  (sotto la testa, sotto il guscio, lato in ombra); riflessi grandi negli occhi; guscio con rilievo disegnato, non
  esagoni piatti. Tenera e super deformed come il riferimento di William; rosso unico colore.
- In piedi su due zampe: corpo eretto, guscio sulla schiena come uno zaino, due braccia libere (saluto, esultanza),
  due gambe corte per camminare. Testa enorme, ciglia (D-055).
- Da mostrare a confronto: Slo in piedi e Slo a quattro zampe, tutte e due nel nuovo tratto da fumetto, perché William
  scelga la postura. Per quella in piedi: fronte tre quarti, di lato che cammina, saluto, più una vignetta vera
  (riquadro, sfondo a retino o linee cinetiche, eventuale onomatopea) e la strada della Home in giorno e notte.
- Correggere dal sesto giro: occhi più grandi e lucidi; testa bianca anche di notte; zampa del saluto che stacca dal
  guscio.
- Resta il vincolo per animare: ogni parte mobile è una forma intera con il suo contorno e le sue ombre dentro, che si
  sovrappone alle vicine senza giunture. Se il tratto da fumetto lo rende difficile, dirlo nell'Esito.

**Consegna.** In `/Volumes/SSD/Temp/NEAT/t036-fumetto/`: confronto (riferimento di William, manga pulita del sesto
giro, fumetto a quattro zampe, fumetto in piedi), le pose di quella in piedi, la vignetta, la Home giorno e notte.
Sorgenti in `docs/design/T-036-concetto/fumetto/`. Esito in questo file. Divieti invariati.

## Ottavo giro: Slo in piedi animata in Rive, massimo sforzo (12/12/2026)

Aspetto deciso (D-056): `docs/design/riferimenti/slo-tartaruga-in-piedi-william.jpg`. Alla proposta di animarla con
filmati generati William risponde: «Riprova con Rive. Massimo sforzo. Agente Fable che lo fa.»

**Il metro di giudizio è uno solo:** in movimento non si deve vedere nessun pezzo, taglio, buco o bordo, e l'aspetto
deve restare quello dell'immagine di William. Il quarto giro è stato bocciato così: «quando si muove fa schifo perché
si vedono i pezzi». Ha rifiutato a priori anche l'immagine intera deformata «di gomma». Meglio pochi movimenti
perfetti che molti con difetti.

**Indicazioni del Director (da superare se trovi di meglio).**
- Questa immagine ha un contorno nero attorno a ogni parte (testa, braccia, gambe, pancia, guscio, coda): i tagli
  vanno fatti lungo i contorni, tenendo il contorno nel pezzo che sta sopra, così la giuntura coincide con una linea
  che c'è già. Mai un taglio in mezzo a una superficie ombreggiata.
- Ogni pezzo va completato sotto: le zone nascoste (spalla sotto la testa, attacco della gamba sotto la pancia, guscio
  dietro il corpo) vanno ridipinte in Python continuando colore e ombra, così quando il pezzo ruota non compare un
  buco. Attacchi arrotondati e sovrapposti, perno dentro la zona coperta.
- Dentro ogni pezzo, ossa e maglia con pesi solo dove serve una piega morbida (gomito, ginocchio, collo, coda), con
  deformazioni piccole: niente effetto gomma.
- Occhi: palpebre e ciglia vettoriali sopra l'immagine, riflessi che restano; bocca in due o tre forme.
- Animazione da animatore, non da codice: anticipazione, curve di accelerazione, sovrapposizione (testa e coda in
  ritardo sul corpo), peso sul passo, ombra a terra che reagisce. Niente rotazioni lineari da marionetta.
- Controllo severo prima di consegnare: esporta i fotogrammi di ogni animazione, ingrandisci le giunture, cerca
  buchi, doppi contorni, salti. Correggi e ripeti finché non ne trovi più. Guarda anche il video in movimento.

**Animazioni.** `respiro` (ciclo, con ciglia che battono), `passo` verso destra (ciclo, sul posto, con terreno che
scorre per giudicarlo), `saluto`, `esulta`. Macchina a stati con ingressi per passare dall'una all'altra senza scatti.

**Consegna.** In `/Volumes/SSD/Temp/NEAT/t036-rive2/`: un video per animazione, almeno 720 px, su fondo bianco e su
fondo scuro; un foglio con le giunture ingrandite nei fotogrammi peggiori; il peso del `.riv`. Sorgenti in
`docs/design/T-036-concetto/rive/slo-in-piedi/`. Nell'Esito: cosa regge, cosa no, senza abbellire. Se dopo ogni
tentativo un difetto resta, dillo e mostra dov'è.

**Divieti invariati:** niente `rive login`, `--publish`, `--rev`, `push`, `rive update`; nessuna spesa né crediti;
niente sul disco interno; nessun processo lasciato acceso.

## Esito

### Esito (11/12/2026, Designer)
Tre concetti, ognuno con le otto schermate chieste a grandezza iPhone (393×852), più il primo avvio nel preferito.
Pagina unica che si apre sul confronto: https://claude.ai/artifact/YA6xkoxPSijxJGcNrZEQFo (privata, del proprietario).

**I tre concetti**
- **A · La strada di Slo (consigliato).** La giornata è una strada: casa in basso, bandierina in cima. Slo la percorre
  con i passi e lascia dietro la scia rossa. Si apre e si vede dove si è, senza leggere un numero; il resto lo dice
  Slo nel fumetto. Rapporto: si cammina insieme verso un posto.
- **B · Due chiacchiere con Slo.** Slo a tutto schermo e sotto quello che dice, come in una chat, con tre risposte
  pronte da toccare. Lo storico è il diario di Slo, una riga al giorno. Rapporto: una compagnia che ti scrive.
- **C · Il giardino di Slo.** Ogni giorno un seme nel vaso: con i passi diventa germoglio e poi fiore, che va in
  giardino. Il giardino è lo storico. Rapporto: si coltiva qualcosa che resta.

**Consiglio:** A. È l'unico in cui l'immagine è già il camminare e il progresso si capisce senza numeri; scia,
widget e notifiche ne discendono da soli. Da B porterei dentro le risposte pronte da toccare.

**Cosa costa di più (da far stimare al Developer)**
- A: Slo che si muove lungo la curva con la scia; la strada che cambia con l'obiettivo. Medio.
- B: poco disegno ma moltissime frasi, ogni situazione per dieci lingue, più le risposte alle domande. Rischio: sembra
  un assistente che non è.
- C: il più caro. Tante piante, il giardino che si riempie e si conserva, crescite animate; e due crescite insieme
  (Slo e giardino) si fanno concorrenza.
- In comune: Slo in Rive con cinque stadi e gli umori; i due widget; le notifiche con i passi veri del momento
  (**da chiedere al Developer** se si possono leggere i passi senza aprire l'app, altrimenti le frasi delle notifiche
  non possono contenere numeri aggiornati).

**Velocità del tapis roulant:** via dalla Home; proposta: una riga nelle impostazioni («Passo per contare i minuti»,
4 km/h), che serve a Slo per dire i minuti.

**Immagini singole** in `ios/docs/design/T-036-concetto/img/` (JPG 786×1704):
- confronto: `confronto-tre-concetti.jpg` (metà giornata nei tre concetti);
- per ogni concetto `a-`, `b-`, `c-`: `01-mattina`, `02-indietro`, `03-fatto`, `04-sera`, `05-storico`,
  `06-impostazioni`, `07-notifiche`, `08-widget`;
- primo avvio (solo A): `a-09-avvio-1-uovo`, `a-10-avvio-2-slo`, `a-11-avvio-3-salute`, `a-12-avvio-4-obiettivo`.
Sorgenti: `build_schermate.py` (un HTML per schermata in `schermate/`), `scatta.sh` (immagini con Chrome senza
finestra), `build_pagina.py` (pagina), `asset/slo.png` e `asset/slo-notte.png` (Slo del sesto giro ritagliata).

**Limiti**
- Slo è sempre la stessa immagine: gli umori sono accennati con stelline, nuvoletta e «zzz»; di sera ha gli occhi
  aperti. Pose e stadi veri sono da disegnare (lì servirebbero i crediti, o Rive).
- Frasi di esempio, non approvate. Controllate a occhio per il genere, non dal Traduttore.
- Schermate ferme: nessun movimento. Blocco schermo e widget ricostruiti a mano.
- Lo storico mostra la crescita di Slo con una scheda uguale nei tre concetti (cinque gusci): è la parte meno pensata.
- Solo iPhone, solo tema chiaro tranne la sera; niente Dynamic Type né accessibilità.
- Ho guardato tutte le 28 schermate in fogli di controllo; la pagina pubblicata non l'ho riaperta sul telefono.

**Spesa:** nessuna. 0 crediti usati, restano 8 (non riletti: non ho generato nulla). File temporanei cancellati.

### Esito del secondo giro: la strada che scorre (11/12/2026, Designer)
La strada come mondo orizzontale, lungo cinque schermi per giornata. Pagina aggiornata allo stesso indirizzo
(https://claude.ai/artifact/YA6xkoxPSijxJGcNrZEQFo): il secondo giro è in cima, il primo sotto.

**Cosa propongo**
- **Mondo:** Slo cammina verso destra e la schermata la segue (Slo sta a sinistra, così davanti si vede più strada).
  Dietro la scia rossa, davanti la strada tratteggiata. Colline lontane che scorrono a metà velocità.
- **Tappe:** tre, a 25, 50 e 75% dell'obiettivo (con 10.000: 2.500, 5.000, 7.500). All'arrivo: festa piccola, una
  frase di Slo, il gagliardetto della tappa diventa rosso. Nessuna notifica in più: le tre della giornata nominano
  la prossima tappa. Sotto i 4.000 passi di obiettivo, due tappe.
- **Obiettivo che cambia:** le tappe si ricalcolano sulle stesse frazioni; quelle già prese restano prese.
- **Guardare avanti:** fino alla prossima tappa tutto chiaro; oltre, solo sagome grigie (la sorpresa resta). In basso
  una riga piccola mostra sempre tutta la giornata con le tappe. Si torna con «Torna da Slo» o da sola dopo qualche
  secondo senza toccare.
- **Ogni giorno diverso:** cielo secondo l'ora vera; paesaggio per stagione; le tre tappe pescate da un catalogo
  (una dozzina) con ordine deciso dalla data, così app e widget mostrano la stessa strada; piccoli incontri a caso;
  lo stadio di Slo. Il primo giorno è fisso: panchina, fontana, ponte.
- **Storico a sinistra della casa (proposta del Director):** regge, ma in forma corta. Un tratto breve per giorno
  con la sua bandierina (rossa presa, bianca no, sasso per il Jolly); si tocca un giorno e Slo lo racconta. La strada
  intera di ogni giorno passato no: sarebbero cinque schermi a giorno. Mese e numeri restano una schermata a parte.
- **Risposte da toccare (da B):** le ho messe, due sole sotto la scena («Quanto manca?», «Guarda avanti →»).

**Immagini singole** in `ios/docs/design/T-036-concetto/img/`:
- `r2-striscia-giornata.jpg` (3000×1278): la giornata intera, casa → panchina → fontana → ponte → bandierina;
- `r2-01-mattina.jpg`, `r2-02-vicino-tappa.jpg`, `r2-03-arrivo-tappa.jpg`, `r2-04-dito-avanti.jpg`,
  `r2-05-bandierina.jpg`, `r2-06-sera.jpg`, `r2-07-storico.jpg` (786×1704);
- `r2-trascinamento.mp4` (4 secondi, 99 kB): il dito trascina avanti e si torna da Slo.
Sorgente: `build_strada.py` (`python3 build_strada.py video` rigenera anche i fotogrammi).

**Cosa costa di più:** il disegno (catalogo di tappe ed elementi, per quattro stagioni), poi Slo che cammina in
Rive. La camera che segue, la parallasse e le sagome sono lavoro normale. Da chiedere al Developer: widget e app
devono calcolare la stessa strada dalla data.

**Limiti**
- Video finto: fotogrammi fermi montati, 15 al secondo. Mostra lo scorrimento, non l'inerzia del dito né Slo che
  cammina. Montato e non rivisto in movimento: ho guardato tre fotogrammi.
- Slo è sempre la stessa immagine, anche di sera (occhi aperti) e in festa.
- Un solo paesaggio disegnato: stagioni, catalogo delle tappe e incontri sono descritti, non mostrati.
- Di notte le sagome quasi non si vedono sul blu: da ridisegnare.
- Lo storico è una schermata sola; la vista del mese non è rifatta.
- Impostazioni, notifiche, widget e primo avvio sono ancora quelli del primo giro (strada in una schermata).
- La pagina aggiornata non l'ho riaperta sul telefono; il video nella pagina non l'ho provato.

**Spesa:** nessuna. 0 crediti, restano 8 (non riletti). File temporanei cancellati.

### Esito del terzo giro: Slo è una tartaruga (11/12/2026, Designer)
Scheda del personaggio fatta sempre con l'immagine di William allegata al generatore, e strada rifatta con la
tartaruga. Pagina aggiornata allo stesso indirizzo (https://claude.ai/artifact/YA6xkoxPSijxJGcNrZEQFo): il terzo
giro è in cima, lumaca e primi giri sotto come storia.

**Scheda del personaggio** (in `ios/docs/design/T-036-concetto/img/`)
- `r3-stadi.jpg`: i cinque stadi. Uovo a pois rossi che si schiude; appena nata, guscio molle rosa senza piastre;
  cucciola (il riferimento); ragazza, guscio più grande e scuro con bordo chiaro; adulta, guscio a cupola con bordo
  nero. Testa grande a ogni stadio, nessun collo lungo.
- `r3-lato-cammina.jpg`: di profilo verso destra, tre pose del passo a quattro zampe.
- `r3-umori.jpg`: contenta, fiera, assonnata, un po' giù, festa, saluto, ritirata nel guscio.
- `r3-lato-in-piedi-scartata.jpg`: primo tentativo della vista di lato, venuto su due zampe. Scartato, tenuto solo
  per confronto (non è in pagina).

**Sulla strada**
- `r3-striscia-giornata.jpg`, `r3-02-vicino-tappa.jpg`, `r3-03-arrivo-tappa.jpg`, `r3-06-sera.jpg` (i tre chiesti),
  più `r3-01-mattina.jpg`, `r3-04-dito-avanti.jpg`, `r3-05-bandierina.jpg` e il video `r3-trascinamento.mp4`.
- **Al posto della scia: orme rosse** sulla strada già fatta. Alternativa: strada colorata di rosso come prima, più
  leggibile da lontano ma meno da tartaruga. Lo storico (`r2-07-storico.jpg`) non è rifatto: lì non c'è Slo, ma la
  linea rossa andrebbe cambiata in orme.
- **Sistemato:** di notte le sagome sono chiare e si vedono; lo sguardo in avanti parte dallo stesso momento del
  video (4.400 passi) e mostra la fontana a colori e tutto il resto in sagoma.
- Pose ritagliate per le schermate in `asset/tarta-*.png` (giorno e `-notte`), da `cut.py` non conservato: sono
  ritagli delle tavole, non pezzi per Rive.

**Limiti**
- La tartaruga ha ombre morbide e volume; il mondo attorno è a linea piatta. Insieme reggono, ma lo stile del
  paesaggio andrà avvicinato a lei (o viceversa): da decidere.
- «Un po' giù» è venuta triste, con le sopracciglia in giù: per il tono (D-049) la rifarei più neutra.
- L'adulta ha il bordo nero del guscio, la ragazza quello chiaro: sono scelte del generatore su mia indicazione,
  non di William.
- Le tre pose del passo non sono un ciclo vero: bastano per capire la vista, non per animare.
- La versione notte è la stessa immagine tinta d'azzurro con un bordo chiaro, non un disegno notturno.
- Video finto come nel secondo giro; non rivisto in movimento (un fotogramma guardato). Pagina non riaperta sul
  telefono.
- Impostazioni, notifiche, widget e primo avvio sono ancora quelli del primo giro, con la lumaca.

**Spesa del terzo giro:** saldo riletto prima di generare: 8 crediti. Spesi 8 (4 immagini: stadi, lato in piedi,
umori, lato a quattro zampe). **Restano 0** (calcolati). Nessun acquisto. Per altre pose serve che generi William
con lo stesso riferimento.

**Rive:** non ho controllato se l'accesso è stato fatto; la prova viene dopo questo giro.

### Prova di Rive con la tartaruga (11/12/2026, Designer)
William ha fatto l'accesso nel pannello Browser della mia sessione. Fatta in circa dieci minuti, piano gratuito,
senza acquisti né modifiche all'account. **Riuscita fino all'esportazione; il file `.riv` non è arrivato su disco.**

**Cosa ho fatto** (file «Untitled» nei file personali dello spazio NEAT, `editor.rive.app/file/untitled/2791534`)
- **Importazione:** un SVG a pezzi della tartaruga disegnato a mano per la prova (testa con occhi, guancia e bocca,
  guscio, corpo, due zampe, coda: è una versione semplificata, non il personaggio di William). Rive lo importa
  tenendo i gruppi con i loro nomi: `testa`, `guscio`, `corpo`, `zampa-davanti`, `zampa-dietro`, `coda`.
- **Riposo:** una linea del tempo di un secondo in ciclo, la testa sale di 12 punti e torna (tre chiavi).
- **Macchina a stati:** creata da Rive in automatico (Entry → Timeline 1); aggiunto un ingresso numerico `stadio`.
  L'ingresso esiste ma non pilota ancora nulla.
- **Esportazione:** menu → Export → For Runtime (.riv) è disponibile nel piano gratuito. Ho premuto «Export your
  Rive file», ma dal browser interno il download non è arrivato in nessuna cartella. Per avere il file: William
  apre quel file in Rive e fa lo stesso menu dal suo browser.

**Cosa dice Rive sul piano gratuito** (testo della finestra di esportazione e voci del menu)
- Il `.riv` funziona ovunque gratis con i runtime open source; **con il piano gratuito resta la schermata iniziale
  con il marchio Rive**, che si toglie solo passando a un piano a pagamento.
- Con «Upgrade» accanto: cronologia delle revisioni, esportazione di backup, URL da incorporare, pubblicazione di
  librerie e sul Marketplace, creare un progetto.
- Alla creazione del file Rive offre anche una costruzione fatta dal suo agente («A free kickstart is available»):
  non l'ho usata.

**Cosa serve al Developer:** il runtime Rive per iOS (pacchetto Swift open source), il file `.riv` nel progetto, il
nome della macchina a stati e degli ingressi (`stadio`, più umore e notte quando ci saranno). Da verificare con
lui: peso del pacchetto, e come si comporta la schermata con il marchio dentro un'app.

**Limiti**
- Non ho visto l'animazione girare: non ho premuto Play. Le tre chiavi ci sono, il ciclo è impostato.
- Niente ossa né deformazioni: ho mosso un gruppo intero. Legare davvero i pezzi resta da provare.
- La tartaruga vera è un'immagine: per Rive va ridisegnata a pezzi vettoriali (o importata come immagini separate).
- L'editor è tutto disegnato su tela: lo guido con clic a coordinate, lento e impreciso (un valore sbagliato a
  22.208, corretto). Per il lavoro vero serve una persona su Rive, o il suo agente.
- File di prova lasciato com'è, non rinominato e non condiviso.

### Esito del quarto giro: Slo animata con la Rive CLI (12/12/2026, Designer)
**Riuscito: tutti e quattro i passi reggono**, senza account Rive e senza crediti. Slo respira, batte le ciglia,
saluta e cammina; il file `.riv` pesa 20 kB. Tempo: circa un quarto d'ora di lavoro di macchina (00:15–00:27),
quasi tutto per leggere `rive docs` e scrivere il generatore.

**Cosa c'è** (in `ios/docs/design/T-036-concetto/rive/`)
- `slo/`: progetto Rive tutto vettoriale. Due tavole da 600×600 in un file: **`Slo`** (tre quarti: `respiro` in
  ciclo di 3 s, `ciglia` ogni 4 s, `saluto`) e **`SloCammina`** (di lato: `passo` in ciclo di 1,2 s più le ciglia).
  Il saluto parte dal dato `saluta` (vero/falso) del view model `Slo`: è l'ingresso che userà il Developer.
- `slo-foto/`: variante «pezzi come immagini». La testa ritagliata dal riferimento di William sopra il corpo, con
  palpebre vettoriali: solo respiro e ciglia.
- `build_slo.py` scrive insieme `scene.rml` e i due SVG a livelli (`slo-tre-quarti.svg`, `slo-lato.svg`: testa,
  occhi, guance, guscio, quattro zampe, coda, con le sovrapposizioni); `taglia_foto.py` e `build_foto.py` fanno la
  variante a immagini; `scatta.sh` monta i video dai fermi immagine di `rive --screenshot --advance`.

**Il punto da giudicare: quanto resta del look** (`img/r4-confronto-riferimento-rive.jpg`, `img/r4-confronto-lato.jpg`)
- **Vettoriale:** restano la testa enorme, gli occhi lucidi, le guance, i colori e il contorno nero; il volume c'è
  con sfumature radiali e un lucido sfumato. **Si perdono** l'ombreggiatura morbida, il retino, il rilievo delle
  piastre e le pieghe del corpo: è più «adesivo» che «3D». Le forme sono a occhio dal riferimento, non identiche
  (guscio più liscio, piastre semplificate).
- **Pezzi ritagliati:** il look è quello di William, identico, e respiro e ciglia funzionano. Ma si muove solo la
  testa: per zampe e passo ogni pezzo va ritagliato e va ridipinto quello che sta dietro (lì servono crediti o mano).
- **Quale regge meglio:** per l'aspetto i ritagli; per il movimento il vettoriale. Proposta: vettoriale rifinito da
  una mano sul riferimento, oppure ritagli per le pose ferme e vettoriale solo per il passo. Decide William.

**Cosa ha retto**
- La CLI da sola: `rive create`, `--verify`, `inspect`, `--screenshot`, `--once`. Nessun `login`, `push`, `--publish`.
- I pezzi con le sovrapposizioni: in nessuna delle quattro animazioni si stacca qualcosa.
- L'ingresso `saluta`: provato con `--data=saluta=true`, torna al respiro a fine saluto.
- Peso: `slo.riv` **19.774 byte** (due tavole, cinque animazioni); `slo-foto.riv` **122.137 byte** (due immagini).

**Cosa non ha retto, o non è come nel video**
- **VectorCraft non fa i livelli per pezzo.** Il ricalco automatico del riferimento dà 533 tracciati raggruppati
  per colore (635 kB), fedele da fermo ma non animabile. L'ho usato per quello e per controllare l'SVG.
- **La Rive CLI non importa SVG:** la scena si scrive in RML. Per questo SVG e RML escono dallo stesso generatore.
- Il `.rev` da aprire nell'editor di Rive chiede l'accesso (`--rev`): non fatto. Chi rifinisce lavora sui sorgenti.

**Limiti**
- Video montati da fermi immagine a 30 al secondo: ho guardato i fotogrammi, non i video in movimento.
- Il passo è sul posto, con zampe rigide che ruotano dall'anca (niente ginocchio); non c'è il terreno che scorre.
- Nel saluto la zampa lontana esce da dietro il petto: funziona, ma è una zampa, non un braccio.
- Variante a immagini: lo sfondo bianco è dentro l'immagine del corpo; nel battito resta visibile la piega dell'occhio.
- Solo cucciola, solo giorno; nessuno stadio, umore o notte.
- **Da verificare con il Developer:** che il runtime iOS carichi il `.riv` non firmato di `--once` (non ha script),
  la versione minima per view model e sfumati, e la schermata con il marchio del piano gratuito. Non provati.

**Consegna** (in `/Volumes/SSD/Temp/NEAT/t036-rive/`, da cancellare dopo l'invio)
- `respiro.mp4` (12 s), `saluto.mp4` (4 s), `passo.mp4` (4 s): vettoriale;
- `respiro-foto.mp4` (12 s): pezzi ritagliati;
- `confronto-riferimento-rive.jpg`, `confronto-lato.jpg` (anche in `img/` come `r4-…`).

**Spesa:** nessuna. 0 crediti, nessun accesso, nessuna pubblicazione. Nessun processo acceso.


### Esito del quinto giro: Slo piatta, ferma (12/12/2026, Designer)
Slo ridisegnata da zero a forme piatte: tre varianti, ognuna in tre pose. Nessuna animazione, nessuna spesa.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t036-piatta/`, copie in `ios/docs/design/T-036-concetto/img/r5-*.jpg`)
- `confronto-riferimento-piatta.jpg`: da sinistra il riferimento di William, poi **1** con contorno nero, **2** senza
  contorno, **3** senza contorno con rilievo morbido. Le immagini non hanno scritte: l'ordine è questo.
- `slo-piatta-contorno.jpg`, `slo-piatta-senza.jpg`, `slo-piatta-rilievo.jpg`: tre quarti, di lato che cammina, saluto.

**Com'è costruita**
- Testa: una forma sola. Guscio: una forma rossa più le piastre a esagono ritagliate dentro. Zampe: quattro capsule
  uguali, perno in alto, infilate dietro il guscio; le due lontane di un tono più scuro. Pancia e coda: una forma
  ciascuna. Occhi neri con una luce, tre ciglia per occhio, guance rosa, bocca.
- Le tre pose usano **gli stessi pezzi**, solo spostati e ruotati sul loro perno: il saluto è la zampa davanti ruotata
  di 166°, il passo sono le quattro zampe a ±24°. È la prova che ruotando non si aprono giunture.
- Sei colori: rosso, rosso scuro (fughe del guscio), crema, crema scura, rosa, nero. Bianco solo nella luce
  dell'occhio.
- Rilievo (variante 3): la sfumatura vettoriale di Rive (feathering) **funziona dalla CLI**. Ogni macchia è ritagliata
  dentro il suo pezzo e si muove con lui, quindi non crea tagli tra un pezzo e l'altro.

**Il mio parere**
- La 2 (senza contorno) è la più vicina a Duolingo e la più pulita da animare. Sul bianco della pagina regge solo
  perché la testa è crema e non bianca: è il prezzo di togliere il contorno.
- La 1 tiene il nero del riferimento e dell'app; costa che dove due pezzi si sovrappongono si vede una riga nera
  (zampa sul guscio, pancia). Ferma va bene, in movimento le righe si incrociano.
- La 3 recupera un po' di volume, ma è la meno «Duolingo» e la più pesante da rendere.

**Cosa si perde rispetto al riferimento:** il volume 3D, le dita delle zampe, il piastrone disegnato, il bordo del
guscio, i riflessi negli occhi. La testa non è più bianca. Resta lei per sagoma: testa enorme, occhi bassi, guance,
guscio rosso a esagoni.

**Limiti**
- La guida di illustrazione di Duolingo (design.duolingo.com/illustration) oggi rimanda all'indice del blog: non
  l'ho potuta leggere. Ho letto solo l'articolo sullo «shape language» (poche forme, meno dettagli possibili, sagoma
  leggibile, forme tonde). Regole su contorni, ombre e costruzione dei personaggi: non verificate sulla fonte.
- Il saluto è la zampa alzata sopra il guscio: davanti alla testa, senza contorno, crema su crema non si vedrebbe.
- Solo cucciola, solo giorno, solo sfondo bianco. Niente palpebre chiuse né altri umori.
- Controllo: `rive --verify` 0 errori, `rive inspect` senza problemi; guardate tutte e nove le tavole. Non provato
  in movimento (non era chiesto) né sul runtime iOS.

**Sorgenti** in `ios/docs/design/T-036-concetto/piatta/`: `build_piatta.py` (scrive `slo-piatta/scene.rml`, 9 tavole,
e i 9 SVG a livelli in `svg/`), `scatta.sh` (rende e monta le immagini). Il `.riv` non è nel ramo: `rive slo-piatta
--once`, 50 kB con le nove tavole. Tempo: circa dieci minuti. Nessun processo acceso; file temporanei cancellati.

### Esito del sesto giro: Slo in stile manga, ferma (12/12/2026, Designer)
Slo ridisegnata a china con il rosso come unico colore: due varianti, tre pose ciascuna, più la strada della Home in
giorno e notte con i colori dei token. Nessuna animazione, nessuna spesa.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t036-manga/`, copie in `ios/docs/design/T-036-concetto/img/r6-*.jpg`)
- `confronto-riferimento-piatta-manga.jpg`: da sinistra il riferimento di William, la piatta con contorno del quinto
  giro, la manga **pulita**, la manga **carica**. Le immagini non hanno scritte: l'ordine è questo.
- `slo-manga-pulita.jpg`, `slo-manga-carica.jpg`: tre quarti, di lato che cammina, saluto.
- `slo-manga-home.jpg`: sopra giorno, sotto notte. È solo la scena (strada, colline, sole o luna, bandierina, orme
  rosse), senza testi né comandi della Home.

**Com'è fatta**
- **Linea di spessore variabile:** ogni pezzo è la sua forma con un contorno sottile, sopra la stessa forma in nero
  spostata in basso a destra. La linea viene fine in alto a sinistra e grossa in basso a destra, e ogni pezzo resta
  una forma intera con il suo contorno.
- **Retino:** punti a 45° ritagliati dentro il loro pezzo, più grossi verso l'ombra. Nella pulita solo sul guscio e
  negli occhi; nella carica anche su testa, bordo del guscio e zampe lontane, con i trattini sulle guance, l'ombra a
  tratteggio a terra e le linee di movimento.
- **Occhi da manga:** neri, due luci, retino chiaro in basso, palpebra spessa e tre ciglia a punta.
- **Rilievi del Director corretti:** testa bianca; zampe più larghe al piede con due dita accennate; bordo del guscio
  come pezzo a sé; di lato la bocca sta dentro il muso.
- **Notte:** Slo resta chiara (il suo bianco è la china della notte, E2EAFF) e le sue linee prendono il blu della
  carta; il rosso è quello della notte (FF3B30). È una mia scelta: l'alternativa è Slo blu con le linee chiare.
- Le tre pose usano gli stessi pezzi ruotati sul perno, come nel quinto giro.

**Il mio parere:** la pulita per Slo, la carica solo per i momenti (festa, corsa). Il retino sulla testa sporca il
viso da piccola; a grandezza di Home, invece, la carica regge bene.

**Cosa non va ancora**
- Le ciglia sono tre punte rigide: da vicino sembrano spine più che ciglia.
- Il bordo del guscio di tre quarti si legge poco: sembra una seconda gobba rossa più che un orlo.
- Niente piastrone disegnato e niente riflessi morbidi: del riferimento restano sagoma, occhi, guance e guscio.
- «Dandadan» lo interpreto dai token e dalla descrizione del compito (china, retino, linee di movimento): non ho
  confrontato le illustrazioni vere della Home dell'app.
- **Peso:** ogni punto del retino è un oggetto. Il file con le otto tavole pesa 588 kB (quello piatto 50 kB). Per
  l'app il retino va fatto in un altro modo (una trama sola ripetuta, o molti meno punti): da vedere con il
  Developer prima di animare.
- Solo cucciola. Non provata in movimento né sul runtime iOS. Controllo: `rive --verify` 0 errori, `rive inspect`
  senza problemi; guardate tutte e otto le tavole.

**Sorgenti** in `ios/docs/design/T-036-concetto/manga/`: `build_manga.py` (scrive `slo-manga/scene.rml` e i sei SVG
a livelli in `svg/`), `scatta.sh`. Il `.riv` non è nel ramo: `rive slo-manga --once`. Nessun processo acceso; file
temporanei cancellati.

### Esito del settimo giro: Slo da fumetto, in piedi (12/12/2026, Designer)
Slo ridisegnata con un tratto da fumetto stampato, in piedi e a quattro zampe a confronto, più una vignetta e la
strada della Home in giorno e notte. Nessuna animazione, nessuna spesa.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t036-fumetto/`, copie in `ios/docs/design/T-036-concetto/img/r7-*.jpg`)
- `confronto-riferimento-manga-fumetto.jpg`: da sinistra il riferimento di William, la manga pulita del sesto giro,
  il fumetto **a quattro zampe**, il fumetto **in piedi**. Le immagini non hanno scritte: l'ordine è questo.
- `slo-fumetto-in-piedi.jpg`: tre quarti, di lato che cammina, saluto.
- `slo-fumetto-vignetta.jpg`: riquadro, linee cinetiche, Slo che esulta a occhi chiusi, onomatopea.
- `slo-fumetto-home.jpg`: sopra giorno, sotto notte, con Slo in piedi che cammina. Solo la scena, senza testi.

**Cosa cambia nel tratto**
- **Pennellate:** ogni segno a china parte a punta, ingrossa e torna a punta (piastre del guscio, ciglia, bocca,
  tratteggi, linee di movimento). Il contorno dei pezzi resta fine in alto a sinistra e grosso in basso a destra.
- **Neri pieni:** falce nera sul lato in ombra del guscio, ombra nera del mento sul busto e sotto il guscio sulla
  pancia.
- **Tratteggio che segue la forma:** un ventaglio di pennellate dal bordo verso dentro, su testa, busto, zampe; a
  terra un'ombra tutta a tratteggio.
- **Guscio in rilievo:** ogni piastra ha il suo colpo di luce bianco e tre graffi d'ombra; retino solo nel passaggio
  tra rosso e nero; bordo tutto intorno.
- **Occhi:** più grandi, con tre luci, un filo di luce in basso, palpebra spessa, ciglia curve e sopracciglio.
- **Corretti dal sesto giro:** testa bianca anche di notte; nel saluto il braccio esce di fianco alla testa, sulla
  carta bianca, lontano dal guscio; di lato la bocca è dentro il muso.

**Postura in piedi:** testa enorme, busto piccolo con il piastrone disegnato, guscio sulla schiena, due braccia e
due gambe corte. Le braccia libere danno saluto ed esultanza senza trucchi; a quattro zampe il saluto resta
forzato. In piedi però il guscio si vede poco (un terzo, dietro la schiena) e Slo sembra meno tartaruga.

**Vincolo per animare: regge, con due avvertenze**
- Ogni pezzo ha forma, contorno e ombre ritagliate dentro di sé: nessuna ombra sta a cavallo di due pezzi, e le pose
  sono gli stessi pezzi ruotati sul perno.
- Le ombre sono disegnate per una luce fissa in alto a destra: se un pezzo ruota molto (il braccio del saluto fa
  128°), il suo lato grosso e il suo tratteggio ruotano con lui e la luce non torna. Per i gesti ampi servirà una
  seconda versione del pezzo, o tratteggio solo sui pezzi che ruotano poco.
- L'ombra del mento sta sul busto: se la testa si sposta molto, l'ombra non la segue.

**Cosa non va ancora**
- Il tratteggio incrociato vero (archi più trattini) sul viso sembrava una cucitura: l'ho tolto e ho lasciato il
  ventaglio. Incrociato non c'è da nessuna parte.
- Il tratto è «vivo» per regola, non per mano: tutte le pennellate hanno lo stesso profilo. Da vicino si vede che è
  costruito. Per un fumetto vero servirebbe il disegno a mano (o il generatore, che oggi è a 0 crediti).
- L'onomatopea «ドン!!» è un segnaposto disegnato a pennellate: parola e lingua sono da decidere (e da far vedere al
  Traduttore).
- Nella Home le colline e il cielo sono ancora quelli del sesto giro, più piatti di Slo.
- Peso: 700 kB con le sette tavole, quasi tutto per retino e pennellate. Da ridurre con il Developer prima di
  animare.
- Solo cucciola. Non provata in movimento né sul runtime iOS. Controllo: `rive --verify` 0 errori, `rive inspect`
  senza problemi; guardate tutte e sette le tavole.

**Sorgenti** in `ios/docs/design/T-036-concetto/fumetto/`: `build_fumetto.py` (usa i pezzi comuni di
`../manga/build_manga.py`; scrive `slo-fumetto/scene.rml` e quattro SVG a livelli in `svg/`), `scatta.sh`. Il `.riv`
non è nel ramo: `rive slo-fumetto --once`. Nessun processo acceso; file temporanei cancellati.

### Esito dell'ottavo giro: Slo in piedi animata in Rive (13/12/2026, Designer)
L'immagine di William è montata in Rive senza ridisegnarla: dieci pezzi tagliati lungo i contorni neri, ogni zona
nascosta ridipinta sotto, quattro animazioni e una macchina a stati. Nessuna spesa, nessun comando Rive vietato.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t036-rive2/`)
- `slo-respiro-*.mp4`, `slo-passo-*.mp4`, `slo-saluto-*.mp4`, `slo-esulta-*.mp4`: un video per animazione, 900 × 1170,
  60 fotogrammi al secondo, `-bianco` su fondo bianco e `-scuro` sul blu notte dell'app (0E1430).
- `slo-passaggi-*.mp4`: la macchina a stati vera, da fermo → passo → saluto mentre cammina → fermo → esulta.
- `giunture-ingrandite.png`: collo, spalle, gambe e coda ingranditi nei fotogrammi più tirati, poi i tre difetti
  rimasti (sotto, con il numero di fotogramma).
- `slo-in-piedi.riv`: **526.507 byte (514 kB)**, immagini comprese (dodici WebP, 464 kB).

**Come comandarla:** tavola `Slo` 1200 × 1560, macchina a stati `Slo`, ingressi `cammina` (interruttore: passo o
respiro), `saluta` e `esulta` (scatti: una volta, poi si torna allo stato di prima). I passaggi sfumano in 120-320 ms.

**Cosa regge**
- **Nessun buco né taglio nei pezzi.** Controllo automatico su tutti i 1.770 fotogrammi ripresi, su bianco e su scuro
  (dove i due differiscono si vede il fondo): `respiro` e `passo` puliti; le sole trasparenze sotto la figura sono i
  segni del terreno che scorre, semitrasparenti per disegno.
- **Giunture:** collo, spalle, anche e coda restano chiuse in tutte le pose usate; i perni stanno sotto la parte che
  copre, i contorni dei pezzi coincidono con le linee dell'immagine. Si vede nel foglio delle giunture.
- **Movimento:** anticipazione, curve morbide, testa e coda in ritardo sul corpo, ombra a terra che si stringe quando
  Slo salta. Il salto di `esulta` segue la fisica del baricentro: nessuno scatto allo stacco né all'atterraggio
  (differenza tra fotogrammi che sale e scende liscia).
- **Battito di ciglia:** l'occhio si chiude in una riga nera piena (un velo scuro copre i riflessi), riapre pulito.

**Cosa non regge (difetti rimasti, visibili nel foglio delle giunture)**
- **Fessura tra braccio lontano e guancia.** Quando il braccio destro (lontano) sale o scende, per **un fotogramma** il
  suo contorno passa accanto a quello della guancia e tra i due si vede uno spicchio di fondo lungo 15-50 px e largo
  1-3 px: `esulta` fotogrammi 45 e 115, `saluto` 49 e 136. Con il braccio fermo in alto resta una punta di 2-7 px
  nell'angolo tra braccio e guancia (`saluto` 56-131). Non è un buco nei pezzi ma fondo vero tra due parti separate;
  a velocità normale non l'ho visto, ingrandito sì.
- **Ciglia a occhio chiuso.** Con l'occhio destro chiuso, la ciglia che sporge dalla testa diventa un filo sottile che
  supera il contorno di circa 20 px (`respiro` 105-107, e in ogni battito). Su scuro si vede appena.
- **Battito a schiacciamento:** la palpebra non scende come una tendina, l'occhio si appiattisce in una riga dritta.
- **Bocca:** non ha forme diverse, resta quella dell'immagine. **Ossa e maglia** non usate: solo pezzi rigidi che si
  sovrappongono (meno pieghe, ma nessun effetto gomma).
- **Escursioni limitate:** braccio lontano non oltre l'orizzontale, braccio vicino solo all'indietro (in avanti
  comparirebbe un doppio contorno sul bordo del guscio), gambe di pochi gradi. I limiti sono in `anima.py` e il
  montaggio rifiuta animazioni che li superano.
- I video non li ho visti scorrere: li ho controllati fotogramma per fotogramma (sono fatti con gli stessi fotogrammi).

**Sorgenti** in `ios/docs/design/T-036-concetto/rive/slo-in-piedi/` (`LEGGIMI.md` spiega file e comandi; la scena Rive
è `scena/scene.rml` in formato testo). Il `.riv` non è nel ramo: `rive scena --once`. Nessun processo acceso.
