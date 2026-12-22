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

### Designer (22/12/2026)
**D1, D2 e D3 consegnate** sul ramo `design/T-039-neat-2`. Specifica: `docs/design/T-039-neat-2.md` (numeri di Slo e mondo al §13).
File pronti: `docs/design/T-039-neat-2/consegna/` (`slo.riv`, `slo/`, `mondo/`, `coriandoli/`, `icona/`, `tessere/`). Fermi: `/Volumes/SSD/Temp/NEAT/t039/fermi/`.
- **Provato** con il comando `rive`: 48 sequenze di comandi ravvicinati finiscono nello stato giusto, 52 scatti e nessuno perso; Slo non
  tocca mai i bordi della tavola. Icona provata con lo strumento di Icon Composer nelle sei versioni di iOS.
- **Non provato:** `slo.riv` e le strisce dentro l'app e su telefono; testo molto grande, movimento ridotto, VoiceOver, due tappe e feste
  su iPhone SE sono solo descritti.
- **Scelte mie, ribaltabili:** icona col volto di Slo su verde prato (sul rosso il guscio spariva, sulla crema spariva il volto); ingresso
  in più `corre` per i tratti lunghi; Slo dorme in piedi con le zeta; bandiera grande ferma, con la formula per farla ondeggiare. Le altre al §12 della specifica.
- **Ritocchi del Director fatti:** sole di giorno e di sera, sei nuvole a quote e velocità diverse; tolta la macchia a bordo netto nel
  prato; fontana, ponte e bandiera grande rifatti; colline dipinte anche in Storico e widget. Striscia intera: `sorgenti/striscia.py`.
