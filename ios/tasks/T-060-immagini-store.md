# T-060 · Immagini dello store per la 2.0

Director, 24/12/2026. **Designer.** Ramo `design/T-060-store`. William: «Dopo la mia prova»; la prova l'ha fatta («Molto molto bella», 1.265.1). Le immagini di oggi (`store/screenshots/`) sono della 1.3: scarpa, cuore, bianco e rosso.

## Che cosa serve adesso
**Una bozza in italiano da far scegliere a William**, non ancora le dieci lingue.
1. Sei immagini 1320 × 2868, nello stile dell'app 2.0 (mondo a fumetti, scritte Anton col bordo), con Slo protagonista. La prima deve bastare da sola: la faccia grande di Slo gli è piaciuta molto.
2. Dentro i telefoni **solo schermate vere** del codice fd9c032, con i dati finti delle prove: Home di giorno, sera con Slo che dice i minuti, widget nuovi, serie e Jolly, Storico, dati solo tuoi. Niente che l'app non faccia.
3. I titoli di oggi erano approvati: si tengono dove sono ancora veri, si cambiano dove Slo dice meglio. Titoli nuovi: proposta, li approva William. Mai il genere di chi legge. Devono stare anche in francese, tedesco e giapponese.
4. Neve e sciarpa ci sono, come nell'app di adesso (D-071). Icona, se compare, solo quella nuova (D-066).

**Consegna:** `/Volumes/SSD/Temp/NEAT/t060/T-060-store.jpg`, le sei affiancate, leggibili sul telefono; la prima anche da sola; l'elenco dei titoli in `docs/design/T-060-store.md`, vecchi e nuovi, con le due o tre scelte che servono da William.

## Per le definitive (Director, dopo la bozza d08fd53)
1. **Immagine 3:** via le icone delle altre app (Fitness, Watch, Promemoria…): solo i widget di NEAT su uno sfondo nostro, come nell'immagine approvata della 1.3.
2. **Ora coerente con la luce:** 9:41 di giorno; di sera e di notte un'ora vera (20:41), visto che Slo quella frase la dice solo dalle 20.
3. Numeri uguali da un'immagine all'altra e dentro la stessa schermata (serie, Jolly, passi della settimana).
4. Nella B, a 6.240 passi non si dice più «Siamo a metà!» (T-059): la frase è quella che l'app dice davvero.

5. **William ha scelto la A (D-078)** per la prima immagine. La B non serve più. I titoli nuovi si usano come nella bozza.
6. **Solo italiano, per ora:** le sei definitive in 1320 × 2868, da far vedere a William; le altre lingue dopo il suo sì. Intanto controlla che i caratteri per giapponese, coreano e cinese abbiano tutti i segni.
7. Le schermate si rifanno dal simulatore col codice finale di `task/T-059-faccione`, **dopo** il collaudo T-061: prima il simulatore serve a Developer e QA.

8. **Dopo la parte senza simulatore (bcf70c4), scelte del Director:** festa alle **19:41** (alle 20:41 è notte e Slo dorme), Home della sera e Salute alle 20:41; nell'immagine 3 widget veri messi sulla Home, con un confronto **in positivo** che l'app
   dà davvero con quei passi finti; settimana del grafico piena almeno fino a giovedì. Codice delle schermate: 61856bb o quello che esce da T-061.

9. **Sì di William alle sei in italiano, titoli compresi (D-079).** Restano le dieci lingue, tutte nello stesso giorno e con lo stesso codice (l'italiano si rifà con loro): titoli da `localizzazione/T-062-titoli.json` (ramo `lang/T-062-testi`), schermate dal commit di T-063, dove il numero del
   widget piccolo non tocca più il bordo. «Niente account» resta. Consegna: `definitive/<lingua>/1.png`…`6.png`, coi nomi di cartella di `store/screenshots/`, più un foglio per lingua. Parti quando il Director scrive i due commit.

## Regole
Il simulatore ora lo usa il Developer (T-059): comincia da titoli e impaginazione con le schermate già fatte in `/Volumes/SSD/Temp/NEAT/t057/`; quelle definitive quando lui ha spento il suo. Nessuna spesa: niente generatori d'immagini a pagamento. Niente su App Store Connect, nessun commit `[store…]`. File pesanti solo in `t060/`.

## Esito
(Designer)
