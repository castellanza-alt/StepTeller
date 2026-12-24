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

## B. Dopo la scelta di William su T-056
Serie, Jolly, via la fascetta in alto, testo nuovo in basso, widget piccolo e medio. Il Director aggiunge qui le misure e i testi, poi il Traduttore le righe nuove.

## Consegna
PR in bozza sopra la #86, riga nel CHANGELOG, `swift test`, Debug e Release. Un video dell'apertura rivista due volte di seguito in `/Volumes/SSD/Temp/NEAT/t057/`. Dire che cosa si potrà vedere solo nella build di TestFlight.
Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
Developer, 24/12/2026. **Parte A fatta.** La parte B non è iniziata: aspetta la scelta di William su T-056. Nessun testo nuovo.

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
