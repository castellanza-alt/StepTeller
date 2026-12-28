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
Developer, 27/12/2026. Ramo `task/T-070-serie-jolly`, PR in bozza verso `task/T-068-capsule`.

**Fatto.** La schermata è la numero 8 (`IntroView`, `Onboarding.Path`): chi installa la vede fra la 5 e la 6 (otto trattini, sette senza la domanda sul genere), chi rivede dopo la 3 (quarta di cinque), chi aggiorna no. Fiamma e carta sono quelle della Home:
`flameSign` e `cardSign`, separati dal numero. Il 15 viene da `StreakEngine.jollyEvery`. Sei chiavi nuove `first.streak…`, in fondo al foglio della 2.0; le nove traduzioni sono di T-071.

**Movimento.** Fumetto; riga della fiamma, grigia e poi accesa con un rimbalzo; riga del Jolly, con la carta che si gira; il bottone comincia a comparire a 0,95 secondi. Slo annuisce quando arriva il Jolly. Con «Riduci movimento» solo dissolvenza.

**Diverso dalla bozza.** Titoli delle righe a 17 punti (18,5 nella bozza) e angoli del cartoncino come nelle altre schermate; gli a capo del fumetto li decide il telefono. Il testo del Jolly ha un a capo fra le due frasi.

**Corretto lungo la strada.**
- Le altezze stimate non valgono sul SE e col testo grande: il prato scattava di 20 punti in un fotogramma. In questa schermata la correzione è animata. Nelle altre è come prima.
- `RoadWorld.show`: quando Slo cambia grandezza (solo nel primo avvio, col testo grande) i piedi scendevano per un attimo sotto la strada. Difetto di prima; vale per tutte le schermate del primo avvio, la Home non è toccata.

**Provato, simulatore.** iPhone 18 Pro (402 punti, come il 17), SE e Pro Max; giorno e notte; quattro grandezze di testo; testi finti lunghi come il tedesco su iPhone e SE; i tre percorsi; uscita nella Home del telefono e rientro; «Riduci movimento»; ordine ed etichette letti dall'albero di accessibilità.
Con i caratteri più grandi e testi lunghi il fumetto scorre, con la freccia, come nelle altre schermate; in italiano sta tutto intero sui tre telefoni. 230 test, Debug e Release. Revisione indipendente in due passate.

**Non provato.** VoiceOver acceso; un iPhone vero; Xcode 26.3 (lo dice la CI); `scripts/screenshots.sh` intero; lo schermo da 320 punti (SE con zoom), dove i trattini sono più stretti per lasciare posto a «Salta».

Video e scatti: `/Volumes/SSD/Temp/NEAT/t070/` (`T-070-entra.mp4`, `T-070-giorno.jpg`, `T-070-notte.jpg`).

**Dieci lingue (T-071), 27/12/2026.** Testi del ramo `lang/T-071-testi` (5ed039c) portati qui. Viste tutte su iPhone 17 e SE, di giorno: nessun testo tagliato, nessun segno mancante, le due parole in rosso al loro posto.
- **Francese cambiato:** sul SE la prima riga del Jolly andava a capo, ora è «Un tous les 15 jours d’affilée.», come proposto dal Traduttore, e sta su una riga.
- **Tedesco:** su iPhone il titolo va su due righe, sul SE su una.
- **Righe della serie:** due in tedesco, francese, spagnolo e portoghese, come previsto. In portoghese e francese la seconda è corta («à meta.», «l’objectif.»).
- **Cinese:** sul SE, nel fumetto, l'a capo cade dentro «一天». È la regola del telefono, non è un errore.
- **Testo molto grande, tedesco e francese:** cartoncino e bottone interi. In tedesco, alla grandezza massima, l'ultima riga del fumetto si legge scorrendo, con la freccia.

Foglio: `/Volumes/SSD/Temp/NEAT/t070/T-070-lingue.jpg`.
