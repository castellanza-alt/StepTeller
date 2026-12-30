# Note per chi subentra (ios/)

## Team di agenti (dal 17/11/2026) — vale prima delle note sotto
Quattro ruoli come in briciola: **Director** (unico che parla con Will, scrive i compiti, decide le questioni
tecniche, unisce in `main`, chiede le build), **Designer**, **Developer**, **QA**. Memoria del team, da leggere per
prima: `docs/PIANO.md` (stato vero), `docs/DECISIONI.md` (D-001…), `comms/feedback.md` (giudizi di Will), `tasks/`
(un file per compito, con Esito), `comms/qa/` (collaudi), `docs/design/` (specifiche). Dove questa sezione e
`docs/DECISIONI.md` (D-030…D-035) contrastano con il resto, valgono loro: rami `task/` `design/` `qa/`, nessuno unisce
tranne il Director, build solo da `main`. «Chat di coordinamento» in `RILASCIO.md` = Director.
Dal 28/12/2026 c'è anche **Marketing** (D-086): si sveglia ogni lunedì, propone al Director che cosa celebrare, scrive solo in
`docs/stagioni/`. Regole, limiti e sì già dati da William: `docs/stagioni/REGOLE.md`.

**Nessuna richiesta di permesso a William (28/12/2026, D-092).** Ogni iPhone simulato nuovo collegato al pannello del simulatore gli fa comparire una domanda e ferma tutto. Si usano solo i dispositivi già approvati nella propria
chat (QA: `QA80-ProMax` e `QA80-SE`, mai cancellati né ricreati). Se un passo farebbe comparire una richiesta non si fa: avanti col resto, «non provato» nel rapporto, e lo si dice al Director.

**Avviso «Chiusura inattesa di PosterBoard» sul Mac (30/12/2026).** Compare a William quando si accende un simulatore con l'archivio degli sfondi rovinato, e va chiuso a mano ogni volta. Ogni blocco lascia un file `PosterBoard-*.ips` in `~/Library/Logs/DiagnosticReports`: `coalitionName` dice quale simulatore è.
Rimedio, a simulatore spento: spostare in `/Volumes/SSD/Temp/NEAT/` la cartella `data/Library/Application Support/PRBPosterExtensionDataStore` di quel dispositivo, che si rifà da sola; poi riaccendere e controllare che non nascano file nuovi. App e dati restano. Fatto su T060 (53 blocchi dal 24 dicembre), tre accensioni senza errori.

## Disco (18/11/2026, William) — vale per tutti
Si lavora **solo sull'SSD esterno** (`/Volumes/SSD`, sempre collegato), mai sul disco interno. Mappa e regole in
`/Volumes/SSD/LEGGIMI.md`: progetti e worktree in `/Volumes/SSD/Developer`, build Xcode in `/Volumes/SSD/DerivedData`
(impostato), simulatori in `/Volumes/SSD/CoreSimulator`, file pesanti (screenshot, video, archivi, build esportate) in
`/Volumes/SSD/Temp/NEAT/`, cancellati a fine compito. A fine turno nessuna registrazione (`simctl io … recordVideo`),
simulatore o processo resta acceso. Lo scratchpad delle sessioni solo per file piccoli.

## Note
- Italiano con Will (non programma, lavora da telefono). Prima la conclusione, breve.
- Il modello di calcolo è in `Sources/StepTellerCore`; i valori golden dei test vengono dalla web app v4.0: non cambiarli
  senza motivo. L'interfaccia è quella di Slo (2.0, T-039): token in `Shared/SloDesign.swift`,
  niente colori scritti a mano nelle viste. Jolly ogni 15 giorni (non 14 come nel handoff), minuti dal modello tarato.
- La distribuzione passa da GitHub Actions (`.github/workflows/ios-*.yml`). Da ottobre 2026 c'è anche un Mac con Xcode e simulatori:
  build e screenshot si possono fare in locale. Linux può fare `swift test`.
- Repo pubblico: nessun segreto/profilo/chiave nel repo. Segreti solo `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_PRIVATE_KEY`.
- Non toccare i file in radice (web app) né il repo `diario-alimentare` (briciola.).
- Streak, Jolly e statistiche sono funzioni pure in `StepTellerCore` (`StreakEngine`, `HistoryStats`, `GoalHistory`): si calcolano dai dati di Salute, non si salvano. Regole in `StreakEngine.swift`.
- Il merge su `main` pubblica anche su Pages: chiederlo a Will, una volta, dopo la sua prova.
- Versioni e registro: `RILASCIO.md`. Ogni PR che tocca il codice aggiunge la sua riga alla sezione in cima di
  `CHANGELOG.md`, che deve essere «in lavorazione» e uguale a `MARKETING_VERSION`; se è chiusa, si apre la versione
  successiva nella stessa PR. La CI (`scripts/registro.py`) rifiuta le PR senza riga. Novità dello store in 10 lingue
  nel foglio `localizzazione/NEAT_novita.xlsx`, italiano approvato da Will prima di tradurre.
- Salute: solo lettura passi, mai scrittura né rete. Il provider finto è solo `#if DEBUG`.
