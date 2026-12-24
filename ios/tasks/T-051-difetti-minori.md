# T-051 · I difetti minori prima dei disegni nuovi (2.0)

Director, 24/12/2026. **Developer**, poi QA insieme ai disegni di T-046. Ramo `task/T-051-minori`, da `task/T-048-rifinitura` (cae4940). Fonte: `ios/comms/qa/T-050.md` su `qa/T-050` (PR #81), nessun bloccante né medio.

**Perché adesso:** William ha fretta di pubblicare e i disegni di T-046 aspettano il suo sì. Niente di quello che segue dipende dai disegni. Nessun testo nuovo: valgono quelli approvati e già tradotti.

## Che cosa fare
1. **Notifica dopo la festa** (T-050, 1). Chiusa la festa dell'obiettivo, la notifica «Obiettivo raggiunto!» di quel giorno non serve più: toglierla sia in coda sia già consegnata, come per i Jolly
   (`RootView.markSeen()`, caso `.goal`; `EventNotifier.withdraw`). Vale per il giorno della festa, non per altri.
2. **Frase 26 oltre l'obiettivo** (deciso qui sotto). «{n} passi meno del solito…» solo se {n} non supera i passi che mancano all'obiettivo. Se li supera: di giorno la 5, dalle 18 alle 20 la 11 o la 12. Test
   con obiettivo 3.000 e solito molto più alto.
3. **Storico, testo medio** (T-050, 2): il totale della settimana non si rimpicciolisce e non tocca «passi»; la data intera, su due righe se serve («21 – 27 dicembre»).
4. **Primo avvio, testo ingrandito** (T-050, 3). Conta il risultato: su SE e iPhone, a ogni livello, **nessuna riga tagliata a metà** e la domanda sempre intera, col numero proposto. Prima si fa posto (Slo e paesaggio
   più piccoli, la spiegazione sotto); se ancora non basta si scorre, e si deve vedere che sotto c'è altro.
5. **Altri tagli** (T-050, 4): «Rivedi la presentazione», «Al femminile», le date dello Storico vanno a capo tra le parole, mai coi puntini né in mezzo a una parola. La frase tedesca del solito su SE intera.
6. **Numero e parola insieme:** «22 Tagen», «22 天», «21 minutes» non si separano a fine riga, in nessuna lingua. In giapponese a capo tra una parola e l'altra. Regola unica nel punto in cui si compone il
   testo, non spazi speciali messi a mano nelle traduzioni.
7. **Salute negata, fumetto dello Storico:** la frase 23, «Non riesco a vedere i tuoi passi.», al posto di «Oggi siamo a 0 passi, per ora.». Stessa condizione della Home.
8. **Storico per anno appena acceso:** 0 per più di 9 secondi e poi il conto giusto. Finché i dati non sono arrivati non si scrive 0. Se la correzione è grande, solo la causa nell'Esito.

## Deciso dal Director
- **«Mai indietro con la serie in pericolo» vale dalle 20**, non tutto il giorno: non è un difetto. Di giorno una serie senza Jolly è sempre da confermare; con la regola tutto il giorno chi non ha Jolly non saprebbe
  mai di essere indietro, che è quello che ha chiesto William (D-072).
- **Camminate lunghe nella 26** («8.500 passi meno del solito. Cammina 75 minuti…»): resta, il conto è giusto e di giorno c'è tempo.
- **Numero dell'avviso della sera senza widget:** resta quello dell'ultima apertura. Limite di iOS già noto.
- **«Ti piace la sciarpa?»** resta nel codice: nessuna build prima dei disegni di T-046.

## Consegna
PR in bozza sopra la #80, riga nel CHANGELOG, `swift test`. Schermate prima e dopo di 3, 4, 5 e 6 (iPhone e SE, italiano e tedesco, testo medio e massimo; una in giapponese) in `/Volumes/SSD/Temp/NEAT/t051/`. I fogli
del QA sono in `/Volumes/SSD/Temp/NEAT/t050/difetti/`. Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
(Developer)
