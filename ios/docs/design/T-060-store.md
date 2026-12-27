# T-060 · Immagini dello store per la 2.0

> **Dalla 2.1 la 1, la 2, la 4 e la 6 sono quelle di [T-073](T-073-store-2.1.md).** Gli strumenti sono sempre questi e ora scrivono in `t073/` (altra cartella: `NEAT_STORE=…`).

Designer, 24/12/2026. **Le sessanta immagini sono finite: sei per dieci lingue, con le schermate vere di 962905c (la 3 in giapponese, coreano e nei due cinesi, di 3a1bd62).** Italiano approvato da William con le schermate di prima, titoli compresi (D-079); le altre nove lingue aspettano il suo sì.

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
`T-060-store/scatta.sh APP`, in sottofondo: 30 minuti. Poi `store.py`. Scrive in `t060/schermate/<lingua>/` e in `t060/definitive/<lingua>/`.

1. **La lingua si cambia al telefono intero**, a simulatore spento, non solo all'app: così anche il widget parla quella lingua. Poi si riaccende.
2. **Widget senza rimetterli a mano:** i due widget sono già sulla schermata Home del simulatore «T060» e ci restano. Lo script porta quella pagina per prima, fa contare all'app 6.240 passi col solito finto «ufficio» e fotografa la Home: è l'immagine vera dell'app, in ogni lingua.
3. **L'ora in alto è scritta come la scrive ogni paese:** 09:41 in italiano, 9:41 in giapponese, 8:41 di sera in inglese, coreano e cinese tradizionale (12 ore).
4. **Slo con gli occhi aperti e la stessa posa:** per Home di notte, festa e Salute si fa una raffica, e lo script sceglie lo scatto più vicino a quello italiano approvato. **La festa va guardata sempre a occhio:** Slo esulta solo nei primi secondi, e se la raffica la manca resta ferma. Dalla 2.1 lo script se ne accorge da solo e riprova.
   Se non si comincia dalla Home, lo script prima apre l'app tre volte a vuoto: a simulatore appena acceso la festa perde l'esultanza e i widget restano senza «2.400 più del solito». `store.py` si ferma se nei widget manca quella riga.
5. Il riquadro del grafico si trova da solo, perché con la lingua può spostarsi.

**Quando farli.** Slo crede sempre che sia il 24/12/2026, prima del regalo di Natale. Il grafico e il confronto col solito usano invece il giorno vero, che non si può fingere:
- **solo di giovedì o venerdì.** Da lunedì a mercoledì la settimana ha poche barre; sabato e domenica il widget direbbe «5.900 più del solito», quasi tutti i passi della giornata;
- **fra le 9:41 e le 22:30**, tutte le lingue nello stesso giorno. Lo script si ferma se non è così;
- quindi: stasera, venerdì 25, oppure da giovedì 31. Venerdì il totale della settimana non è più 40.170, perché c'è un giorno in più; resta uguale fra Storico e grafico.

**Il fumetto della 2 è ritagliato dalla schermata.** Provato con frasi finte in inglese, giapponese e cinese, su una e due righe: copre sempre quello piccolo e non esce dal bordo.
**Anche la fascia bassa della 1 viene dalla Home vera**, in ogni lingua. Come si ritaglia: T-073.

## I titoli nelle dieci lingue
Guardati uno per uno sulle immagini, a grandezza piena e in miniatura: nessuno esce, nessuno copre il telefono, gli a capo sono quelli del Traduttore. In francese e in portoghese, nella 6, la targa toccava il telefono: alzata.
Altezza delle lettere, in punti su 440 (in italiano da 57 a 76):

| | Più piccolo | Si legge in miniatura? |
|---|---|---|
| giapponese, 6 | 46 | sì |
| portoghese, 4 | 51 | sì |
| giapponese, 1 | 52 | sì |

L'inglese della 1, che era il più debole, il Traduttore l'ha accorciato in «Slo moves»: ora è a grandezza piena. In portoghese, nella 1, la targa copriva la cediglia di «avança»: ora ha il suo posto.

## Caratteri e altre lingue
**Con i caratteri interi non manca nessun segno** in giapponese, coreano, cinese semplificato e tradizionale: né nei testi dello store già approvati, né in quelli dell'app. Con quelli ridotti dell'app ne mancano 10, 8, 13 e 16. Per lo store quindi si usano gli interi: Dela Gothic One, Black Han Sans, Noto Sans SC e TC, gli stessi file da cui nascono quelli dell'app. Italiano, inglese, spagnolo, francese, tedesco e portoghese: Anton ha tutto.
**Rifatto sui titoli tradotti, sulle targhette e sulle parole della fascia bassa: non manca nessun segno, in nessuna delle dieci lingue.** Il controllo è `T-060-store/caratteri.py`; si ripete solo se cambia una parola.

Corretto l'accento sulle maiuscole della seconda riga («QU'À», «GEHÖREN»), che toccava la riga sopra.

## Che cosa non convince
Niente impedisce di usarle. In ordine di peso:
1. Nella 6 due a capo dell'app lasciano una parola da sola a fine riga: inglese «I / only read», cinese semplificato «我 / 不写入». Si nota solo ingrandendo.
2. Nella 5 titolo e targa dell'app si somigliano in quasi tutte le lingue, di più in francese («Que de chemin parcouru !» e «Le chemin parcouru»). È così anche in italiano, già approvato.

«Niente account» nella 6 resta (deciso).

**Regola di Apple, le immagini devono mostrare l'app in uso:** con D-078 il faccione si vede davvero a ogni avvio, quindi la A mostra una cosa che nell'app c'è. La 2, la 4, la 5 e la 6 hanno schermate intere; la 3 ha i widget veri su uno sfondo nostro, come quella approvata della 1.3.

## Come sono fatte
Tela 440 × 956 punti a 3 pixel. Titolo come le feste dell'app: Anton, prima riga d'oro e seconda bianca col retino, bordo e ombra d'inchiostro, girato di 4°; sotto la targa rossa. Dietro, la città di T-046 che va avanti da un'immagine all'altra, dalla casa al parco, con le tre luci e la neve.
Telefono con cornice nera, filo bianco e ombra dura. Un solo pezzo per immagine esce dal telefono. Nessuna immagine generata, nessuna spesa, nessuna icona.

In `T-060-store/`: `store.py` rifà le immagini (`prova` per i titoli sulle schermate italiane); `scatta.sh` le schermate, con `simulatore.py`; `caratteri.py` i segni. Finché T-041…T-056 non sono uniti legge una copia dei loro script in `t060/sorgenti`.

**In `/Volumes/SSD/Temp/NEAT/t060/`:** `definitive/<lingua>/1.png`…`6.png` la consegna, coi nomi di cartella di `store/screenshots/`; `T-060-<lingua>.jpg` un foglio per lingua; `T-060-tutte.jpg` il foglio unico per il telefono (`store.py tutte`). `definitive/1.png`…`6.png`, fuori dalle cartelle, sono le italiane di 61856bb viste da William: non consegnarle (non sono doppioni di `it/`: cinque su sei sono diverse). `schermate/<lingua>/` gli scatti veri; `T-060-titoli-*.jpg`, `caratteri/`, `build/`, `collaudo/`, `raffica/`, `prova/` di lavoro.

## Esito
24/12/2026, parte senza simulatore finita: prima immagine A definitiva, sfondo della 3, `store.py` pronto per le schermate vere, controllo dei caratteri.
Provato che `store.py` riceva bene le schermate con immagini finte a grandezza piena: trova i widget al pixel, si ferma se manca una misura o se la grandezza è sbagliata.
Nella prima, rispetto a quella scelta da William, sono spariti due trattini scuri sul ciglio del prato; il resto è uguale.

24/12/2026, **sei definitive in italiano finite** con le schermate vere di 61856bb, compilato da un'esportazione del commit. Numeri, ore e frasi controllati uno per uno. Simulatore spento.
Mancano il sì di William e poi le altre nove lingue. Nessuna spesa, niente su App Store Connect, nessun file cancellato.

24/12/2026, **titoli nelle dieci lingue montati, segni controllati, scatti preparati.** Il giro nuovo rifà la 3, la 4, la 5 e la 6 italiane identiche a quelle approvate, pixel per pixel; nella 2 il fumetto si sposta di meno di un pixel, nella 1 la fascia bassa è quella vera, 2 punti più in basso. Simulatore non usato. Nessuna spesa, niente su App Store Connect, nessun file cancellato.

24/12/2026, sera, **sessanta immagini finite**, tutte dello stesso giorno (scatti 18:43–19:19) e dello stesso codice, 962905c compilato da un'esportazione del commit; titoli del commit 920d098. Totale della settimana 40.170, come nell'italiano approvato.
Guardate tutte: nessuna parola tagliata, fumetto della 2 con a capo buoni in ogni lingua, numeri scritti nel modo del paese (6.240, 6,240, 6240, 6 240), niente fuori dalle targhe dell'app, widget tradotti davvero. Rifatta la festa in giapponese e cinese semplificato, dove Slo non esultava; corretta l'ora dello spagnolo nella 3 (il telefono scrive 09:41).
Simulatore «T060» spento. Nessuna spesa, niente su App Store Connect, nessun file cancellato.
Poi, col commit 5ca221c del Traduttore, rimontata solo la 2 nei due cinesi: «quanti» ora è quello dei numeri grandi («多少»), nel titolo tradizionale e nelle due targhe. Segni ricontrollati, nessuno manca; foglio unico rifatto.
Poi, col commit 3a1bd62 (T-063), rifatta la 3 in giapponese, coreano e nei due cinesi: accanto al numero ora c'è «passi» («歩», «걸음», «步»), nel widget medio e nel blocco schermo, visti tutti e quattro sui widget veri. `p.health.read` è solo il testo della finestra di permesso di Apple e non compare in nessuna delle sei.
