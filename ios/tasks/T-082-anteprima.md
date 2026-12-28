# T-082 · «Anteprima»: vedere prima le novità in arrivo, solo in TestFlight

Director, 28/12/2026. **Developer**, poi QA. Ramo `task/T-082-anteprima`, da `origin/uscita/2.2` (e6b4452). Decisione D-093.

William, 28/12, sulla build 1.275.1: «vorrei avere su TestFlight e che ovviamente nella versione di produzione non ci deve essere […] un'impostazione nei setting in cui io posso vedere in anteprima le cose future. […] oggi ho
l'applicazione che ha dentro le robe di carnevale, ma le robe di carnevale non le vedo. E quindi che cosa sto testando? […] posso entrare in impostazioni e attivare la visibilità delle funzioni future. Se ci sono più funzioni avrò
un menu che me le farà scegliere.»

«Prova le feste» (T-078) c'è già, ma non è questo: sta in mezzo alla pagina, sembra una scheda come le altre e a ogni avvio torna su Oggi, quindi non ci si può convivere per qualche giorno.

## A. Che cosa fare
1. **Prima sezione di Impostazioni, solo in TestFlight:** titolo «Anteprima», al posto di «Prova le feste», che sparisce.
2. **Un interruttore:** «Vedi le novità in arrivo». Spento: l'app è identica a quella dello store. Acceso: vale subito, e **resta acceso anche chiudendo l'app**, finché non si spegne.
3. **Acceso, con più novità:** sotto compare l'elenco, una scelta alla volta (`ChoiceRow`, che c'è già): nome e, sotto, il periodo vero. Con una sola novità niente elenco: nome e periodo sotto l'interruttore.
   - Carnevale a Venezia · dal 23 gennaio al 9 febbraio
   - San Valentino a Parigi · dal 10 al 24 febbraio
   - Anno della Capra · dal 5 al 20 febbraio, in cinese e coreano
   La prima volta è già scelta la prossima in ordine di data.
4. **L'elenco nasce dalla tabella delle feste in `StepTellerCore`**, non è scritto a mano nella vista: le uscite dopo (primavera, festa di Slo, estate) ci entrano da sole. Una novità il cui periodo è finito esce dall'elenco; se era
   quella scelta si passa alla prossima; se non ne restano la sezione non si vede e l'app è quella di oggi.
5. **Slo** dice la frase quando si sceglie, e poi una volta al giorno alla prima apertura, come farà davvero.
6. **Mai nello store.** La scelta salvata si legge solo se `Onboarding.isTestFlight`: chi passa da TestFlight allo store non deve portarsi dietro niente. Serve un test. Il salvataggio non entra nel backup iCloud né nel file di Backup.
7. Italiano; inglese per tutte le altre lingue («Preview», «See what's coming»). Nomi e periodi in inglese allo stesso modo.
8. Widget, notifiche, icona, serie, Jolly e passi non cambiano (D-091).
9. `CHANGELOG.md`: l'intestazione della 2.2 torna «in lavorazione», la riga su «Prova le feste» si riscrive. Le note per il revisore (`store/note_revisore.txt`, «NEW IN 2.2») dicono il nome nuovo della sezione e che la scelta resta; sotto 4000 caratteri.

## B. Annullata il 28/12: un secondo modo di riconoscere TestFlight
**Non si fa.** William vede «Prova le feste» sul suo iPhone con la 1.275.1: la ricevuta basta. Resta scritto qui sotto nel caso un iOS nuovo la cambi.

Oggi conta il nome della ricevuta (`sandboxReceipt`), mai verificato su un iPhone vero; Apple lo dà per vecchio da iOS 18 e sul suo forum c'è chi racconta di averlo visto sbagliare. È stato chiesto a William se vede «Prova le feste» nella 1.275.1.
Se non la vede: `AppTransaction.shared`, ambiente `.sandbox` e verificato, letto solo aprendo Impostazioni, mai `refresh()` (può chiedere la password). Prima si scrive al Director che cosa farebbe a chi ha l'app dello store: niente rete in più, se si può.

## Riuscita
- Test: elenco per data (prima, durante, dopo ogni festa; nessuna rimasta), scelta che resta dopo il riavvio, scelta ignorata senza TestFlight.
- Scatti della sezione spenta, accesa, e della Home dopo un riavvio con Carnevale scelto; iPhone grande e SE; italiano e inglese; testo grande.
- Simulatori: solo quelli già approvati nella propria chat (D-092). Quello che farebbe comparire una richiesta a William non si fa: «non provato».
- PR in bozza verso `main`, senza unire. File pesanti in `/Volumes/SSD/Temp/NEAT/t082/`, cancellati a fine compito. Niente resta acceso.

## Esito
**Director, 28/12/2026: accettata la parte A (027bc5b, PR 104).** L'Esito del Developer è sul suo ramo. **Sì a tutte e due le scelte:** finito il Carnevale, in italiano si passa a Parigi, perché è quello che l'app farà davvero; a festa vera
cominciata Slo dice le frasi vere, altrimenti William proverebbe una cosa diversa dallo store. Scatti visti (Pro Max, SE, Home dopo il riavvio). La ricevuta vera di TestFlight è confermata dall'iPhone di William.
