# T-076 · Home: la prima e l'ultima ora tagliate dagli angoli dello schermo

Director, 27/12/2026. **Developer. Urgente: ferma l'invio della 2.1 (D-085).** Ramo `task/T-070-serie-jolly`, PR #98. Trovato dal Designer (T-073) e misurato dal QA (T-075 B).

**Difetto:** con l'orologio a 12 ore, sotto le capsule, l'angolo dello schermo taglia un pezzo di «12 AM» (inglese USA), «6 a.m.» e «12 a.m.» (spagnolo del Messico), e delle stesse ore in coreano e cinese tradizionale. iPhone 17 peggio del Pro Max. A 24 ore è tutto intero.

**Che cosa fare:** in `HourStrip.marks` la scritta resta centrata sulla sua linea quando ci sta; altrimenti rientra, ad almeno 20 punti dal bordo (disegno da 393). Linea tratteggiata, capsule e altezze non cambiano. Due scritte vicine non si toccano, nemmeno col testo massimo o quando la giornata comincia prima delle 6.

**Scelta del Director:** si corregge prima dell'invio, non dopo: la Home è la prima cosa che si vede e negli Stati Uniti l'orologio è a 12 ore. Costa una build in più e circa un'ora. La 1.272.1 non va allo store.

## Esito
