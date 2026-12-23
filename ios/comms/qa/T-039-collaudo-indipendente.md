# Collaudo indipendente di NEAT 2.0

NEAT-DEV-iPhone, notte del 23/12/2026. Prove eseguite senza vedere il codice. Severità: **blocca / si vede / minore**.
«Release» = `app/NEAT2-Release.app`; «Debug» = `app/NEAT2-Debug.app`, opzioni scritte senza il prefisso `-stepteller.`.
Le immagini sono in `prove/`.

## Difetti
**1. minore. Nome lungo tagliato male.** Release, installazione da zero, schermata 1: scrivere «Massimiliano Bartolomeo Pierfrancesco Della Rovere Visconti», freccia. Il nome viene tagliato a 24 caratteri senza dirlo e lo spazio finale resta: «Piacere, Massimiliano Bartolomeo !», poi «mancano 1.800 passi, Massimiliano Bartolomeo . Un giretto…» e «Pronta, Massimiliano Bartolomeo ?». Atteso (testi 7): «Pronta, {nome}?». Basta togliere gli spazi *dopo* il taglio. `01-nome-tagliato-spazio.png`

**2. minore. La schermata 4 promette meno di quello che iOS chiede.** Release, schermata 4: scheda «Passi, solo lettura · niente in rete», poi iOS chiede tre voci: Allenamenti, Distanza camminata/corsa, Passi. Anche la descrizione di sistema tace la distanza («i tuoi passi e i tuoi allenamenti»).

**3. si vede. Senza dati, «Apri Impostazioni» non porta al permesso.** Release, Salute rifiutata, Home, «Apri Impostazioni»: si apre l'app Impostazioni (nel simulatore la pagina iniziale), mentre la strada scritta sopra («Salute → Condivisione → App → NEAT») sta nell'app Salute. I testi sono quelli approvati, ma chi li segue non arriva. Nella scheda la riga è allineata a sinistra; nel fermo `home-8` è al centro. `02-salute-negata.png`

**4. si vede. «Fine» sopra la tastiera: rosso su blu, in vetro.** Impostazioni di notte, toccare il nome o l'obiettivo: il bottone «Fine» è quello di vetro di iOS, col testo rosso scuro sul blu della notte, quasi illeggibile. Atteso (specifica §1 «Niente vetro», §2 contrasti). `04-fine-rosso-su-blu.png`

**5. minore. Obiettivo da scrivere, mezzo coperto.** Impostazioni aperte dall'alto, toccare il numero dell'obiettivo: la pagina non scorre, la tastiera copre metà della carta e «Fine» sta sopra il «+». Il segnaposto «0» è crema su crema. `05-obiettivo-sotto-tastiera.png`


### 6. Home vuota con 0 passi e nessuna storia (solo Debug, vedi nota) — minore
- **Passi:** Debug, `-stepteller.debugSteps 0 -stepteller.debugNow 2026-12-24T12:00`, senza `debugHistory`. Ripetuto 3 volte (anche il 23/12).
- **Atteso:** «Non riesco a vedere i tuoi passi» oppure 0 passi con la frase del mattino e Slo a casa.
- **Visto:** niente numero, niente fumetto, niente minuti; Slo resta all'ultimo posto salvato anche dopo 20 s.
- **Nota:** con la Release e dati veri in Salute non succede: senza dati c'è la schermata giusta, con passi solo ieri c'è «0 passi». Quindi probabilmente è un effetto dell'opzione di prova; da guardare solo per sicurezza.
- **Schermata:** 06-home-vuota-zero-senza-storico.png

### 7. «Tappa appena presa» si ripete a ogni apertura — minore
- **Passi:** Debug, `-stepteller.debugHistory 1 -stepteller.debugNow 2026-12-23T12:00`: obiettivo 3.000 e 2.100 passi (aperta 3 volte); obiettivo 10.000 e 5.100 passi (aperta 2 volte).
- **Atteso:** testi.md, «mai due volte di fila la stessa».
- **Visto:** sempre «La fontana! …» finché i passi restano appena oltre la tappa; a 5.300 passa a «Il ponte: mancano 2.200 passi». Se è voluto, ignorare.
- **Schermata:** 07-tappa-ripetuta.png

### 8. Jolly usato: dice sempre «Ieri», anche se il giorno saltato è un altro — si vede
- **Passi:** Debug, `-stepteller.debugHistory 1 -stepteller.debugSteps 3800 -stepteller.debugNow 2026-12-23T14:30 -stepteller.debugMissedDay 3 -stepteller.debugEventsSince 5` (anche con MissedDay 2, EventsSince 20).
- **Atteso:** una frase vera per chi riapre NEAT dopo più giorni. testi.md prevede solo «Ieri la bandierina era lontana…»: manca il caso.
- **Visto:** «Ieri la bandierina era lontana», ma nello Storico il sasso è su domenica (3 giorni prima) e ieri la bandierina è presa. La 1.3 non diceva quando.
- **Schermata:** 08-jolly-usato-ieri-sbagliato.png

### 9. Testo molto grande: la carta delle feste copre la testa di Slo — si vede
- **Passi:** `content_size accessibility-extra-large`; Debug, `-stepteller.debugHistory 1 -stepteller.debugMissedDay 1 -stepteller.debugEventsSince 3` (2 volte). Con `debugCelebrate 1` copre solo la cima della testa.
- **Atteso:** niente coperto; sotto resta molto prato vuoto. **Visto:** Slo senza testa.
- **Schermata:** 09-testo-grande-festa-copre-slo.png

### 10. Testo molto grande, primo avvio: la 2 e la 6 coprono la testa di Slo — si vede
- **Passi:** stesso testo; `-stepteller.debugOnboarding 2` (anche con `debugExisting 1`) e `-stepteller.debugOnboarding 6`. Nella 5 è coperta solo la cima.
- **Schermate:** 10-testo-grande-domanda-copre-slo.png, 12-testo-grande-notifica-copre-slo.png

### 11. Testo molto grande, schermata 4: la scritta a mano finisce sopra il testo — si vede
- **Passi:** stesso testo; `-stepteller.debugOnboarding 4` (2 volte).
- **Visto:** «poi te lo chiede l'iPhone» si sovrappone a «solo lettura · niente in rete»: nessuna delle due si legge bene.
- **Schermata:** 11-testo-grande-scritta-sopra-testo.png

### 12. Impostazioni non conta il Jolly di Natale — si vede (da verificare: può essere un effetto della prova)
- **Passi:** Debug con `debugHistory 1`: aprire con `debugNow 2026-12-25T14:30` (regalo), poi con `debugNow 2026-12-26T14:30`. Visto anche tornando al 23/12.
- **Atteso:** stesso numero ovunque. **Visto:** Home «Jolly 4», Storico «Jolly pronti: 4», Impostazioni «30 novembre 2026 · 3 Jolly».
- **Nota:** nelle prove il regalo è salvato in una chiave a parte (`debug.jollyGifts`); controllare che con il regalo vero Impostazioni lo conti.
- **Schermate:** 13-home-4-jolly.png, 13-impostazioni-3-jolly.png

### 13. Storico a obiettivo fatto: «La strada è ancora aperta» — minore
- **Passi:** Debug, `-stepteller.debugHistory 1 -stepteller.debugSteps 11000 -stepteller.debugTab storico`, obiettivo 10.500.
- **Visto:** «Oggi siamo a 11.000. La strada è ancora aperta.» È il testo di testi.md, ma stona quando la bandierina di oggi è già presa.

### 14. Grafico dello Storico: l'etichetta dell'obiettivo copre le ultime barre — minore
- **Passi:** Debug, `-stepteller.debugHistory 1 -stepteller.debugTab storico -stepteller.debugScroll 1`, poi Mese e Anno (2 volte).
- **Visto:** «10.500» nasconde la cima delle barre a destra. **Schermata:** 15-grafico-etichetta-copre-barre.png

### 15. Apertura di notte per chi aveva già NEAT: un attimo con il mondo a metà — minore
- **Passi:** telefono in aspetto chiaro, Riduci movimento acceso; Debug, `-stepteller.debugOnboarding 0 -stepteller.debugExisting 1`, scatto a circa 1,5 s.
- **Visto:** dopo il lancio chiaro, cielo notturno con il mondo sbiadito e un bordo netto sull'erba. A 1,7 e 1,9 s, con il movimento normale, è già completo. La specifica (§10) ammette una dissolvenza di 0,25 s: forse è quella.
- **Schermata:** 14-apertura-notte-mezza-vuota.png

### 16. «No, grazie» di notte si legge poco — minore
- **Passi:** schermata 6, luce notte. Crema sul prato azzurro: contrasto stimato circa 2,5:1. Nel cielo (prima che il mondo compaia) si legge bene.

### 17. Tema in Impostazioni: la nota non coincide con la specifica §1 — minore, da decidere
- **Visto:** il comportamento segue la nota in app: con «Sistema» e telefono scuro è notte anche alle 14:30; con «Giorno» resta giorno anche di notte. La specifica §1 dice altro. Con «Giorno» all'una di notte Slo dorme sotto il sole.

### 18. «Una notifica sola», ma si accendono anche gli avvisi di obiettivo e Jolly — minore
- **Passi:** schermata 6, «Sì, avvisami», poi Impostazioni: è acceso anche «Avvisi di obiettivo e Jolly».

### 19. VoiceOver — minore
- Home: la coda del fumetto è un elemento senza nome (240,814).
- Home: dopo «Guarda avanti» il pulsante «Slo» resta dov'era, anche se Slo è fuori schermo.
- Storico: barre lette «M: 10.353» e «M: 3.800»: martedì e mercoledì non si distinguono.
- Schermata 5: 7.000 è letto come selezionato, ma non si vede selezionato.

### 20. Piccole differenze — minore
- Primo avvio: i trattini salgono di circa 5 punti quando sparisce «Salta».
- Primo avvio: ordine «Al maschile, Al femminile»; in Impostazioni e testi.md è il contrario.
- Carta del regalo: riga in più «Ora ne hai 4.» e regalo sopra il titolo, rispetto a testi e fermo.
- Testo molto grande: fumetto e nomi dei giorni dello Storico non crescono.
- Viste una volta sola, da ricontrollare: stella del Jolly azzurrina nello Storico di notte; con dati Debug senza storico, serie non mostrata il primo giorno a obiettivo fatto (con dati veri in Release «1 giorno» c'è).

### 21. Importare un Backup senza tema lascia il tema di prima — minore
- **Passi:** NEAT con tema Notte; Impostazioni, Importa backup, `NEAT-backup-2026-12-23.json` (dalla 1.3, senza voce `theme`). Visto dopo due importazioni.
- **Atteso:** «Obiettivi e impostazioni verranno sostituiti con quelli del backup». **Visto:** il tema resta Notte.

## Provato e passato / non provato

### 1. Primo avvio
- **Passato (Release, due installazioni pulite):** schermate 1–7 e testi; doppi tocchi su 1, 2, 3, 4, 5 e 7; nome vuoto, spazi, emoji, lungo; maschile, femminile, senza genere; Salute e notifiche consentite e negate; «Salta» nella 2 da utente nuovo. Debug: «No, grazie» (promemoria e avvisi restano spenti).
- **Passato (Debug, `debugExisting 1`):** lettere, Slo, 5 schermate fino alla Home; obiettivo 10.500, miglia e velocità restano.
- **Avviso:** in quel percorso ho toccato una volta «Salta» nella schermata del nome: porta alla 3. Era un aggiornamento simulato con le opzioni di prova, non uno vero dalla 1.3, ma è vicino alla prova che spettava ad altri: non vale come verifica.
- **Non provato:** scelta dell'ora nella 6.

### 2. Home
- **Passato:** frasi di mattina, verso la tappa, vicino, tappe, ultimo tratto, pomeriggio, sera, notte, obiettivo (m, f, senza genere), oltre, serie a rischio con Jolly; luci ai confini (6:25/6:35, 17:55/18:05, 20:25/20:35); due tappe sotto 4.000; «Guarda avanti», trascinamento, «Torna da Slo»; tocco su Slo (5 frasi su 6, mai la stessa di fila); ritorno dallo sfondo; cambio di giorno; senza dati.
- **Non provato:** serie a rischio senza Jolly (nessuna opzione li azzera). Mai viste «Un giretto prima di cena?» e «Due passi insieme?…» in Home.

### 3. Feste
- **Passato:** obiettivo giorno e notte, anche in Release con 11.000 passi veri in Salute; Jolly usato; regalo del 25/12 una volta sola.
- **Passato:** due feste di fila, Jolly usato e poi obiettivo, ognuna una volta.
- **Non provato:** Jolly guadagnato e ultimo Jolly finito: con le opzioni usate non sono comparsi.

### 4. Storico, Impostazioni, Backup, widget, notifiche
- **Passato:** Settimana/Mese/Anno/Sempre, passi/miglia, medie e totali, giorno toccato, storico vuoto; tutte le voci di Impostazioni viste; Backup 1.3 → 2.0 (obiettivo, velocità, miglia, promemoria, avvisi); anteprima widget piccolo, medio, blocco; testi delle notifiche in attesa.
- **Provato solo in parte, serie dal Backup:** nel simulatore c'era già, da prove precedenti alle mie, una copia iCloud locale con inizio 2 settembre. Il Backup dice 30 novembre e NEAT tiene la data più vecchia, come promette («La serie non si accorcia»). Serie di 22 giorni e 3 Jolly li avevo letti con lo storico finto: non provano che la serie passi dal Backup. Va rifatto su un simulatore senza quella copia.
- **Nota:** per la stessa copia, disinstallare e reinstallare non azzera obiettivo, miglia, tema e inizio della serie; il primo avvio riparte comunque dalla schermata 1.
- **Non provato:** Privacy e Supporto (aprono la rete), widget sulla schermata Home vera e scuro, notifiche consegnate, testo senza Jolly.

### 5. Accessibilità e resti del vecchio aspetto
- **Passato:** Riduci movimento; testo molto grande salvo 9, 10, 11 e 20; etichette VoiceOver salvo 19 (lette dall'albero, non ascoltate); nessun resto del vecchio aspetto visto.
