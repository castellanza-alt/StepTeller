# T-070 · Primo avvio: una schermata che spiega serie e Jolly

Director, 27/12/2026. **Developer.** Ramo `task/T-070-serie-jolly`, dalla punta di `task/T-068-capsule` (non da `main`). PR in bozza verso `task/T-068-capsule`. Decisione D-084.

**Che cosa ha scelto William:** `docs/design/T-070/approvata-A.jpg`, la A «due righe». Misure e colori in `docs/design/T-070/bozza.py`, funzioni `bubble`, `card` e `A`, in punti dello schermo 393 × 852. È un disegno sopra uno scatto vecchio: dove il
primo avvio di oggi ha già una regola (margini, caratteri, ombre, altezza del bottone) vale quella dell'app.

## 1. Dove e per chi
- **Una schermata nuova dopo l'obiettivo (5) e prima dell'avviso della sera (6)**, per chi installa: i trattini diventano otto, sette dove la domanda sul genere non c'è (D-074).
- **Anche in «Rivedi la presentazione di Slo»**, dopo la strada (3).
- **Non per chi aggiorna** (`existing`): serie e Jolly li conosce già.
- Stesso posto sulla strada e stessa luce della 5: Slo non cammina per arrivarci. Niente «Salta», come le altre dopo la 2.

## 2. I testi
| Dove | Testo |
|---|---|
| Fumetto, titolo | Ci vediamo anche domani? |
| Fumetto, sotto | Ogni volta che arrivi all'obiettivo, la **serie** si allunga di un giorno. E se un giorno salta, ci pensa un **Jolly**. |
| Riga 1, fiamma | **Serie** / I giorni di fila in cui arrivi all'obiettivo. |
| Riga 2, carta | **Jolly** / Ne guadagni uno ogni 15 giorni di fila. Salva la serie da solo. |
| Bottone | Ho capito (`first.understood`, c'è già) |

- «serie» e «Jolly» in rosso nel fumetto, come i nomi negli altri titoli.
- Il **15** viene dal modello (`StreakEngine`), non scritto nel testo.
- Per ora solo in italiano: chiavi nuove in `localizzazione/in_attesa.txt`. Le nove traduzioni le faccio fare dopo la tua consegna: lascia spazio, tedesco e francese sono più lunghi di circa un terzo.

## 3. Il disegno
- **Gli stessi segni della Home**, non copie: fiamma e carta di `ComicPieces.swift` (`daysSign`, `jollySign`), qui senza numero. Se serve, separa il segno dal numero senza cambiare la Home.
- Un cartoncino solo, due righe divise dal tratteggio, come nella schermata 2.

## 4. Il movimento
Regola di William per tutto il primo avvio: animato, fluidissimo, 60 fps. Il fumetto come nelle altre; poi entra la riga della fiamma, che si accende con un piccolo rimbalzo; poi la riga del Jolly, con la carta che si gira e mostra la stella. Meno di un secondo in tutto, poi il
bottone. Con «Riduci movimento» una dissolvenza. Slo fa uno dei gesti che ha già.

## 5. Che cosa non cambia
Le altre schermate. **La 3 tiene la strada di oggi:** se cambiarla lo decide William. Regole di serie e Jolly, Home, Impostazioni.

## Da guardare
Giorno e notte; iPhone 17, SE, Pro Max; testo molto grande (il fumetto si legge tutto, il bottone resta raggiungibile); VoiceOver: ordine e etichette; percorso di chi installa, di chi rivede e di chi aggiorna; uscire a metà e rientrare. `debugOnboarding` e `scripts/screenshots.sh` con la
schermata nuova.

Regole di sempre: test, Debug e Release, revisione indipendente del diff, riga nel CHANGELOG nella sezione 2.1, che nel tuo ramo deve essere «in lavorazione». La CI compila con Xcode 26.3: espressioni corte e tipi scritti (vedi T-068). Niente unito, nessuna build. **Mandami appena puoi uno
scatto e un video della schermata che entra**, in `/Volumes/SSD/Temp/NEAT/t070/`. Alla fine simulatori spenti e file pesanti cancellati, tranne questi.

## Esito
