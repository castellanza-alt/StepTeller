# T-073 · Immagini dello store per la 2.1

Designer, 27/12/2026. **Rifatte la 1, la 2, la 4 e la 6 in dieci lingue con la Home nuova (T-068), app 0098110.** Titoli, targhe e composizione sono quelli approvati (D-079). La 3 e la 5 restano quelle di T-060.
Il resto (titoli, numeri, caratteri, come si fanno gli scatti) è in [T-060-store.md](T-060-store.md), e gli strumenti sono gli stessi, in `T-060-store/`.

## Che cosa cambia
| | Che cosa si vede di nuovo | Ora | Passi |
|---|---|---|---|
| 1 | nastro giallo, cartellino dei minuti, capsule di giorno | nessun orologio (17:41 per l'app) | 6.240, 38 minuti |
| 2 | nastro, prato e capsule di notte; il fumetto è lo stesso | 20:41 | 7.300 |
| 4 | nastro tutto giallo e prato della sera | 19:41 | 10.400 |
| 6 | otto trattini in alto in italiano, spagnolo, francese e portoghese; sette nelle altre sei lingue, dove la domanda sul genere non c'è | 20:41 | |

**Le ore d'esempio** (la somma è il numero grande, l'ultima è l'ora dello schermo). Al lavoro a piedi verso le 8, pausa pranzo alle 13, ritorno alle 17:
- **1:** quelle del disegno approvato (T-067), 6.240 alle 17:41. Alle 9:41, l'ora di prima, le capsule sarebbero state tre. Nella 1 non si vede un'ora, quindi non contraddice i widget della 3.
- **2:** le stesse, più la sera: 7.300 alle 20:41.
- **4:** 10.400 alle 19:41, con una passeggiata dopo le 18. Le capsule lì non si vedono, le copre il pulsante.

**La fascia della 1 è quella vera, coi pixel dell'app, in ogni lingua.** Non si ridisegna più: l'app si fotografa due volte davanti a un mondo tutto nero e a uno tutto bianco (`debugMondo`), e dalla differenza esce il contorno esatto, anche dove la cifra sporge sopra il prato. **Non l'ho ingrandita:** in miniatura le capsule si leggono, e di più toccherebbe i bordi.

## Gli scatti
`T-060-store/scatta.sh APP`, poi `store.py LINGUA:1246`. Da solo fa le quattro schermate che servono (`giorno fascia notte festa salute`), in qualunque giorno della settimana. Storico, grafico e widget restano da giovedì o venerdì.
Due difetti che a Mac carico succedono, e che ora lo script riconosce e rifà:
- **la barretta grigia di iOS** in fondo allo schermo, che l'app nasconde solo dopo qualche secondo;
- **la festa fuori tempo:** Slo ferma perché l'esultanza è passata, o la festa non ancora cominciata.

## Una sola differenza di cornice
Nella 2 in coreano e in cinese tradizionale il telefono ha gli angoli meno tondi (`angolo=.110` invece di `.150`): lì le ore sotto le capsule sono larghe («오전 6시», «清晨6時») e l'angolo di sempre tagliava la prima e l'ultima. Nelle altre otto la cornice è identica a prima.

## Esito
27/12/2026, Designer. **Quaranta immagini nuove in `store/screenshots/<lingua>/` (01, 02, 04, 06), 1320 × 2868.** Le venti 03 e 05 sono identiche, byte per byte, a quelle già su `main`.

- **Guardate tutte, lingua per lingua.** Il cartellino dei minuti si legge e non tocca niente in nessuna: in italiano, inglese e spagnolo sta accanto al nastro, nelle altre sulla riga sotto. Slo esulta in tutte e dieci le 4. Nessuna barretta di iOS negli scatti (controllati tutti).
- **3 e 5 confrontate con l'app di adesso** (Storico e widget rifotografati in italiano): la grafica è la stessa, cambiano solo i numeri che dipendono dal giorno della settimana.
- **Da vedere nell'app, Developer (non toccato):** in coreano e in cinese tradizionale, su iPhone 17 Pro Max, l'angolo tondo dello schermo taglia un pezzo della prima e dell'ultima ora sotto le capsule. In inglese ci sta di misura, dove si scrive «6» e «24» non succede. Basta spostare quelle due scritte verso il centro (`HourStrip.marks`), come `max/min` sul bordo.
- **Scatti di lavoro non cancellati:** sono in `/Volumes/SSD/Temp/NEAT/t073/`. Per cancellare serve il sì di William.
- Simulatore spento, nessuna spesa. Foglio con tutte: `/Volumes/SSD/Temp/NEAT/t073/T-073-tutte.jpg`.
