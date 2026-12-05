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
