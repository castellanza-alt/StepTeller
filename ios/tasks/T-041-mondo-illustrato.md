# T-041 · La Home nel mondo illustrato (D-062)

**Chi:** Designer (aspetto e prova animata), poi Developer (tecnica), poi QA. **Aperto:** 23/12/2026, Director.

## Che cosa ha chiesto William
Video fatto da lui con ChatGPT (32,5 s, 720 × 1560): «La vorrei così. O meglio di così. Ma [inizia] a farla così. Con il tuo
Slo (ma la forma della testa di questo mi piace). Poi metteremo altri item sul percorso e frasi di Slo durante la giornata.»

## Riferimenti, in `/Volumes/SSD/Temp/NEAT/t041/` (non vanno nel repo)
- `rif/sheet01…04.jpg`: tutto il video, due fotogrammi al secondo. `rif/passo.jpg`: la camminata.
- `rif/striscia-dal-video.png` (4140 × 1560): il paesaggio ricostruito dal video, senza Slo. Barra in alto e pannello in basso
  restano dentro (buone le righe 170–1150). Serve per le prove: la risoluzione non basta per l'app.
- `prova-slo-nel-mondo.png`: la Slo di oggi dentro quel mondo, fatta dal Director. Regge.

## Che cosa si tiene del video
- Il paesaggio: contorni neri, colori pieni, un posto riconoscibile a ogni tratto (casa, ferrovia, ponte, tempio, bandierina).
- Numero dei passi enorme, linea con le tappe, pannello scuro in basso, barra scura in alto, bottone inclinato «Guarda avanti».
- La luce che cambia con l'ora. ~~La testa di Slo più larga e allungata~~: vista e scartata da William il 23/12, resta quella di oggi.

## Dove si fa meglio
1. **Profondità.** Nel video tutto scorre insieme come un foglio solo (misurato: cielo, monte e strada alla stessa velocità).
   Servono piani separati: cielo, monti, case e alberi, strada, foglie davanti.
2. **Camminata.** Nel video sono pochi disegni ripetuti, a 24 fotogrammi. La nostra è a 60 (D-058) e i piedi non scivolano.
3. **Slo viva.** Nel video ha sempre gli occhi chiusi e all'obiettivo non cambia faccia. La nostra tiene occhi grandi e ciglia
   (D-055), guarda, parla, festeggia.
4. **Sera e notte vere.** Nel video alle 19:20 il cielo è ancora azzurro. Finestre e lanterne accese.
5. **Mondo vivo:** petali, acqua, campanella, treno che passa.
6. **Fermo bello.** Chi apre l'app vede qualche passo e poi un'immagine ferma: ogni punto della strada deve reggere da solo.

## Vincoli
- La strada va da 0 all'obiettivo di ciascuno (3.000 come 20.000): si misura in frazione, non in passi. Restano le tappe di oggi.
- Sopra la testa di Slo ci vuole posto per il fumetto (D-061): davanti a uno sfondo fitto deve leggersi bene.
- Riduci movimento, testo grande, VoiceOver, SE e Pro Max come oggi. Dati, serie, Jolly e avvisi non cambiano.
- Oggetti nuovi sul percorso e frasi durante la giornata: secondo momento, i testi li approva William. Qui si lascia il posto.
- Nessun acquisto (D-035). Canva sì, per le immagini del paesaggio (William, 23/12: «Usa ciò che vuoi: canva o higg»); Higgsfield
  ha 0 crediti. Il video e le immagini di William restano sull'SSD.

## Consegne del Designer (`design/T-041-mondo`, da `design/T-040-primo-piano`), in `t041/`
- **M1 Testa** (fatta, scartata: «Testa usiamo la vecchia»): Slo di oggi e Slo con la testa nuova, affiancate: ferma, che cammina, che parla, occhi chiusi. Una proposta sola,
  più un fermo della Home. Consegnare subito.
- **M2 Prova animata:** video a 60 fps, 12–15 s, sotto i 25 MB: Slo con la testa di oggi cammina nel mondo di Canva (approvato: «Paesaggio ok») a più piani, si ferma a
  una tappa e parla; poi sera e notte. Con barra, pannello e bottone.
- **M3 Le immagini definitive, fatte da noi** (William: «No fai tu»): misure, piani separati, tratti che si attaccano senza
  salto, giorno, sera e notte. Il testo usato per generarle va nella specifica.
- **M4 Tutta l'app** (William: «Tutta la app»): dopo il suo sì alla prova della Home, lo stesso mondo nel primo avvio, Storico,
  Impostazioni, feste e widget. Prima della prova non si comincia.

## Il paesaggio, primo tratto (Director, 23/12)
`t041/gen/canva-1-4x.jpg` (7104 × 3584, circa 3,4 schermi) fatto con Canva da un ritaglio della striscia, poi ingrandito 4 volte;
`t041/gen/home-canva-testa-oggi.png` è la Home con quel paesaggio e la testa di oggi: approvati da William il 23/12. Costo: nessun acquisto; 1 immagine e 1 ingrandimento della
quota del piano. Le condizioni di Canva lasciano a chi genera la proprietà dell'immagine e l'uso commerciale
(canva.com/policies/ai-product-terms); non garantiscono che sia unica. Da rileggere prima dello store.

## Developer
Dopo le tre correzioni di T-040: prova tecnica dietro un interruttore solo Debug, con la striscia di prova divisa in piani. Quanto
pesa, quanta memoria, 60 fotogrammi al secondo, caricamento a pezzi.

## Che cosa si ferma
Il bottone a guscio (T-040 §2) è pronto in specifica ma non si costruisce finché William non ha visto la prova: nel video i bottoni
hanno un'altra forma, e il guscio va rivisto in quel mondo. Restano valide le correzioni, l'entrata e il fumetto di T-040.

## Esito

### Director, 23/12/2026: M2 vista e mandata a William
`t041/M2-prova.mp4` (8fa8aea): 1080 × 2340, 60 fps, 900 fotogrammi, 15 s, 13,9 MB, controllati i dati e un fotogramma al secondo. Giorno, sera e
notte, piani separati, tappa e lanterna. Provvisori: le due frasi («Metà strada! Ora il ponte.», «Si è accesa la lanterna.»), da
approvare; il ramo di ciliegio sfocato, che viene dal video di William; nessun treno. È un filmato, non l'app.

**Giudizio di William, 23/12: «mi piace molto la strada».** M3 parte: le immagini di tutta la strada. L'interfaccia passa a T-042 (via il
bottone «Guarda avanti», stile a fumetto dal suo mockup).

### Director, 23/12/2026: M3 vista
Tutta la strada montata nelle tre luci (b7c9bff, `t041/m3/M3-strada.png`), tavola mandata a William. 15 immagini e 9 ingrandimenti con Canva: la quota
AI del piano è finita, nessun acquisto. Ritocchi chiesti, in locale: casa tagliata prima del ponte (dal primo paesaggio), fine del viadotto, luna che non
tocca il monte, lanterna non coperta da Slo. Non provati: movimento su tutta la strada, peso, memoria, SE e Pro Max.

### Director, 23/12/2026: M4, fermi del resto dell'app
14 immagini del Designer (0885708, `t041/m4/`), viste e mandate a William: pulsante unico a targa, festa e tre carte dei Jolly, Storico, Impostazioni, primo avvio,
widget. Deciso: 30 fondali per i widget (circa 2,1 MB) vanno bene; nel widget piccolo la parola «passi» può mancare. **William, 23/12: «Va bene»** (D-065):
stile per tutta l'app e pulsante a targa al posto del guscio. Ora la specifica, poi il Developer. Niente di tutto questo entra nella build di prova con la Home.

### Developer, 23/12/2026: M4, pezzi 1 e 2 (ramo task/T-041-m4, da T-042)
**Non ancora visti nell'app: il simulatore era del QA.** Titoli, nuvola, volo, carte e pulsante disegnati fuori dall'app col codice vero e confrontati coi fermi.
175 test, Debug e Release riuscite; revisione indipendente su tutti e due i pezzi.
- **Pulsante a targa** in feste, scheda di Salute e primo avvio (`ButtonPlate`, `RedButton`). «No, grazie» resta un testo: la targa di carta c'è, non usata.
  Schizzi con semi 57 e 58 al posto di 21 e 24: il generatore dell'app dà altre forme, questi somigliano di più al fermo. Su SE lo schizzo in alto a
  destra può toccare di qualche punto la scheda sopra, nel primo avvio: da guardare.
- **Festa** con un orologio solo (`PartyShow`); mondo, raggi, carta e passi di Slo in `RoadWorld`; scritte in `PartyView`; coda in `RootView`.
- **Ordine delle feste:** quello consigliato dal Designer (usato, regalo, camminata, bandierina, guadagnato oggi). **Confermato dal Director il 23/12.** Una carta che
  arriva a camminata iniziata aspetta che Slo si fermi.
- **Se la lettura dei Jolly non è finita all'arrivo**, il grido aspetta fino a 3 secondi: così non si vede due volte.
- **Scelte mie, da giudicare a schermo:** tornando dall'asta Slo si gira, cammina circa 2 secondi e si rigira; dopo la bandierina, il Jolly la trova ancora
  vicino all'asta (su SE e col testo grande passa in dissolvenza).
**Da provare:** tempi, vibrazioni, nitidezza del paesaggio ingrandito su Pro Max, SE, testo grande, Riduci movimento, VoiceOver, uscita a metà festa, 15° giorno, regalo.

### Developer, 23/12/2026: M4, pezzi 3–6 (ramo task/T-041-m4b, da task/T-041-m4)
**Prima passata, fuori dall'app** (il simulatore era del QA). Storico (SE, 393, Pro Max, giorno e notte), Impostazioni e widget disegnati fuori dall'app col codice
vero e confrontati coi fermi; il primo avvio no, è solo compilato. 180 test, Debug e Release riuscite, revisione indipendente.
- **Primo avvio:** sul mondo della Home (`RoadWorldView`), cambio di vignetta a taglio (`PanelCut`). Uscita prima della fine dell'entrata: riparte da capo; schermo
  solo coperto: riprende. Tolta la nota «poi te lo chiede l'iPhone». Via `primo-avvio.riv`, `FaceTrack` e i due mondi dipinti.
- **Storico:** `DaysLayout` mette un numero intero di giorni nello schermo, almeno 48 punti l'uno: su SE il più vecchio (28 punti dal bordo) si vede intero, e quello
  prima sfuma invece di mostrare la punta della bandierina. Il disegno è uguale al fermo nelle tre larghezze.
- **Impostazioni:** testata, carte, segni e interruttori nuovi; testi e comportamento invariati.
- **Widget:** colori, versione semplice e schermata di blocco. L'estensione apre **un fondale alla volta**, già ridotto alla misura del widget.
  **Peso: 30 fondali, 2.277.574 byte (2,3 MB), da 37 a 122 KB l'uno**; niente piani della Home. Tolti 2,4 MB di disegni della prima versione. Estensione
  in Release: 4,8 MB. La memoria usata su un iPhone vero non è misurata.
- **Luce dei widget:** segue il tema scelto nell'app; la linea del tempo ha già il prossimo cambio di luce e la mezzanotte (0 passi).
- **Scelta mia:** se chi usa il telefono nasconde i dati a schermo bloccato, il widget mostra «—» e la strada vuota.

### Developer, 23/12/2026: revisione, tre correzioni del QA, prove a schermo (stesso ramo)
Simulatore iOS 27, iPhone, SE e Pro Max. 183 test, Debug e Release riuscite. Video e schermate in `t041/m4/app/`.
- **Revisione indipendente, nessun blocco.** Corretti: widget «APRI NEAT» dopo mezzanotte a telefono bloccato (ora 0); paesaggio e frase di VoiceOver che
  svelavano i dati nascosti; disegni dello Storico 6 punti troppo alti; giorni vecchi forse persi da VoiceOver; tastiera scura di giorno. Non toccato: i 61
  giorni dello Storico si disegnano tutti insieme (da misurare su un telefono vero).
- **Correzioni del QA:** fatte tutte e tre (la 1 e la 3 con i test). Nella 3 le frasi sono quelle approvate in `docs/design/T-042-testi.md`; i numeri sono il
  totale a cui sta la tappa o la bandierina, come nella frase che c'era già.
- **T-042:** «Torna da Slo» toccato durante la corsa la riprende e la segue fino all'arrivo; la bandiera sventola solo all'arrivo.
- **Pulsante e feste:** grido, titolo, salto all'asta, coriandoli, ritorno e poi le parole, come nei fermi; carta del Jolly usato; schizzo d'inchiostro su SE.
- **Primo avvio:** entrata intera; uscendo a metà riparte da capo con una sola Slo; tutte le schermate sui tre telefoni. **Trovato e corretto:** l'altezza del
  fumetto era misurata male, e su SE nella 6 mancava la riga piccola. Al testo massimo, su SE nelle 4, 5 e 6 il fumetto scorre, come da specifica.
- **Storico:** si apriva sul giorno più vecchio invece che su oggi: **trovato e corretto**. Scatto dei giorni e fumetto a posto.
- **Widget veri sulla Home del telefono:** piccolo e medio a colori, piccolo in vetro e a una tinta.
- **CI:** su PR 71 il Mac Intel è partito, ma Xcode 26.3 non riusciva a compilare `HomeView.body`; spezzato in pezzi (sul ramo `task/T-041-m4`).

**Non provato:** VoiceOver, Riduci movimento, StandBy, schermata di blocco vera, carte del Jolly regalato e guadagnato, permesso di Salute, memoria del widget e
fluidità su un iPhone vero, tedesco e giapponese.
### Director, 23/12/2026: M4, specifica completa
Pezzi 3–6 del Designer (39296d3, `t041/m4/consegna/`) visti e buoni. Deciso: la nota a mano «poi te lo chiede l'iPhone» della schermata di Salute si toglie; ordine
delle feste usato, regalo, camminata, bandierina, Jolly guadagnato oggi. Pezzi 1 e 2 costruiti (PR #71, 3b9860c), pezzi 3–6 al Developer. Da vedere a schermo quando
il QA libera il simulatore. Una build con M4 chiede un altro sì di William.
