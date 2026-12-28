# T-069 · Collaudo breve delle capsule nella Home (2.1), prima di TestFlight

Director, 27/12/2026. **QA.** Codice: `task/T-068-capsule` (35fb76a, PR #96). Ramo `qa/T-069`, rapporto in `comms/qa/T-069.md`. Incarico di partenza ed Esito del Developer: `tasks/T-068-capsule-nella-home.md` su quel ramo; immagini approvate in `docs/design/T-067/`.

**Domanda a cui rispondere: c'è un difetto grave che impedisce di darla a William su TestFlight?** Breve: niente giro completo dell'app, niente ripetizione di ciò che il Developer ha già guardato con le ore finte.

1. **Ore vere, da Salute (la cosa più importante):** il Developer ha provato solo con gli argomenti di Debug, quindi la lettura vera delle ore di oggi non l'ha vista nessuno. Metti campioni di passi nell'app Salute del Simulatore in ore diverse di oggi (anche uno a cavallo di due ore, uno prima delle 6, uno
   nell'ora in corso) e avvia **senza** argomenti di Debug. Capsule nelle ore giuste, altezze sensate, ora in corso col bordo, asse 0–24 se di notte ci sono 200 passi o più. La somma delle ore deve tornare col numero grande.
2. **Passi che arrivano con l'app aperta e in sottofondo:** aggiungi un campione, torna sulla Home: cambia solo la capsula giusta, il numero e il nastro giallo vanno insieme.
3. **Permesso negato o tolto:** pallini scuri, mai chiari; la scheda di Salute come prima.
4. **Aggiornamento dalla 2.0** (`v2.0`) sopra dati veri: obiettivo, serie, Jolly e nome restano; niente introduzione di nuovo; icona di Slo giusta sulla Home (D-066).
5. **Cambio d'ora e mezzanotte ad app aperta**, se si riesce senza toccare l'orologio del Mac; se no scrivi «non provato».
6. **Occhio:** giorno, tramonto e notte, 6.240 e 12.345 passi, iPhone normale e SE; l'apertura con le capsule che crescono, in video, senza scatti né sfarfallii.
7. Test, Debug e Release una volta.

Gravità come sempre; ciò che non è grave si elenca e basta. File pesanti in `/Volumes/SSD/Temp/NEAT/t069/`, cancellati alla fine tranne gli scatti utili. Simulatori e registrazioni spenti. Niente unito, nessuna build.
