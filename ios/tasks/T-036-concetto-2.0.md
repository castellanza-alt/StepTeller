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
