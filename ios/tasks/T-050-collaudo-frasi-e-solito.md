# T-050 · Collaudo di frasi, solito, lingue e strada (2.0, prima dei disegni nuovi)

Director, 24/12/2026. **QA.** Ramo `qa/T-050`, codice da provare: `task/T-048-rifinitura` a cae4940 (PR #80, contiene T-045, T-047, T-048 e T-049).

**Perché adesso:** William ha fretta di pubblicare. Il paesaggio di città e la sciarpa (T-046) aspettano il suo sì; tutto il resto è finito e si può provare subito. Quando arrivano i disegni si riprova
solo quello che cambia: immagini, luci, widget, fluidità. Quindi **qui non si giudicano il paesaggio giapponese né la neve.**

## Che cosa provare, in ordine di importanza
1. **Le frasi di Slo ora per ora** (`docs/design/T-048-testi.md`, regole in T-049 e D-073). Italiano. Solito sera, pranzo, ufficio e nessuno: mattina, pomeriggio, 18–20, 20–22, dopo le 22, dopo mezzanotte.
   Le tre regole che contano di più: dalle 20 alle 22 spinge sempre se l'obiettivo manca; mai «indietro» con la serie in pericolo; i minuti e i passi detti tornano coi numeri sullo schermo.
2. **Solito vero:** storia di passi scritta in Salute, prima apertura, riapertura il giorno dopo, meno di 10 giorni, Salute negata. Il numero non deve comparire da nessuna parte dell'app.
3. **Aggiornamento** dalla 1.3 e dalla 1.262.1: obiettivo, serie, Jolly, nome, tema e promemoria conservati; niente seconda entrata; notifiche in attesa coi testi nuovi.
4. **Avviso della sera:** ora, testo e numero giusti, a obiettivo mancato, quasi raggiunto e raggiunto; numero fresco dopo altri passi. Se il simulatore lo permette, consegnato davvero e non solo letto.
5. **Jolly:** «Ci ha pensato un Jolly.» vista a schermo; un Jolly e due giorni saltati: niente carta e niente notifica (T-045).
6. **Primo avvio:** in italiano (con la scelta femminile, maschile, senza genere: tutte e tre), in inglese (senza quella schermata, conto delle schermate giusto), in tedesco.
7. **Lingue:** cambio di lingua con l'app già usata; una passata in inglese, tedesco e giapponese. Per le altre bastano i fogli in `/Volumes/SSD/Temp/NEAT/t048/lingue/`: guardati dal Director, i testi ci stanno.
8. **Testo ingrandito:** un livello medio e il massimo, in italiano e in tedesco, su iPhone e SE. Dire quali dei minori 5, 6 e 7 di `T-041-M4.md` ci sono ancora.
9. **Mai provati finora:** Esporta e Importa backup, cambio del nome in Impostazioni, Storico per anno e sempre. Nel backup il solito e il nome **non** ci devono essere.
10. **Icona:** è il volto di Slo di D-066, nella Home del telefono e nelle notifiche.

## Già noto, non da riportare
- Il numero va a capo staccato dalla parola («22 / Tagen», «22 / 天», «21 / minutes») e in giapponese qualche parola si spezza a fine riga: si corregge con i disegni di T-046.
- All'apertura, per un attimo, Slo può parlare coi passi dell'ultima volta. VoiceOver non annuncia un cambio raro tra le 18 e le 20.

## Regole
- Solo il rapporto, in `ios/comms/qa/T-050.md`, stessa forma di `T-041-M4.md`: PR in bozza, niente unito, nessuna build, nessuna correzione al codice.
- Per ogni difetto: che cosa si vede, come rifarlo, gravità. Dire sempre che cosa è visto e che cosa è solo letto nel codice.
- Un simulatore alla volta, il tuo. File pesanti in `/Volumes/SSD/Temp/NEAT/t050/`. A fine turno niente registrazioni né processi accesi.
- Se trovi un bloccante, fermati e scrivimi subito: lo passo al Developer mentre continui.

## Esito
Fatto il 24/12: `ios/comms/qa/T-050.md` su `qa/T-050`, PR #81. Nessun bloccante né medio, quattro minori passati a T-051. Decisioni del Director in T-051.
