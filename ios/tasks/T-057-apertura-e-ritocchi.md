# T-057 · Apertura sempre visibile in TestFlight, poi i ritocchi di T-056 (2.0)

Director, 24/12/2026. **Developer**, poi QA. Ramo `task/T-057-ritocchi`, da `task/T-054-primo-avvio` (63e32d4). Fonte: William sulla 1.264.1, D-076.

## A. Subito (non dipende dai disegni)
1. **L'apertura «ora la nuova faccia si chiama Slo» a ogni avvio, solo in TestFlight.** William: «finché in test flight lo voglio vedere ogni volta. Quando invece andremo in produzione lo vedremo solo la prima volta».
   - A ogni **avvio da zero** dell'app installata da TestFlight parte il percorso di chi usa già NEAT (`.existing`), con l'entrata di Slo in primo piano. Non al rientro dal secondo piano, non aprendo da una notifica o da un widget.
   - «Salta» c'è dall'inizio. **Rivederla non deve cambiare niente**: nome, modo di rivolgersi, obiettivo, avvisi, serie e Jolly restano quelli, e i campi si trovano già compilati. Le feste aspettano la fine, come in T-054.
   - TestFlight o App Store si riconosce **mentre l'app gira**, non con un'opzione di compilazione: la build che va nello store è la stessa provata in TestFlight. Va deciso prima di disegnare la prima schermata, senza rete e senza richieste di accesso.
     In caso di dubbio l'app si comporta come nello store. Leggere la documentazione di Apple: `AppTransaction` risponde dopo, la ricevuta di prova (`sandboxReceipt`) subito ma è segnata come superata.
   - Nello store: una volta sola, come adesso. Con i test sulla regola e un argomento di prova in Debug per vedere tutti e due i casi.
2. **Il solito nel widget, solo i dati.** Il widget dovrà dire «{n} meno del solito», «{n} più del solito» o «Come al solito», con la stessa regola di Slo (metà centrale dei giorni, almeno 500 passi). Oggi il conto sta in `UsualFile`, che il widget non legge.
   Renderlo leggibile al widget restando sul telefono, fuori dai backup e protetto a telefono bloccato; se non si può leggere, la riga non c'è. Nessuna grafica finché William non ha scelto.
3. **La fascetta in basso manca quando Slo dice già i minuti all'obiettivo** (frasi 11 e 27, e 4 e 5 quando {dove} è «all'obiettivo»). Con le altre frasi resta: Slo di solito parla del prossimo quarto o del solito, non dell'obiettivo.
   Nel fumetto e nella fascetta mai due conti diversi per la stessa cosa. Quando manca, il resto non si sposta.

## B. Home B e widget 2 (scelti da William il 24/12: «home farei B, widget farei 2»)
Bozze in `/Volumes/SSD/Temp/NEAT/t056/`, specifica in `ios/docs/design/T-056-ritocchi.md` sul ramo `design/T-056-ritocchi`; i disegni nascono da `home.py` e `widget.py` lì accanto, le misure sono già dentro.
1. **In alto:** via targa, bandiera e fascetta. Fiamma col numero dei giorni, carta con la stella e numero dei Jolly, solo segni e numeri. A zero, fiamma e carta grigie. Vale anche a 365 giorni e 12 Jolly.
   Senza parole a schermo, VoiceOver le deve dire: `st.streak.vo` e i Jolly come adesso. Gli stati della fascetta («Ancora all'inizio», «Quasi a metà»…) si tolgono dai testi se non servono altrove.
2. **In basso:** «{min} minuti di camminata all'obiettivo», con la regola del punto A3. A obiettivo raggiunto resta «Obiettivo raggiunto!».
3. **Widget piccolo e medio:** fondo blu, blu notte col telefono scuro; numero col bordo; Slo da vicino con la sciarpa; una riga sola. Niente paesaggio, stradina, barra né «su 10.000». Le immagini di `LiveActivity/Sfondi` che non servono più
   si tolgono dall'app. Versioni trasparente e colorata comprese. I widget della schermata di blocco non cambiano.
   La riga: raggiunto → «Obiettivo raggiunto!»; altrimenti il confronto; se il solito non c'è, nessuna riga; senza dati «Apri NEAT». «{n} meno del solito» si dice anche quando supera i passi che mancano: qui Slo non chiede di camminare.

**Testi nuovi** (approvati da William con le bozze; il Traduttore li mette nel foglio, ramo `lang/T-057-testi`, il Developer lo unisce nel suo ramo e lancia `cataloghi.py`):
| Chiave | Italiano | Dove |
|---|---|---|
| `home.togo.walk` | {min} minuti di camminata all'obiettivo (1: {min} minuto di camminata all'obiettivo) | Home, in basso |
| `w.usual.less` | {n} meno del solito | widget |
| `w.usual.more` | {n} più del solito | widget |
| `w.usual.level` | Come al solito | widget |

**Prove:** iPhone e SE, tre luci, italiano, tedesco e giapponese, testo grande; widget veri sulla Home del telefono, chiaro, scuro, trasparente e colorato. Immagini in `t057/`: una della Home e una dei widget pronte per William.

## C. Deciso dal Director il 24/12, dopo la parte B (49438e9)
1. **Il confronto a telefono bloccato: sì, si salva il solo risultato.** Il telefono sta quasi sempre in tasca bloccato: senza, William non troverebbe la riga che ha chiesto. Si salva accanto all'ultimo conteggio dei passi: stesso momento, stessa
   durata (2 ore, e mai oltre la mezzanotte), stessa protezione; si toglie quando non vale più. Il solito ora per ora resta protetto e fuori dai backup. Il numero dei passi e il confronto sono sempre della stessa lettura.
2. **Francese più corto** in `w.usual.less`: il Traduttore lo cambia su `lang/T-057-testi`, il Developer lo unisce.

## Consegna
PR in bozza sopra la #86, riga nel CHANGELOG, `swift test`, Debug e Release. Un video dell'apertura rivista due volte di seguito in `/Volumes/SSD/Temp/NEAT/t057/`. Dire che cosa si potrà vedere solo nella build di TestFlight.
Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
(Developer)
