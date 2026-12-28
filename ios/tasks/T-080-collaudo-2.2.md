# T-080 · Collaudo della 2.2, le feste di febbraio

Director, 28/12/2026. **QA.** Ramo `qa/T-080`, report in `comms/qa/`. Decisioni D-087, D-088, D-089. Parte quando il Director manda il commit coi disegni definitivi. Si prova il ramo `task/T-078-feste`, non `main`.

## Che cosa provare
1. **Le date**, nelle tre colonne (italiano, cinese semplificato, coreano; una prova anche in cinese tradizionale), spostando l'orologio dell'app con gli strumenti di prova: 22, 23 e 24 gennaio; 3, 4, 5, 6, 7, 9, 10, 14, 20, 21, 24 e 25 febbraio.
   Per ognuno: che cosa ha addosso Slo, che cosa scende, che sfondo c'è, che cosa dice. La tabella giusta è in `tasks/T-078-feste-a-data.md`, «Le date nuove».
2. **Le frasi:** una al giorno al massimo, solo nei giorni scritti; chi apre l'app per la prima volta a festa iniziata; chiudere e riaprire lo stesso giorno. Tutte e dieci le lingue nel fumetto su iPhone SE.
3. **I passaggi con l'app aperta:** mezzanotte fra il 9 e il 10 (Venezia → Parigi) e fra il 24 e il 25 (Parigi → inverno); ritorno dallo sfondo il giorno dopo. Mai due paesaggi insieme, mai un accessorio che compare di colpo.
4. **Le tre luci** per ogni festa, al 5, 25, 40, 60 e 95% dell'obiettivo, su iPhone SE e su un telefono grande. Numeri, minuti e fumetto sempre leggibili.
5. **Primo avvio** e presentazione per chi aggiorna, in un giorno di festa. Nella presentazione la punta del fumetto tocca un corno del cappuccio: di' se disturba.
6. **Riduci movimento:** non scende niente; accessorio, sfondo e frase restano.
7. **Che cosa non deve cambiare:** widget, notifiche, icona (faccia di Slo, D-066), Jolly, serie, minuti, festa dell'obiettivo. Un giorno d'inverno normale deve essere uguale alla 2.1.
8. **«Prova le feste»:** si vede con la ricevuta di TestFlight, mai nella build dello store; torna su Oggi a ogni avvio; in italiano mostra anche Capra e Muraglia; in inglese per le altre lingue.
9. **Peso:** scrivi quanto cresce l'app; non c'è un tetto (D-090). Le immagini nuove non finiscono nei widget. Fotogrammi al secondo con ognuna delle tre città.

## Da sapere prima di cominciare
- **Versione da provare:** `ee226cf` del ramo `task/T-078-feste` (PR 102). Disegni, testi e icona controllati dal Director: identici a quelli approvati.
- Slo ricorda le frasi già dette: prima di ogni data va tolta l'app dal simulatore e rimessa.
- **Mai provato dal Developer, quindi da guardare con più cura:** il passaggio fra il 24 e il 25 febbraio coi disegni veri; la presentazione col cappuccio in coreano e in cinese tradizionale; tutte le schermate della presentazione in cinese semplificato dopo lo spostamento del fumetto.
- Un giro di Venezia ha perso 5 fotogrammi con Slo ferma, poi tre giri puliti: rifallo a Mac scarico.
- Quattro caratteri per coreano, giapponese e cinese sono stati allargati: nessun quadratino vuoto e nessuna lettera di forma diversa nelle frasi nuove.
- `Shared/WorldArt.swift` e `Shared/Localization.swift` servono anche ai widget: confronta widget grande, medio e piccolo con la 2.1, in un giorno di festa e in uno normale.

## Consegna
Report con esito per punto e scatti delle tre feste. Difetti in ordine di gravità: chi blocca, chi no. Le domande vanno al Director, mai a William. Un simulatore alla volta, spento alla fine; file pesanti in `/Volumes/SSD/Temp/NEAT/t080/`. Nessuna unione, nessuna build.
**Da dire apertamente:** iPhone vero, VoiceOver acceso e lettura di madrelingua non si possono provare.

## Esito
Fatto il 28/12 su ee226cf: **si può mandare**, niente da correggere. Rapporto in `comms/qa/T-080.md` (ramo `qa/T-080`, PR 103). Il Director ha guardato i nove scatti e il video: buoni. Tre osservazioni lasciate come sono:
- il 10 febbraio, tornando nell'app dallo sfondo, la maschera sparisce circa 0,9 secondi dopo che è comparsa Parigi: succede una volta sola;
- a mezzanotte, con l'app aperta, Slo dice subito la frase del giorno nuovo: è la regola di sempre;
- fra il 25 e il 40% dell'obiettivo le case vicine coprono buona parte della città. **Da passare al Designer per la 2.3:** negli sfondi nuovi, i pezzi più riconoscibili vanno dove la strada è aperta.
