# T-053 · Collaudo breve della città, prima di TestFlight (2.0)

Director, 24/12/2026. **QA.** Ramo `qa/T-053`, codice da provare: `task/T-052-citta`, **fd6c403** (PR #84, contiene anche T-051). **Dal 24/12 l'ultimo è 440f7e1:** cambiano solo 38 immagini di sera e di notte (luci corrette), nessun codice.
Chi ha già cominciato su fd6c403 continua, e alla fine riguarda su 440f7e1 solo sera e notte nella Home e nei widget. È l'ultimo passo prima della build che William aspetta (D-075): **breve**, si riprova solo quello che è cambiato.

## Che cosa provare, in ordine di importanza
1. **Aggiornamento sopra la 1.263.1**, la build che William ha sul telefono: si apre, conserva obiettivo, serie, Jolly, nome e solito; si vede la città e Slo con la sciarpa, widget compresi.
2. **Tutta la strada** a obiettivo da 0 a oltre il 100%, di giorno, di sera e di notte, su iPhone; una passata su SE. Testi leggibili sulla neve, treno, acqua, lanterna sotto l'arco, tappe, arrivo al parco.
3. **Nessun resto del Giappone e nessuna Slo senza sciarpa** in nessuna schermata: Home, primo avvio intero, Storico, Impostazioni, festa, i due Jolly, widget piccolo e medio, anche trasparenti e colorati. L'icona e il volto nelle
   notifiche restano quelli di D-066.
4. **I quattro minori di T-050**, corretti in T-051. Per primo quello solo letto nel codice: obiettivo preso di notte ad app in secondo piano, festa vista, la notifica delle 8 non resta in coda.
5. **Primo avvio** da installazione nuova al maschile e senza genere, che in T-050 mancavano.
6. **Movimento:** Slo che corre per tutta la strada. Dire se si vedono pause e dove; quelle note sono in T-052.

## Già noto, non da riportare
- Il quadrato giallo dietro la lanterna sotto l'arco, di sera e di notte, anche nei widget a tre quarti: il Designer lo sta correggendo. Arriva in un commit dopo, e si guarda solo quello.
- Le pause nei video dell'iPhone le fa il registratore del Simulatore, non l'app (T-052, C). Per il punto 6 si guarda lo schermo dal vivo, o si registra lo SE, che non le ha.

## Regole
- Rapporto in `ios/comms/qa/T-053.md`, stessa forma di T-050, PR in bozza. Niente unito, nessuna build, nessuna correzione al codice.
- Un bloccante si scrive subito. I minori non fermano la build.
- Un simulatore alla volta, spento a fine turno. File in `/Volumes/SSD/Temp/NEAT/t053/`. Chiuso questo, si può cancellare `t050/`.

## Esito
**24/12/2026, fatto:** nessun bloccante né medio, due minori nuovi passati a T-054. Rapporto in `ios/comms/qa/T-053.md` (PR #85). Provato solo sul Simulatore.
