# T-057 · Apertura sempre visibile in TestFlight, poi i ritocchi di T-056 (2.0)

Director, 24/12/2026. **Developer**, poi QA. Ramo `task/T-057-ritocchi`, da `task/T-054-primo-avvio` (63e32d4). Fonte: William sulla 1.264.1, D-076.

## A. Subito (non dipende dai disegni)
1. **L'apertura «ora la nuova faccia si chiama Slo» a ogni avvio, solo in TestFlight.** William: «finché in test flight lo voglio vedere ogni volta. Quando invece andremo in produzione lo vedremo solo la prima volta».
   - A ogni **avvio da zero** dell'app installata da TestFlight parte il percorso di chi usa già NEAT (`.existing`), con l'entrata di Slo in primo piano. Non al rientro dal secondo piano, non aprendo da una notifica o da un widget.
   - «Salta» c'è dall'inizio. **Rivederla non deve cambiare niente**: nome, modo di rivolgersi, obiettivo, avvisi, serie e Jolly restano quelli, e i campi si trovano già compilati. Le feste aspettano la fine, come in T-054.
   - TestFlight o App Store si riconosce **mentre l'app gira**, non con un'opzione di compilazione: la build che va nello store è la stessa provata in TestFlight. Va deciso prima di disegnare la prima schermata, senza rete e senza richieste di accesso.
     In caso di dubbio l'app si comporta come nello store. Leggere la documentazione di Apple: `AppTransaction` risponde dopo, la ricevuta di prova (`sandboxReceipt`) subito ma è segnata come superata.
   - Nello store: una volta sola, come adesso. Con i test sulla regola e un argomento di prova in Debug per vedere tutti e due i casi.
2. **Il solito nel widget, solo i dati.** Il widget dovrà dire «{n} meno del solito», «{n} più del solito» o «Come al solito», con la stessa regola di Slo (metà centrale dei giorni, almeno 500 passi). Oggi il conto sta in `UsualFile`, che il widget non legge.
   Renderlo leggibile al widget restando sul telefono, fuori dai backup e protetto a telefono bloccato; se non si può leggere, la riga non c'è. Nessuna grafica finché William non ha scelto.
3. **La fascetta in basso manca quando Slo dice già i minuti all'obiettivo** (frasi 11 e 27, e 4 e 5 quando {dove} è «all'obiettivo»). Con le altre frasi resta: Slo di solito parla del prossimo quarto o del solito, non dell'obiettivo.
   Nel fumetto e nella fascetta mai due conti diversi per la stessa cosa. Quando manca, il resto non si sposta.

## B. Home B e widget 2 (scelti da William il 24/12: «home farei B, widget farei 2»)
Bozze in `/Volumes/SSD/Temp/NEAT/t056/`, specifica in `ios/docs/design/T-056-ritocchi.md` sul ramo `design/T-056-ritocchi`; i disegni nascono da `home.py` e `widget.py` lì accanto, le misure sono già dentro.
1. **In alto:** via targa, bandiera e fascetta. Fiamma col numero dei giorni, carta con la stella e numero dei Jolly, solo segni e numeri. A zero, fiamma e carta grigie. Vale anche a 365 giorni e 12 Jolly.
   Senza parole a schermo, VoiceOver le deve dire: `st.streak.vo` e i Jolly come adesso. Gli stati della fascetta («Ancora all'inizio», «Quasi a metà»…) si tolgono dai testi se non servono altrove.
2. **In basso:** «{min} minuti di camminata all'obiettivo», con la regola del punto A3. A obiettivo raggiunto resta «Obiettivo raggiunto!».
3. **Widget piccolo e medio:** fondo blu, blu notte col telefono scuro; numero col bordo; Slo da vicino con la sciarpa; una riga sola. Niente paesaggio, stradina, barra né «su 10.000». Le immagini di `LiveActivity/Sfondi` che non servono più
   si tolgono dall'app. Versioni trasparente e colorata comprese. I widget della schermata di blocco non cambiano.
   La riga: raggiunto → «Obiettivo raggiunto!»; altrimenti il confronto; se il solito non c'è, nessuna riga; senza dati «Apri NEAT». «{n} meno del solito» si dice anche quando supera i passi che mancano: qui Slo non chiede di camminare.

**Testi nuovi** (approvati da William con le bozze; il Traduttore li mette nel foglio, ramo `lang/T-057-testi`, il Developer lo unisce nel suo ramo e lancia `cataloghi.py`):
| Chiave | Italiano | Dove |
|---|---|---|
| `home.togo.walk` | {min} minuti di camminata all'obiettivo (1: {min} minuto di camminata all'obiettivo) | Home, in basso |
| `w.usual.less` | {n} meno del solito | widget |
| `w.usual.more` | {n} più del solito | widget |
| `w.usual.level` | Come al solito | widget |

**Prove:** iPhone e SE, tre luci, italiano, tedesco e giapponese, testo grande; widget veri sulla Home del telefono, chiaro, scuro, trasparente e colorato. Immagini in `t057/`: una della Home e una dei widget pronte per William.

## C. Deciso dal Director il 24/12, dopo la parte B (49438e9)
1. **Il confronto a telefono bloccato: sì, si salva il solo risultato.** Il telefono sta quasi sempre in tasca bloccato: senza, William non troverebbe la riga che ha chiesto. Si salva accanto all'ultimo conteggio dei passi: stesso momento, stessa
   durata (2 ore, e mai oltre la mezzanotte), stessa protezione; si toglie quando non vale più. Il solito ora per ora resta protetto e fuori dai backup. Il numero dei passi e il confronto sono sempre della stessa lettura.
2. **Francese più corto** in `w.usual.less`: il Traduttore lo cambia su `lang/T-057-testi`, il Developer lo unisce.

## Consegna
PR in bozza sopra la #86, riga nel CHANGELOG, `swift test`, Debug e Release. Un video dell'apertura rivista due volte di seguito in `/Volumes/SSD/Temp/NEAT/t057/`. Dire che cosa si potrà vedere solo nella build di TestFlight.
Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
### Parte A (accettata)
Developer, 24/12/2026. Nessun testo nuovo.

1. **Apertura a ogni avvio, solo in TestFlight.** Il riconoscimento usa il nome della ricevuta (`sandboxReceipt`) e l'assenza del profilo di sviluppo nell'app: risposta immediata, senza rete né richieste.
   Se qualcosa non torna, l'app si comporta come nello store. Regola in `Sources/StepTellerCore/Opening.swift`, con i test. In Debug: `-stepteller.debugTestFlight 1` (come da TestFlight) o `0` (come dallo store).
   Apple segna la ricevuta come superata e non documenta quel nome: lo riportano gli sviluppatori. L'alternativa ufficiale (`AppTransaction`) risponde dopo e può volere la rete.
   | Prova (dati finti dell'app) | Risultato |
   |---|---|
   | Due avvii da zero di fila, SE (video) | due aperture; «Salta» dall'inizio; nome e scelta già compilati |
   | Dati prima e dopo, iPhone | nome, modo di rivolgersi e obiettivo uguali |
   | Come dallo store | dritto alla Home |
   | Uscire e rientrare | non torna |
   | App chiusa, tocco sul widget piccolo o medio, o su una notifica | dritto alla Home, l'apertura non si vede mai |
   | Obiettivo già raggiunto | la festa parte dopo l'apertura; all'avvio seguente non torna |
   | 25 dicembre, app chiusa a metà apertura | alla riapertura il regalo c'è, poi la festa; dopo non torna |
2. **Il solito per il widget.** `solito.json` sta nella cartella comune ad app e widget: escluso dai backup, con protezione completa a telefono bloccato. Il widget usa la stessa funzione di Slo (`Usual.standing`).
   Provato con il widget vero: 1.000 passi, per Slo e per il widget «3.000 meno del solito»; senza il file, niente. Il dato è in `WidgetSnapshot.standing` e nessuno lo disegna.
   Vale solo per un conto letto in quel momento: con un numero vecchio, o più tardi senza una nuova lettura, la riga non c'è.
3. **Fascetta.** Manca con le frasi 11 e 27 e con la 4 quando dice «all'obiettivo»; lascia il posto vuoto e il resto non si sposta. La 5 non arriva mai a dire «all'obiettivo».
   «Ancora 1.700 passi e siamo all'obiettivo» dice passi e non minuti: lì la fascetta resta. Con il testo molto grande manca la seconda riga della carta. Visto su iPhone e SE.

**Trovato e corretto, fuori dal compito:** con l'app chiusa, toccare una notifica la faceva chiudere dopo 2 secondi (2 volte su 2, nel simulatore con iOS 27). Il codice c'era dalla 1.2, quindi può riguardare anche la versione nello store.
Con l'app già aperta non succedeva. Causa in `App/NotificationRouter.swift`: la risposta a iOS partiva dal thread sbagliato. Dopo la correzione, 2 prove su 2 aprono la Home. Commit a parte, 917e8f9.

**Prove:** 215 test, Debug e Release compilano. Revisione indipendente: nessun difetto bloccante. Il più serio era il regalo di Natale, che si poteva perdere chiudendo l'app durante l'apertura rivista: corretto e provato. Corretti anche gli altri difetti segnalati nel codice.

**Si vedrà solo nella build di TestFlight:** che l'app si riconosca davvero come arrivata da TestFlight (se il nome della ricevuta fosse diverso, l'apertura non tornerebbe). Su un iPhone vero, anche il solito a telefono bloccato e la fluidità dell'apertura mentre si legge Salute.
**Non provati:** Salute vera, «Riduci movimento», VoiceOver, versioni di iOS prima della 27. Il comportamento nello store è provato solo con l'argomento di Debug.

**Da sapere:**
- Chi prova l'app per Apple probabilmente ha la stessa ricevuta di prova: vedrebbe l'apertura a ogni avvio. Si salta e non cambia niente.
- La prima schermata dice «Ti guido io, solo per questa prima volta»: in TestFlight, rivista, non è vero. Testo non toccato.
- Per la parte B: il solito lo ricalcola l'app quando si apre. Se non si apre per giorni, il widget usa quello dell'ultima volta. Con un obiettivo basso «{n} meno del solito» può superare i passi che mancano.

**In `/Volumes/SSD/Temp/NEAT/t057/`:** `apertura-due-volte.mp4` (SE), `iphone-fascetta.png` (sei frasi), `se-fascetta-testo-grande.png`.

### Parte B
Developer, 24/12/2026. **Fatta**, con le misure e i due disegni di Slo della specifica T-056 (f7b76e9) e i quattro testi di `lang/T-057-testi`.

1. **Home.** In alto fiamma coi giorni e carta coi Jolly, grigie a zero; via targa, bandiera, fascetta e i loro testi. In basso «N minuti di camminata all'obiettivo», che manca quando li dice già Slo.
   Col testo molto grande resta la frase corta, come da specifica. Il Jolly guadagnato vola sulla carta nuova.
2. **Widget piccolo e medio.** Fondo blu o blu notte, passi, una riga, Slo da vicino. Via le 30 immagini di `LiveActivity/Sfondi`: l'estensione, compilata, pesa 2,7 MB. Schermata di blocco invariata.
   Il confronto sparisce 2 ore dopo il conto dei passi; a mezzanotte il widget passa da solo a 0 passi, senza riga.
3. **Due scelte mie in StandBy**, dove la specifica non bastava: Slo che esulta sta 11 punti più in basso, perché la testa copriva «Obiettivo raggiunto!»; senza dati, Slo è intera anche lì.

**Prove:** 216 test; Debug e Release compilano. Sul simulatore, con dati finti:
| Dove | Visto |
|---|---|
| Home, iPhone e SE | giorno in italiano, sera in tedesco, notte in giapponese; testo molto grande; su iPhone anche 365 e 12, 0 e 0 |
| Widget veri, iPhone, italiano | chiaro, scuro, trasparente, colorato; meno del solito, come al solito, obiettivo raggiunto |
| Widget nell'anteprima di Debug | senza dati, tedesco, giapponese, coreano, cinese tradizionale, sfondo nero di StandBy |

Visti solo prima di passare alle misure definitive: il volo del Jolly guadagnato, le voci di VoiceOver, «più del solito» sul widget vero. Il punto d'arrivo del Jolly è stato ricalcolato dalla revisione e torna.

**Revisione indipendente:** misure uguali alla specifica, un solo difetto vero (qui sotto). Corretti i residui segnalati; gli orari del widget ora hanno i loro test.

**Da decidere (Director): la riga del confronto a telefono bloccato.** Il solito è protetto a telefono bloccato (A2: «se non si può leggere, la riga non c'è»). Se iOS aggiorna il widget mentre il telefono è bloccato, la riga sparisce e torna solo
all'aggiornamento dopo: chi sblocca può non trovarla, e in StandBy non ci sarà quasi mai. Si può evitare salvando per 2 ore il solo risultato («700 in meno»), non protetto come lo è già l'ultimo numero di passi. Non l'ho fatto: allenta la regola di A2.

**Per il Traduttore:** `w.usual.less` in francese è di 29 caratteri, oltre i 26 della specifica: nel widget piccolo scende sotto gli 11 punti. Portoghese e spagnolo sono al limite (circa 11-12 punti). Si legge tutto, ma piccolo.

**Da provare (QA):**
1. Widget veri su SE, piccolo e medio; tedesco, giapponese e francese; cinque cifre.
2. Widget: senza dati, «più del solito», obiettivo raggiunto, nelle quattro versioni. Il colorato di iOS 27 tinge tutto, Slo compresa.
3. Contrasto aumentato: fondo blu notte, scritte bianche senza bordi, Slo a colori.
4. A mezzanotte: 0 passi e nessuna riga. Due ore dopo l'ultimo conto: la riga sparisce, i passi restano.
5. Jolly guadagnato: la carta vola su quella in alto e il numero salta, anche col testo molto grande. Serie che sale: salta la fiamma.
6. VoiceOver: serie e Jolly in alto, e nei widget passi e confronto.
7. In basso: la fascetta manca quando Slo dice i minuti, torna con le altre frasi; a obiettivo raggiunto «Obiettivo raggiunto!».
8. Aggiornamento da una build precedente coi widget già sulla schermata: cambiano da soli.
9. Solo su un iPhone vero: StandBy, telefono bloccato con dati nascosti («—»), passi di Salute veri.

**Non provati da me:** i punti 1, 3, 4, 8 e 9 sui widget veri; versioni di iOS prima della 27.

**In `/Volumes/SSD/Temp/NEAT/t057/`:** `T-057-home.jpg` e `T-057-widget.jpg` pronte per William; `T-057-prove-home.jpg`, le altre prove della Home (iPhone sopra, SE sotto).

### Parte C
Developer, 24/12/2026. **Fatta**, tutti e due i punti. 220 test; Debug e Release compilano. Nessuna prova sul simulatore e nessuna revisione indipendente in questo giro.

1. **Confronto a telefono bloccato.** Accanto all'ultimo conteggio si salva solo il risultato («700 in meno»), insieme ai passi e all'ora a cui si riferisce: se i passi mostrati non sono quelli, non si usa.
   Vale 2 ore e mai oltre mezzanotte, anche cambiando fuso; il widget lo cancella quando lo trova scaduto. Stessa protezione dell'ultimo conteggio, quindi come quello può finire nel backup del telefono. Il solito ora per ora resta com'era.
   **Resta un caso senza riga:** appena bloccato, per qualche minuto Salute risponde ancora ma il solito no. Se in quel momento i passi sono cambiati, il widget mostra i passi nuovi senza confronto, perché quello vecchio è di un'altra lettura.
   Regola e test in `Sources/StepTellerCore/UsualComparison.swift`. Sostituisce il «da decidere» della parte B.
2. **Francese:** «{n} de moins que d'hab» e «{n} de plus que d'hab» (c2fae95), uniti e cataloghi rigenerati. Con quattro cifre sono al massimo 24 caratteri, sotto i 26 della specifica.

**Per il QA, sui widget:**
- Come provarlo nel simulatore (strada non provata da me): se lì Salute non risponde al widget è come a telefono bloccato. Con passi e solito finti (`-stepteller.debugSteps`, `-stepteller.debugSolito`) e senza `debugWidgetSteps`, il widget usa il risultato salvato dall'app. Il confronto si fa all'ora vera del Mac.
- Da vedere: la riga c'è; dopo 2 ore sparisce e i passi restano; a mezzanotte 0 passi e nessuna riga; francese nel widget piccolo.
- Su un iPhone vero: riga presente col widget aggiornato a telefono bloccato, e in StandBy.
