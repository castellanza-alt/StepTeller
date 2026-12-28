# T-077 · Accessori di Slo, cielo e sfondi delle feste di febbraio (2.2)

Compito: `ios/tasks/T-077-accessori-e-cielo.md`. Stato: **pezzo A consegnato il 28/12/2026, in attesa del sì del Director** per il pezzo B e per gli altri due sfondi.

## La domanda tecnica
Sì: in `slo.riv` e `slo-entrata.riv` un ingresso numerico `accessorio` (0 niente, 1 mascherina, 2 cappuccio) vale in tutti gli stati. È uno strato a parte, attaccato all'osso della testa: segue passo, corsa, sonno, saluto, esultanza,
tocco e parola senza toccare le animazioni di oggi. Con 0 Slo è identica a oggi. Piume e orecchio vicino arrivano un attimo dopo la testa (molla calcolata sul movimento vero di ogni animazione).

## Che cosa si vede
| Festa | Addosso | Scende | Sfondo |
|---|---|---|---|
| Carnevale | mascherina viola col bordo d'oro, alzata sulla fronte: occhi e ciglia liberi; nastro rosso, tre piume piegate all'indietro | stelle filanti viola, gialle, verdi | Venezia inventata |
| Anno della Capra | cappuccio di lana con corna curve e orecchie; riccioli a nuvoletta, bordo rosso e filo d'oro (provati e tenuti: a grandezza Home restano leggeri) | la neve di oggi | quello di oggi, per ora |
| San Valentino | niente | cuori rossi e rosa, qualcuno doppio | quello di oggi, per ora |

**Venezia** cambia solo `monte` e `citta`: palazzi con finestre ad arco e balconi, due campanili inventati con una palla d'oro in cima (niente croci), ponticelli, gondola vuota, pali a strisce, laguna; dietro, le montagne di oggi più
piccole. Niente persone, scritte, San Marco o Rialto. Treno, torrente, case e strada restano e non stonano: non serve spegnere niente. Sera e notte escono dalle stesse funzioni di luce della città di oggi.

## Quanto è costata Venezia
- **Canva: 0 immagini usate.** Una generata e scartata (da qui si vede solo in miniatura), poi la quota si è fermata. Nessuna spesa.
- **Disegno a mano, a forme** (`venezia.py`): circa 17 minuti dalla prima riga ai pezzi tagliati, prove nell'app comprese, con tre giri di correzione (monti a specchio, giunta sfocata, gondole coperte).
- **Peso: 0,94 MB nelle tre luci**, come i due piani di oggi.
- **Parigi e la Muraglia** possono avere la stessa qualità con lo stesso metodo: luci, neve, taglio e prova sono già pronti, resta il disegno. Consiglio di farle uguali.

## Pesi
| | MB in più |
|---|---|
| Venezia | 0,94 (misurato) |
| `slo.riv` / `slo-entrata.riv` | 0,19 / 0,51 (misurati) |
| forme che scendono, tre luci | 0,06 (misurato) |
| Parigi e Muraglia | circa 1,9 (stima: come Venezia) |
| pose ferme coi due accessori | circa 0,9 (stima: 36 immagini) |
| **Tutto** | **circa 4,5, tetto 5** |

Se serve spazio, `slo-entrata.riv` si alleggerisce abbassando la definizione degli accessori.

## Misure usate nei video (punti di uno schermo da 393)
Stesse tre distanze di `Snow.swift`, tutte dietro Slo; stesse regole di oggi (ferme se l'app è coperta, spente con Riduci movimento).

| | quante | scala | caduta pt/s | oscillazione pt |
|---|---|---|---|---|
| Stelle filanti: lontane, medie, vicine | 5, 4, 3 | 0,46 / 0,64 / 0,84 | 22 / 31 / 41 | 6 / 9 / 12 |
| Cuori: lontani, medi, vicini | 8, 6, 4 | 0,52 / 0,74 / 1 | 19 / 27 / 36 | 7 / 10 / 13 |

In più dondolano: ±0,2 rad le stelle filanti, ±0,3 rad i cuori, un giro ogni 3,2–4,6 s, ognuna con una sua inclinazione di partenza (±0,16 rad).

## Per il Developer, da sapere subito
- All'apertura l'app mostra per un attimo la posa ferma, **senza accessorio**, e poi l'animata con l'accessorio: si vede comparire. Servono le pose ferme coi due accessori (pezzo B).
- I piani di festa hanno altezze dei pezzi diverse da oggi: con le immagini cambiano anche le due voci di `planes` in `mondo.json` (`taglia_festa.py` le scrive in `piani.json`).

## Come sono stati fatti i video
App vera, compilata da una **copia usa e getta** dei sorgenti di `main` in `/Volumes/SSD/Temp/NEAT/t077/build` (mai in commit), con quattro aggiunte di prova: accessorio, forme, frase e gesti scelti all'avvio. Ripresa dal simulatore
iPhone 17 Pro Max a 60 fps. All'arrivo di Slo, quando esce il fumetto, ci sono due piccoli scatti di circa 0,2 s: li fa **anche l'app di oggi** senza accessori, nello stesso simulatore e negli stessi punti.

## File
`disegni.py` accessori · `accessori_rive.py` ingresso e strato in Rive · `ritardo.py` molla di piume e orecchio · `cadono.py` forme · `venezia.py` disegno · `piani_festa.py` tre luci · `taglia_festa.py` pezzi · `strumenti/` anteprime e riprese.
I `strumenti/` puntano alla cartella di lavoro `/Volumes/SSD/Temp/NEAT/t077/`.

## Esito
**Pezzo A, 28/12/2026.** Tre video da 10 s a 60 fps e sei fermi (sera e notte di ogni festa) in `/Volumes/SSD/Temp/NEAT/t077/consegna-a/`; i fermi anche in `T-077-febbraio/fermi-sera-notte.jpg`.
- Visti ingranditi: accessori attaccati alla testa in camminata, arrivo, saluto, tocco e fumetto; contorni dello stesso spessore di Slo; stelle filanti leggibili sui tetti innevati; numeri e fumetto leggibili nelle tre luci.
- Corretto durante la prova: le piume finivano sotto la punta del fumetto, ora sono più basse e piegate all'indietro; la giunta dei monti si vedeva, ora è un taglio netto.
- I video mostrano Venezia salvata a qualità 80; i pezzi consegnati sono a 72, confrontati ingranditi: uguali a occhio.
- Non provato: iPhone vero; `slo-entrata.riv` dentro l'app (solo con Rive sul Mac); le frasi nelle altre lingue. Neo noto: di notte, quando Slo dorme, le Z sfiorano il corno lontano.
