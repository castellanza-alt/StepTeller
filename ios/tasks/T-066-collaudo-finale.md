# T-066 — Collaudo finale della 2.0 prima dell'invio (QA)

William ha detto di pubblicare (D-081). Il codice dell'app è `task/T-064-icona-notifiche`, **c2c0732**: la build finale avrà
lo stesso codice (dopo cambiano solo testi e script dello store). Rispetto a 3a1bd62, già collaudata e provata da
William, cambia solo T-064. Collaudo breve, una passata per punto, configurazione **Release**, un simulatore alla volta.

1. **Chi aggiorna dallo store, il caso più importante:** installa la **1.2.1** (tag o ramo `uscita/1.2.1`), con icona di Natale accesa,
   obiettivo diverso da quello di serie, serie e Jolly; poi installa sopra c2c0732. Apertura «NEAT cambia faccia», dati conservati
   (obiettivo, serie, Jolly, unità, promemoria), nessun avviso di iOS sull'icona, nessuna battuta vecchia programmata.
2. **Chi installa da zero:** primo avvio intero, permesso Salute, obiettivo, promemoria, Home.
3. **Icona:** Slo in Home, Spotlight, Impostazioni e in una notifica, nei due percorsi.
4. **Seconda apertura:** solo il faccione corto, poi la Home.
5. **Immagini dello store:** le sei in inglese e in italiano (`/Volumes/SSD/Temp/NEAT/t060/definitive`) dicono il vero sull'app di oggi.

Bloccante = chiusura improvvisa, dati persi, schermata ferma, testo mancante o non tradotto, icona sbagliata sulla Home.
Se trovi un bloccante scrivimi subito, prima di finire il resto. Rapporto in `comms/qa/T-066.md` su `qa/T-066`.
File pesanti in `/Volumes/SSD/Temp/NEAT/t066`, da cancellare alla fine; nessun simulatore acceso.
