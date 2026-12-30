# T-091 · «Novità» della 2.3 con icona e città, in dieci lingue

Director, 30/12/2026. **Traduttore.** Ramo `lang/T-091-novita-2.3`, da `origin/task/T-085-guscio` (3226eb1). Prende il posto del testo di T-088, mai uscito. Italiano approvato da William il 30/12: «Va bene». Non si cambia nemmeno una virgola.
**Questo file lo modifica solo il Director:** l'Esito va nel messaggio.

## Il testo
> Buonanotte, Slo.
>
> La sera, dalle 22, Slo sbadiglia, si sdraia e dorme nel guscio. Con l'obiettivo raggiunto va a dormire prima, dalle 20:30. La mattina, dalle 6:30, apri NEAT e la vedi svegliarsi. Se la tocchi mentre dorme, si muove nel sonno.
>
> Nuova icona: adesso è la Slo che vedi nell'app, con la sciarpa.
>
> Venezia e Parigi sono tutte nuove. Dal 23 gennaio Slo cammina fra gondole e palazzi, dal 10 febbraio davanti alla torre Eiffel, con i cuori.
>
> Obiettivo, serie e Jolly restano come sono.

## Che cosa fare
1. **Riga `novita.2.3`** del foglio «Novità» sostituita, poi `python3 scripts/store_metadata.py`. In `store/metadata.json` cambia solo la voce 2.3. Le frasi già tradotte in T-088 restano quelle: cambiano gli a capo e si aggiungono i due paragrafi nuovi.
2. **Cinese e coreano:** Venezia e Parigi lì non si vedono, quindi quel paragrafo cambia (William lo sa).
   - `zh-Hans`: la Grande Muraglia è tutta nuova; dal 5 al 20 febbraio Slo ci cammina sopra, col cappuccio di lana dell'anno della Capra.
   - `zh-Hant` e `ko`: dal 5 al 20 febbraio, per l'anno della Capra, Slo cammina col cappuccio di lana. Niente Muraglia e niente «nuovo»: lì il paesaggio resta quello di oggi.
   Le parole per la Capra e il cappuccio sono quelle delle Novità 2.2.
3. **Regole di sempre:** tono di Slo, mai il genere di chi legge, Slo è femmina, date come si scrivono in ogni lingua, glossario. «Davanti alla torre Eiffel»: la torre è dietro di lei, sullo sfondo.
4. **`store/note_revisore.txt`:** l'invio è previsto verso il 14 gennaio. Si toglie tutto il Capodanno (fuochi e «Il tuo 2026»), che sarà finito. In «NEW IN 2.3» si aggiungono l'icona nuova e i paesaggi rifatti di Venezia, Parigi e, solo in cinese semplificato, Grande Muraglia: solo disegni, nessun dato nuovo, si accendono da soli alle date già scritte e si vedono subito da Settings, Preview. Niente di quello che è ancora vero si perde. Limite 4000 caratteri.
5. Seconda lettura indipendente, come in T-088.

Il Developer lavora sullo stesso ramo di partenza per T-090: tu tocchi solo foglio, `metadata.json` e note.
**Consegna:** commit e push sul ramo, nessuna PR, nessuna unione, nessun commit `[store]`. Messaggio al Director con le nove traduzioni e le scelte. Nessuna domanda a William.

## Esito

**30/12/2026, Traduttore, 2555729:** nove traduzioni, foglio, `metadata.json` e note per il revisore (3986 caratteri). Seconda lettura fatta, tre ritocchi applicati (giapponese, coreano, cinese semplificato).
**Director:** accettato. Riletti i dieci testi, ritocchi compresi; foglio e `metadata.json` coincidono e in `metadata.json` cambia solo la voce 2.3. Entra in `task/T-085-guscio` con il Developer. I testi valgono se la 2.3 è pubblica prima del 23 gennaio. Non verificato: nessun madrelingua li ha letti.
