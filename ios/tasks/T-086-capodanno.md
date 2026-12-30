# T-086 · Capodanno: fuochi d'artificio e «Il tuo 2026»

Director, 29/12/2026, ore 15. **Designer, Traduttore e Developer insieme, da subito; poi QA.** Decisioni D-095 e D-096.
**Questo file lo modifica solo il Director.** Designer: nota in `docs/design/T-086-capodanno.md` sul suo ramo. Developer e Traduttore: Esito nel messaggio al Director e nella PR. Così niente conflitti.

William, 29/12: «la sera di capodanno vorrei una animazione speciale per cui, dopo le 21, ogni volta che l'utente entra vede i fuochi d'artificio di fine anno. E magari per l'occasione SLO può dargli un mini wrap del 2026 intero per quanto riguarda i passi. il wrap sarà disponibile fino al 6 gennaio.»

## Tempi (il 31 alle 21 non si sposta)
- **Stasera:** disegni, testi, codice. Ciò che è pronto si consegna subito, a pezzi, senza aspettare il resto.
- **Mercoledì 30, mattina:** collaudo e build su TestFlight. **Pomeriggio:** ad Apple, col sì di William. Le ultime due versioni sono state approvate in circa un giorno.
- Se qualcosa non sta nei tempi si toglie, in quest'ordine: capsule dei mesi nel riassunto, luce dei fuochi sulla scena. Mai i fuochi, mai il totale dell'anno.

Rami, tutti da `origin/task/T-082-anteprima` (027bc5b): `design/T-086-capodanno`, `lang/T-086-capodanno`, `task/T-086-capodanno`. Versione **2.2**.

## Che cosa succede
**Fuochi.** Dalle 21:00 del 31 dicembre alle 3:00 del 1° gennaio, ora del telefono, **a ogni apertura** (avvio o ritorno in primo piano): circa 12 secondi pieni, poi uno scoppio ogni 2-4 secondi finché la Home resta aperta.
- Scoppiano nel cielo, dietro case, monti e Slo, sotto l'interfaccia: mai sopra un numero o un fumetto.
- La Home è di notte anche se il tema scelto è quello chiaro, solo in quelle ore.
- Slo è sveglia: il 31 non va a dormire (oggi andrebbe alle 22, o alle 20:30 a obiettivo raggiunto). Esulta coi gesti che ha già; `slo.riv` non si tocca.
- Se nella stessa apertura c'è la festa per l'obiettivo o un Jolly, prima quella, poi i fuochi.
- Bagliori morbidi, **mai più di tre lampi al secondo** e mai a tutto schermo. «Riduci movimento»: fuochi disegnati, fermi, che appaiono in dissolvenza.
- Nessun suono, nessuna notifica nuova. Widget invariati (D-091).

**«Il tuo 2026».** Dalle 21:00 del 31 dicembre a tutto il 6 gennaio. Slo lo propone nel fumetto alla prima apertura utile (il 31 dopo la frase dei fuochi); una targhetta nella Home lo apre quante volte si vuole, e il 7 sparisce. Cinque vignette a tutto schermo, si va avanti col tocco:
1. **Copertina.** Titolo e Slo.
2. **Il totale:** passi dell'anno che salgono, distanza, maratone (42,195 km).
3. **Il mese più forte:** nome, passi, dodici capsule come quelle delle ore nella Home.
4. **Il giorno più lungo:** data e passi.
5. **I giorni con almeno N passi**, N = obiettivo di oggi (NEAT nel 2026 c'era solo da ottobre: «obiettivo raggiunto» a marzo sarebbe falso), e il saluto per il 2027. Con zero giorni la riga dei giorni non c'è, resta il saluto.

Regole dei numeri: solo Salute, solo sul telefono, niente salvato e nessun permesso nuovo (passi e distanza si leggono già). Il totale è **lo stesso dello Storico**. Il 31 comprende i passi fatti fin lì, dal 1° gennaio l'anno è completo. Meno di 30 giorni con passi nell'anno: niente
riassunto, solo i fuochi. Senza distanza: niente chilometri né maratone. Sotto una maratona: solo la distanza. Meno di due mesi con dati: si salta la vignetta 3. Miglia per chi usa le miglia.
**Vale ogni anno da solo:** l'anno si calcola, non si scrive. Date gregoriane qualunque sia il calendario del telefono.

## Testi (italiano del Director; William li legge oggi, se li cambia si aggiornano)
| Chiave | Italiano |
|---|---|
| `newyear.eve` | È l'ultima sera del %1$@. Guarda che cielo! |
| `newyear.day` (dalla mezzanotte) | Buon %1$@! Si riparte da zero passi. |
| `wrap.offer` | Ho ripercorso tutto il tuo %1$@. Vuoi vedere? |
| `wrap.title` (targhetta e copertina) | Il tuo %1$@ |
| `wrap.cover` | L'ho rifatto tutto a piedi. Con calma, ovvio. |
| `wrap.distance` | Sono %1$@. |
| `wrap.marathons` (plurale) | Sono %1$@: più o meno %2$lld maratone. / … più o meno una maratona. |
| `wrap.marathons.slo` | Nessuno ti ha dato la medaglia? Te la do io. |
| `wrap.month` | Il mese più forte: %1$@ |
| `wrap.month.slo` | Che cosa ti era preso? |
| `wrap.day` | Il giorno più lungo: %1$@ |
| `wrap.day.slo` | Io ci avrei messo una settimana. |
| `wrap.goal` (plurale) | %1$lld giorni con almeno %2$@ passi. / Un giorno con almeno %2$@ passi. |
| `wrap.goal.slo` (solo se mancano almeno due giorni) | Gli altri restano tra noi. |
| `wrap.end` | E nel %1$@ si riparte. Un passo alla volta. |

L'anno entra come testo, senza punto delle migliaia. Mai il genere di chi legge.

**Novità 2.2** (sostituiscono quelle di T-081): «Buon anno da Slo. / La sera del 31 dicembre, dalle 21, fuochi d'artificio ogni volta che apri NEAT. E fino al 6 gennaio Slo ti racconta il tuo 2026: passi, chilometri, il mese più forte e il giorno più lungo. / Dal 23 gennaio, per il Carnevale
2027, Slo va a Venezia con la mascherina. Poi Parigi, fino al 24 febbraio, con i cuori al posto della neve. Cambia tutto da solo. / Obiettivo, serie e Jolly restano come sono.» In cinese e coreano la parte di febbraio è quella già tradotta in T-081 (Capra, Muraglia solo in cinese semplificato).

## Designer
Spesa zero. Stile di Slo: contorno d'inchiostro, retino, i colori delle capsule di sera più giallo e rosso. File pesanti in `/Volumes/SSD/Temp/NEAT/t086/`.
1. **Subito, entro un'ora:** i disegni dei fuochi (tre o quattro scoppi, scia, scintille) in webp e i tempi dello spettacolo scritti in chiaro, perché il Developer cominci. Poi un video di 12 secondi nella Home vera delle 21.
2. **Le cinque vignette ferme**, con numeri verosimili, più la targhetta nella Home (dove sta, senza coprire capsule, segni in alto e fumetto), su Pro Max e SE. Con parole lunghe: tedesco e francese.
3. Come si entra, si passa da una vignetta all'altra e si esce: poche righe, coi tempi.

## Developer
1. In `StepTellerCore`, funzioni pure con test: finestra dei fuochi, finestra e anno del riassunto, numeri del riassunto da `HistoryStats` e obiettivo. Un tipo suo, non un `Feast`: è una sera, non un design di 15 giorni.
2. Fuochi in Core Animation come `Snow`, 60 fps, fermi quando l'app è coperta o in sottofondo.
3. Il riassunto e la targhetta, coi disegni del Designer appena arrivano; intanto l'ossatura coi testi.
4. **«Anteprima»:** prima voce, «Capodanno: fuochi e il tuo 2026», dal 31 dicembre al 6 gennaio; scelta quella, fuochi a ogni apertura e targhetta a qualunque ora. È il solo modo in cui William può provarli prima del 31.
5. **T-084 si fa qui:** William userà l'anteprima proprio in questi giorni.
6. CHANGELOG 2.2 e `store/note_revisore.txt` (Apple guarda l'app prima del 31: scrivere che cosa si accende, quando, e come vederlo prima).
7. Da provare con la data finta: 31 dicembre 20:59, 21:00, 22:30 a obiettivo raggiunto e no, mezzanotte con l'app aperta, 1° gennaio 2:59 e 3:01, 6 e 7 gennaio. iPhone 18 Pro, SE e Pro Max già approvati, nessun altro dispositivo (D-092).
Commit e push spesso, PR in bozza, nessuna unione.

## Traduttore
Le righe della tabella e le Novità 2.2 in nove lingue, consegnate **stasera** al Developer sul ramo `lang/T-086-capodanno`, con seconda lettura indipendente. Il nome del mese e la data li scrive il sistema: controllare che la frase regga («Bester Monat: Juni»). Slo è femmina, chi legge non ha
genere. Novità in `localizzazione/NEAT_novita.xlsx` e `scripts/store_metadata.py`, come in T-081. Nessun commit `[store]`.

## QA
Si apre quando il Developer consegna. Solo QA80-ProMax e QA80-SE. Prima di tutto: i casi del punto 7, il totale uguale allo Storico, aggiornamento dalla 2.1, un giorno normale identico alla 2.1, dieci lingue sulle vignette. Poi il resto di 2.2 solo dove il codice è cambiato da 027bc5b.

## Esito

**29/12/2026, William:** «Sì, mandala»: invio ad Apple appena supera le prove, testi e Novità compresi (D-097).

**29/12/2026, Traduttore** (`lang/T-086-capodanno`, d552388): quindici testi e Novità 2.2 in dieci lingue, seconda lettura indipendente. Non visti nell'app, nessun madrelingua. **Accettato dal Director:** Novità rilette in dieci lingue. Le due regole proposte (zero giorni, un giorno solo mancante)
sono nella tabella qui sopra. «Chilometri» nelle Novità italiane resta; dove si usano le miglia c'è già «distanza».

**29/12/2026, ore 16, Designer** (`design/T-086-capodanno`, 092a5fc) **e Developer** (`task/T-086-capodanno`, 965cf43, PR 106 in bozza): fuochi, cinque vignette, targhetta, «Anteprima», T-084, dieci lingue. 281 test. Nel finale i fuochi disegnano una tartaruga. Tolta la luce dei fuochi sulla scena.
**Accettato dal Director:** visti i due video e le vignette, letto il codice; icona D-066 uguale alla 2.1, nessun file dei widget toccato. Un ritocco chiesto: la tartaruga finale è in parte sotto i segni in alto, più bassa e un po' più piccola. Video e vignette **mandati a William** alle 16.
**In corso:** collaudo del QA su 965cf43. Non provati finora: iPhone vero con Salute vera, VoiceOver acceso, ripresa dei fuochi dopo una festa o tornando da Storico e Impostazioni.

**29/12/2026, ore 16:45, Developer:** 2770386. Tre cose: la tartaruga finale intera (ritocco del Designer, 195a3c9), una riga di `Fireworks.swift` che Xcode 26.3 non compilava (la verifica di 965cf43 era fallita solo per quella), e una correzione non richiesta: se iOS tarda a rispondere sulle notifiche il cielo resta vuoto al massimo 2 secondi, non 8.
**Accettato dal Director**, correzione in più compresa: differenze rilette, tartaruga intera nel video nuovo, mandato a William. Il giudizio del QA va dato su 2770386. **Nessuna build finché la verifica su GitHub non compila.**

**29/12/2026, ore 16:50, QA, primo giro su 965cf43: superato, nessun difetto bloccante** (simulatori). Date attraversate dal vivo, riassunto uguale al calcolo a parte, giorno normale uguale alla 2.1, aggiornamento 2.1 → 2.2, feste prima dei fuochi, Release senza «Anteprima». Non provato: il permesso di Salute dopo un aggiornamento vero. Rifà su 2770386 i punti toccati dai due commit nuovi, poi il secondo giro; il «si può mandare» arriva alla fine.
**Director:** `store-prova` della 2.2 su 2770386 riuscita (solo lettura): dodici schede, note per il revisore e immagini a posto, nessun errore. Da rileggere prima dell'invio se la scheda cambia. **Build su TestFlight quando** il QA conferma 2770386 e la verifica su GitHub compila (alle 16:50 in coda).

**29/12/2026, ore 17:25, QA, secondo giro su 2770386 finito** (rapporto in `ios/comms/qa/T-086.md`, ramo `qa/T-086`, PR 107): «si può mettere su TestFlight». Nessun difetto bloccante né grave. Manca un solo caso prima dell'invio ad Apple: la carta o la festa che arriva a fuochi già partiti.
**Director:** su GitHub 2770386 compila con Xcode 26.3; **build 1.277.1 lanciata alle 17:28** dal ramo `task/T-086-capodanno`. I quattro difetti minori non fermano la 2.2 e passano alla 2.3: sul SE con le grandezze di testo di Accessibilità i fuochi quasi non si vedono; le vignette non seguono il testo molto grande; un punto di troppo per VoiceOver quando manca la distanza; il 月 del calendarietto giapponese un po' chiuso.

**29/12/2026, ore 17:35, QA: verdetto finale «si può mandare»** su 2770386 (PR 107, 42b560f). Provate anche feste e carte che arrivano a fuochi già partiti: fuochi e festa mai insieme. Un'inezia in più per la 2.3: con l'obiettivo già raggiunto e iOS molto lento sulle notifiche il cielo aspetta la festa, vuoto per circa 15 secondi con un ritardo forzato di 14.
**Director:** condizioni di D-097 verificate: verdetto del QA, verifica su GitHub tutta verde (build macOS compresa), icona D-066 uguale alla 2.1, `store-prova` letta. **Scheda della 2.2 scritta su App Store Connect** (`store`), rilettura «Nessuna differenza»: cambiano solo versione, Novità in dodici schede e note per il revisore. Manca l'invio: aspetta la build 1.277.1.

**29/12/2026, ore 18:24, Director: la 2.2 è inviata ad Apple**, build 1.277.1 dal commit 2770386, su TestFlight dalle 18:20 (gruppo «Personale»). Dopo la build il ramo ha solo due commit sull'intestazione del registro. Il sì di D-097 è consumato. Uscita automatica dopo l'approvazione. **Restano:** esito di Apple; poi intestazione «pubblicata», tag `v2.2` su 2770386, e a William, una volta, l'unione in `main`.

**30/12/2026, ore 8:50, Director: la 2.2 è pubblicata.** Uscita da sola il 29/12 alle 22:14, meno di un minuto dopo l'approvazione, 3 ore e 50 dopo l'invio; vista 2.2 sullo store in dieci Paesi. Intestazione del registro «pubblicata», tag `v2.2` su 2770386. **Resta** l'unione in `main`, chiesta a William il 30/12: la #106 contiene già la #102 e la #104; conflitto solo in `tasks/T-082-anteprima.md`, nessun file fuori da `ios/`.

**30/12/2026, William: «Sì, unisci».** 2.2 in `main` alle 9:25 (PR 106, c956ad4); chiuse con lei la 102 e la 104. Codice uguale a 2770386, cambia solo il registro; pagine del sito controllate e raggiungibili. **Compito chiuso.**
