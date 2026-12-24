# T-060 · Immagini dello store per la 2.0

Designer, 24/12/2026. **Italiano, verso le definitive.** William ha scelto la prima immagine **A, solo il faccione (D-078)**; la B non si fa più. I titoli nuovi li rivede nelle immagini finite, prima di tradurre.
**La prima è finita. Le altre cinque aspettano le schermate vere** (dopo T-059 e il collaudo T-061): impaginazione, titoli e sfondi sono quelli definitivi, dentro i telefoni ci sono ancora schermate di prova.

## I titoli
| | Oggi (1.3) | 2.0 | Che cosa si vede |
|---|---|---|---|
| 1 | Quanti passi hai fatto oggi? / Datti un obiettivo e controllalo | **Tu cammini, Slo va avanti** / Il contapassi che cammina con te | Slo da vicino, passi e strada della Home |
| 2 | Quanti te ne mancano? / In minuti di camminata e chilometri | Quanti te ne mancano? / **Te lo dice Slo, in minuti di camminata** | Home di sera, col fumetto dei minuti ingrandito |
| 3 | Sempre sotto gli occhi / Widget per Home e blocco schermo (era la 5) | uguale | i widget nuovi |
| 4 | Ogni giorno allunga la serie / Ogni 15 giorni di fila arriva un Jolly | uguale | obiettivo raggiunto, 23 giorni di fila, la carta del Jolly |
| 5 | Quanto devi ancora camminare? / Alla velocità che scegli (era la 3) | **Guarda quanta strada hai fatto** / **Settimane, mesi, anni e record** | Storico, col grafico ingrandito |
| 6 | I tuoi dati sono solo tuoi / Nessuno li vede, nemmeno noi + niente account, niente pubblicità, niente tracciamento | uguale | la domanda di Slo su Salute |

In grassetto le parole nuove, da far rivedere a William. Perché cambiano: nella Home non ci sono più i chilometri, e la velocità si sceglie in Impostazioni. Nessun titolo dice il genere di chi legge.

## Numeri e ore, uguali dappertutto
| | Ora | Luce | Passi | Serie e Jolly |
|---|---|---|---|---|
| 1 faccione | nessuna (non c'è telefono) | giorno | 6.240, 38 minuti | |
| 2 Home | 20:41 | notte | 7.300, mancano 2.700 e 27 minuti | 22 · 3 |
| 3 widget | 09:41 | giorno | 6.240, 38 minuti | |
| 4 festa | **19:41** | sera | 10.400 | 23 giorni |
| 5 Storico | 09:41 | giorno | 6.240 | 22 · 3, prossimo tra 8 giorni |
| 6 Salute | 20:41 | notte | | |

**La festa è alle 19:41, non alle 20:41:** nell'app la sera finisce alle 20:30. Alle 20:41 sarebbe già notte e, con l'obiettivo raggiunto, Slo dorme. La frase dei minuti della 2 si dice dalle 20 alle 22: lì 20:41 va bene.

## L'immagine 3
Via le icone delle altre app. Lo sfondo del telefono è nostro, disegnato: cielo chiaro, neve, tre colline col bordo d'inchiostro e la bandiera del traguardo. È chiaro perché i widget blu si stacchino. Sopra, solo NEAT, nell'ordine dell'immagine approvata della 1.3: piccolo, medio, blocco schermo.
- I due widget si ritagliano da una schermata vera; lo script li trova da solo. Oggi sono i disegni di T-056.
- Del blocco schermo si prendono solo i segni bianchi, su una targhetta blu scuro nostra: non è la foto di un blocco schermo vero.
- **«800 più del solito» è un numero di prova.** Se i widget si prendono dalla pagina di prova dell'app diranno «1.200 meno del solito»: per lo store meglio un confronto in positivo, quindi widget veri sulla Home con uno storico finto adatto.

## Come si fanno le schermate vere
1. `T-060-store/scatta.sh APP` (build Debug): fa Home di notte, festa, Storico, grafico, Salute e pagina dei widget. Usa un simulatore suo («T060», iPhone 17 Pro Max), lo spegne alla fine e non cancella niente. **Mai eseguito:** controllate solo la sintassi e le opzioni.
2. A mano, `widget.png`: la schermata Home coi due widget NEAT, 6.240 passi.
3. Misurare il riquadro del grafico e scriverlo in `GRAFICO`, in `store.py`: finché manca, lo script si ferma e lo dice.
4. `store.py`, poi `store.py foglio`. Per ogni telefono scrive «schermata vera» o «PROVVISORIA»; se una schermata non è 1320 × 2868 si ferma.

Non di lunedì: il grafico della settimana usa i giorni veri e avrebbe una barra sola.
Da guardare quando arrivano: la frase di Slo nella 2 (il fumetto grande è ridisegnato, deve dire le stesse parole), la fascia bassa della 1 contro la Home vera, i passi della settimana uguali fra Storico e grafico.

## Caratteri e altre lingue
**Con i caratteri interi non manca nessun segno** in giapponese, coreano, cinese semplificato e tradizionale: né nei testi dello store già approvati, né in quelli dell'app. Con quelli ridotti dell'app ne mancano 10, 8, 13 e 16. Per lo store quindi si usano gli interi: Dela Gothic One, Black Han Sans, Noto Sans SC e TC, gli stessi file da cui nascono quelli dell'app. Italiano, inglese, spagnolo, francese, tedesco e portoghese: Anton ha tutto.
Il controllo è `T-060-store/caratteri.py`; **va rifatto dopo la traduzione**, perché le parole nuove in coreano e cinese non ci sono ancora.

`T-060-titoli-lingue.png` mostra i titoli in francese, tedesco, giapponese, coreano e cinese: stanno tutti su due righe e nessuno esce. I riquadri vuoti sono i titoli nuovi non tradotti. Le parole nuove in francese, tedesco e giapponese le ho tradotte io solo per misurarle: le rifà il Traduttore. Inglese, spagnolo e portoghese non provati.
Corretto anche l'accento sulle maiuscole della seconda riga («QU'À», «GEHÖREN»), che toccava la riga sopra.

## Che cosa è provvisorio
| | Adesso | Manca |
|---|---|---|
| 1 | finita; la fascia bassa è disegnata dai miei script, confrontata con la Home vera di T-057: stesse parole, stessi numeri | solo un ultimo confronto con la build finale |
| 2 | Home vera di T-057, piccola, segna le 09:41 | Home di notte alle 20:41 |
| 3 | sfondo finito; widget disegnati, blocco schermo vero ma piccolo | i widget veri |
| 4, 6 | vere ma di prima dei ritocchi, piccole, segnano le 09:41 | festa alle 19:41, Salute alle 20:41 |
| 5 | Storico e grafico di prove diverse: i passi non coincidono (7.600, 41 mila e 38.130) | Storico e grafico con gli stessi dati |

**Regola di Apple, le immagini devono mostrare l'app in uso:** con D-078 il faccione si vede davvero a ogni avvio, quindi la A mostra una cosa che nell'app c'è. Le altre cinque hanno schermate intere.

## Come sono fatte
Tela 440 × 956 punti a 3 pixel. Titolo come le feste dell'app: Anton, prima riga d'oro e seconda bianca col retino, bordo e ombra d'inchiostro, girato di 4°; sotto la targa rossa. Dietro, la città di T-046 che va avanti da un'immagine all'altra, dalla casa al parco, con le tre luci e la neve.
Telefono con cornice nera, filo bianco e ombra dura. Un solo pezzo per immagine esce dal telefono. Nessuna immagine generata, nessuna spesa, nessuna icona.

In `T-060-store/`: `store.py` rifà le immagini, `store.py foglio` i fogli, `store.py lingue` la prova dei titoli; `scatta.sh` le schermate; `caratteri.py` i segni. Finché T-041…T-056 non sono uniti legge una copia dei loro script in `t060/sorgenti`.

**In `/Volumes/SSD/Temp/NEAT/t060/`:** `pezzi/1.png`…`6.png` (1320 × 2868), `T-060-store.jpg` (le sei, tre per riga), `T-060-store-in-fila.jpg` (come nello store), `T-060-prima.jpg`, `T-060-titoli-lingue.png`; `schermate/` è vuota e aspetta quelle vere; `caratteri/` ha i quattro caratteri interi.

## Esito
24/12/2026, parte senza simulatore finita: prima immagine A definitiva, sfondo della 3, `store.py` pronto per le schermate vere, controllo dei caratteri.
Provato che `store.py` riceva bene le schermate con immagini finte a grandezza piena: trova i widget al pixel, si ferma se manca una misura o se la grandezza è sbagliata.
Nella prima, rispetto a quella scelta da William, sono spariti due trattini scuri sul ciglio del prato; il resto è uguale.
Mancano: schermate vere, sì di William sulle sei finite, altre nove lingue. Nessuna spesa, niente su App Store Connect.
