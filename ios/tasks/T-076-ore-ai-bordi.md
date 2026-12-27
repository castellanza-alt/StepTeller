# T-076 · Home: la prima e l'ultima ora tagliate dagli angoli dello schermo

Director, 27/12/2026. **Developer. Urgente: ferma l'invio della 2.1 (D-085).** Ramo `task/T-070-serie-jolly`, PR #98. Trovato dal Designer (T-073) e misurato dal QA (T-075 B).

**Difetto:** con l'orologio a 12 ore, sotto le capsule, l'angolo dello schermo taglia un pezzo di «12 AM» (inglese USA), «6 a.m.» e «12 a.m.» (spagnolo del Messico), e delle stesse ore in coreano e cinese tradizionale. iPhone 17 peggio del Pro Max. A 24 ore è tutto intero.

**Che cosa fare:** in `HourStrip.marks` la scritta resta centrata sulla sua linea quando ci sta; altrimenti rientra, ad almeno 20 punti dal bordo (disegno da 393). Linea tratteggiata, capsule e altezze non cambiano. Due scritte vicine non si toccano, nemmeno col testo massimo o quando la giornata comincia prima delle 6.

**Scelta del Director:** si corregge prima dell'invio, non dopo: la Home è la prima cosa che si vede e negli Stati Uniti l'orologio è a 12 ore. Costa una build in più e circa un'ora. La 1.272.1 non va allo store.

## Esito

Developer, 27/12/2026. **Fatto**, in `HourStrip.marks`.

**Com'è adesso.** La scritta resta centrata sulla sua linea se sta ad almeno 20 punti dai bordi. Altrimenti rientra: a 23 punti a testo normale, a 20 col testo molto grande. Con 20 anche a testo normale il cinese restava a 2,8 punti dall'angolo, troppo poco; col testo molto grande le scritte stanno più in alto e 20 basta. Linee, capsule e altezze non cambiano. La schermata 3 del primo avvio usa la stessa funzione.

**Misurato sugli scatti, con la sagoma dello schermo.** Spazio più piccolo fra scritta e angolo: iPhone 5 punti, Pro Max 7,7. Il «24» a 24 ore ne ha 4,9 e non si è mosso: a testo normale le ore in italiano sono identiche a prima, pixel per pixel. Col testo massimo il «24» rientra di circa un punto.

**Provato, simulatore.** iPhone 18 Pro (schermo come il 17): inglese USA, spagnolo del Messico, coreano, cinese tradizionale e italiano, a testo normale e massimo. Giornata che comincia a mezzanotte, in coreano e cinese, normale e massimo: le scritte non si toccano, le più vicine distano circa 10 punti. Pro Max a testo normale in inglese, coreano e cinese. 230 test, Debug e Release.

**Non provato.** Un iPhone vero, Xcode 26.3 (lo prova la CI), SE. Nessuna revisione di un altro agente: cinque righe di calcolo, rilette da chi le ha scritte.

Scatti: `/Volumes/SSD/Temp/NEAT/t076/` (`T-076-lingue.png`, `T-076-mezzanotte-e-promax.png`).
