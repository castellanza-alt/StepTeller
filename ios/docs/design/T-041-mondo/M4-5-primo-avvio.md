# T-041 M4 · Pezzo 5: il primo avvio

**Per il Developer. Pronto da costruire dopo i pezzi 1 e 4.** Cambiano `IntroView` e `IntroScene`. Percorsi, testi, permessi e valori salvati restano quelli.
Fermi `6-entrata-*` e `6-avvio-*` in `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/`. Nessuna immagine nuova.

## 1. L'idea: è già la Home
Il primo avvio non ha più un mondo suo. Usa **la strada della Home** (`RoadWorld`) e **la Slo della Home** (`SloFigure`), così alla fine si è già a casa.
- **Escono dall'app:** `primo-avvio.riv`, `FaceTrack`, `IntroWorldDay` e `IntroWorldNight`.
- **Resta** `slo-entrata.riv`, il primo piano di D-061, sopra al mondo nuovo.
- **Niente camminate fra una schermata e l'altra: si cambia vignetta** (§4). Un quarto di strada a piedi durerebbe cinque secondi.

## 2. Le schermate
Installa: 1 → 7. Aggiorna: 0, 1, 2, 3, 7. Rivedi: 1, 2, 3, 7. Un trattino per schermata.

| | Fermo | Dove siamo | Slo | Comandi sul prato |
| --- | --- | --- | --- | --- |
| 0 | `0-annuncio`, `0-chi-aggiorna` | casa | `saluta` alla terza frase | nessuno. Le due frasi di annuncio stanno nel fumetto, da sole; il pulsante arriva con la terza frase |
| 1 | `1-nome`, `1-nome-tastiera` | casa | parla | campo del nome; freccia rossa 42 solo quando c'è un nome |
| 2 | `2-come-ti-parlo` | casa | `annuisce` a ogni scelta | tre scelte con l'esempio; «Avanti» spento finché non si sceglie |
| 3 | `3-tu-cammini` | ferrovia, 25% | cammina 1,5 s, poi si ferma | **la stradina vera della Home**, ferma a un quarto, con due nastri: «una tappa a 2.500 passi» e «la bandierina: il tuo obiettivo» |
| 4 | `4-salute` | ferrovia | parla | scheda di Salute |
| 5 | `5-obiettivo`, `5-obiettivo-media` | ferrovia | `annuisce` a ogni cambio | − numero + e tre scelte; con la media, la riga della media |
| 6 | `6-sera`, `6-notte` | ponte, 50%, **scende la sera** | parla | ora, anteprima della notifica, «Sì, avvisami» e sotto «No, grazie» |
| 7 | `7-pronta` | casa | `saluta` | nessuno |

- **3:** i nastri sostituiscono le scritte a mano e le frecce; le parole sono le stesse. La testina corre da casa alla prima tappa in 1,5 s mentre Slo cammina, poi i nastri entrano uno dopo l'altro.
  Il numero è un quarto dell'obiettivo in uso: a questo punto non è ancora stato scelto, quindi 2.500.
- **4:** via la nota a mano «poi te lo chiede l'iPhone», che non ha più posto. Se va tenuta, è la terza riga del fumetto: **lo decide il Director.**
- **6, l'icona:** quella nuova di D-066, 38 × 38, angolo 9. Nel codice è già `icona.webp`: niente da fare.
- **6, «No, grazie»:** la targa di carta del pezzo 1, alta 42, Anton 19. Ha lo stesso peso di lettura del rosso, non è nascosta.
- **7, «Andiamo!»:** fumetto, trattini e pulsante svaniscono in 0,2 s; Slo corre fuori a destra in 1,1 s; cambio di vignetta e si è nella Home.
- **Luci:** giorno o notte, come oggi; di sera si usa il giorno, perché `slo-entrata.riv` non ha la sera. Nella 6, di giorno, scende la sera; di notte resta notte.

## 3. Le misure: dal basso in su
Una regola sola per tutti i telefoni. `u` = larghezza / 393; `base` = altezza − 852·u + scarto del pannello della Home (−6·u, SE +5·u).

| | 393 e Pro Max | SE |
| --- | --- | --- |
| Pulsante, cima | base + 762·u; nella 6 base + 700·u e «No, grazie» 72·u più giù | uguale |
| Comandi: finiscono | 14 sopra il pulsante | 8 |
| Prato, bordo a sinistra (a destra è 28 più su) | 18 sopra i comandi; senza comandi base + 694·u | 16 |
| **Piedi di Slo** | 44·u sopra il bordo del prato, x 158·u | uguale |
| Testa | 187·u·k sopra i piedi | uguale |
| **Fumetto, fondo** | 20 sopra la testa; cresce verso l'alto, largo L − 32; coda sulla bocca, x (158 + 27·k)·u | 14 |
| Trattini | y 72, 20 larghi, ogni 25, a quattro angoli storti | y 38 |

- Altezze dei comandi: nome 60 · scelte 176 (SE 172) · stradina 136 (124) · Salute 72 · obiettivo 140 · obiettivo con la media 112 · ora e notifica 138 (136).
- Nella 1 il campo sta 18 sotto il bordo del prato. **Con la tastiera** tutto sale insieme, col campo 12 sopra la tastiera, nello stesso tempo della tastiera. Trattini e «Salta» svaniscono: il fumetto prende il loro posto.
- `k` è la grandezza di Slo: 1, e **si riduce solo se il fumetto toccherebbe i trattini**, fino a 0,62. Si calcola una volta per schermata. Nei fermi SE: 0,8 nella 6 e con la tastiera, 0,9 nella 2, 0,95 nella 5.
- Il mondo non si ingrandisce mai: sale e scende coi piedi di Slo.
- Fumetto: titolo SF Rounded 24 `black` (SE 22), testo 16 `semibold` (14).

## 4. Il cambio di vignetta (`cambio-vignetta`)
Il bordo bianco e nero della Home, in piedi e inclinato di 10°, attraversa lo schermo da destra a sinistra in **0,45 s** (parte svelto, frena). Dietro di lui c'è già la schermata nuova, intera, con Slo al suo posto.
Si usa per 2→3, 5→6, 6→7, 3→7 (chi aggiorna o rivede) e all'ingresso nella Home. Fra due schermate nello stesso posto (0→1→2, 3→4→5) il mondo scivola alla quota nuova in 0,4 s e cambiano solo fumetto e comandi.
La schermata nuova si prepara prima: se non è disegnata, il taglio aspetta. Mai un taglio che scopre il vuoto. Durante il passaggio i tocchi non contano.

## 5. L'entrata in primo piano
Tempi di oggi (T-040 §4): 0–0,40 mondo vuoto e «Salta» · 0,40 spunta · 1,08 primo piano · 1,52 ride · 2,14 indietreggia · 3,75 ferma · 3,87 scambio · 4,00 trattini e fumetto.

- **Combaciare.** `slo-entrata.riv` finisce coi piedi a (158, 626) e la testa 175 più su. La Slo della Home è alta 187 e qui ha i piedi a y 650. Quindi la vista di sopra si ingrandisce di **1,069 attorno a (158, 626) e scende di 24**, tutto per `u`.
  Il volto resta intero: i bordi passano da 22 e 358 a circa 13 e 372 su 393. Si allinea ai piedi, non al centro dello schermo: su SE il primo piano è più in alto, giusto così.
- **Lo scambio.** A 3,87 sotto c'è già `SloFigure`, ferma, **disegnata da almeno due fotogrammi**; solo allora la vista di sopra sfuma in 0,12 s. Se sotto non è pronta, resta l'altra. È ciò che toglie anche il buco di 0,25 s visto una volta su 31 dal QA.
- L'immagine fissa di `SloFigure` c'è subito, prima del motore: usarla come garanzia, così Slo non manca mai.
- `slo-entrata.riv` parte solo quando il mondo è sullo schermo. Finita l'entrata si libera (40 MB).
- Una volta sola; mai in «Rivedi». «Salta», un tocco o VoiceOver: Slo è al suo posto in 0,15 s e parla, stessa schermata.

## 6. Se si esce durante l'entrata: che cosa si vede al ritorno
**Regola: il primo piano è visto solo se è arrivato in fondo, o se l'ha saltato chi legge. E il fumetto non c'è mai senza Slo.**

| Quando si esce | Al ritorno |
| --- | --- |
| Lo schermo è solo coperto (Centro di Controllo, una chiamata in alto), in qualunque momento | tutto si ferma, e **riprende dallo stesso punto** |
| L'app va dietro **prima di 4,00 s**, anche con la testa già in vista | **l'entrata riparte da capo:** mondo vuoto, 0,4 s, poi la testa spunta. Niente fumetto, trattini o campo del nome prima della fine |
| L'app va dietro dopo i 4,00 s, o dopo un salto | Slo **già al suo posto** dal primo fotogramma, col fumetto e la schermata di prima. Niente entrata, niente animazione di arrivo |
| L'app viene chiusa del tutto | come sopra, secondo quanto si era visto |

- L'istantanea che iOS mostra riaprendo può avere la testa a metà: appena l'app torna si copre col mondo vuoto e si riparte. Nessuna dissolvenza dal vecchio fermo.
- Nel codice: `enteredKey` si scrive **solo** alla fine o al salto, non in `left()`. `left()` non chiama più `endEntrance()`: segna `away`, e `back()` riapre. `covered()` ferma tutte e due le viste anche dopo 0,5 s.
- **Ordine fisso in ogni schermata e a ogni ritorno:** mondo, Slo, poi fumetto e comandi. Fumetto e comandi aspettano che Slo sia disegnata; dopo 1 s compaiono comunque, con la sua immagine fissa.

## 7. Testo grande, accessibilità
- Limiti di oggi: AX1, nelle schermate 2 e 6 xxxLarge (SE xLarge). Slo scende fino a 0,62 (`4-testo-grande`); se non basta, scorre il fumetto, mai il pulsante. Da AX1 pulsante grande del pezzo 1.
- La stradina della 3 non cresce: VoiceOver legge i due nastri come una frase sola.
- **Riduci movimento:** niente entrata; Slo appare in 0,3 s. Vignette, salite e camminate diventano dissolvenze di 0,3 s.
- **VoiceOver:** fuoco sul fumetto a ogni schermata; titolo letto come intestazione. Mondo, Slo e stradina nascosti.
- **Contrasti:** testo del fumetto 10,6, di notte 7,6; riga piccola della 0 di notte 5,0; esempi della 2 7,0, **di notte 4,5 (al limite)**; segnaposto del nome 5,1; pulsante spento 3,3, voluto.

## 8. Non provato
Niente nell'app. Il primo piano dei fermi `6-entrata-*` è ricostruito con la Slo della Home: tempi e gesti veri sono in `slo-entrata.riv`. **Da guardare per primo:** lo scambio a 3,87 s, di giorno e di notte (le due Slo potrebbero avere
un tono di notte un po' diverso; se si nota, serve un ritocco al file, ditemelo). **Nessun testo nuovo.** Sorgente: `m4_avvio.py`.
