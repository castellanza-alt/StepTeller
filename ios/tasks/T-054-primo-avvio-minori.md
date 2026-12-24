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

## Esito
(Developer)
