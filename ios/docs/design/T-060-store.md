# T-060 · Immagini dello store per la 2.0

Designer, 24/12/2026. **Le sei definitive in italiano sono finite**, tutte con schermate vere del codice 61856bb. Prima immagine **A, solo il faccione (D-078)**. Aspettano il sì di William, titoli compresi, prima di tradurre.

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

## Come si fanno le schermate vere
1. `T-060-store/scatta.sh APP` (build Debug): Home di giorno e di notte, festa, Storico, grafico, Salute, pagina dei widget. Usa un simulatore suo («T060», iPhone 17 Pro Max), lo spegne alla fine e non cancella niente. Non usa `debugTestFlight`.
2. **L'ora è vera per tutta l'app**, non solo per Slo: si lancia con un fuso orario per cui adesso sono le 9:41, o le 20:41. Serve al confronto col solito, che l'app fa con l'orologio vero.
3. Festa e Salute: con `T060_RAFFICA=cartella` si fanno più scatti e si sceglie (Slo che esulta, occhi aperti).
4. `T060_ACCESO=1 scatta.sh APP solito`, poi a mano i due widget sulla Home: tenere premuto, Modifica, Aggiungi widget, NEAT. Si salva `widget.png` entro due ore, finché il confronto vale. Poi spegnere il simulatore.
5. `store.py`, poi `store.py foglio`. Se una schermata non è 1320 × 2868 si ferma. `GRAFICO`, in `store.py`, è il riquadro del grafico: da rimisurare se la pagina cambia.

Non di lunedì: il grafico della settimana usa i giorni veri e avrebbe una barra sola. Dal 25/12 al 6/1 dare `T060_GIORNO=2026-12-20`, se no arriva il regalo di Natale. Dopo, la data nel grafico cambia («21 – 27 dicembre»): per le altre lingue, tutte le schermate nello stesso giorno.

**Il fumetto della 2 è ritagliato dalla schermata**, non più ridisegnato: stesse parole e stesso a capo dell'app, in qualunque lingua.

## Caratteri e altre lingue
**Con i caratteri interi non manca nessun segno** in giapponese, coreano, cinese semplificato e tradizionale: né nei testi dello store già approvati, né in quelli dell'app. Con quelli ridotti dell'app ne mancano 10, 8, 13 e 16. Per lo store quindi si usano gli interi: Dela Gothic One, Black Han Sans, Noto Sans SC e TC, gli stessi file da cui nascono quelli dell'app. Italiano, inglese, spagnolo, francese, tedesco e portoghese: Anton ha tutto.
Il controllo è `T-060-store/caratteri.py`; **va rifatto dopo la traduzione**, perché le parole nuove in coreano e cinese non ci sono ancora.

`T-060-titoli-lingue.png` mostra i titoli in francese, tedesco, giapponese, coreano e cinese: stanno tutti su due righe e nessuno esce. I riquadri vuoti sono i titoli nuovi non tradotti. Le parole nuove in francese, tedesco e giapponese le ho tradotte io solo per misurarle: le rifà il Traduttore. Inglese, spagnolo e portoghese non provati.
Corretto anche l'accento sulle maiuscole della seconda riga («QU'À», «GEHÖREN»), che toccava la riga sopra.

## Che cosa resta provvisorio
- **Titoli nuovi** (1, 5 e il sottotitolo della 2): li deve vedere William.
- **Altre nove lingue:** traduzione, schermate e controllo dei segni, dopo il suo sì.
- **Nella 1 la fascia bassa è disegnata dai miei script**, non fotografata. Confrontata con la Home vera a 6.240 passi: stesse parole, numeri e forme, 2 punti più in alto.
- **Da decidere, nella 6:** la targhetta dice «Niente account» (già nella 1.3) e poco sotto Slo dice «i dati restano nel tuo account Apple». È vero tutto e due, ma si leggono insieme. Se disturba: «Niente registrazione».

**Regola di Apple, le immagini devono mostrare l'app in uso:** con D-078 il faccione si vede davvero a ogni avvio, quindi la A mostra una cosa che nell'app c'è. La 2, la 4, la 5 e la 6 hanno schermate intere; la 3 ha i widget veri su uno sfondo nostro, come quella approvata della 1.3.

## Come sono fatte
Tela 440 × 956 punti a 3 pixel. Titolo come le feste dell'app: Anton, prima riga d'oro e seconda bianca col retino, bordo e ombra d'inchiostro, girato di 4°; sotto la targa rossa. Dietro, la città di T-046 che va avanti da un'immagine all'altra, dalla casa al parco, con le tre luci e la neve.
Telefono con cornice nera, filo bianco e ombra dura. Un solo pezzo per immagine esce dal telefono. Nessuna immagine generata, nessuna spesa, nessuna icona.

In `T-060-store/`: `store.py` rifà le immagini, `store.py foglio` i fogli, `store.py lingue` la prova dei titoli; `scatta.sh` le schermate; `caratteri.py` i segni. Finché T-041…T-056 non sono uniti legge una copia dei loro script in `t060/sorgenti`.

**In `/Volumes/SSD/Temp/NEAT/t060/`:** **`definitive/1.png`…`6.png`: le sei da consegnare, 1320 × 2868**; `T-060-definitive.jpg` (tre per riga), `T-060-definitive-in-fila.jpg` (come nello store), `T-060-prima.jpg`, `T-060-titoli-lingue.png`; `schermate/` ha quelle vere; `build/` è l'app compilata da 61856bb; `T-060-store*.jpg` e `pezzi/1B.png` sono della bozza, superati; `caratteri/` ha i quattro caratteri interi.

## Esito
24/12/2026, parte senza simulatore finita: prima immagine A definitiva, sfondo della 3, `store.py` pronto per le schermate vere, controllo dei caratteri.
Provato che `store.py` riceva bene le schermate con immagini finte a grandezza piena: trova i widget al pixel, si ferma se manca una misura o se la grandezza è sbagliata.
Nella prima, rispetto a quella scelta da William, sono spariti due trattini scuri sul ciglio del prato; il resto è uguale.

24/12/2026, **sei definitive in italiano finite** con le schermate vere di 61856bb, compilato da un'esportazione del commit. Numeri, ore e frasi controllati uno per uno. Simulatore spento.
Mancano il sì di William e poi le altre nove lingue. Nessuna spesa, niente su App Store Connect, nessun file cancellato.
