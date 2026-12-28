# T-077 · Accessori di Slo, cielo e sfondi delle feste di febbraio (2.2)

Compito: `ios/tasks/T-077-accessori-e-cielo.md`. Stato: **tutto consegnato il 28/12/2026**: Carnevale, Parigi, Grande Muraglia. Venezia accettata dal Director; Parigi e Muraglia corrette lo stesso giorno come chiesto (vedi Esito). Ordine e date: D-089.
**Da fare prima di unire (Developer):** togliere le pose con l'accessorio dai widget, altrimenti si passa il tetto di 5 MB (vedi «Pesi»).

## Carnevale: file definitivi e dove stanno
| Che cosa | Dove | MB in più |
|---|---|---|
| Slo della Home e del faccione d'apertura, con mascherina e cappuccio dentro | `App/Slo/slo.riv`, `App/Intro/slo-entrata.riv` | 0,19 + 0,51 |
| 18 pose ferme con la mascherina, 560 × 560 | `Shared/Mondo/slo/<posa>_<luce>_mascherina.webp` | 0,45 |
| Stelle filanti, tre forme nelle tre luci, 3 pixel per punto | `App/Strada/cade/stella-<1…3>_<luce>.webp` | 0,04 |
| Venezia: `monte`, `citta` e le loro quote | `App/Strada/venezia/`, con `piani.json` | 0,97 |
| **Tutto** | | **2,16** |

- Pose: `ferma`, `cammina`, `dorme`, `felice`, `esulta`, `saluta`. Le due dei widget (`vicino`, `vicino-festa`) non si toccano. Rifatte senza accessorio con lo stesso metodo coincidono con quelle di oggi: stessa trasparenza, stesso posto.
- **Peso doppio da evitare:** `project.yml` copia `Shared/Mondo` anche nei widget, che le pose con l'accessorio non le usano: vedi «Pesi».
- Cartella, nomi e `piani.json` sono quelli che il ramo `task/T-078-feste` si aspetta: provati lì, entrano senza cambiare codice. Fa eccezione `cade/`, che in `Snow.swift` è da collegare: `strumenti/stelle-in-snow.patch`
  è la modifica che ho usato per la prova (su 9a22558), per stelle filanti e cuori insieme, con le misure qui sotto. È un riferimento: decide il Developer.

## Venezia: il campanile grande, e perché la cima sta a 222
Il foglio chiede la cima a 165-180 e, su iPhone SE, nessuna cima sotto i pulsanti. **Insieme non si può.** Fatto e provato a 169: sul SE la torre finiva dietro il pulsante dello Storico al 25% e dietro il numero dei Jolly al 60%.
- Sul SE pulsanti e numeri scendono fino a **quota 222**; i tetti davanti arrivano a 266. Restano **44 punti** in cui un monumento si vede sempre e su ogni telefono.
- Spostarlo di lato non basta: fra il 25 e il 60% si muove di 149 punti, lo spazio libero in alto è di 104.
- **Fatto così:** cima a 222, loggia larga e di mattone rosa che comincia a 266, cupoletta con la neve, palla d'oro. Nello stesso gruppo una cupola bassa e una torre sottile, aggiunte da me: al 40%, dove dei palazzi non si vede niente,
  è il profilo di torri e cupola a dire Venezia, non un campanile solo. Le torri di `citta` sono scese di 10-19 punti per la stessa ragione, tranne una.
- **Vale anche per le altre città:** quello che deve farsi riconoscere sta fra quota 222 e 266, centro intorno a 430.
- **Da scoprire lungo la strada (D-089):** bandierine di carta tese fra le case all'inizio (intorno al 12%), drappi rossi e viola sui balconi e un gabbiano sul ponte a metà (60%), un gatto nero su una terrazza verso la fine (95%). Di notte restano, più spenti.
- La versione alta è in `/Volumes/SSD/Temp/NEAT/t077/venezia-2-pezzi/`: sui telefoni grandi è più bella, sul SE no.

## Parigi (10-24 febbraio): file, misure, scelte
| Che cosa | Dove | MB in più |
|---|---|---|
| Parigi: `monte`, `citta` e le loro quote | `App/Strada/parigi/`, con `piani.json` | 0,98 |
| Cuori, tre forme nelle tre luci, 3 pixel per punto | `App/Strada/cade/cuore-<1…3>_<luce>.webp` | 0,01 |

- **La torre** (`monte`): centro a quota **437**, cabina a 229, punta a **215**. Non 165-180: fino a 222 su iPhone SE ci sono i pulsanti, come per il campanile. Sotto quella riga entra solo l'antenna, che è sottile e passa accanto
  al pulsante dello Storico (25%) e sotto ai Jolly (60%) senza toccarli. A 444 si allineava col comignolo della casa di davanti e al 25% sembrava appoggiata lì.
- È un poco più larga di quella vera: al 25 e al 40% se ne vedono solo gli ultimi 50-70 punti e deve bastare quel pezzo. **Di sera e di notte è spenta**, nessuna luce addosso.
- Dietro i tetti non ci sono montagne: c'è il cielo, e la torre stacca meglio. `citta` è inventata: palazzi color crema coi tetti di zinco, balconi di ferro, botteghe con le tende a strisce (nessuna scritta), lungofiume, alberelli, chiatte.
- **Da scoprire lungo la strada:** all'inizio il mulino di legno chiaro sulla collina (2-25%); a metà la mongolfiera col cuore, i due gatti sul tetto con le code a cuore e la chiatta dei fiori (40-75%); verso la fine il ponticello coi fiori, la bicicletta e le
  lampadine a cuore, accese la sera (82-97%).
- Nessuna chiesa, nessun simbolo religioso, nessuna persona. Il mulino è inventato: assi di legno chiaro, base di pietra, tetto grigio. **Mai rosso:** richiamerebbe il Moulin Rouge, che è un marchio.

## Grande Muraglia (5-20 febbraio, cinese semplificato): file, misure, scelte
| Che cosa | Dove | MB in più |
|---|---|---|
| Muraglia: `monte`, `citta` e le loro quote | `App/Strada/muraglia/`, con `piani.json` | 0,72 |
| 18 pose ferme col cappuccio, 560 × 560 | `Shared/Mondo/slo/<posa>_<luce>_cappuccio.webp` | 0,56 |

- **La Muraglia** (`monte`) corre su tutta la cresta, da un capo all'altro della strada: si riconosce in tutti e cinque i punti, anche al 40%. Torri quadrate coi merli, le più alte con la cima intorno a quota **222**; da due di loro un
  ramo scende a serpentina verso il lago, con una torre più grande e più vicina.
- `citta` è solo natura: due file di colline innevate, pini a punta come quelli di `monte`, rocce, il lago e un ponte di pietra ad arco basso. **Niente case, tetti curvi, padiglioni, alberi in fiore, pini a strati, gru, bambù o barche:** da lontano
  sembrerebbero giapponesi. Nessuna lanterna, nessun drago, nessuna scritta, nessuna persona.
- Scende la neve di oggi. La notte sono accese solo le finestre delle torri.
- **Da scoprire lungo la strada:** all'inizio una capra col capretto su un sasso (2-30%); a metà un aquilone sfuggito a qualcuno e una capra che passa il ponte (40-75%); verso la fine una capra che si affaccia fra i merli di una torre (60-97%).
- Su iPhone SE, al 60%, la capra della torre è mezza fuori dal bordo destro, sotto il pulsante delle Impostazioni: esce libera poco dopo e al 95% è in piena vista.

## La domanda tecnica
Sì: in `slo.riv` e `slo-entrata.riv` un ingresso numerico `accessorio` (0 niente, 1 mascherina, 2 cappuccio) vale in tutti gli stati. È uno strato a parte, attaccato all'osso della testa: segue passo, corsa, sonno, saluto, esultanza,
tocco e parola senza toccare le animazioni di oggi. Con 0 Slo è identica a oggi. Piume e orecchio vicino arrivano un attimo dopo la testa (molla calcolata sul movimento vero di ogni animazione).

## Che cosa si vede
| Festa | Addosso | Scende | Sfondo |
|---|---|---|---|
| Carnevale | mascherina viola col bordo d'oro, alzata sulla fronte: occhi e ciglia liberi; nastro rosso, tre piume piegate all'indietro | stelle filanti viola, gialle, verdi | Venezia inventata |
| Anno della Capra | cappuccio di lana con corna curve e orecchie; riccioli a nuvoletta, bordo rosso e filo d'oro (provati e tenuti: a grandezza Home restano leggeri) | la neve di oggi | Grande Muraglia in cinese semplificato; quello di oggi in cinese tradizionale e coreano |
| San Valentino | niente | cuori rossi e rosa, qualcuno doppio | Parigi |

**Venezia** cambia solo `monte` e `citta`: palazzi con finestre ad arco e balconi, campanili inventati con una palla d'oro in cima (niente croci), una cupola, ponticelli, gondola vuota, pali a strisce, laguna; dietro, le montagne di oggi più
piccole. Niente persone, scritte, San Marco o Rialto. Treno, torrente, case e strada restano e non stonano: non serve spegnere niente. Sera e notte escono dalle stesse funzioni di luce della città di oggi.

## Quanto è costata Venezia
- **Canva: 0 immagini usate.** Una generata e scartata (da qui si vede solo in miniatura), poi la quota si è fermata. Nessuna spesa.
- **Disegno a mano, a forme** (`venezia.py`): circa 17 minuti dalla prima riga ai pezzi tagliati, prove nell'app comprese, con tre giri di correzione (monti a specchio, giunta sfocata, gondole coperte).
- **Peso: 0,94 MB nelle tre luci**, come i due piani di oggi.
- **Parigi e la Muraglia** possono avere la stessa qualità con lo stesso metodo: luci, neve, taglio e prova sono già pronti, resta il disegno. Consiglio di farle uguali.

## Pesi (misurati sui file definitivi)
| | MB in più |
|---|---|
| `slo.riv` e `slo-entrata.riv` | 0,69 |
| 36 pose ferme: mascherina 0,45, cappuccio 0,56 | 1,01 |
| Venezia / Parigi / Muraglia | 0,98 / 0,98 / 0,72 |
| stelle filanti e cuori | 0,06 |
| **Tutto** | **4,43, tetto 5** |

**Attenzione:** è così solo se le pose con l'accessorio restano fuori dai widget. Oggi (`task/T-078-feste`, 9a22558) `project.yml` copia tutta la cartella `Shared/Mondo` anche lì: le stesse 36 immagini due volte, **5,4 MB**.
Se toglierle dai widget è scomodo, l'alternativa è spostarle in una cartella che sta solo nell'app.

## Misure di quello che scende (punti di uno schermo da 393)
Stesse tre distanze di `Snow.swift`, tutte dietro Slo; stesse regole di oggi (ferme se l'app è coperta, spente con Riduci movimento).

| | quante | scala | caduta pt/s | oscillazione pt |
|---|---|---|---|---|
| Stelle filanti: lontane, medie, vicine | 5, 4, 3 | 0,46 / 0,64 / 0,84 | 22 / 31 / 41 | 6 / 9 / 12 |
| Cuori: lontani, medi, vicini | 8, 6, 4 | 0,42 / 0,60 / 0,80 | 19 / 27 / 36 | 7 / 10 / 13 |

In più dondolano: ±0,2 rad le stelle filanti, ±0,3 rad i cuori, un giro ogni 3,2–4,6 s, ognuna con una sua inclinazione di partenza (±0,16 rad).

## Per il Developer, da sapere subito
- All'apertura l'app mostra per un attimo la posa ferma e poi l'animata: con le pose nuove la mascherina c'è già. Lo stesso vale per il cappuccio.
- I piani di festa hanno altezze dei pezzi diverse da oggi: stanno in `piani.json`, accanto alle immagini. Larghezze, velocità e numero di pezzi sono quelli di oggi.
- Stelle filanti e cuori si danno a turno: forma `(numero nella fila + distanza) % 3 + 1`. Così le tre forme sono sempre tutte sullo schermo.

## Come sono stati fatti i video
App vera, compilata da una **copia usa e getta** dei sorgenti di `main` in `/Volumes/SSD/Temp/NEAT/t077/build` (mai in commit), con quattro aggiunte di prova: accessorio, forme, frase e gesti scelti all'avvio. Ripresa dal simulatore
iPhone 17 Pro Max a 60 fps. All'arrivo di Slo, quando esce il fumetto, ci sono due piccoli scatti di circa 0,2 s: li fa **anche l'app di oggi** senza accessori, nello stesso simulatore e negli stessi punti.

## File
`disegni.py` accessori · `accessori_rive.py` ingresso e strato in Rive · `ritardo.py` molla di piume e orecchio · `cadono.py` forme · `pose_ferme.py` pose con l'accessorio · `venezia.py`, `parigi.py`, `muraglia.py` disegni · `piani_festa.py` tre luci · `taglia_festa.py` pezzi · `strumenti/` anteprime e riprese.
I `strumenti/` puntano alla cartella di lavoro `/Volumes/SSD/Temp/NEAT/t077/`.

## Esito
**Due correzioni chieste dal Director, 28/12/2026.** Stessi nomi dei file: si sostituiscono le cartelle `App/Strada/parigi/` e `App/Strada/muraglia/` intere. **Anche `muraglia/piani.json` è cambiato**, perché le colline hanno altezze diverse dalle case.
- **Parigi:** mulino di legno chiaro su base di pietra, tetto grigio, pale come prima. Cambia solo `monte`.
- **Muraglia:** `citta` rifatta con sole colline, pini a punta, rocce, lago e un ponte di pietra. `monte` è rimasto identico. Il foglio diceva già «niente tetti curvi, pagode o ciliegi»: errore mio nella prima consegna.
- **Trovato e corretto da me:** a Parigi, di sera e di notte, alcune finestre accese galleggiavano sulla neve e sulle siepi (erano di case nascoste dalla collina). Venezia ricontrollata: non succede.
- Rifatti gli scatti di tutte e due: tre luci, iPhone 17 Pro Max e iPhone SE.

**Grande Muraglia e cappuccio, 28/12/2026.** Stessa prova, app in cinese semplificato, data finta 12 febbraio 2027: 20 scatti in `T-077-febbraio/scatti-muraglia.jpg` (iPhone 17 Pro Max nelle tre luci, ultima fila iPhone SE di giorno).
- Cappuccio presente dalla prima immagine, corna libere dalla punta del fumetto, frasi cinesi leggibili nelle tre luci. Lo sfondo si accende da solo con lingua e data: nessuna modifica al codice.
- Corretto durante la prova: l'aquilone sembrava una farfalla (ora è a rombo, con la coda), la capra sulla torre era troppo piccola, i costoni di neve tutti uguali.
- Provati anche iPhone SE di sera e di notte; coreano e cinese tradizionale (cappuccio e neve, sfondo di oggi, come deciso); l'apertura vera: il faccione entra col cappuccio, sbatte gli occhi, si rimpicciolisce e saluta senza salti.
- Neo noto: nella presentazione iniziale la punta del fumetto tocca il corno lontano. Nella Home no.
- Non provato: iPhone vero.

**Parigi definitiva, 28/12/2026.** Stessa prova di Venezia, sul ramo T-078 aggiornato (9a22558), data finta 12 febbraio 2027: 20 scatti in `T-077-febbraio/scatti-parigi.jpg` (iPhone 17 Pro Max nelle tre luci, ultima fila iPhone SE di giorno).
- La torre si riconosce al 25, 40 e 60%; su iPhone SE la punta resta libera in tutti e cinque i punti. Cuori leggibili nelle tre luci, davanti ai tetti e nel cielo.
- Corretto durante la prova: mulino nascosto dalle case, vetrine accese disegnate sopra le tende, lampioni confusi con le finestre.
- Provato anche iPhone SE di sera e di notte. Non provato: iPhone vero, il cambio da Venezia a Parigi a mezzanotte con l'app aperta.

**Carnevale definitivo, 28/12/2026.** Provato dentro l'app del ramo T-078 (copia usa e getta, data finta 7-9 febbraio 2027), non solo nei disegni: 20 scatti al 5, 25, 40, 60 e 95% dell'obiettivo, iPhone 17 Pro Max nelle tre luci e
iPhone SE di giorno. Tutti insieme in `T-077-febbraio/scatti-pro-max.jpg` e `scatti-se.jpg`; interi in `/Volumes/SSD/Temp/NEAT/t077/scatti/`.
- Al 25, 40 e 60% Venezia si riconosce senza leggere la frase. Il punto più debole resta il 40%: si vedono solo torri, loggia e cupola sopra i tetti.
- iPhone SE: nessuna cima sotto pulsanti e numeri, in nessuno dei cinque punti.
- La mascherina c'è dalla prima immagine della Home; la frase del giorno esce e sta nel fumetto.
- Apertura vera col faccione (`slo-entrata.riv` dentro l'app, mancava nel pezzo A): parte già con la mascherina, ride, si rimpicciolisce e passa la mano a Slo della Home senza salti.
- Non provato: iPhone vero; iPhone SE di sera e di notte; fotogrammi al secondo con questi file definitivi (misurati dal Developer con quelli di prova).
- Non toccati: codice Swift, widget, icona, immagini dello store, `CHANGELOG.md` (la 2.2 la apre il ramo T-078).

**Pezzo A, 28/12/2026.** Tre video da 10 s a 60 fps e sei fermi (sera e notte di ogni festa) in `/Volumes/SSD/Temp/NEAT/t077/consegna-a/`; i fermi anche in `T-077-febbraio/fermi-sera-notte.jpg`.
- Visti ingranditi: accessori attaccati alla testa in camminata, arrivo, saluto, tocco e fumetto; contorni dello stesso spessore di Slo; stelle filanti leggibili sui tetti innevati; numeri e fumetto leggibili nelle tre luci.
- Corretto durante la prova: le piume finivano sotto la punta del fumetto, ora sono più basse e piegate all'indietro; la giunta dei monti si vedeva, ora è un taglio netto.
- I video mostrano Venezia salvata a qualità 80; i pezzi consegnati sono a 72, confrontati ingranditi: uguali a occhio.
- Non provato: iPhone vero; `slo-entrata.riv` dentro l'app (solo con Rive sul Mac); le frasi nelle altre lingue. Neo noto: di notte, quando Slo dorme, le Z sfiorano il corno lontano.
