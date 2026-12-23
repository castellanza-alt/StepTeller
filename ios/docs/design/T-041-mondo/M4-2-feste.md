# T-041 M4 · Pezzo 2: la festa dell'obiettivo e le carte dei Jolly

**Per il Developer. Pronto da costruire dopo il pezzo 1.** Cambia `PartyView`, il grido nella Home e la vista del mondo. Nessuna immagine nuova.
Fermi in `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/`, 3 pixel per punto. Punti su 393 × 852, pannello attaccato al fondo e titolo alla zona sicura, come nella Home.

## 1. L'idea: la parola si legge una volta sola
Oggi Slo grida «BANDIERINA!», poi arriva una carta con scritto «Bandierina presa!», e lei esulta due volte.
Da ora è un gesto solo: **Slo salta fino all'asta gridando «BANDIERINA!», e quella stessa parola vola in alto e diventa il titolo.** Sotto le cade «PRESA!».
Il numero non si muove e non si ripete. Un'esultanza sola. Fermo: `2-passaggio.png`.

## 2. Dalla camminata alla festa
Secondi dall'arrivo della testina alla bandiera. Tutto parte da un solo orologio, non da attese in fila.

| Quando | Che cosa |
| --- | --- |
| 0,00 | Slo si ferma. Parte `esulta` (2,1 s, due salti). La bandiera comincia a sventolare |
| 0,10–0,35 | entra il grido, da 0,7 a 1, accanto alla testa di Slo e non più a sinistra. Vibrazione leggera |
| 0,25–0,72 | nel primo salto la app sposta Slo **avanti di 70**, da x 112 a 182: arriva all'asta (x 262) |
| 1,00–1,20 | spariscono strada piccola, titolo coi giorni, Jolly e tondi. Il pannello e il numero restano |
| 1,00–1,15 | la nuvola del grido svanisce, **la parola resta** |
| 1,00–1,40 | la parola vola al posto del titolo, cresce da 32 a 74, perde il «!» e da rossa diventa oro. Il mondo si avvicina: 1 → 1,18 attorno ai piedi di Slo |
| 1,00–1,30 | si aprono i raggi dietro Slo |
| 1,35–1,55 | «PRESA!» cade sotto, da 1,4 a 1. Vibrazione di successo. Partono 60 coriandoli |
| 1,60–1,80 | entra la targa coi giorni di fila, da sinistra, 30 punti |
| 1,55–1,90 | sale il pulsante dal fondo. Si può toccare da 1,90 |

Mentre dura il grido, titolo e riga rossa della Home **restano quelli di prima** («22 giorni», «Quasi finito») e il nastro «Obiettivo raggiunto!» non compare:
direbbero la stessa cosa in tre posti. Prendono i valori nuovi mentre sono nascosti.

**Senza camminata** (Slo era già alla bandiera, o prima c'era un Jolly): si parte da 1,00, senza grido. «BANDIERINA» cade come «PRESA!», 0,15 s prima;
`esulta` parte in quel momento e Slo avanza di 70 nel primo salto.

**Chiusura, «Evviva!»:** in 0,35 s raggi, scritte e pulsante svaniscono, il mondo torna a 1, Slo torna a x 112 camminando piano. Poi tornano strada e titolo coi giorni
nuovi, che fa un piccolo scatto (1 → 1,12 → 1). Solo allora il fumetto. Slo non esulta di nuovo.

**Se si esce durante il passaggio:** al ritorno la festa si vede già finita, senza ripetere il grido. La festa si segna come vista solo quando compare il pulsante.
Prima di mostrarla si ricontrollano giorno e obiettivo (sospetto 2 del QA).

## 3. La festa, a riposo
Fermi: `2-festa-giorno`, `-sera`, `-notte`, `-SE`, `-ProMax`, `-tedesco`.

| Pezzo | Dove e come |
| --- | --- |
| Mondo, Slo, bandiera | ingranditi insieme 1,18 attorno ai piedi (y 631). Slo a x 150, asta a x 244 |
| Raggi | 22 spicchi bianchi dal centro di Slo (165 sopra i piedi; nei Jolly 48 più a destra), larghi 4–9°; trasparenti fino a 86 dal centro, 30% da 215 in poi. Fermi |
| Ombra dietro l'ora | quella della Home, **sopra** i raggi: l'ora resta leggibile |
| Titolo | due righe Anton 74, basi a y 166 e 244, centrate, la seconda 10 più a destra; ruotate −4°, inclinate −5° |
| Riga 1 | oro da `#FFDB57` a `#FFB01F`, puntini `#F08A12`; bordo 13; ombra nera a (3, 6) con bordo 15 |
| Riga 2 | bianca coi puntini del numero (`#A9ACB8`), stesso bordo e ombra |
| Targa dei giorni | 21 sotto la base della riga 2; Anton 21, bianco su `#C81B14`; (0, 2) (w, 0) (w−6, 35) (−5, 37), `w` = scritta + 34. Con la serie a 0 non c'è |
| Numero e nastro | identici alla Home, stesso posto |
| Pulsante | pezzo 1, in alto a y 756 |
| Luna | non si disegna: finirebbe dietro il titolo |

Dopo `esulta` Slo torna in piedi e sorride; il gesto si ripete ogni 5 s, al massimo tre volte. Nei fermi ha le braccia alzate, cioè il momento del gesto.
Per tenerle alzate servirebbe uno stato nuovo in `slo.riv`: non è necessario.

## 4. Le tre carte dei Jolly
Stesso disegno: la carta al posto della bandiera, una didascalia al posto del numero. Fermi: `3-guadagnato`, `3-usato`, `3-regalo`, più SE, Pro Max e testo grande.

| Pezzo | Dove e come |
| --- | --- |
| Pannello | sale di 65: bordo da y 604 a 576. Piedi di Slo a y 566, x 128 |
| Titolo | basi a y 150 e 228, corpo 74; «Ci ha pensato / un Jolly.» corpo 58, basi 150 e 211 |
| Carta | 96 × 136, angolo 13, rosso del pulsante, bordo 5, ombra (4, 6); cornice bianca 75% a 9 dal bordo; stella gialla 34. Scala 1,14, ruotata 9°, angolo alto a (224, 318) |
| Fiocco (regalo) | nastro bianco 12 col bordo 3, due anse e un nodo, sopra la carta |
| Didascalia | (24, 630), larga 345, carta della Home, angolo 4, ruotata −1°. Prima riga SF Rounded 18 `heavy`, le altre 16,5 `semibold`. Cresce verso il basso, mai sotto 12 dal pulsante |
| Bandiera grande del mondo | non si disegna: starebbe dietro la carta |

| | Come arriva | Slo | Raggi e coriandoli |
| --- | --- | --- | --- |
| **Guadagnato** | cade dall'alto con un giro su sé stessa, 0,55 s, e si ferma con un colpetto (1,08 → 1) | `esulta` | sì, 34 |
| **Usato** | sale piano da dietro Slo, 0,5 s | `saluta` | **no**: è una rassicurazione, non una vittoria |
| **Regalo** | cade dritta dondolando di 8°, il fiocco rimbalza | `esulta` | sì, 34 |

Tempi: pannello e mondo 0–0,45 s · titolo 0,30 e 0,45 · carta 0,45–1,00, vibrazione quando si ferma · didascalia 0,80 · pulsante 1,00–1,35.

**Chiusura, «Grazie, Slo!»:** guadagnato e regalo volano nel biglietto «JOLLY» in alto a sinistra, 0,4 s; lì il numero cambia e il biglietto fa uno scatto.
Usato svanisce, col numero già sceso.

**Più feste insieme.** Fra una e l'altra non si torna alla Home: cambiano titolo, carta e didascalia in 0,3 s.
Ordine consigliato: **usato, regalo, camminata, bandierina, guadagnato.** Oggi il Jolly guadagnato arriva prima della bandierina che l'ha fatto vincere.
Vale solo se il Jolly è di oggi; se è di ieri resta prima. **Lo decide il Director.**

## 5. Telefoni, lingue, accessibilità
| | 393 e gli altri alti | Pro Max | SE |
| --- | --- | --- | --- |
| Festa: ingrandimento, Slo x | 1,18 · 150 | uguale, per `u` | 1,08 · 166 |
| Jolly: ingrandimento, Slo x | 1,18 · 128 | uguale, per `u` | 1 · 112 |
| Titolo | come sopra | uguale, per `u` | 12 più in basso della regola; nei Jolly è all'84% |

- **Righe del titolo:** ognuna si stringe per stare in 350. La divisione in due righe è nel testo, la sceglie chi traduce. Una parola sola: riga unica, base a y 205.
- **Da AX1** (fermi `-testo-grande`): via titolo storto, raggi sul testo, numero e coriandoli. Tutto in una scheda dritta 8 sotto la zona sicura, larga 361: titolo SF
  Rounded 36 (SE 31), righe 24 (SE 21). Pannello dritto, pulsante grande, mondo a 1. Se la scheda supera la testa di Slo, scorre lei; il pulsante resta fermo. Limite AX1, come oggi.
- **Riduci movimento:** niente grido, volo, salto, avvicinamento o giro della carta. Dalla Home alla festa finita con una dissolvenza di 0,3 s. Dodici coriandoli fermi. Le vibrazioni restano.
- **Aumenta contrasto:** via retini e raggi.
- **VoiceOver:** il grido non si legge. A festa ferma il fuoco va sul titolo, letto intero: «Bandierina presa!», poi «10.240 passi su 10.000», «23 giorni di fila», pulsante.
  Disegni, raggi e coriandoli nascosti. Gesto di uscita: chiude, come oggi.
- **Contrasti:** oro sul bordo nero 10,1, sui puntini 7,3; bianco sulla targa 5,8; nero sulla didascalia 18,2, di notte 11,8; rosso di notte `#A8120C` 4,9. Il titolo regge
  su ogni cielo perché ha il bordo suo: **mai toglierlo**.

## 6. Testi
Tutti già scritti in `T-039-testi.md` e nel codice. **Nessun testo nuovo.** Il titolo si divide in due righe, le parole non cambiano. Il tedesco del fermo è mio, solo per misurare.

## 7. Non provato
Niente nell'app: tempi, vibrazioni e volo della parola vanno giudicati lì. Ingrandito 1,18, il paesaggio su Pro Max è un po' oltre la sua misura: controllare che non
sembri morbido. Sorgenti: `m4.py` (forme), `m4_feste.py` (telefoni e passaggio).
