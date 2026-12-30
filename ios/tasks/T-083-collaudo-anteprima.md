# T-083 · Collaudo di «Anteprima» e della 2.2 che la contiene

Director, 28/12/2026. **QA.** Ramo `qa/T-083`, da `origin/task/T-082-anteprima` (027bc5b, PR 104). Compito e scelte: `tasks/T-082-anteprima.md`, D-093. La 1.275.1 è già collaudata (T-080): qui si prova quello che è cambiato e che il resto non si è mosso.

**Simulatori: solo `QA80-ProMax` e `QA80-SE`** (D-092). Per ripartire da zero si disinstalla l'app. Quello che farebbe comparire una richiesta a William non si fa: «non provato».

## Che cosa provare
1. **«Anteprima»:** prima sezione, visibile senza scorrere sui due telefoni; interruttore e scelta restano dopo la chiusura dell'app e dopo il riavvio del simulatore; spenta, la Home è quella di oggi. Le tre novità, nelle tre luci.
2. **Mai nello store:** con l'anteprima accesa e salvata, l'app aperta come dallo store non mostra la sezione, né la festa, né la frase. Anche con una build Release, senza opzioni di prova.
3. **Aggiornamento dalla 1.275.1 (ee226cf) con dati veri simulati:** obiettivo, serie, Jolly, nome e scelte restano; nessuna presentazione che riparte.
4. **Anteprima spenta, date vere:** 22 e 23 gennaio, 9, 10, 24 e 25 febbraio in italiano; 4, 5, 20 e 21 febbraio in cinese semplificato e coreano. Uguale a T-080.
5. **Anteprima accesa a cavallo delle date:** Carnevale scelto il 22, 23 e 24 gennaio e il 4, 9 e 10 febbraio; Parigi scelta il 1° febbraio; mezzanotte tra il 9 e il 10 con l'app aperta. Una frase al giorno al massimo.
6. **Nessuna novità rimasta** (25 febbraio): niente sezione, inverno.
7. Widget identici alla 1.275.1; la scelta non finisce nel file di Backup.
8. Italiano, inglese, giapponese; testo più grande; Riduci movimento. Fotogrammi al secondo solo se qualcosa sembra a scatti.
9. **Leggere `Coming.swift` e il suo uso in `StepsStore+Slo.swift`:** le ultime correzioni del Developer sono venute dopo la sua revisione e non le ha riviste nessuno.

## Già deciso, non è un difetto
- Finito il Carnevale, in italiano la scelta passa a Parigi e non alla Capra (in cinese e coreano si parte dalla Capra).
- A festa vera cominciata Slo dice le frasi vere nei giorni giusti, anche con l'anteprima accesa.
- La sera, con Slo che dorme, la frase arriva la mattina dopo.

## Consegna
Rapporto in `comms/qa/T-083.md`, PR in bozza, verdetto in testa: «si può mandare su TestFlight» oppure che cosa correggere. Messaggio al Director. File pesanti in `/Volumes/SSD/Temp/NEAT/t083/`. Simulatori spenti alla fine.

## Esito
QA, 28/12/2026: **si può mandare su TestFlight.** Rapporto completo in `comms/qa/T-083.md` sul ramo `qa/T-083` (PR 105). Un difetto minore, solo con l'anteprima accesa e dal 23 gennaio in poi → T-084. Non provato: iPhone vero, Home e Impostazioni della build Release (lì compare la
richiesta di Salute), VoiceOver acceso, widget sulla schermata Home, esportazione del Backup. **Director:** accettato.
