# T-078 · Le feste si accendono e si spengono da sole

Director, 28/12/2026. **Developer.** Ramo `task/T-078-feste`, da `main`. Decisione D-087; tabella e motivi in `docs/stagioni/proposte/2026-12-28.md`. Apre la **2.2**: sezione nuova in cima a `CHANGELOG.md`, `MARKETING_VERSION` 2.2.

## Che cosa fare
1. **La regola, funzione pura in `StepTellerCore`:** data del telefono e lingua dell'app → festa di oggi, o nessuna. Date con l'anno scritto, così nel 2028 non torna la Capra. Niente rete, niente posizione, nessun interruttore.

| Febbraio 2027 | Tutti | zh-Hans, zh-Hant | ko |
|---|---|---|---|
| 4 | Carnevale | Carnevale | Carnevale |
| 5, 6 | Capra | Capra | Capra |
| 7, 8, 9 | Carnevale | Capra | Capra |
| 10-13 | niente | Capra | niente |
| 14 | San Valentino | San Valentino | San Valentino |

2. **Una festa è:** un accessorio di Slo (nessuno, mascherina, cappuccio), che cosa scende (fiocchi, stelle filanti, cuori), una frase del giorno e al massimo una frase al tocco. Fuori dalle feste tutto resta com'è oggi.
3. **Che cosa scende:** `Snow` impara a far cadere altre forme, con immagini e misure del Designer. Stesse regole di oggi: dietro interfaccia e numeri, ferma fuori vista, niente con Riduci movimento.
   **Lo sfondo della festa** (aggiunta di William, 28/12): nei giorni di festa i piani `monte` e `citta` di `App/Strada` vengono da un altro gruppo di immagini, gli altri restano. Venezia a Carnevale, Parigi a San Valentino, Grande
   Muraglia per la Capra, tranne in coreano e cinese tradizionale, dove resta il paesaggio di oggi. Si caricano solo le immagini della festa del giorno: la memoria non deve crescere. Il cambio non si vede a metà.
4. **L'accessorio** arriva dal Designer come ingresso numerico `accessorio` di `slo.riv` e `slo-entrata.riv` (da confermare in T-077 A) e nelle immagini ferme: non deve comparire di colpo né all'avvio né al cambio.
   Finché i file non ci sono, usa segnaposto.
5. **La frase del giorno:** la dice Slo da sola alla prima apertura di ogni giorno di festa, una volta; poi tornano le frasi di sempre. Quel giorno le due frasi invernali al tocco lasciano il posto a quella della festa.
   La fascetta coi minuti resta visibile mentre Slo dice la frase della festa (regola di D-076).
6. **Mezzanotte con l'app aperta, e ritorno dallo sfondo il giorno dopo:** la festa cambia senza riavviare.
7. **Anteprima solo in TestFlight:** in Impostazioni una riga «Prova le feste» con Oggi, Carnevale, Capra, San Valentino. A gennaio William deve poterle vedere senza spostare la data del telefono. Mai visibile nell'app dello
   store; torna su Oggi a ogni avvio. TestFlight era già riconosciuto in 51002db (T-057). In italiano; in inglese per tutte le altre lingue.
   **Deciso il 28/12:** nessuna data di scadenza. Chi controlla l'app da Apple può vederla: è un bene, a gennaio le feste non si vedono in altro modo. Lo si scrive nelle note per la revisione.

8. **Gli sfondi:** in ogni festa cambiano `monte` e `citta`. Le larghezze sono quelle di oggi, **le quote dei pezzi (`y`, `h`) no**: ogni sfondo porta le sue, in un `piani.json` come quello di Venezia. Se manca un'immagine si vede il paesaggio di oggi.

## Le date nuove (28/12/2026, D-089): valgono al posto di quelle di sopra
| Festa | Lingue | Accesa | Sfondo | Slo parla da sola |
|---|---|---|---|---|
| Carnevale | tutte tranne cinese e coreano | 23 gennaio - 9 febbraio | Venezia | alla prima apertura con questo design: `season.carnival.touch`, oppure `season.carnival.day` se è già il 4 febbraio o dopo; poi `season.carnival.day` il 4 e il 9 |
| Capra | zh-Hans, zh-Hant, ko | 5 - 20 febbraio | Muraglia solo in zh-Hans | `season.goat.day` alla prima apertura, poi il 6 in cinese e il 7 in coreano |
| San Valentino | tutte tranne cinese e coreano | 10 - 24 febbraio | Parigi | `season.hearts.day` alla prima apertura e il 14 |

- Il **6 febbraio**, nelle lingue del Carnevale, Slo dice `season.goat.day` senza cambiare né vestito né sfondo.
- Una frase al giorno al massimo. Negli altri giorni le frasi di sempre. Al tocco resta la regola di sopra.
- Da Venezia a Parigi si passa direttamente, a mezzanotte del 10. Prima, dopo e in mezzo: inverno di oggi.
- «Prova le feste» mostra in italiano anche Capra e Muraglia: è l'unico posto in cui William le vede.
- Test su ogni confine nelle tre colonne (lingue del Carnevale, cinese, coreano), e su chi apre l'app per la prima volta a festa già iniziata.

## Testi (italiano deciso, traduzioni in T-079)
| Chiave | Testo |
|---|---|
| `season.carnival.day` | È Carnevale: oggi si cammina in maschera. |
| `season.carnival.touch` | Con la maschera non mi riconosce nessuno. Vero? |
| `season.goat.day` | Arriva l'anno della Capra. Io resto tartaruga. |
| `season.goat.touch` | Anche da capra vado piano lo stesso. |
| `season.hearts.day` | Due passi con chi ti vuole bene? Vengo anch'io. |

Il 28/12 sono cambiate le due della Capra: l'anno comincia il 6 e la frase esce anche il 5; «corna» in italiano fa pensare al tradimento.

## Riuscita
- Test su ogni confine della tabella nelle tre colonne, su un fuso a est e uno a ovest, sul 2026 e sul 2028.
- Con `debugNow`: scatti delle tre feste, del giorno prima e del giorno dopo, nelle tre luci. Fotogrammi al secondo come in T-047.
- Widget, notifiche, icona, Jolly e serie non cambiano di una riga.

## Consegna
Primo pezzo subito, senza aspettare i disegni: punti 1, 5, 6 e 7 con segnaposto. PR in bozza verso `main`. Un simulatore alla volta, spento alla fine. File pesanti in `/Volumes/SSD/Temp/NEAT/t078/`. Nessuna unione, nessuna build.

## Esito
