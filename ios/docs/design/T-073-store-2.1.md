# T-073 · Immagini dello store per la 2.1

Designer, 27/12/2026. **Rifatte la 1, la 2, la 4 e la 6 in dieci lingue con la Home nuova (T-068), app 0098110.** Titoli, targhe e composizione sono quelli approvati (D-079). La 3 e la 5 restano quelle di T-060.
Il resto (titoli, numeri, caratteri, come si fanno gli scatti) è in [T-060-store.md](T-060-store.md), e gli strumenti sono gli stessi, in `T-060-store/`.

## Che cosa cambia
| | Che cosa si vede di nuovo | Ora | Passi |
|---|---|---|---|
| 1 | nastro giallo, cartellino dei minuti, capsule di giorno | nessun orologio (17:41 per l'app) | 6.240, 38 minuti |
| 2 | nastro, prato e capsule di notte; il fumetto è lo stesso | 20:41 | 7.300 |
| 4 | nastro tutto giallo e prato della sera | 19:41 | 10.400 |
| 6 | otto trattini in alto invece di sette | 20:41 | |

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
