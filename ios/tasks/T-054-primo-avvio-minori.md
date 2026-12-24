# T-054 · Due difetti minori del primo avvio (2.0)

Director, 24/12/2026. **Developer**, poi QA. Ramo `task/T-054-primo-avvio`, da `task/T-052-citta` (440f7e1). Fonte: `ios/comms/qa/T-053.md` su `qa/T-053` (PR #85), nessun bloccante né medio.

**Perché:** la build 1.264.1 è partita senza queste correzioni perché chi aggiorna non le incontra. Chi scarica la 2.0 dallo store sì: servono prima dello store. Nessun testo nuovo.

## Che cosa fare
1. **Festa mancata al primo avvio.** Obiettivo di oggi già raggiunto quando si preme «Andiamo!»: Slo lo dice, la serie sale, ma la festa parte solo uscendo e rientrando.
   Causa probabile, letta e non provata: `RootView.introDone()` mette `activeSince = Date()` dopo che Salute è già stata letta, e `goalDue` vuole `history.refreshedAt` ed `eventsCheckedAt` più recenti. Prima riprodurlo, poi correggere.
   Atteso: finita l'entrata di Slo nella Home, la festa parte da sola, **una volta sola**. Da tenere d'occhio: non deve partire sopra il primo avvio, né con i passi di ieri, né due volte; lo stesso per chi arriva dall'apertura «ora la nuova faccia si chiama Slo» e per chi rivede la presentazione dalle Impostazioni.
2. **Fumetto dell'avviso serale tagliato su SE, testo normale.** Arrivando dalla schermata dell'obiettivo si legge una riga sola della spiegazione, poi la freccia; la stessa schermata aperta direttamente mostra tutto. Lo spazio quindi c'è: la misura resta quella della schermata prima.
   Rifarlo: SE, `-stepteller.debugOnboarding 5`, poi il pulsante rosso. Atteso: tutta la spiegazione, senza freccia. Controllare anche gli altri passaggi da una schermata all'altra, avanti e indietro, su SE e iPhone.

## Consegna
PR in bozza sopra la #84, riga nel CHANGELOG, `swift test`. Per il punto 1 un video corto, per il 2 le schermate prima e dopo, in `/Volumes/SSD/Temp/NEAT/t054/`. Le immagini del QA sono in `/Volumes/SSD/Temp/NEAT/t053/difetti/`.
Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Riprova del QA
Codice 63e32d4 (PR #86). Ramo `qa/T-054`, rapporto breve in `ios/comms/qa/T-054.md`, PR in bozza. Solo questo:
1. **Il caso originale con Salute vera del Simulatore:** più passi dell'obiettivo, installazione nuova, primo avvio fino ad «Andiamo!». La festa parte da sola, una volta; non torna uscendo e rientrando.
2. **Lo stesso con pochi passi:** nessuna festa. E con Salute negata: nessuna festa, «Non riesco a vedere i tuoi passi.»
3. **SE:** la schermata dell'avviso serale dopo quella dell'obiettivo, intera; una volta anche in tedesco.
4. **Un Jolly da mostrare insieme alla festa** al primo avvio: le due carte una dopo l'altra, nessuna persa.

## Esito
Developer, 24/12/2026: fatti tutti e due, dettagli in questo file sul ramo `task/T-054-primo-avvio`.
