# NEAT (ex Step Teller) — app iOS nativa

Versione nativa (SwiftUI) di Step Teller, sul telefono col nome **NEAT**, con i passi di oggi letti da Apple Salute.
La web app resta in radice al repository (non toccata).

## Struttura

| Percorso | Contenuto |
|---|---|
| `Sources/StepTellerCore/` | Nucleo (solo Foundation): cadenza e taratura, calcolo, formato e date italiane (test golden), testi del promemoria come dati, logica sorgente passi |
| `Tests/StepTellerCoreTests/` | Test del nucleo (valori golden della web app v4.0) — `swift test` anche su Linux |
| `App/` | App SwiftUI: `RootView` (luce, percorso, feste), `StepsStore`, `HealthKitStepsProvider`, `OldVoice` (toglie le notifiche della 1.3) |
| `App/Slo/` | Le schermate della 2.0: Home (`HomeView`, `RoadWorld`), Storico, Impostazioni, feste, avvio, pezzi comuni (`SloComponents`), Slo in Rive (`SloFigure`, `slo.riv`) |
| `App/Intro/` | Primo avvio con `primo-avvio.riv` |
| `Shared/SloDesign.swift`, `Shared/Mondo/` | **Token** delle tre luci (unico posto per i colori) e le immagini del mondo, disposte da `mondo.json` |
| `project.yml` | Progetto XcodeGen (nessun `.xcodeproj` versionato) |
| `scripts/` | `asc.py` e `asc_store.py` (API App Store Connect: TestFlight e scheda dello store), `store_metadata.py` e `store_screenshots.py` (dati della scheda), `screenshots.sh`, `cataloghi.py` (String Catalog dal foglio), `check_icon.py`, `select_xcode.sh` |
| `store/` | Scheda App Store: testi per lingua (`metadata.json`, generato dal foglio), screenshot JPEG, note per il revisore, guida ai passi a mano |
| `localizzazione/` | Foglio delle traduzioni approvate (fonte dei cataloghi), prompt e screenshot usati per tradurre |

Bundle ID `it.castellanza.stepteller` · Team `5E426PLFWN` · iOS 17+.

## Dove si aggiungono i punti di taratura

`Sources/StepTellerCore/CadenceModel.swift`, enum `Calibration` (un solo posto). Esempio per la camminata:
`public static let walk = [CalibrationPoint(speed: 5.0, cadence: 112.0)]`. Con 1 punto il rapporto è costante,
con 2 o più è interpolato e costante oltre gli estremi. Aggiornare poi i test golden se cambiano.

## Stile e tema

Stile di Slo (T-039), specifica in `docs/design/T-039-neat-2.md` del Designer: tela 393 × 852, colori da `SloPalette` via
`@Environment(\.slo)`. Tre luci: giorno 6:30–18, sera 18–20:30, notte 20:30–6:30 (`ThemeMode.light(now:)`). Slo dorme dalle
22 alle 6:30, o dalle 20:30 a obiettivo fatto.
La Home è un mondo di `CALayer` (`RoadWorld`): livelli con parallasse, una `UIScrollView` trasparente per il dito, un
`CADisplayLink` acceso solo mentre qualcosa si sposta; nuvole e mulino sono animazioni di Core Animation, ferme fuori dallo
schermo e in sottofondo. SwiftUI non si ridisegna a ogni fotogramma. Strada, tappe e frasi sono nel nucleo (`Road`, `SloVoice`).
Debug: `-stepteller.debugSteps n`, `debugHistory 1`, `debugNow 2026-12-22T14:30`, `debugLight giorno|sera|notte`,
`debugTab storico`, `debugSheet 1`, `debugScroll 0…1` (Storico e Impostazioni), `debugCelebrate goal|used|last|earned|gift`, `debugWidget 1`.

## Introduzione (primo avvio)

`App/Intro/`: sette schermate per chi è nuovo; per chi aveva già l'app cinque (0, 1, 2, 3, 7), una volta sola
(`stepteller.slo.met`), senza richiedere permessi né toccare obiettivo e promemoria. La 2, come rivolgersi a chi legge, c'è solo
dove femminile, maschile e senza genere sono parole diverse (D-074): lo dicono i testi stessi (`L10n.addressMatters`), non una lista di lingue. Chi aveva già l'app si riconosce dalle
chiavi salvate (`Onboarding.resolveAtLaunch`). `StepsStore.start()` parte a presentazione conclusa. Nome e modo di
rivolgersi restano sul telefono (né iCloud né Backup). Se l'obiettivo torna da iCloud, si parte da quello.
Si rivede da Impostazioni → «Rivedi la presentazione di Slo». Debug: `-stepteller.debugOnboarding 0…7`, `debugExisting 1`,
`debugAverage n` (0 = Salute senza dati). Con `debugSteps` l'app parte subito dalla Home; aggiungendo `-stepteller.debugLaunch 1` si vede
l'avvio vero: l'apertura intera la prima volta, poi il faccione corto (T-059).

## Lingue

Italiano (lingua di sviluppo) e inglese, spagnolo, francese, tedesco, portoghese (Brasile), giapponese, coreano, cinese
semplificato e tradizionale: l'app segue la lingua del telefono (o quella scelta per NEAT in Impostazioni di iOS).

- **Fonte dei testi**: due fogli in `localizzazione/`, foglio «Testi», una riga per testo (ID, contesto, limite, una colonna per lingua).
  `NEAT_2.0_testi_nuovi.xlsx` ha i testi della 2.0; `NEAT_testi_tradotti.xlsx` quelli della 1.x già tradotti, e il foglio «Glossario».
  I cataloghi **non si modificano a mano**: si correggono le righe del foglio e si rigenerano con `python3 scripts/cataloghi.py`
  (serve `pip install openpyxl`). Entrano solo le chiavi scritte nel codice.
- **`in_attesa.txt`**: gli ID ancora senza traduzione, i soli che possono mancare in una lingua (l'app mostra l'italiano). Tradotti, escono dalla
  lista. Prima di pubblicare deve essere vuota.
- **Cataloghi**: `App/Localizable.xcstrings` (app), `Shared/Widget.xcstrings` (ID che cominciano per `w.`, `n.`, `notif.`: widget e notifiche,
  nell'app e nell'estensione), `App/InfoPlist.xcstrings` e `LiveActivity/InfoPlist.xcstrings` (permessi di Salute).
- **Nel codice nessuna parola**: il nucleo dà una `Phrase` (chiave, valori, numero del plurale), l'app la scrive con
  `L10n.text(Phrase("w.togo", .number(38)))` o `L10n.text("set.you")`. Una frase è una voce intera: niente pezzi incollati.
- **A capo**: `LineRule`, dentro `L10n.text`, tiene insieme numero e parola in ogni lingua e in giapponese le parole intere. Nessuno spazio speciale nei fogli.
- **Segnaposto** `{passi}` → `%1$@` nell'ordine della colonna «Segnaposto», che è quello dei valori di `Phrase`; le lingue possono spostarli.
  Righe `.one`/`.other` → una chiave con plurale. `*…*` = parte in rosso.
- **Prova automatica** (`TextsTests`, anche su Linux): fallisce se una parola mostrata è scritta nel codice, se una chiave manca o non si usa, se
  manca una lingua, se segnaposto, plurali o parti in rosso non tornano. I test leggono l'italiano dagli stessi cataloghi (`Catalogs.swift`).
- **Numeri e date**: `LocalFormat` e `HistoryLabels.current`. In italiano restano `ItalianFormat` e
  `HistoryLabels.italian` del nucleo (stessi valori dei test golden: iOS scriverebbe «7200» e «19–25 ottobre»); nelle
  altre lingue `NumberFormatter`, `DateFormatter` e `DateIntervalFormatter` con la lingua del telefono. Il campo dei
  passi accetta qualsiasi separatore.
- **Unità di misura**: con il paese del telefono negli USA o nel Regno Unito (`Locale.current.measurementSystem` `.us`
  o `.uk`) distanze in miglia e velocità in mph, altrimenti km e km/h; Impostazioni → «Unità di misura» sceglie
  Automatiche (predefinito), Chilometri o Miglia. **Dentro tutto resta in km/h e km** (calcoli, taratura, App Group,
  test golden): le miglia sono solo visualizzazione (`DistanceUnit` nel nucleo, `Shared/Units.swift`). Il cursore in
  miglia va da 2 a 6 mph a scatti di 0,5 sulla stessa strada; cambiando unità la velocità salvata passa allo scatto
  più vicino (4 km/h → 2,5 mph). Testi in miglia: righe del foglio con «mi» nell'ID (es. `home.minutes.mi`,
  `n.body.mi`); nel codice `unit.pick("home.minutes.km", "home.minutes.mi")`. L'unità arriva al widget via App Group.
  Debug: `-stepteller.units miles|kilometers|automatic`.
- **Promemoria**: il nucleo (`ReminderPlanner`) dà il caso e i numeri (`ReminderMessage`) e `SloVoice.reminder` le frasi; l'esempio
  nel primo avvio usa le stesse.
- **Screenshot per lingua**: `scripts/screenshots.sh APP USCITA [lingua] [giorno]` (es. `… build/shots-de de`;
  `giorno` = solo tema giorno). Un altro paese per la stessa lingua con `NEAT_LOCALE` (es. `NEAT_LOCALE=en_GB … en`:
  inglese britannico, in miglia).

- **Caratteri**: i testi sono di sistema (tondi). I titoli a fumetto sono in Anton, che ha solo l'alfabeto latino; in giapponese,
  coreano e cinese li disegna un carattere pesante ridotto ai segni dei cataloghi (`App/Fonts/*-NEAT.ttf`). Cambiati i testi:
  `python3 scripts/font_asia.py` dopo `cataloghi.py` (serve `pip install fonttools`); `FontTests` fallisce se manca un segno.

**Aggiungere una lingua**: una colonna nel foglio (titolo come le altre, es. «Olandese (NL)») con tutte le righe;
la coppia colonna → codice (`("Olandese (NL)", "nl")`) in `LANGUAGES` di `scripts/cataloghi.py` (e in
`PLURAL_CATEGORIES` se la lingua non ha le forme one/other); `python3 scripts/cataloghi.py`; `xcodegen generate`
(le lingue del progetto si leggono dai cataloghi); la lingua in `case "$LINGUA"` di `scripts/screenshots.sh`; poi
screenshot e controllo delle lunghezze.

## Salute (HealthKit)

Solo lettura di `stepCount`, `HKStatisticsQuery` `.cumulativeSum` da mezzanotte (deduplica iPhone/Watch),
`HKObserverQuery` in primo piano. Se non arrivano dati (vuoto, negato o errore: iOS non li distingue) l'app mostra
0 passi e l'avviso con il pulsante per le Impostazioni. I passi non si inseriscono a mano (tolto nella 1.1) e non
vengono mai salvati.
Il fornitore finto (`DebugStepsProvider`) esiste **solo in Debug** per gli screenshot.

Privacy manifest: `App/PrivacyInfo.xcprivacy` e `LiveActivity/PrivacyInfo.xcprivacy` (inclusi da `project.yml`).
Nessun tracciamento, nessun dato raccolto; unica API «required reason» è UserDefaults (CA92.1, 1C8F.1 per
l'App Group `group.it.castellanza.stepteller` condiviso col widget). Se si aggiungono API di quella lista
(date dei file, uptime, spazio su disco, tastiere attive) vanno dichiarate lì.

## Widget

`LiveActivity/WidgetsBundle.swift` (punto di ingresso), `LiveActivity/StepsWidget.swift` (provider e lettura Salute) e
`Shared/StepsWidgetView.swift` (piccolo, medio, blocco schermo): Slo ferma sulla strada, con i token e le immagini dell'app.
Obiettivo, taratura, velocità del cursore, unità di misura, serie e Jolly arrivano dall'app via App Group (`Shared/SharedStore.swift`);
i minuti usano lo stesso modello tarato dell'app. Tocco → `stepteller://oggi`. In Debug `WidgetPreviewScreen` mostra i widget
per gli screenshot (`-stepteller.debugWidget 1`).

## Apertura

Nessuna animazione sopra la Home (le lettere «NEAT» restano solo nella scena di chi incontra Slo per la prima volta).
`App/Launch.storyboard` è la schermata di lancio di iOS: una tinta unita, il blu in alto del cielo della Home (`LaunchBackground`),
uguale in tutte le luci e senza disegni. `RootView` tiene lo stesso blu finché il primo fotogramma è disegnato, poi lo dissolve.
Il primo fotogramma della Home ha già mondo, Slo ferma e ultimo numero noto di oggi; il motore Rive parte dopo
(`App/Slo/FirstFrame.swift`) e Slo animata prende il posto dell'immagine nella stessa posa. Senza un numero vero il posto dei
passi resta vuoto. Nel Simulatore iOS ricorda la vecchia schermata di lancio finché non cambia il numero di build.

## Icona

`App/AppIcon.icon` (Icon Composer): Slo sul prato, varianti chiara, scura e colorata del Designer (T-039). `scripts/check_icon.py`
la verifica in CI.

`App/AppIconNatale.icon` è la stessa icona sotto il nome di quella di Natale della 1.x (T-064): iOS ricorda quel nome sui telefoni che
l'avevano accesa e nelle notifiche mostrerebbe ancora il disegno vecchio. Se cambia `AppIcon.icon` va ricopiata uguale (lo controlla
`check_icon.py`). L'app non chiama mai `setAlternateIconName`: iOS mostra un avviso e può ripescare il disegno vecchio anche nella Home.

## CI

- `.github/workflows/ios-verifica.yml` — su PR e push a `main` quando cambia `ios/**`: `swift test` (Linux),
  build simulatore + test + screenshot chiaro/scuro (artefatto `screenshot-simulatore`).
- `.github/workflows/ios-testflight.yml` — con un push su `main` il cui messaggio contiene `[apple]` (solo preparazione Apple) o `[testflight]` (build completa); avvio manuale dopo il merge: verifica Apple, firma automatica con
  chiave API, upload, assegnazione al gruppo «Personale». Numero di build `1.<run_number>.<run_attempt>`.

- `.github/workflows/ios-store.yml` — scheda App Store via API con un push su `main` il cui messaggio
  contiene `[store-prova]` (solo lettura: cosa cambierebbe), `[store]` (applica e rilegge) o `[store-invio]` (build 1.0 in
  revisione, solo dopo l'ok di Will). Testi, screenshot e istruzioni in `store/` (`store/README.md`).

Segreti Actions (solo nomi): `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_PRIVATE_KEY`; per la scheda dello store anche
`ASC_REVIEW_FIRST_NAME`, `ASC_REVIEW_LAST_NAME`, `ASC_REVIEW_PHONE`, `ASC_REVIEW_EMAIL`, `ASC_COPYRIGHT`. Il repository è pubblico: **mai**
chiavi, profili o certificati nel codice.

## Distribuzione

Commit con `[testflight]` sul ramo → build su TestFlight → Will aggiorna dall'app TestFlight. La versione di marketing è in
`project.yml` (`MARKETING_VERSION`) e coincide con la prima sezione di `CHANGELOG.md`.

Versioni, registro e Novità dello store seguono `RILASCIO.md`: numeri `MAGGIORE.MINORE.CORREZIONE`, una riga nel
registro per ogni PR che tocca il codice (la CI la pretende, `scripts/registro.py`), Novità in 10 lingue dal foglio
`localizzazione/NEAT_novita.xlsx`.
