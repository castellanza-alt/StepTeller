# T-039 — NEAT 2.0: tutta l'app nello stile di Slo

Director · 22/12/2026, ore 22:30 · **consegna: build su TestFlight alle 5:00 del 23/12**

## Perché
William, 22/12: «Ora voglio che tu lavori anche per ore, ma fai fare un completo restyling della app con la grafica che
ci siamo detti. Domani mattina, tra sette ore, al mio risveglio voglio poter testare questa nuova versione.»

Al risveglio apre l'app dal telefono e deve trovare **un'app nuova da cima a fondo**: nessuna schermata con la grafica
«Dan Dan Dan» (nero obliquo, Anton, scarpa) deve restare raggiungibile. Meglio una cosa in meno ma finita che una
schermata a metà.

## Cosa vale (decisioni già prese)
Strada che scorre verso destra (D-053), Slo tartaruga in piedi con le ciglia (D-054…D-056), tutto dipinto come Slo e
animato a 60 fps (D-058), tono morbido (D-049), primo avvio con nome e genere (D-057), apertura per chi usa già NEAT
(D-059). Riferimento visivo unico: la scena `primo-avvio` di T-037 (cielo crema, colline verdi morbide, carta crema con
contorno nero, bottoni rossi lucidi con la base nera, testo nero arrotondato). Contenuto delle schermate: terzo giro di
T-036 (`r3-*.jpg`, `r2-07-storico.jpg`, `a-06`, `a-08`), **ridipinto** in quello stile, non nella sua linea piatta.

## Architettura (Director)
- **Il mondo della Home è nativo**, a strisce di immagini con parallasse (scorre col dito, cambia con i passi, carica
  solo la luce in uso). **Slo è un file Rive a parte**, con sfondo trasparente, appoggiata sopra. Il primo avvio resta
  la scena Rive intera (`primo-avvio-app.riv`) con testi e bottoni nativi.
- Rive entra nel progetto normale (`project.yml`, versione **2.0**). La pagina di prova di T-038 non entra.
- La 2.0 parte da `main` nel ramo `task/T-039-neat-2`. **Niente merge in `main`** (pubblica anche Pages: lo chiede il
  Director a William dopo la prova). La build parte dal ramo, avviata dal Director.
- **I dati di William non si toccano:** è l'app che usa davvero. Chiavi salvate, streak, Jolly, obiettivi, iCloud e
  Backup restano compatibili nei due versi. L'aggiornamento dalla 1.3/1.3.99 va provato.

## Le schermate
1. **Avvio (splash):** breve, Slo o la tessera NEAT nello stile nuovo, senza salto di colore verso la Home.
2. **Primo avvio** (1–7) e **apertura per chi usa già NEAT** (0,1,2,3,7). Campo nome, scelte, stepper, permesso di
   Salute e di notifiche veri. Testi della 0 approvati, non si toccano. Un doppio tocco non salta due schermate.
3. **Home, la strada:** cinque schermi di mondo, casa → tre tappe (25, 50, 75%) → bandierina. Slo sta a un terzo dello
   schermo e la strada le scorre sotto; all'apertura cammina dal punto dell'ultima volta a quello di adesso. Dietro di
   lei la strada fatta si vede (orme rosse o strada rossa: scelta del Designer). Il dito guarda avanti e indietro, si
   torna con «Torna da Slo» o da soli dopo qualche secondo. Tappe prese: gagliardetto rosso. In alto serie, Jolly,
   storico, impostazioni; fumetto di Slo; sotto passi, obiettivo, minuti e la riga della giornata. Toccare Slo la fa
   reagire e dire qualcosa. Sotto i 4.000 passi di obiettivo le tappe sono due (33 e 66%).
4. **Storico:** in testa la strada dei giorni fatti (bandierina rossa presa, bianca no, sasso per il Jolly; si tocca un
   giorno e Slo lo racconta); sotto tutto quello che c'è oggi (serie, serie più lunga, prossimo Jolly, passi e
   distanza, settimana/mese/anno/sempre, grafico, record) in schede di carta.
5. **Impostazioni:** tutte le voci di oggi più nome e come rivolgersi, più «Passo per contare i minuti» (il cursore della
   velocità esce dalla Home). Via la sezione Voce.
6. **Feste e avvisi in app:** obiettivo raggiunto, Jolly guadagnato, usato, in regalo. Con Slo.
7. **Widget:** piccolo, medio, blocco schermo. Slo ferma (immagine) sulla strada, nella posizione giusta.
8. **Icona** dell'app con Slo.
9. **Notifiche:** testi di Slo, stessi momenti e regole di oggi.
Luci: giorno, sera (tema giorno, dalle 18 alle 20), notte (tema notte). Testi in `docs/design/T-039-testi.md`.

## Tolto dalla 2.0 (scelte del Director, ribaltabili; da dire a William)
- Voce cattiva, cuore, battute e notifiche roast: spenti per tutti, codice e catalogo fuori dalle schermate.
- Tema di Natale (stivale, slitta, icona): sono disegni del vecchio stile. **Resta il Jolly in regalo del 25/12.**
- Cinque stadi di crescita: serve disegnarli, e non ci sono crediti per le immagini. Non si finge.

## Chi fa cosa
**Designer** (`design/T-039-neat-2`, da `design/T-037-primo-avvio`), consegne in `/Volumes/SSD/Temp/NEAT/t039/`, ognuna
appena pronta, avvisando il Director con una riga:
- **D1, entro le 23:30:** `docs/design/T-039-neat-2.md`, specifica numerica (colori delle tre luci, caratteri, raggi,
  contorni, ombre, carta, bottoni, interruttori, fumetto, misure di ogni schermata) e un fermo per schermata.
- **D2, entro l'1:00:** `slo.riv` (solo Slo, sfondo trasparente) e le strisce del mondo della Home nelle tre luci.
  Ingressi di Slo: `luce` 0/1/2, `cammina` sì/no, `dorme` sì/no, `parla` sì/no, scatti `saluta`, `esulta`, `annuisce`,
  `tocco`; in attesa respira e batte gli occhi. La velocità del passo va scritta, perché la strada scorra uguale.
- **D3, entro le 2:30:** tappe e oggetti (panchina, fontana, ponte, bandierina), bandierine e sasso dello storico,
  Jolly, coriandoli, immagini dei widget, icona (chiara, scura, colorata), prato vicino alla bandierina ritoccato.
**Developer** (`task/T-039-neat-2`): parte subito, senza aspettare D1, da progetto, dati, tappe, nome e genere, frasi e
primo avvio, con le immagini che ci sono già in `t037-animato/`; poi Home, Storico, Impostazioni, feste, widget.
**QA** (`qa/T-039`): dalle 2:30, giro completo sul Simulatore, compreso l'aggiornamento dalla 1.3 con dati veri.
**Traduttore:** fermo. Le altre nove lingue si fanno dopo l'approvazione dei testi italiani (D-005): nella build di prova
le frasi nuove possono restare in italiano ovunque.

## Orari
| Ora | Cosa |
|---|---|
| 2:30 | app intera percorribile, anche se non rifinita: **prima build** di sicurezza |
| 4:00 | codice chiuso, correzioni del collaudo dentro |
| 4:10 | build finale (la coda dei Mac di GitHub oggi era lunga) |
| 5:00 | su TestFlight, resoconto a William |

## Esito

### Developer, 22/12/2026
**Fatto.** App intera nello stile di Slo sul ramo `task/T-039-neat-2`: primo avvio (7 schermate) e percorso «già utente» (5, una volta),
Home come strada nelle tre luci, Storico, Impostazioni, feste, avvio, widget, icona, notifiche. Le schermate vecchie sono state
tolte dal codice. Grafica e file Rive del Designer: ultime consegne del 22/12 (primo avvio delle 22:56).

**Provato sul Simulatore (iOS 27)**
- Compilazione Debug e Release (Release senza firma), 164 test del nucleo, `registro.py`, `check_icon.py`, `cataloghi.py`.
- Aggiornamento dalla 1.3 vera (compilata dal punto di partenza del ramo) con dati salvati: obiettivo 8.000, inizio serie, storico
  obiettivi, passo, tema, orario e unità invariati; sei promemoria in attesa riscritti con le parole di Slo; percorso «già utente»
  fino alla Home.
- Primo avvio pulito al tocco, con i permessi di Salute e notifiche.
- Gesti: «Guarda avanti» e ritorno, trascinamento, tocco su Slo, giorni e periodi dello Storico, + e − tenuti premuti.
- Backup esportato, modificato e reimportato: l'obiettivo nuovo resta dopo il riavvio; nome e genere non sono nel file.
- iPhone SE, 18 Pro, 18 Pro Max; testo massimo su SE e 18 Pro; «Riduci movimento».
- Consumo sul Mac: Home ferma 4–5% di processore e 58 MB, in sottofondo 0%.

**Revisione indipendente** (sola lettura): 13 rilievi, nessuno di perdita dati nell'aggiornamento. Corretti 12: + e − che potevano continuare
da soli, Home che al risveglio mostrava i passi di ieri, obiettivo di iCloud sostituito dal suggerimento, notifiche vecchie ritirate
anche da widget e sottofondo prima di aprire l'app, ritorno dalla presentazione, avviso «senza dati» fuori luogo, giorno salvato dal
Jolly senza passi, Storico che si ridisegnava scorrendo, «Salta» troppo presto, festa di ieri, avvisi dopo «No, grazie», memoria
delle immagini (tetto alla cache; la decodifica resta sul thread principale). Non corretto: il vecchio catalogo delle battute è
ancora nel nucleo, non usato.

**Non provato:** iPhone vero e i 60 fps misurati; roast già in attesa sul telefono (nel Simulatore non ce n'erano); obiettivo
che torna da iCloud (corretto leggendo il codice); VoiceOver ascoltato (controllate solo le
etichette); firma e pacchetto Rive su GitHub.

**Scelte e cose da decidere**
1. Impostazioni › Tema: messa la frase del Designer scelta dal Director («Sistema: il cielo segue l'ora vera…»), da approvare da William.
2. Permesso di Salute: testo nuovo del Director in app e widget, solo in italiano; le altre lingue hanno ancora il vecchio.
3. Riga aggiunta da me: giorno salvato da un Jolly senza passi registrati, «{Giorno}: ci ha pensato un Jolly.»
4. `scripts/screenshots.sh` adattato alla 2.0 (otto schermate del primo avvio, ora fissa), non ancora eseguito; `font_asia.py` non serve più.

**Secondo giro (dopo la build di sicurezza da 5266703)**
- Mulino: le pale c'erano ma finivano fuori scena; ora girano al loro posto.
- Luce: una sola regola nel nucleo, con test (`SloLight.of`): «Sistema» segue l'ora e resta notte col telefono scuro.
- Senza risposta di Salute: Slo sveglia, targhette nascoste; se passi e serie erano noti restano, invece di tornare a zero.
- Primo avvio → Home: dissolvenza da strada a strada; tolta la striscia chiara sotto il prato nella schermata del nome.
- Jolly di notte nei colori di giorno, su targhette e feste.
- Cambio di giorno con l'app in memoria: provato nel Simulatore simulando i dati di ieri (`-stepteller.debugNextDay 1`), non a mezzanotte vera.
- Video in `/Volumes/SSD/Temp/NEAT/t039/app/`: `primo-avvio-gia-utente.mov` (l'apertura è rifatta: vedi terzo giro); screenshot `h-festa`, `h-nodati`, `h-usato`, `h-notte`.
- Difetto 1 del QA (fascia nella schermata del nome): la scena è opaca, quindi il prato sta davanti e non sotto; controllato nelle tre luci su iPhone 18 Pro e SE.
- Seconda revisione indipendente, sulle sole modifiche di questo giro: tre rilievi, corretti (serie ricontata su giorni vecchi se Salute tace, festa
  che poteva dire un giorno in meno, prato troppo alto su SE). 165 test. Da sapere: se si revoca il permesso di Salute il widget tiene l'ultima serie nota.

**Terzo giro: l'apertura** (tempi dal video, Release nel Simulatore, dal primo movimento dopo il tocco)

| | prima | dopo |
|---|---|---|
| qualcosa di disegnato | 1,84–1,98 s | 0,25–0,27 s |
| Home con la cartella | 3,06–3,25 s | 1,8–2,2 s (una volta su 18: 4,0 s, non ripetuto, causa non trovata) |

- Dove andava il tempo: circa 1,5 s prima della prima riga dell'app (carico del sistema; un'app vuota sullo stesso Mac fa lo stesso), 0,2 s per
  costruire la Home (0,04 le immagini), 0,25 s Rive, 0,05 s Salute, più 1,1 s di lettere.
- Schermata di lancio `App/Launch.storyboard` col mondo fermo, chiara e scura; la Home arriva intera con Slo ferma; Rive parte dopo il primo
  fotogramma e lo scambio non si vede. Lettere solo in «già utente». Finché non c'è un numero vero il posto di passi e serie resta vuoto.
- Provato: iPhone 18 Pro, SE, Pro Max; aggiornamento sopra la build precedente. Il Simulatore ricorda la vecchia immagine di lancio se il numero
  di build non cambia. La schermata di lancio segue il telefono, non il tema scelto nell'app: con telefono chiaro di sera o di notte si passa dal giorno.
- Revisione indipendente: sei rilievi, cinque corretti (saluto prima del numero, gesti durante il caricamento, esultanza sotto un Jolly, numero di
  ieri dopo mezzanotte, zero che rotola); resta uno scarto di circa 6 punti della strada sugli schermi larghi 375. 165 test.
- Video: `avvio-giorno.mov`, `avvio-notte.mov` in `/Volumes/SSD/Temp/NEAT/t039/app/`.

### Quarto giro: collaudo indipendente (23/12, ore 00:20–01:30)
Fatto da un subagente che non ha visto il codice, su d0696a0, solo sul simulatore NEAT-DEV-iPhone. Rapporto completo:
`comms/qa/T-039-collaudo-indipendente.md`. **Nessun difetto bloccante, 21 rilievi.**

**Corretti e rivisti a schermo:** 1 nome lungo con spazio in fondo · 2 schermata 4 e permesso: «passi, distanza e
allenamenti» · 3 senza dati: strada giusta · 4 «Fine» illeggibile di notte · 5 obiettivo sotto la tastiera · 8 Jolly usato
sempre «Ieri» (visti «Ieri» e «Domenica»; la forma con la data, da una settimana in su, solo nei test) · 9, 10, 11 testo
molto grande · 13 Storico a obiettivo raggiunto · 16 «No, grazie» di notte · 19 in parte: giorni della settimana per
intero, Slo fuori schermo non più leggibile · 20 in parte: stella del Jolly nello Storico di notte.

**Strada per il permesso (3).** Su iOS 27, nel simulatore, Salute → Condivisione → App dice «Nessuna», con il permesso
negato e anche dato. NEAT è in Impostazioni → Privacy e sicurezza → Salute → NEAT: provato fino in fondo, dato il permesso
NEAT riparte da sola. Quindi testo con quella strada e bottone «Apri Impostazioni», non «Apri Salute». Su iPhone vero
l'app Salute potrebbe elencare NEAT: da guardare.

**Non sono difetti:** 6 (opzione di prova) · 12 («3 Jolly» in Impostazioni sono quelli di partenza della serie).

**Lasciati, minori:** 7 la frase della tappa si ripete a ogni apertura · 14 l'etichetta dell'obiettivo copre le ultime
barre del grafico · 15 dissolvenza dell'apertura di notte · 17 nota del tema (attende William) · 18 «Una notifica sola», ma
si accendono anche gli avvisi di obiettivo e Jolly · 19 coda del fumetto senza nome, 7.000 letto come selezionato · 20 ordine
maschile/femminile diverso tra primo avvio e Impostazioni, riga in più nella carta del regalo, trattini che salgono di 5
punti · 21 un Backup senza tema lascia il tema di prima.

**Non provato:** serie portata dal Backup (nel simulatore c'è una copia iCloud locale più vecchia, che vince) · testi con
zero Jolly · scelta dell'ora nella 6 · due frasi della Home · collegamenti Privacy e Supporto · widget sulla schermata Home
e scuro · notifiche consegnate · VoiceOver ascoltato · schermi piccoli e iPhone vero per queste correzioni · «Salta» dopo
l'aggiornamento (del QA). Visto dopo il collaudo: festa del Jolly guadagnato.

**Da sapere.** iOS 27, dando il permesso, chiede se condividere tutti i dati o solo gli ultimi 30 giorni: con 30 giorni
Storico e serie potrebbero risultare più corti. Non provato.

Revisione indipendente del codice: due difetti lievi, corretti (scorrimento non annullato in Impostazioni; Slo di riserva
senza Rive), e il dubbio sulla fascia di cielo in cima col testo grande, vero e corretto. 166 test; Debug e Release per il
Simulatore; Release per iPhone senza firma.
