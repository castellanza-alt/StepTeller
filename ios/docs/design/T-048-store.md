# T-048 · Testi dello store e della privacy per la 2.0

Director, 24/12/2026. **Approvati da William il 24/12/2026** («Sì ok tutto»), città, neve e sciarpa comprese. Si traducono così come sono (T-048, passo 6).

## 1. Novità 2.0
NEAT cambia faccia. Si chiama Slo: è una tartaruga, va piano e arriva sempre.

Cammina con te dal letto al traguardo, in una città a fumetti che cambia luce di giorno, di sera e di notte. Adesso è inverno: nevica, e lei ha messo la sciarpa.

• Slo ti dice quanto manca, quanti minuti bastano e se sei avanti o indietro rispetto al tuo solito.
• La sera, se manca ancora qualcosa, ti dà una spinta.
• Storico, Impostazioni e widget nuovi.
• Obiettivo, serie e Jolly restano come sono.

## 2. Frase in cima (massimo 170 caratteri)
NEAT ha una faccia nuova: Slo, una tartaruga che cammina con te fino all'obiettivo. Va piano, ma arriva sempre.

## 3. Descrizione
Quanti passi ho fatto oggi? Quanti me ne mancano? Quanto devo ancora camminare?

NEAT risponde a queste tre domande, in un colpo d'occhio. E con te cammina Slo, una tartaruga che va piano e arriva sempre.

• I passi di oggi, letti da Salute: sono loro a portare Slo dal letto al traguardo.
• Quanti ne mancano al tuo obiettivo.
• Quanti minuti di camminata servono per raggiungerlo, alla velocità che scegli.

Slo conosce il tuo solito e ti dice se oggi sei avanti o indietro. La sera, se manca ancora qualcosa, ti ricorda quanti minuti bastano.

Ogni giorno a obiettivo allunga la tua serie, e un Jolly la salva se ne salti uno. Lo storico ti mostra settimane, mesi e record. E i widget ti tengono aggiornato senza aprire l'app.

I tuoi dati sono solo tuoi. NEAT legge soltanto: niente account, niente pubblicità, niente tracciamento. Serie e impostazioni si salvano nel tuo iCloud, mai su server di altri. Cambi iPhone? Ritrovi la tua serie.

Ogni passo conta.

## 4. Pagina della privacy, due voci in più in «Dove restano i dati»
- **Il tuo solito:** i passi ora per ora degli ultimi 56 giorni, letti da Salute, per dirti se oggi sei avanti o indietro. Restano solo su questo iPhone: non vanno in iCloud né nei backup.
- **Il nome,** se lo scrivi, e come preferisci che ti parli. Non vanno nella copia in iCloud di NEAT.

Da ritoccare anche la frase «I dati di Salute restano in Salute: NEAT li rilegge ogni volta che serve» e la data. In inglese col passo 6 di T-048.

## Non cambiano
Nome, sottotitolo, parole chiave. Le note per il revisore di Apple vanno riscritte dal Director: descrivono ancora la 1.3 con la voce cattiva, che nella 2.0 non c'è; anche l'età consigliata va rivista.

## 5. Pagina della privacy, correzioni (**approvate da William il 24/12/2026**, «Vanno bene»)
Trovate dal Traduttore confrontando la pagina col codice della 2.0; iCloud riscontrato dal Director in `CloudBackup.swift`. Servono prima dello store, non della build di TestFlight.

| Dove | Oggi | Nuovo |
|---|---|---|
| sotto l'elenco dei dati | Come gli altri dati delle app, possono finire nel backup di iCloud o del computer se li hai attivati | **Tranne il tuo solito, questi dati** possono finire nel backup di iCloud o del computer se li hai attivati |
| elenco dei dati, prima voce | …tema, velocità scelta | …tema, velocità scelta**, notifiche accese o spente e il punto della strada a cui è arrivata Slo** |
| copia in iCloud | …tema e taratura della cadenza | …tema**, notifiche accese o spente, Jolly ricevuti in regalo** e taratura della cadenza. **Se usavi la 1.3, restano lì anche le scelte sulla voce e sui temi stagionali.** |
| notifiche | Il promemoria serale è una notifica locale: viene calcolata e programmata sul telefono […] Puoi spegnerla in NEAT (Impostazioni → Promemoria serale) | **L'avviso della sera e quelli di obiettivo e Jolly sono notifiche locali: vengono calcolate e programmate** sul telefono […] Puoi **spegnerle** in NEAT (Impostazioni → **Notifiche**) |
| togliere l'accesso a Salute | Impostazioni → Salute → Accesso ai dati e dispositivi → NEAT […] nell'app Salute: Condivisione → App → NEAT | Impostazioni → **Privacy e sicurezza → Salute → NEAT** (una strada sola, quella che dice l'app) |
| senza accesso | NEAT mostra 0 passi e un avviso con il collegamento alle Impostazioni | NEAT **non può contare i passi e ti dice dove riattivarlo** |

Pagina di supporto: la sezione si chiama «Notifiche», non «Promemoria serale». In inglese le stesse correzioni, e «Joker» come nell'app, non «Jolly».

## 6. Pagina di supporto, correzioni (**approvate da William il 24/12/2026**, «Vanno bene»)
Trovate dal Traduttore (Esito di T-048), riscontrate dal Director nel codice di T-052. Servono prima dello store, non della build di TestFlight.

| Dove | Oggi | Nuovo |
|---|---|---|
| domanda sui passi | Perché vedo 0 passi? […] NEAT mostra 0 passi e l'avviso «Nessun dato da Salute» in tutti questi casi | **Perché Slo non vede i miei passi?** iOS non dice alle app se l'accesso è stato negato o se semplicemente non ci sono dati: **in tutti e due i casi Slo dice «Non riesco a vedere i tuoi passi.»** Controlla, nell'ordine: |
| stesso elenco, ultima voce | È presto: appena dopo mezzanotte i passi ripartono da zero. | (tolta: Slo lo dice solo se da una settimana non arriva nessun passo) |
| permesso di Salute, in due risposte | Impostazioni → Salute → Accesso ai dati e dispositivi → NEAT […] | Impostazioni → **Privacy e sicurezza → Salute → NEAT** |
| regole di serie e Jolly, nome della sezione | Impostazioni → Streak e Jolly → Come funzionano | Impostazioni → **Serie e Jolly** → Come funzionano |
| regole di serie e Jolly, voce nuova | (manca) | **A Natale c'è un Jolly in regalo: basta aprire NEAT tra il 25 dicembre e il 6 gennaio. Uno per ogni Natale.** |
| regole di serie e Jolly, in fondo | Serie e Jolly si ricalcolano ogni volta dai passi in Salute: non vengono salvati altrove | Serie e Jolly si ricalcolano ogni volta dai passi in Salute**. NEAT salva solo la data d'inizio, gli obiettivi che hai avuto e i Jolly ricevuti in regalo** |
| notifiche | Come tolgo (o sposto) il promemoria serale? […] Il promemoria arriva solo se l'obiettivo del giorno non è ancora raggiunto | Come tolgo **le notifiche** (o sposto **quella della sera**)? […] **L'avviso della sera** arriva solo se l'obiettivo del giorno non è ancora raggiunto […] **Quelli di obiettivo e Jolly si spengono nello stesso posto, con «Avvisi di obiettivo e Jolly».** |
| cambio di iPhone | (manca) | **Il nome e il modo in cui Slo si rivolge a te non sono in questa copia: Slo te li chiede di nuovo.** |

**Deciso dal Director (24/12):** restano come sono «guarda se oggi ci sono passi» (è un consiglio, non una regola dell'app) e «Le stesse regole sono nell'app», anche se il Jolly di Natale lì non c'è: non portano nessuno fuori strada.

## 7. Pagina della privacy, una riga per il widget (approvata da William il 24/12, D-079)
Con T-057 il widget dice quanto si è avanti o indietro, e quel numero si salva accanto ai passi. Serve prima dello store, non della build di TestFlight.

| Dove | Oggi | Nuovo |
|---|---|---|
| dati condivisi col widget | […] serie, Jolly e l'ultimo conteggio dei passi di oggi | […] serie, Jolly, l'ultimo conteggio dei passi di oggi **e di quanto sei avanti o indietro rispetto al solito** |
