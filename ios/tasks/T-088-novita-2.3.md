# T-088 · «Novità» della 2.3 in dieci lingue e note per il revisore

Director, 30/12/2026. **Traduttore.** Ramo `lang/T-088-novita-2.3`, da `origin/task/T-085-guscio` (736bce1). Italiano approvato da William il 30/12: «Vanno bene». Non si cambia nemmeno una virgola.
**Questo file lo modifica solo il Director:** l'Esito va nel messaggio.

## Il testo
> Buonanotte, Slo.
>
> La sera, dalle 22, Slo sbadiglia, si sdraia e dorme nel guscio. Con l'obiettivo raggiunto va a dormire prima, dalle 20:30.
>
> La mattina, dalle 6:30, apri NEAT e la vedi svegliarsi.
>
> Se la tocchi mentre dorme, si muove nel sonno.
>
> Obiettivo, serie e Jolly restano come sono.

## Che cosa fare
1. Riga `novita.2.3` in cima al foglio «Novità» di `localizzazione/NEAT_novita.xlsx`, poi `python3 scripts/store_metadata.py`. Un testo solo per tutte le lingue. In `store/metadata.json` deve cambiare solo la voce 2.3.
2. **Regole di sempre:** tono di Slo, mai il genere di chi legge, Slo è femmina, ore come si scrivono in ogni lingua (10 PM, 22:00, 22 h, 22 Uhr…). «Buonanotte» è quella della frase dell'app, `slo.night`; obiettivo, serie e Jolly come nel glossario; ultima riga come nella 2.2.
3. «Dorme nel guscio»: il muso resta fuori. Niente parole che facciano pensare che sparisca o si nasconda.
4. **`store/note_revisore.txt`:** paragrafo «NEW IN 2.3»: dalle 22 (20:30 a obiettivo raggiunto) alle 6:30 Slo dorme nella Home, si sdraia una volta per sera e si alza una volta per mattina; solo disegni, nessun dato nuovo. Per vederlo subito: Settings, Preview, «Slo falls asleep».
   Il limite è 4000 caratteri e oggi sono 3903: si accorcia «NEW IN 2.2», senza togliere quello che si accende dopo (Capodanno fino al 6 gennaio, Venezia, Parigi, Capra) né la riga su «Preview». Il punto 4 lo richiama: va aggiornato anche lì.
5. Seconda lettura indipendente, come in T-081. Lunghezze entro i limiti dello script.

**Consegna:** oggi se puoi. Commit e push sul ramo, nessuna PR, nessuna unione, nessun commit `[store]`. Messaggio al Director con le nove traduzioni e le scelte. Nessuna domanda a William.

## Esito
**30/12/2026, Traduttore** (`lang/T-088-novita-2.3`, 9e7d72e): nove lingue, seconda lettura indipendente, note per il revisore a 3970 caratteri su 4000. In giapponese, coreano e cinese il guscio la copre come una coperta, perché alla lettera sembrerebbe che ci sparisca dentro. Nessun madrelingua ha letto i testi.
**Director:** letti tutti, accettati; in `metadata.json` cambia solo la voce 2.3. Entrano nel ramo `task/T-085-guscio` insieme alla correzione del difetto 1. Se l'invio cade dopo il 6 gennaio, dalle note si toglie il Capodanno.
