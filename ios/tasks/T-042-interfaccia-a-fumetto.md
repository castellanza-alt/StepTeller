# T-042 · L'interfaccia della Home a fumetto (D-063)

**Chi:** Designer, poi Developer, poi QA. **Aperto:** 23/12/2026, Director. Il mondo dietro è quello di T-041, approvato.

## Che cosa ha chiesto William
Vista la prova animata M2: «mi piace molto la strada. come interfaccia mi piaceva anche questa che vedi nel mockup che allego. il
bottone (guarda avanti" non serve secondo me. e la strada sotto mi piace ma facciamola meno noiosa».

Il mockup: `/Volumes/SSD/Temp/NEAT/t041/rif/mockup-interfaccia-william.jpg` (921 × 2000, resta sull'SSD). «La strada sotto» è letta come
la linea con le tappe sotto il numero dei passi: se William intendeva altro, lo dirà davanti ai fermi.

## Che cosa si prende dal mockup
- In alto: etichette inclinate a strati, giallo e rosso, con schizzi d'inchiostro; la serie come titolo di un albo («GIORNO 1», sotto una
  riga piccola); il Jolly come biglietto con la carta; Storico e Impostazioni tondi, bianchi, bordo nero e inchiostro.
- Il numero dei passi grande, bianco, retinato, bordo nero, con «PASSI» inclinato accanto; «su 10.000» e «117 min alla bandierina» su nastri di carta.
- La strada in basso: curva, con stelle, segnaposto e bandiera a scacchi. È la linea delle tappe, non più una riga dritta.
- Il fumetto spigoloso; le onomatopee («Zzz») solo quando dicono qualcosa.

## Dove si fa meglio
1. **Gerarchia.** Nel mockup tutto è inclinato e grida insieme, su uno sfondo quasi vuoto. Il nostro è fitto: prima Slo e il numero, poi la
   strada, poi il resto. Schizzi e retini pochi e dietro le etichette. Le scritte stanno su carta o colore pieno, mai sul paesaggio nudo.
2. **La strada in basso racconta la giornata.** Ogni tappa è il suo posto (casa, ferrovia, ponte, tempio, bandierina) con un disegno piccolo; la parte
   fatta si riempie, con le orme di Slo; un segno mostra dove sei. A obiettivo raggiunto la bandiera sventola. Si deve capire in un colpo d'occhio
   quanto manca, anche a chi la vede per la prima volta.
3. **La riga piccola sotto il giorno** («Capitolo 01 · Riposo notturno» nel mockup) ha un senso solo: il capitolo è il posto in cui si trova Slo, per
   esempio «CAPITOLO 3 · IL PONTE». Scelta del Director, ribaltabile. Testi da far approvare a William.
4. **Slo che parla piano** usa il fumetto morbido di T-041, quello spigoloso è per le esclamazioni: il tono resta morbido (D-049).

## Via il bottone «Guarda avanti»
Il gesto resta: la strada si trascina già col dito. «Torna da Slo» compare solo quando ci si è allontanati. Con VoiceOver il giro in avanti resta
come azione, perché il trascinamento da solo non basta. Lo spazio del bottone va alla strada e a Slo.

## Vincoli
- Niente dati nuovi: serie, Jolly, tappe, minuti e regole non cambiano. Se «GIORNO n» chiede un conto diverso dai «22 giorni» di oggi, scriverlo e fermarsi.
- Scritte vere, non immagini: 10 lingue, testo grande, VoiceOver. Contrasto da misurare di giorno, sera e notte. Tocchi di almeno 44 × 44.
- Slo tiene la testa di oggi. Colori dai token. SE e Pro Max. Riduci movimento.
- Nessun acquisto (D-035). Canva sì, solo per le immagini.

## Consegne del Designer (ramo `design/T-041-mondo`, immagini in `t042/` sull'SSD)
- **I1 Fermi, subito:** 1179 × 2556, nel mondo di M2: (a) giorno, 5.053 passi al ponte, Slo che parla; (b) notte, 0 passi, Slo che dorme, la stessa
  situazione del mockup; (c) obiettivo raggiunto. La strada in basso in **due versioni** sul fermo (a), il resto una proposta sola.
- **I2 Dopo il sì di William:** misure, stati, movimenti (la strada che si riempie, la tappa presa), SE, Pro Max, testo grande, e un video breve.
- Il bottone a guscio (T-040 §2) e i bottoni del primo avvio si rivedono in questo stile dopo I1, con T-041 M4.

## Developer
William ha visto I1 il 23/12 e ha scelto la strada B: si costruisce quando il Designer consegna I2, sopra la base di T-041.

## Esito

### Director, 23/12/2026: I1 vista e mandata a William
Quattro fermi in `t042/` (sorgenti dffd60f su `design/T-041-mondo`): giorno con la strada A (curva a S) e B (onde larghe), notte, obiettivo
raggiunto. Il Designer e il Director consigliano la A. Resta «22 GIORNI», non «GIORNO 22»: l'app conta i giorni riusciti e oggi entra solo a
obiettivo raggiunto. Da sistemare in I2: con cinque cifre il nastro «su 10.000» sfiora la strada; contrasto da misurare.

**Scelta di William, 23/12: «B, onde larghe».** Nessuna altra correzione chiesta. Vale per giorno, sera, notte e obiettivo raggiunto.

**D-064, 23/12:** niente nomi di posti e niente «capitolo»: la riga rossa e le frasi dicono quanta strada è fatta (`docs/design/T-042-testi.md`). Tappe
sempre tre, a un quarto, metà e tre quarti. Supera il punto 3 di «Dove si fa meglio».

### Director, 23/12/2026: Home costruita, prima revisione
PR 70 in bozza (`task/T-042-home`, c7e7168): Home a fumetto nel mondo illustrato, con le immagini definitive del Designer (c1db420). Dal Developer: 171 test verdi, Debug e
Release riuscite, SE, iPhone e Pro Max nelle tre luci al Simulatore. Video e schermate visti dal Director e mandati a William.
Correzioni chieste prima del collaudo: il fumetto anticipa il finale; il mondo parte già a metà strada; schermata di lancio con le colline vecchie; due serie di «z»; coda del
fumetto di un altro colore. Non provati: iPhone vero (60 fotogrammi, memoria, formato), VoiceOver ascoltato, altre lingue, CI.

### Director, 23/12/2026: collaudo del QA
c67d5e8, solo Simulatore: nessun bloccante, dati conservati da 1.261.1 e da 1.3 (`comms/qa/T-042.md` su `qa/T-042`, c225a9e). Il difetto medio («Torna da Slo» toccato
mentre corre) è corretto in da65b45, da rivedere a schermo. Tre minori al Developer: giorni sbagliati sulla carta del Jolly guadagnato ieri; «Salta» di chi aggiorna, che
dalla schermata 0 deve portare dritto alla Home (D-059, scelta del Director); ultima schermata che dice «La prima tappa è a…» anche a chi ha già camminato (testi da
approvare). Non provati: iPhone vero, Watch, widget, notifiche, VoiceOver ascoltato, giorno che cambia mentre la festa aspetta.
