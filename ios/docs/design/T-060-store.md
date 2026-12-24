# T-060 · Immagini dello store per la 2.0

Designer, 24/12/2026. **Italiano approvato da William, titoli compresi (D-079).** Titoli montati e guardati nelle dieci lingue. **Mancano solo gli scatti veri nelle dieci lingue**, col commit di T-063: tutto è pronto per farli di fila.

## I titoli
| | Oggi (1.3) | 2.0 | Che cosa si vede |
|---|---|---|---|
| 1 | Quanti passi hai fatto oggi? / Datti un obiettivo e controllalo | **Tu cammini, Slo va avanti** / Il contapassi che cammina con te | Slo da vicino, passi e strada della Home |
| 2 | Quanti te ne mancano? / In minuti di camminata e chilometri | Quanti te ne mancano? / **Te lo dice Slo, in minuti di camminata** | Home di sera, col fumetto dei minuti ingrandito |
| 3 | Sempre sotto gli occhi / Widget per Home e blocco schermo (era la 5) | uguale | i widget nuovi |
| 4 | Ogni giorno allunga la serie / Ogni 15 giorni di fila arriva un Jolly | uguale | obiettivo raggiunto, 23 giorni di fila, la carta del Jolly |
| 5 | Quanto devi ancora camminare? / Alla velocità che scegli (era la 3) | **Guarda quanta strada hai fatto** / **Settimane, mesi, anni e record** | Storico, col grafico ingrandito |
| 6 | I tuoi dati sono solo tuoi / Nessuno li vede, nemmeno noi + niente account, niente pubblicità, niente tracciamento | uguale | la domanda di Slo su Salute |

In grassetto le parole nuove. Le altre lingue sono in `localizzazione/T-062-titoli.json`: `store.py` legge da lì, quindi se il Traduttore ne cambia uno non si tocca lo script. Perché cambiano: nella Home non ci sono più i chilometri, e la velocità si sceglie in Impostazioni. Nessun titolo dice il genere di chi legge.

## Numeri e ore, uguali dappertutto
| | Ora | Luce | Passi | Serie e Jolly |
|---|---|---|---|---|
| 1 faccione | nessuna (non c'è telefono) | giorno | 6.240, 38 minuti | |
| 2 Home | 20:41 | notte | 7.300, mancano 2.700 e 27 minuti | 22 · 3 |
| 3 widget | 09:41 | giorno | 6.240, 38 minuti, 2.400 più del solito | |
| 4 festa | **19:41** | sera | 10.400 | 23 giorni |
| 5 Storico | 09:41 | giorno | 6.240; settimana 40.170, media 11.310 | 22 · 3, prossimo tra 8 giorni |
| 6 Salute | 20:41 | notte | | |

**La festa è alle 19:41, non alle 20:41:** nell'app la sera finisce alle 20:30. Alle 20:41 sarebbe già notte e, con l'obiettivo raggiunto, Slo dorme. La frase dei minuti della 2 si dice dalle 20 alle 22: lì 20:41 va bene.

**Controllati uno per uno nelle immagini finite:** 10.000 − 6.240 = 3.760 passi, 38 minuti (1 e 3); 10.000 − 7.300 = 2.700 passi, 27 minuti (2). La settimana è la stessa nello Storico e nel grafico: lunedì, martedì e mercoledì fanno 33.930, cioè 11.310 di media, più i 6.240 di oggi fanno 40.170. La serie è 22, e 23 a obiettivo raggiunto; 22 è 15 + 7, quindi il prossimo Jolly è tra 8 giorni.

## L'immagine 3
Via le icone delle altre app. Lo sfondo del telefono è nostro, disegnato: cielo chiaro, neve, tre colline col bordo d'inchiostro e la bandiera del traguardo. È chiaro perché i widget blu si stacchino. Sopra, solo NEAT, nell'ordine dell'immagine approvata della 1.3: piccolo, medio, blocco schermo.
- I due widget sono quelli veri, messi sulla Home del simulatore e ritagliati: lo script li trova da solo.
- Del blocco schermo si prendono solo i segni bianchi, dalla pagina di prova dell'app, su una targhetta blu scuro nostra: non è la foto di un blocco schermo vero.
- **«2.400 più del solito» l'ha calcolato l'app**, alle 9:41 con 6.240 passi e il solito finto «ufficio» (chi va al lavoro a piedi verso le 8).

## Come si fanno le schermate vere, dieci lingue
`T-060-store/scatta.sh APP`, in sottofondo: circa mezz'ora (stima, da provare). Poi `store.py`. Scrive in `t060/schermate/<lingua>/` e in `t060/definitive/<lingua>/`.

1. **La lingua si cambia al telefono intero**, a simulatore spento, non solo all'app: così anche il widget parla quella lingua. Poi si riaccende.
2. **Widget senza rimetterli a mano:** i due widget sono già sulla schermata Home del simulatore «T060» e ci restano. Lo script porta quella pagina per prima, fa contare all'app 6.240 passi col solito finto «ufficio» e fotografa la Home: è l'immagine vera dell'app, in ogni lingua.
3. **L'ora in alto è scritta come la scrive ogni paese:** 09:41 in italiano, 9:41 in spagnolo e giapponese, 8:41 di sera in inglese, coreano e cinese tradizionale (12 ore).
4. **Slo con gli occhi aperti e la stessa posa:** per Home di notte, festa e Salute si fa una raffica, e lo script sceglie lo scatto più vicino a quello italiano approvato.
5. Il riquadro del grafico si trova da solo, perché con la lingua può spostarsi.

**Quando farli.** Slo crede sempre che sia il 24/12/2026, prima del regalo di Natale. Il grafico e il confronto col solito usano invece il giorno vero, che non si può fingere:
- **solo di giovedì o venerdì.** Da lunedì a mercoledì la settimana ha poche barre; sabato e domenica il widget direbbe «5.900 più del solito», quasi tutti i passi della giornata;
- **fra le 9:41 e le 22:30**, tutte le lingue nello stesso giorno. Lo script si ferma se non è così;
- quindi: stasera, venerdì 25, oppure da giovedì 31. Venerdì il totale della settimana non è più 40.170, perché c'è un giorno in più; resta uguale fra Storico e grafico.

**Il fumetto della 2 è ritagliato dalla schermata.** Provato con frasi finte in inglese, giapponese e cinese, su una e due righe: copre sempre quello piccolo e non esce dal bordo.
**Anche la fascia bassa della 1 ora viene dalla Home vera**, in ogni lingua; di disegnato resta solo il contorno per ritagliarla. Se il disegno e la schermata non si somigliano lo script si ferma.

## I titoli nelle dieci lingue
Guardati uno per uno sulle immagini, a grandezza piena e in miniatura: nessuno esce, nessuno copre il telefono, gli a capo sono quelli del Traduttore. In francese e in portoghese, nella 6, la targa toccava il telefono: alzata.
Altezza delle lettere, in punti su 440 (in italiano da 57 a 76):

| | Più piccolo | Si legge in miniatura? |
|---|---|---|
| giapponese, 6 | 46 | sì |
| inglese, 1 | 48 | sì, ma è la prima immagine e il titolo è un terzo più piccolo dell'italiano (71) |
| portoghese, 4 | 51 | sì |
| giapponese, 1 | 52 | sì |

Nessuno da accorciare per forza. Se il Traduttore trova per la 1 inglese una seconda riga di 13 lettere o meno al posto di «Slo moves forward» (17), arriva alla grandezza dell'italiano.

## Caratteri e altre lingue
**Con i caratteri interi non manca nessun segno** in giapponese, coreano, cinese semplificato e tradizionale: né nei testi dello store già approvati, né in quelli dell'app. Con quelli ridotti dell'app ne mancano 10, 8, 13 e 16. Per lo store quindi si usano gli interi: Dela Gothic One, Black Han Sans, Noto Sans SC e TC, gli stessi file da cui nascono quelli dell'app. Italiano, inglese, spagnolo, francese, tedesco e portoghese: Anton ha tutto.
**Rifatto sui titoli tradotti, sulle targhette e sulle parole della fascia bassa: non manca nessun segno, in nessuna delle dieci lingue.** Il controllo è `T-060-store/caratteri.py`; si ripete solo se cambia una parola.

Corretto l'accento sulle maiuscole della seconda riga («QU'À», «GEHÖREN»), che toccava la riga sopra.

## Che cosa resta da fare
- **Gli scatti veri nelle dieci lingue**, italiano compreso, col commit di T-063. `scatta.sh` nuovo non è mai girato: provati da soli la sintassi, le ore, il fuso, la scelta dello scatto e, su copie dei file, il cambio di lingua e di pagina. Il punto da guardare per primo è il widget nella seconda lingua.
- «Niente account» nella 6 resta (deciso).

**Regola di Apple, le immagini devono mostrare l'app in uso:** con D-078 il faccione si vede davvero a ogni avvio, quindi la A mostra una cosa che nell'app c'è. La 2, la 4, la 5 e la 6 hanno schermate intere; la 3 ha i widget veri su uno sfondo nostro, come quella approvata della 1.3.

## Come sono fatte
Tela 440 × 956 punti a 3 pixel. Titolo come le feste dell'app: Anton, prima riga d'oro e seconda bianca col retino, bordo e ombra d'inchiostro, girato di 4°; sotto la targa rossa. Dietro, la città di T-046 che va avanti da un'immagine all'altra, dalla casa al parco, con le tre luci e la neve.
Telefono con cornice nera, filo bianco e ombra dura. Un solo pezzo per immagine esce dal telefono. Nessuna immagine generata, nessuna spesa, nessuna icona.

In `T-060-store/`: `store.py` rifà le immagini (`prova` per i titoli sulle schermate italiane, `confronta` per la fascia bassa); `scatta.sh` le schermate, con `simulatore.py`; `caratteri.py` i segni. Finché T-041…T-056 non sono uniti legge una copia dei loro script in `t060/sorgenti`.

**In `/Volumes/SSD/Temp/NEAT/t060/`:** `definitive/1.png`…`6.png` le sei italiane approvate, di 61856bb; `definitive/<lingua>/` quelle che verranno, coi nomi di cartella di `store/screenshots/`; `T-060-titoli-1.jpg`…`6.jpg` i titoli nelle dieci lingue, un foglio per immagine; `T-060-titoli-miniature.jpg` tutte e sessanta in piccolo; `schermate/`, `caratteri/`, `build/`, `collaudo/`, `raffica/` di lavoro.

## Esito
24/12/2026, parte senza simulatore finita: prima immagine A definitiva, sfondo della 3, `store.py` pronto per le schermate vere, controllo dei caratteri.
Provato che `store.py` riceva bene le schermate con immagini finte a grandezza piena: trova i widget al pixel, si ferma se manca una misura o se la grandezza è sbagliata.
Nella prima, rispetto a quella scelta da William, sono spariti due trattini scuri sul ciglio del prato; il resto è uguale.

24/12/2026, **sei definitive in italiano finite** con le schermate vere di 61856bb, compilato da un'esportazione del commit. Numeri, ore e frasi controllati uno per uno. Simulatore spento.
Mancano il sì di William e poi le altre nove lingue. Nessuna spesa, niente su App Store Connect, nessun file cancellato.

24/12/2026, **titoli nelle dieci lingue montati, segni controllati, scatti preparati.** Il giro nuovo rifà la 3, la 4, la 5 e la 6 italiane identiche a quelle approvate, pixel per pixel; nella 2 il fumetto si sposta di meno di un pixel, nella 1 la fascia bassa è quella vera, 2 punti più in basso. Simulatore non usato. Nessuna spesa, niente su App Store Connect, nessun file cancellato.
