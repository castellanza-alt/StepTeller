# T-034 Correzione urgente 1.2.1 (promemoria serale) dal codice della 1.2
**Assegnato a:** Developer **Base:** `448ea50` (build 1.162.1, la 1.2 pubblicata) **Stato:** assegnato 05/12/2026

## Perché
D-048. William, 5/12/2026: «Se l'app nello store ha lo stesso difetto bisogna correggerla subito.» Il difetto è quello
di T-033, che tu stesso hai trovato nella 1.2 (`StepsStore.swift` 296–297 e 465–469 a `448ea50`). La 1.3 non esce
prima di gennaio, quindi serve una **1.2.1** con la sola correzione, senza niente della voce di NEAT.

## Cosa fare
1. **Ramo di uscita `uscita/1.2.1`** da `448ea50`, nel tuo worktree. Riporta lì la regola di T-033 (PR #62) adattata
   al codice della 1.2: promemoria di oggi solo con un conteggio di oggi conosciuto (lettura di oggi con passi o copia
   salvata oggi, la più alta); senza, il promemoria già programmato non si tocca; avviso di obiettivo con il conteggio
   noto. Niente voce, niente roast (nella 1.2 non esistono). Con i test del nucleo.
2. **Versione:** `MARKETING_VERSION` 1.2.1 in `project.yml`; in cima al `CHANGELOG.md` del ramo «## 1.2.1 — in
   lavorazione» con la riga della correzione; la 1.2 sotto diventa «pubblicata il 19 novembre 2026, build 1.162.1».
3. **Build e store dal ramo.** Oggi TestFlight e store partono solo da `main`, dove la versione è la 1.3. Trova il
   modo più semplice e sicuro per far partire dal ramo: la build TestFlight (`ios-testflight.yml` ha già
   `workflow_dispatch`: verifica che con `--ref uscita/1.2.1` costruisca il ramo) e i tre passi dello store
   (`[store-prova]`, `[store]`, `[store-invio]`), per esempio con un `workflow_dispatch` con scelta del passo. Gli
   strumenti dello store sul ramo devono trattare la 1.2.1 come una correzione della 1.2: Novità `novita.correzioni`,
   età e scheda invariate, nessun testo della 1.3. Se serve una modifica ai flussi anche su `main`, falla in una PR
   separata verso `main` e dimmelo.
4. **Non avviare tu** nessuna build TestFlight né alcun passo dello store: li avvia il Director. Scrivimi i comandi
   esatti per farlo dal ramo e cosa hai verificato a secco.
5. **Su `main`:** dimmi come tenere il registro in ordine (sezione 1.2.1 sotto la 1.3) senza rompere `registro.py`;
   la riga la aggiungo io dopo l'invio.
6. Verifiche sul ramo: `swift test`, build Debug e Release, `registro.py`, revisione indipendente. Spingi il ramo
   `uscita/1.2.1` (non è una PR verso `main` e non va unito in `main`).

## Non fare
Niente della 1.3 nel ramo. Nessun segreto o chiave. Nessuna scrittura su App Store Connect. Disco: solo SSD.

## Esito
**Developer, 05/12/2026.** Ramo di uscita `uscita/1.2.1` (da `448ea50`, spinto, non unito in `main`) e PR verso
`main` per il flusso dello store (`task/T-034-flussi`). Nessuna build e nessun passo dello store avviati; niente scritto
su App Store Connect.

**Sul ramo `uscita/1.2.1`**
1. **Correzione:** la regola di T-033 riportata sul codice della 1.2, senza voce né roast.
   - Nucleo: `ReminderPlanner.knownSteps`, `plan` e `Keep`, con i test. La patch di #62 si applica identica: il file
     del nucleo non era cambiato.
   - App: `StepsStore.updateReminders` usa `knownStepsToday()`, cioè la lettura di oggi con passi o la copia salvata
     oggi, la più alta. Senza un conteggio noto, `ReminderScheduler.apply(keeping:)` lascia com'è il promemoria di
     oggi; se intanto è cambiato l'orario lo sposta, se l'ora è passata lo toglie.
   - L'avviso di obiettivo usa il conteggio noto.
2. **Versione e registro:**
   - `MARKETING_VERSION` 1.2.1;
   - `CHANGELOG.md` con «## 1.2.1 — in lavorazione» e la riga della correzione; la 1.2 sotto è «pubblicata il 19
     novembre 2026, build 1.162.1»;
   - `registro.py` passa.
3. **Scheda dello store = quella della 1.2:**
   - `scripts/asc_store.py` e `store/` sono quelli della 1.2: età 4+, testi e screenshot della 1.2;
   - le note per il revisore sono quelle inviate con la 1.2 (`f3c8b93`; `448ea50` aveva una bozza precedente);
   - Novità: la riga fissa `correzioni` per le versioni X.Y.Z («Correzioni e piccoli miglioramenti.», 10 lingue),
     controllata leggendo gli strumenti del ramo in locale.
4. **Verifiche:** `swift test` 120 test verdi, i 3 nuovi del promemoria compresi; build Debug e Release, con
   `CFBundleShortVersionString` 1.2.1.

**Far partire dal ramo** (li avvia il Director)
- **TestFlight:** `ios-testflight.yml` ha già `workflow_dispatch`, e con `--ref` GitHub usa il flusso e il codice del
  ramo: registro `--testflight` con «1.2.1 — in lavorazione», `swift test`, archivio con 1.2.1, numero
  `1.<run>.<attempt>` più alto di quelli della 1.3.

      gh workflow run "iOS TestFlight" --ref uscita/1.2.1

  Dopo la build: sul ramo l'intestazione diventa «## 1.2.1 — su TestFlight, build N» (commit sul ramo, come sempre),
  perché `[store-invio]` la richiede.
- **Store:** `ios-store.yml` partiva solo da un push su `main` con il tag. Ora ha anche `workflow_dispatch` con la scelta
  del passo, sul ramo e su `main` (PR `task/T-034-flussi`). Il passo è uno dei tre ammessi, scelto a mano; il flusso
  stampa il ramo. Un push su altri rami non avvia niente.

      gh workflow run "iOS App Store" --ref uscita/1.2.1 -f passo=store-prova -f versione=1.2.1
      gh workflow run "iOS App Store" --ref uscita/1.2.1 -f passo=store -f versione=1.2.1
      gh workflow run "iOS App Store" --ref uscita/1.2.1 -f passo=store-invio -f versione=1.2.1   # solo con il sì di William

  `versione` è obbligatoria e deve essere la `MARKETING_VERSION` del ramo scelto: senza `--ref` (cioè `main`, la 1.3) o
  con il ramo sbagliato il flusso si ferma prima di toccare App Store Connect.

  Perché GitHub accetti l'avvio a mano, il `workflow_dispatch` deve stare anche sul flusso di `main`: va unita prima
  la PR dei flussi. Con `--ref uscita/1.2.1` girano il flusso e gli script del ramo (versione 1.2.1, scheda della 1.2).

**Registro su `main`:** dopo l'invio aggiungi tra la 1.3 e la 1.2 una sezione
«## 1.2.1 — inviata ad Apple il D mese AAAA, build N» con almeno una riga «- ». Provato con `registro.py` sul testo di
`main`: le versioni scendono 1.3 › 1.2.1 › 1.2 e la cima resta la 1.3 di `project.yml`. Effetto voluto, da T-032: il
`[store-invio]` della 1.3 rifiuterà finché la 1.2.1 non è in vendita, e il `[store]` della 1.3 finché la 1.2.1 è da
Apple.

**Ordine dei passi dal ramo**
1. `gh workflow run "iOS TestFlight" --ref uscita/1.2.1`, poi la prova di William.
2. Sul ramo, a mano: l'intestazione diventa «## 1.2.1 — su TestFlight, build 1.N.1» (con il numero vero). Prima del
   commit, `python3 ios/scripts/registro.py`: sul ramo nessuna CI lo controlla. `[store-invio]` si rifiuta finché c'è
   «in lavorazione».
3. `store-prova`: deve mostrare la creazione della versione 1.2.1 (`versionString None → 1.2.1`), Novità «Correzioni e
   piccoli miglioramenti.» e nient'altro di diverso dalla 1.2.
4. `store`, poi `store-invio` con il sì di William.
5. Su `main`, dopo l'invio: la sezione 1.2.1 nel registro (sotto).

**Revisione indipendente, corretto:**
- `[store]` poteva rinominare in 1.2.1 una bozza già esistente di una versione più alta (per esempio una bozza 1.3), e
  viceversa. Ora si ferma, sul ramo e su `main` (`ensure_version`). Dalla storia di `main` non risulta nessun `[store]`
  della 1.3, quindi la bozza non dovrebbe esserci; se c'è, `store-prova` lo dice.
- L'avvio a mano senza `--ref` sarebbe partito su `main` (1.3): ora serve `versione`, che deve coincidere.
- Il commento di `ios-testflight.yml` sull'avvio a mano era vecchio: corretto.
- Rimane, ed è innocuo: sul ramo non c'è la protezione di T-032 sull'«App Information» in revisione. Basta non
  rilanciare `[store]` sul ramo dopo l'invio.
