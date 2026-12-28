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

### Prima parte (Developer, 28/12/2026): punti 1, 2, 5, 6 e 7
- **Regola:** `Sources/StepTellerCore/Feast.swift`, funzione pura: data, fuso e lingua dell'app → festa o nessuna. Anno scritto (2027), numeri gregoriani anche se il telefono usa un altro calendario. Prove in `FeastTests`: ogni giorno
  della tabella dal primo all'ultimo secondo, nelle tre colonne e in quattro fusi (dalle Kiribati alle Hawaii), tutto il 2026 e il 2028, quattro calendari non gregoriani.
- **Frase del giorno:** la dice Slo alla prima apertura, resta circa 8 secondi da quando si vede, poi tornano le frasi di sempre. Vale come detta dopo 3 secondi sullo schermo: se l'app si chiude prima, la ridice.
  Se Slo dorme (dalle 22, o dalle 20:30 a obiettivo raggiunto) o mancano i dati di Salute, non la dice: resta per dopo, nello stesso giorno. La fascetta coi minuti resta visibile.
- **Frasi al tocco:** nei giorni di Carnevale e Capra le due invernali lasciano il posto a quella della festa. A San Valentino la tabella non ne ha una: restano le due invernali.
- **Mezzanotte con l'app aperta e ritorno il giorno dopo:** cambiano da sole la frase e quello che scende, con una dissolvenza di 0,8 s. Nessun riavvio.
- **«Prova le feste»:** in Impostazioni, sotto Tema. Solo in memoria: a ogni avvio torna su Oggi, e non consuma la frase del giorno vero. Riconoscimento di TestFlight ripreso da 51002db; nel dubbio l'app si comporta come quella dello store.
- **Segnaposto:** stelle filanti e cuori sono forme disegnate in `Snow.swift`, da sostituire con immagini e misure di T-077. La neve di sempre non cambia.
- **Testi:** le cinque frasi sono nel foglio 2.0 e in `in_attesa.txt`; finché non arriva T-079 le altre lingue le mostrano in italiano.

**Da decidere (Director):** chi controlla l'app da Apple usa di solito lo stesso tipo di ricevuta di TestFlight, quindi potrebbe vedere la riga «Prova le feste», in italiano. L'app scaricata dallo store no.
Proposta: la riga sparisce da sola a una data scritta nel codice, prima dell'invio ad Apple.

**Revisione indipendente:** un difetto, corretto: con VoiceOver la frase del giorno passava senza essere letta. Ora viene annunciata quando compare. Non provato con VoiceOver acceso.

**Da sapere per la prova di William:** la sera, quando Slo dorme, «Prova le feste» cambia quello che scende ma lei non dice la frase. Va provata di giorno.

### Aggiunta (28/12/2026): ingresso `accessorio` e sfondo nella regola
- **Accessorio:** l'app dà `Feast.wear` all'ingresso `accessorio` di `slo.riv` e `slo-entrata.riv`, insieme a `luce`: all'avvio c'è già nel primo fotogramma del faccione, che passa la mano a Slo della Home senza salti. Vale anche per il
  primo avvio dell'app, dove ora scende anche quello che scende nella Home. Provato nell'app coi file di prova di T-077 (non nel commit): il motore di iOS si comporta come la riga di comando.
- **Cambio con l'app aperta** (mezzanotte, ritorno dallo sfondo, «Prova le feste»): Slo nuova compare sotto quella vecchia, poi la vecchia svanisce, circa mezzo secondo. Se Slo è coperta, il cambio aspetta che si veda.
- **Revisione indipendente:** nessun blocco; corretti tre casi rari della dissolvenza (foto di Slo non riuscita, motore in ritardo, cambio mentre c'è il faccione). Questi tre non sono riprodotti, solo ragionati sul codice.
- **Coi file Rive di oggi**, che l'ingresso non ce l'hanno, non cambia niente.
- **Immagini ferme:** (dal 28/12 stanno in `App/Strada/slo/`, non più qui: vedi «I disegni definitivi») nomi attesi in `Shared/Mondo/slo/`: `<posa>_<luce>_mascherina.webp` e `<posa>_<luce>_cappuccio.webp`, stesse misure di oggi. Se una manca si vede quella di sempre: con i file di prova, al primo avvio dell'app Slo parte
  senza accessorio per un istante proprio per questo.
- **Sfondo:** `Feast.backdrop(language:)` dice Venezia, Muraglia, Parigi o niente; in coreano e cinese tradizionale la Capra tiene il paesaggio di oggi. È solo il dato: il caricamento dei due piani si fa quando c'è la prima consegna
  tagliata, coi `monte` e `citta` nelle stesse quote e larghezze.

### Sfondi e traduzioni (28/12/2026)
- **Sfondo della festa:** `PaintedRoad` prende i due piani lontani, `monte` e `citta`, dalla cartella della festa in `App/Strada`: `venezia/`, `muraglia/`, `parigi/`, ognuna col suo `piani.json` (quote e altezze proprie). Larghezze, velocità e numero di
  pezzi devono essere quelli di oggi. Le cartelle non sono nel commit: arrivano dal ramo del Designer, senza toccare il codice.
- **Ripiego:** se manca o non si legge anche un solo file, tutti e due i piani restano quelli di sempre. Provato senza cartella, con un pezzo mancante e con un pezzo rovinato, sullo schermo e appena fuori.
- **Cambio con l'app aperta:** la stessa dissolvenza di 0,8 s della luce. In memoria resta un solo paesaggio. Visto a mezzanotte e al ritorno il giorno dopo.
- **«Prova le feste»:** nessuna scadenza; in italiano, in inglese per tutte le altre lingue.
- **Traduzioni (T-079):** foglio di f9fd699 preso intero, cinque chiavi tolte da `in_attesa.txt`, cataloghi e caratteri di giapponese, coreano e cinese rifatti. Su iPhone SE, in francese, tedesco, inglese, giapponese, coreano e cinese semplificato, il
  fumetto sta nello schermo e non copre il viso.
- **Fotogrammi al secondo:** simulatore iPhone 18 Pro, stesso giro di T-047, tre volte con Venezia e stelle filanti e tre senza: 60 al secondo in tutte le fasi (75 o più quando cammina), nessun fotogramma saltato, il peggiore 17 ms. Immagini in
  memoria al massimo 88 MB contro 89 durante un cambio di luce, 52 contro 51 correndo. Un fotogramma con un pezzo non ancora letto quando Slo corre tutta la strada, uguale con e senza. Su iPhone vero non misurato.
- **Revisione indipendente:** un difetto vero, corretto: tornando nell'app il giorno dopo si potevano vedere per un momento due paesaggi insieme. Corretti anche i casi del pezzo che non si legge e del `piani.json` incompleto. Riletta la correzione: nessun
  blocco.
- **Da sapere:** coi passi di metà mattina Venezia si vede poco, dietro le case vicine: un palazzo a sinistra, un campanile e le montagne più basse. Le testate di Impostazioni e Storico tengono il paesaggio di sempre.

### Periodi lunghi (28/12/2026, D-088)
- **Due elenchi separati** in `Feast.periods(language:)`: `days`, dal primo all'ultimo giorno in cui la festa è accesa (accessorio, cosa scende, sfondo, frase al tocco), e `says`, i giorni in cui Slo dice la frase alla prima apertura. Le date sono
  ancora quelle di D-087, con la frase ogni giorno: per la tabella nuova si cambia solo quella funzione. I periodi possono passare da un mese all'altro.
- **Test:** una festa finta di 15 giorni a cavallo di due mesi, detta in quattro giorni, con un'altra subito dopo; un giorno scritto per sbaglio fuori dal periodo non dice niente; la tabella vera ha giorni che esistono, una festa alla volta, e la
  frase almeno il primo giorno.
- **Provato nell'app** con una tabella temporanea (Carnevale 4-18, frase il 4 e il 9): detta il 4, il 5 la festa c'è ma Slo parla come sempre, detta il 9, non ripetuta riaprendo.
- **Da sapere:** chi non apre l'app in uno dei giorni scritti non sente la frase fino al successivo. «Prova le feste» la dice sempre.
- **Pezzi letti più volte** al cambio di luce in movimento (`PaintedRoad.place`): corretto con una condizione. Il difetto era stato trovato leggendo il codice: 24 cambi di luce mentre Slo corre danno 543 letture sia prima sia dopo, quindi in pratica
  non si è visto.

### Le date di D-089 (28/12/2026)
- **Tabella** in `Feast.periods(language:)`, tutta in un punto: periodo, frase della prima apertura (`hello`) e frasi dei giorni che contano (`says`). Sostituisce i due elenchi della sezione qui sopra.
- **Memoria:** una riga sul telefono, con l'ultimo giorno in cui Slo ha parlato di una festa e la festa già salutata. Mai due frasi in un giorno. Conta come detta dopo 3 secondi sullo schermo, come prima.
- **Scelta mia, ribaltabile:** chi apre per la prima volta proprio il 6 febbraio sente la frase della Capra, e quella del Carnevale il primo giorno dopo in cui riapre l'app.
- **Al tocco:** Slo non ripete subito la frase che ha appena detto da sola.
- **Test** (`FeastTests`): la tabella riscritta giorno per giorno dal 20 gennaio al 28 febbraio, in tutte le lingue e in quattro fusi; ogni confine; chi apre tutti i giorni; chi arriva per la prima volta in ciascun giorno di festa; chi salta dei giorni;
  chi cambia lingua; ogni festa almeno 15 giorni.
- **Provato nell'app,** in italiano e coi file di prova: 22, 23 e 24 gennaio, 4, 6 e 10 febbraio, e la mezzanotte fra il 9 e il 10 con l'app aperta. Parigi era Venezia ricolorata: il passaggio diretto è una sola dissolvenza.

### I disegni definitivi (28/12/2026)
- **File** di T-077, commit `3eab36a`, identici byte per byte: due file Rive, tre città, stelle filanti e cuori, 36 pose ferme. Novità della 2.2 da `e98a9c4` (T-081).
- **Le 36 pose stanno in `App/Strada/slo/`,** solo nell'app, non in `Shared/Mondo/slo/`: i widget non le contengono. **Attenzione unendo `design/T-077-febbraio`:** lì sono ancora in `Shared/Mondo/slo/`, vanno tolte da quella cartella; se
  restano, un test (`testThePicturesAreThere`) si rompe apposta.
- **Peso** (Release per iPhone, non firmata): app da 28,3 a 32,9 MB, **4,6 in più** della 2.1; compressa da 16,2 a 20,7, 4,5 in più. Widget: stesse immagini e testi della 2.1, 47 KB in più di solo programma.
- **Stelle filanti e cuori** in `Snow.swift`: quantità, misure, velocità e dondolio della specifica. La neve di sempre è rimasta identica.
- **Presentazione:** col cappuccio la punta del fumetto è spostata di 14 punti a sinistra e cade fra le due corna. Vista in tutte le schermate su iPhone 18 Pro e in tre su iPhone SE. Negli altri giorni non cambia.
- **Mezzanotte fra il 9 e il 10** con l'app aperta: Venezia, mascherina e stelle filanti lasciano il posto a Parigi e ai cuori in una sola dissolvenza; esce la frase di San Valentino, una volta, poi tornano quelle di sempre.
- **Fotogrammi al secondo** (simulatore iPhone 18 Pro, tre giri per città e tre senza festa): 60 in ogni fase, 75 o più quando cammina. Immagini in memoria al massimo 98 MB con Venezia, 80 Parigi, 83 Muraglia, 86 senza festa. Un giro di Venezia
  ha perso 5 fotogrammi con Slo ferma: rifatto tre volte, nessuno perso. Uno perso anche con Parigi e uno senza festa: disturbo del Mac, non delle città.
- **Riduci movimento:** non scende niente; accessorio, sfondo e frase restano. **Apertura:** la mascherina c'è dalla prima immagine.
- **Revisione indipendente** del codice: nessun difetto. Fatta prima del ritocco di Parigi e Muraglia, che cambia solo immagini e quote. 246 test, Debug e Release passano.

**Non provato:** iPhone vero, VoiceOver acceso, ricevuta vera di TestFlight, passaggio fra il 24 e il 25 febbraio coi disegni veri, cappuccio nella presentazione in coreano e cinese tradizionale.
