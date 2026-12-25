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

### Developer, 23/12/2026: la Home nuova è costruita (ramo `task/T-042-home`, PR in bozza)
**Fatto.** Tre tappe sempre (1/4, 1/2, 3/4) e testi approvati, tutti in `SloTexts.swift`, con la frase corretta da William. Titolo, Jolly, tondi,
numero, nastri e strada B; via «Guarda avanti», che resta come azione VoiceOver su Slo; «Torna da Slo» resta. Mondo con le immagini vere del
Designer, non con pezzi di prova: cinque piani, luna, acqua, treno, petali, lanterne e lucciole. In secondo piano le immagini si liberano;
con «Riduci movimento» Slo è subito al suo posto, in dissolvenza, e niente si muove da solo.
**Immagini.** `python3 scripts/strada.py <consegna>` taglia e comprime in `App/Strada`: 145 file, 6 MB in WebP 3x, solo nell'app e non nei
widget. Formato e scala stanno in due costanti in cima allo script; l'app legge il tipo da `mondo.json`.
**Verificato.** 171 test; Debug, Release per simulatore e Release per iPhone senza firma. Al simulatore: SE, iPhone e Pro Max nelle tre luci,
testo grande, senza Salute, sei cifre, notte che dorme, festa, dito e ritorno, uscita e rientro. Schermate e due video in
`/Volumes/SSD/Temp/NEAT/t042/dev/` (`tutte.png`, `altri.png`, `camminata-due-tappe.mp4`, `arrivo-bandierina.mp4`).
**Revisione indipendente:** cinque difetti, corretti: camminata tagliata se Salute risponde mentre Slo cammina, strada di ieri all'inizio di un
giorno nuovo, «Zzz» non disegnate, cambio di luce che poteva restare a metà, osservatori non tolti.
**Non verificato.** Fluidità, memoria e batteria: nessuna misura, come chiesto, e serve un iPhone vero. Cambio di luce ad app aperta non rivisto con
le immagini definitive. VoiceOver letto dall'albero, non ascoltato. Altre lingue non provate: i testi sono solo in italiano.
**Scelte da confermare.**
- «BANDIERINA!», il grido all'arrivo, non è nel foglio dei testi: da mostrare a William.
- Senza Salute e col testo grande la strada in basso sparisce: altrimenti il fumetto copriva la faccia di Slo su SE.
- Quando Slo dorme, `slo.riv` disegna già delle «z» piccole, quasi tutte coperte dal fumetto; col testo grande se ne vedono due serie.
- La schermata di lancio e il primo avvio hanno ancora il mondo di prima: all'apertura si passa dalle colline vecchie al mondo nuovo.

### Director, 23/12/2026: Home costruita, prima revisione
PR 70 in bozza (`task/T-042-home`, c7e7168): Home a fumetto nel mondo illustrato, con le immagini definitive del Designer (c1db420). Dal Developer: 171 test verdi, Debug e
Release riuscite, SE, iPhone e Pro Max nelle tre luci al Simulatore. Video e schermate visti dal Director e mandati a William.
Correzioni chieste prima del collaudo: il fumetto anticipa il finale; il mondo parte già a metà strada; schermata di lancio con le colline vecchie; due serie di «z»; coda del
fumetto di un altro colore. Non provati: iPhone vero (60 fotogrammi, memoria, formato), VoiceOver ascoltato, altre lingue, CI.

### Developer, 23/12/2026: le sei correzioni del Director
1. **Fumetto.** Durante la camminata non c'è; la frase compare quando il numero è arrivato. Alla bandierina prima «BANDIERINA!», poi la festa.
   VoiceOver dice la frase nuova all'arrivo.
2. **Camminata intera.** Via il limite di 330: parte dall'ultimo posto visto, con numero e strada, 5 secondi al massimo compresa la partenza.
   Cammina fino a 112 punti, oltre corre; sui tratti lunghi il mondo scorre più in fretta dei piedi. Contati i fotogrammi con pezzi
   mancanti su tutta la strada: 0 su 608. Un avvio a freddo ha mostrato buchi quando il telefono si bloccava per un attimo e Slo saltava
   avanti: ora riprende da dov'era (blocco finto di 3 secondi: 0 buchi su 342).
3. **Lancio.** Solo il blu in alto del cielo (`LaunchBackground`), poi dissolvenza di 0,4 secondi. Vale anche prima del primo avvio, che non cambia.
4. **Slo dorme.** Le «z» di `slo.riv` non hanno un comando per spegnerle: tolte le nostre, il fumetto sta più in alto e non le copre. Su SE col
   testo grande la frase della notte è un po' più piccola, per starci intera.
5. **Coda del fumetto.** Un tracciato solo con lo stesso riempimento; vale anche per primo avvio e Storico, che usano lo stesso fumetto.
6. **Senza Salute col testo grande:** invariato.

**Cambio di luce ad app aperta** (18:00 e 20:30, orologio simulato): il mondo sfumava ma il prato in basso scattava. Corretto: insieme.
**Revisione indipendente:** quattro punti, corretti: attesa di Slo senza un limite se il motore Rive non risponde, arrivo saltato con passi nuovi a
fine camminata, frase persa da VoiceOver se la camminata si interrompe, README.
**Non verificato.** iPhone vero, fluidità, VoiceOver ascoltato. In due avvii di prova, prima delle ultime correzioni, la festa non è comparsa
su un simulatore dove era già stata vista in giornata; dopo, 6 volte su 6. Causa probabile, non provata: il giorno segnato prima della camminata (vedi sotto).

### Developer, 23/12/2026: quattro ritocchi del Director
1. **Giorni di fila.** Se l'obiettivo si prende in quella camminata, il titolo mostra il numero di prima e sale all'arrivo con un piccolo scatto
   («22» poi «23»); con «Riduci movimento» senza scatto. Widget, notifiche e Storico non cambiano.
2. **Slo dorme.** Dalle 20:30 a obiettivo preso dice solo le frasi della notte, anche se la si tocca (VoiceOver le ripete). La frase cambia
   allo scattare del minuto, insieme alla luce. Due test nuovi, 173 in tutto.
3. **Avvio.** Numero, strada e Slo partono a dissolvenza finita, anche per pochi passi e con «Riduci movimento». La pausa a 1.280 era della
   registrazione: misurati i fotogrammi dentro l'app in tre avvii, uno anche mentre si registrava, nessuna sosta; un solo fotogramma lungo,
   67 millesimi. I due video sono rifatti.
4. **Festa.** Il giorno si segna quando la festa compare, non prima della camminata; finita l'attesa si ricontrollano app in primo piano, pagine e
   carte dei Jolly, e se qualcosa è in mezzo la festa resta dovuta. Provato al simulatore: app chiusa a metà camminata, festa al riavvio;
   uscita e rientro, festa. Pagina o carta dei Jolly aperte durante l'attesa: solo letto nel codice, non provato.
**Revisione indipendente** sui primi tre: sei punti, corretti (il numero lampeggiava se lo storico arrivava prima dei passi; un giorno in meno al
mattino con l'app rimasta aperta; scatto su un numero fermo; arrivo sotto il blu; frase in ritardo; VoiceOver muto). Il quarto e le correzioni non
hanno avuto una seconda revisione.
**Da sapere.** Il quindicesimo giorno di fila anche il Jolly guadagnato si vede già durante la camminata: non toccato.

### Developer, 23/12/2026: sospetti del QA e frasi delle tappe
Dentro anche l'icona T-043 (c67d5e8). **Niente di questo è stato visto a schermo: il simulatore era del QA.** 175 test, Debug e Release riuscite.
- **«Torna da Slo»** la raggiunge dov'è adesso e resta con lei fino all'arrivo. Chi trascina, anche poco, tiene la vista ferma finché non lascia: niente
  tremolio. Uscire dalla Home o una festa fermano lo scorrimento.
- **Festa:** giorno e obiettivo a fine attesa si ricontrollavano già in b3d80e6; riletto, nessuna modifica.
- **Giorno nuovo:** il paesaggio torna a casa in dissolvenza, a mezzanotte con l'app aperta e al mattino.
- **Bandiera grande:** sventola solo quando Slo è lì.
- **Jolly del quindicesimo giorno:** sale all'arrivo con lo scatto. La sua carta aspetta la fine della camminata e il grido: prima copriva Slo mentre
  correva. L'ordine resta Jolly, poi festa; quello nuovo proposto in M4 lo decide il Director.
- **Frasi delle tappe:** «Un quarto è fatto!» e «Quasi a…» solo quando lo dice anche la riga rossa, che è la fonte. 4.990 su 10.000 dice «Quasi a metà»;
  20 su 2.000 «Ancora 480 passi e siamo a un quarto.»
- **Revisione indipendente**, anche sulla festa: sei punti, corretti; le correzioni non hanno avuto una seconda revisione.
**Da provare a schermo:** «Torna da Slo» durante la corsa, dito fermo e poi trascinato, lancio della strada e subito Storico, quindicesimo giorno, mezzanotte.
**CI:** su 897f558 il lavoro macOS non è mai partito, GitHub non ha dato un Mac in 15 minuti. Non è un errore del codice.
### Director, 23/12/2026: collaudo del QA
c67d5e8, solo Simulatore: nessun bloccante, dati conservati da 1.261.1 e da 1.3 (`comms/qa/T-042.md` su `qa/T-042`, c225a9e). Il difetto medio («Torna da Slo» toccato
mentre corre) è corretto in da65b45, da rivedere a schermo. Tre minori al Developer: giorni sbagliati sulla carta del Jolly guadagnato ieri; «Salta» di chi aggiorna, che
dalla schermata 0 deve portare dritto alla Home (D-059, scelta del Director); ultima schermata che dice «La prima tappa è a…» anche a chi ha già camminato (testi da
approvare). Non provati: iPhone vero, Watch, widget, notifiche, VoiceOver ascoltato, giorno che cambia mentre la festa aspetta.
