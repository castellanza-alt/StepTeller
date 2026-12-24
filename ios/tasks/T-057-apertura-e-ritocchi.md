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
(Developer)
