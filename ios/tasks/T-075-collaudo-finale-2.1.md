# T-075 · Collaudo finale della 2.1

Director, 27/12/2026. **QA. Urgente: la 2.1 va ad Apple stasera (D-085).** Un collaudo solo, in due tempi. Rapporto in `comms/qa/T-075.md` sul ramo `qa/T-075`. Non correggere: segnala. Un simulatore alla volta: anche il Designer sta scattando.

## A. Subito, su `task/T-070-serie-jolly` a 0098110 (non cambierà più)
1. **Schermata su serie e Jolly** (T-070): tre percorsi. Chi installa la vede, chi rivede la presentazione la vede, chi aggiorna no. Avanti, indietro, chiusura a metà e riapertura: niente saltato, niente ripetuto, trattini giusti (sette o otto).
2. iPhone SE, testo molto grande, «Riduci movimento», tedesco e giapponese.
3. VoiceOver, per quanto il Simulatore permette: ordine e parole lette nella schermata nuova e nella Home. Scrivi con che cosa l'hai provato.
4. **Aggiornamento sopra la 2.0 pubblicata** (`v2.0`, o il commit della 1.267.1) e sopra la 1.271.1 (d03999e): obiettivo, serie, Jolly, nome e impostazioni restano; icona di Slo.

## B. Al commit del Developer con T-072 (te lo mando io)
5. **Schermata 3**: nastro e capsule al posto della strada, in tutti e tre i percorsi, giorno e notte, SE, tedesco e francese; passaggio 2 → 3 → 4 senza salti.
6. Un giro completo da installazione pulita fino alla Home, con Salute vera del Simulatore; poi Home, Storico, Impostazioni, widget.
7. 230 test, Debug, **Release**: niente argomenti di Debug né dati finti nella Release.

**Che cosa ferma l'uscita:** chiusure improvvise, dati persi, passi o serie sbagliati, testo tagliato o illeggibile, un percorso che si blocca. Tutto il resto si scrive e si corregge dopo. In cima al rapporto: **si può mandare** oppure **no, perché…**, e l'elenco di quello che non hai potuto provare.

## Esito
Fatto il 27/12: **si può mandare** (7e5b154). Rapporto in `comms/qa/T-075.md`, PR #100. Prima parte senza difetti che fermano; nella seconda ore tagliate ai bordi con l'orologio a 12 ore → T-076, riprovate in 100 scatti. Minori, per dopo: dopo il permesso di Salute la schermata può restare ferma qualche secondo senza dirlo; appena acceso il telefono, se Salute tarda, la Home mostra l'ultimo numero e i pallini scuri. Non provato: iPhone e Apple Watch veri, iPad, iCloud vero, VoiceOver acceso.
