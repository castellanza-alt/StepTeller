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
Developer, 24/12/2026. **Fatti tutti e due.** Codice: `App/RootView.swift` e `App/Intro/IntroView.swift`. Nessun testo nuovo.

1. **Festa.** La causa era quella scritta sopra. Se Salute risponde prima che finisca il passaggio alla Home (0,7 secondi), quella lettura risultava più vecchia di `activeSince` e la festa restava in attesa.
   Ora `activeSince` si segna quando finisce la presentazione, prima di rileggere Salute. Finché l'immagine della presentazione è sullo schermo non parte nessuna festa, neanche le carte dei Jolly.
   | Prova (dati finti dell'app) | Prima | Dopo |
   |---|---|---|
   | Primo avvio, obiettivo già raggiunto, SE | nessuna festa in 25 s | parte quando Slo arriva alla bandiera, una volta |
   | Lo stesso su iPhone, dalla prima schermata | non provato | parte |
   | Chi arriva da «la nuova faccia si chiama Slo» (`debugOnboarding 0`), con «Salta» | non provato | parte; uscendo e rientrando non torna |
   | Rivedere la presentazione, festa già vista | non provato | non torna |
   | Obiettivo abbassato in Impostazioni e subito «Rivedi la presentazione» | non provato | niente sopra la presentazione; parte alla fine, una volta |
   I passi di ieri: solo letto nel codice, il controllo che la lettura sia di oggi non è cambiato.
2. **Fumetto.** Le schermate 5 e 6 su SE hanno il fumetto alto uguale (112,5 punti). SwiftUI avvisa solo quando una misura cambia, quindi quella della 6 non arrivava mai. Capitava anche al pulsante dalla 2 alla 3, senza
   effetti visibili. Ora ogni misura porta con sé la sua schermata. Guardati tutti i passaggi in avanti, dalla 2 alla 7 su SE e dalla 1 alla 7 su iPhone: fumetti interi. Indietro non si può andare.
   **Stesso difetto, trovato qui e corretto:** cambiando la grandezza del testo con la schermata aperta le misure si perdevano; sullo SE la spiegazione spariva e, col testo molto grande, «No, grazie» finiva in parte fuori schermo.

**Prove:** 211 test, Debug e Release compilano. Revisione indipendente: nessun difetto.
**Non provati:** Salute vera (il QA ha il caso pronto), iPhone vero, «Riduci movimento», VoiceOver, le altre lingue, versioni di iOS prima della 27.
**Simulatore:** durante le prove l'app si è chiusa una volta, poi non si apriva più: mancava una libreria di iOS nel Simulatore stesso (`libSystem.B.dylib`). Riavviato il simulatore, non è più successo.

**In `/Volumes/SSD/Temp/NEAT/t054/`:** `festa-dopo.mp4` (SE, dall'obiettivo alla festa chiusa), `festa-prima.mp4`, `festa-prima-25s.png`; `se-avviso-serale-prima-dopo.png`, `se-dopo-giro.png`, `iphone-dopo-giro.png`, `se-testo-cambiato-dopo.png`.
## Riprova del QA
Codice 63e32d4 (PR #86). Ramo `qa/T-054`, rapporto breve in `ios/comms/qa/T-054.md`, PR in bozza. Solo questo:
1. **Il caso originale con Salute vera del Simulatore:** più passi dell'obiettivo, installazione nuova, primo avvio fino ad «Andiamo!». La festa parte da sola, una volta; non torna uscendo e rientrando.
2. **Lo stesso con pochi passi:** nessuna festa. E con Salute negata: nessuna festa, «Non riesco a vedere i tuoi passi.»
3. **SE:** la schermata dell'avviso serale dopo quella dell'obiettivo, intera; una volta anche in tedesco.
4. **Un Jolly da mostrare insieme alla festa** al primo avvio: le due carte una dopo l'altra, nessuna persa.

## Esito
Developer, 24/12/2026: fatti tutti e due, dettagli in questo file sul ramo `task/T-054-primo-avvio`.
