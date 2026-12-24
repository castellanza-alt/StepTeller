# T-060 · Immagini dello store per la 2.0

Designer, 24/12/2026. **Bozza in italiano, da far scegliere a William.** Non sono immagini da caricare: le schermate nei telefoni sono provvisorie.

## Le tre scelte per William
1. **La prima immagine: A o B?** A è solo il faccione di Slo coi passi sotto; B è la faccia che spunta da dietro il telefono con la Home intera. Consiglio la A: si capisce anche piccola, nei risultati di ricerca.
2. **Il titolo della prima: «Tu cammini, Slo va avanti» o quello di oggi, «Quanti passi hai fatto oggi?»** Consiglio il nuovo: presenta Slo ed è quasi la frase che lei dice al primo avvio.
3. **Il titolo dello Storico: «Guarda quanta strada hai fatto» va bene?** Oggi lo Storico non ha un titolo suo.

## I titoli
| | Oggi (1.3) | Bozza 2.0 | Che cosa si vede |
|---|---|---|---|
| 1 | Quanti passi hai fatto oggi? / Datti un obiettivo e controllalo | **Tu cammini, Slo va avanti** / Il contapassi che cammina con te | Slo da vicino, passi e strada della Home |
| 2 | Quanti te ne mancano? / In minuti di camminata e chilometri | Quanti te ne mancano? / **Te lo dice Slo, in minuti di camminata** | Home di sera, col fumetto dei minuti ingrandito |
| 3 | Sempre sotto gli occhi / Widget per Home e blocco schermo (era la 5) | uguale | i widget nuovi |
| 4 | Ogni giorno allunga la serie / Ogni 15 giorni di fila arriva un Jolly | uguale | obiettivo raggiunto, 23 giorni di fila, la carta del Jolly |
| 5 | Quanto devi ancora camminare? / Alla velocità che scegli (era la 3) | **Guarda quanta strada hai fatto** / **Settimane, mesi, anni e record** | Storico, col grafico ingrandito |
| 6 | I tuoi dati sono solo tuoi / Nessuno li vede, nemmeno noi + niente account, niente pubblicità, niente tracciamento | uguale | la domanda di Slo su Salute |

In grassetto le parole nuove, da approvare. Perché cambiano: nella Home non ci sono più i chilometri, e la velocità si sceglie in Impostazioni. Nessun titolo dice il genere di chi legge.

**Altre lingue.** Provati francese, tedesco e giapponese: stanno tutti su due righe, i più lunghi si rimpiccioliscono (`T-060-titoli-lingue.png`). I titoli già nello store hanno la traduzione approvata; le parole nuove le ho tradotte io solo per misurarle, le rifà il Traduttore. Non provati coreano, cinese, spagnolo e portoghese.
Per il giapponese serve il carattere Dela Gothic One intero: quello dell'app è ridotto e gli mancano due segni usati qui (進, 者). Da controllare anche coreano e cinese.

## Che cosa è provvisorio
| | Oggi nella bozza | Per le definitive |
|---|---|---|
| 1 A | parte bassa della Home disegnata dai miei script, uguale all'app | la stessa parte da una schermata vera |
| 1 B, 2 | schermate vere della build coi ritocchi (`t057/`), piccole; il fumetto grande della 2 è ridisegnato con le stesse parole | Home di giorno (6.240 passi) e di sera (7.300) |
| 3 | parte alta vera (`t057/`), sotto la stessa schermata della prova prima (`t052/`): in fondo resta un po' di giunta | schermata Home vera intera |
| 4, 6 | vere ma di prima dei ritocchi (`t052/`), piccole | festa di sera, 23 giorni; pagina di Salute di notte |
| 5 | Storico di prima dei ritocchi (`t052/`); il grafico è di una prova ancora più vecchia (`t048/`) e i passi della settimana non coincidono | Storico in alto e scorso fino al grafico, stessi dati |

Le definitive vanno prese a 1320 × 2868 col simulatore, quando il Developer ha finito: 9:41, campo e batteria pieni (oggi il campo è a puntini), Dynamic Island a schermo o disegnata come qui.

**Da sapere, regola di Apple:** le immagini devono mostrare l'app in uso. La A mostra numeri, strada e minuti della Home, ma Slo così grande nella Home non c'è: nell'app si vede così all'entrata e, più piccola, nei widget. Il rischio mi pare basso, perché le altre cinque hanno schermate intere; la B lo toglie.

## Come sono fatte
Tela 440 × 956 punti a 3 pixel. Titolo come le feste dell'app: Anton, prima riga d'oro e seconda bianca col retino, bordo e ombra d'inchiostro, girato di 4°; sotto la targa rossa. Dietro, la città di T-046 che va avanti da un'immagine all'altra, dalla casa al parco, con le tre luci e la neve.
Telefono con cornice nera, filo bianco e ombra dura. Un solo pezzo per immagine esce dal telefono. Nessuna immagine generata, nessuna spesa, nessuna icona.

`T-060-store/store.py`: `store.py` rifà le immagini, `store.py foglio` i fogli, `store.py lingue` la prova dei titoli. Finché T-041…T-056 non sono uniti legge una copia dei loro script in `t060/sorgenti`.

**In `/Volumes/SSD/Temp/NEAT/t060/`:** `T-060-store.jpg` (le sei, tre per riga, si leggono sul telefono), `T-060-store-in-fila.jpg` (tutte in fila, come nello store), `T-060-prima.jpg` (la A da sola), `T-060-prima-A-B.jpg` (le due proposte), `T-060-titoli-lingue.png`; in `pezzi/` le singole a 1320 × 2868.

## Esito
Bozza pronta il 24/12/2026. Riguardate una per una: nessuna scritta tagliata o coperta. Mancano: scelte di William, schermate definitive, altre nove lingue.
**Fuori da questo compito:** descrizione e testo promozionale in `store/metadata.json` parlano ancora della voce cattiva, che nella 2.0 non c'è più. Vanno riscritti prima dell'invio ad Apple.
