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
**Developer, 24/12/2026.** Fatti tutti e otto i punti, nessun testo nuovo. PR in bozza sopra la #80; niente unito, nessuna build. Provato **solo sul Simulatore** (iPhone e SE).

1. **Notifica dopo la festa:** chiusa la festa si toglie quella di quel giorno, in coda e consegnata. Letto nel codice da due parti, **non visto accadere**: con Salute finta la notifica non arriva.
2. **Frase 26:** solo se {n} non supera i passi che mancano; altrimenti la 5 di giorno e la 11 o la 12 dalle 18 alle 20. Test con obiettivo 3.000.
3. **Storico, testo medio:** totale a grandezza piena, staccato da «passi», data intera.
4. **Primo avvio ingrandito:** Slo si rimpicciolisce ancora e scende verso il bordo; se non basta, la domanda resta ferma e intera e scorre solo la spiegazione, a righe intere. Una freccia sul bordo del
   fumetto dice che c'è altro e sparisce in fondo. Tra le schermate provate succede solo in tedesco, in quella dell'avviso. Vista anche la schermata del nome con la tastiera, su SE col testo massimo. Per farci stare almeno due righe la spiegazione può essere più piccola di quanto chiede il telefono.
5. **Altri tagli:** in Storico e Impostazioni le parole non si spezzano più e non ci sono puntini; se una parola sola è più larga dello spazio, tutto quel testo si rimpicciolisce. Frase tedesca intera su SE.
6. **Numero e parola:** una regola sola, `LineRule`, applicata in `L10n.text`; la prova passa su tutti i testi di tutte le lingue. In giapponese si va a capo tra le parole. Il segno invisibile che tiene
   insieme le parole si toglie da ciò che legge VoiceOver, dalle notifiche e dalle scritte disegnate.
   Fuori dalla regola: le date tedesche col punto («13. Dezember») e «17 de dezembro», che possono andare a capo prima del mese.
7. **Salute negata:** la frase 23, con la condizione della Home.
8. **Storico appena acceso.** Causa: la pagina si disegna prima che Salute abbia risposto, e un elenco vuoto dava 0. Ora finché i giorni non arrivano c'è «—», il segno che lo Storico usava già per i record
   mancanti. Vale anche per serie più lunga e prossimo Jolly; la serie salvata si vede subito. Con Salute negata sono tutti «—». Se poi Salute dà una risposta vuota, serie e Jolly già contati restano.

**Cambia anche a testo normale:** solo i punti in cui si va a capo. Il fumetto dei giorni nello Storico può avere quattro righe invece di tre: serve a poche frasi lunghe in tedesco.

**Prove:** 211 test; Debug e Release compilano; revisione indipendente, nessun difetto bloccante, sei piccoli corretti (i più utili: in giapponese la frase nuova restava attaccata alla precedente; una risposta vuota
di Salute cancellava numeri già contati). Caricamento lento provato con un ritardo finto di 40 secondi, poi tolto.
**Non provati:** un iPhone vero, VoiceOver ascoltato, testo ingrandito nelle altre sette lingue.

**Schermate** in `/Volumes/SSD/Temp/NEAT/t051/`: cartelle `prima` e `dopo` con gli stessi nomi (`se-medio`, `se-massimo`, `se-ja`, `ip-medio`, `ip-massimo`, `ip-ja`; sopra italiano, sotto tedesco), più
`salute-negata-prima-dopo.png` e `dati-in-arrivo-dopo.png`.
