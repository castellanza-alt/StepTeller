# T-046 · La strada in città, con la neve e la sciarpa

**Stato:** prima consegna approvata da William (24/12/2026). Seconda consegna: **pezzo A pronto per il Developer**; pezzo B in lavorazione.

# Seconda consegna · A: strada intera, sciarpa, specifica

## Per il Developer: che cosa sostituisce che cosa
Tutto in `/Volumes/SSD/Temp/NEAT/t046/consegna/`. Nomi, misure e formato sono quelli di oggi: **si copia sopra, il codice non cambia.**

| Da `consegna/` | Va in | Note |
|---|---|---|
| `Strada/` (141 file, con `mondo.json`) | `App/Strada/` | stessi 141 nomi: nessuno in più, nessuno da togliere |
| `Slo/slo.riv` | `App/Slo/slo.riv` | stessa tavola, macchina, modello e ingressi |
| `Intro/slo-entrata.riv` | `App/Intro/slo-entrata.riv` | idem; `volto.json` resta quello di oggi |
| `Mondo/slo/` (18 pose) | `Shared/Mondo/slo/` | servono già ora: sono l'immagine che si vede prima che Slo si animi. Senza, la sciarpa comparirebbe di colpo |

**`scripts/strada.py`: quattro valori da cambiare**, altrimenti alla prossima volta riscrive un `mondo.json` sbagliato (quello consegnato è già giusto).
I piani interi da cui ripartire sono in `consegna/piani/`.

| Valore | Oggi | Nuovo | Perché |
|---|---|---|---|
| `train` | `from 250, to 688` | `from 150, to 700` | esce da dietro la casa gialla, sparisce dietro il palazzo color cotto |
| `water` | `q(925, 505, 290, 77)` | `q(1058, 505, 290, 77)` | il torrente ora passa sotto il ponte |
| `lamps` | `[1292, 508], [1717, 492]` | `[1582.7, 535.3]` | trema solo la lanterna sotto l'arco dell'orologio; i lampioni hanno la luce ferma, già dipinta |

**Corretto il 24/12 dopo la consegna:** i 18 pezzi di `citta` erano alti un pixel più del dichiarato, perché l'ultima riga del piano (1810) non è multiplo di 3. In `PIANI` il quarto valore da
cambiare è `("citta", .45, 1810)` → `("citta", .45, 1809)`. Rifatti solo quei 18; `mondo.json` è rimasto uguale. Ora tutti i 99 pezzi misurano `h × 3`: chi ha copiato la cartella prima li ricopi.

**Da cancellare per il pezzo A: niente.** L'elenco dei file giapponesi da togliere arriva col pezzo B; della strada non ne resta nessuno, sono tutti sovrascritti.
Fino al pezzo B restano col paesaggio vecchio: Storico, Impostazioni, widget.

**Da provare nell'app:** il treno (il suo viaggio è più lungo di 112 punti nello stesso tempo), l'acqua sotto il ponte senza riquadro visibile, il passaggio
dall'immagine ferma a Slo animata (sciarpa nella stessa posa), il passaggio dal primo piano dell'avvio a Slo piccola.

## Peso
| | Oggi | Nuovo |
|---|---|---|
| Strada | 5.956.393 | 5.169.257 |
| `slo.riv` | 262.878 | 319.508 |
| `slo-entrata.riv` | 544.583 | 594.596 |
| Pose (18) | 351.540 | 373.882 |
| **In tutto** | **7.115.394** | **6.457.243 byte: 658 KB in meno** |

## La strada, dalla casa al traguardo
Il tratto del video approvato è rimasto com'era. Dopo i palazzi: palazzo rosa con la libreria → **ponte di pietra** sul torrente → **piazzetta con l'orologio**
(portici, torre, caffè, fontana) → **parco** (albero grande, ringhiera, panchine) → palazzo crema. Le tappe cadono così: metà al ponte, tre quarti alla piazza, arrivo
al parco. Le lancette sono dipinte: segnano sempre le dieci e dieci.

La sera e la notte sono state guardate su tutta la strada. Corrette le finestre della sera (tendevano al verde oliva) e il muro sotto l'arco di notte (era spento).

## La sciarpa nei file Rive
- **Gruppo suo, due posti:** `sciarpa_capo` fra corpo e braccio davanti, `sciarpa_fascia` fra braccio e testa. Stanno col busto.
- **Il capo si muove in tutti gli stati**, non solo in quelli del video: fermo, passo, corsa, festa, sonno, saluto, tocco e primo piano dell'avvio. È un'immagine dritta
  legata a sei ossa; gli angoli sono canali dello stato, quindi si mescolano con le dissolvenze che ci sono già.
- **Sonno:** pende più dritto e segue il respiro. **Saluto e tocco:** Slo si inclina, il capo resta a piombo e arriva in ritardo. **Primo piano:** oscilla a ogni passo
  all'indietro e finisce nella posa ferma.
- **Mento:** oggi il contorno della testa in basso manca, perché continua nel collo; con la sciarpa si vedeva, e in primo piano restavano due punte. Ora è una curva sola.
- **Sostituibile:** `python slo_rive.py slo <cartella> senza` rifà `slo.riv` di oggi **identico al byte**. `slo-entrata.riv` esce uguale di contenuto e di peso (cambia solo
  l'ordine di alcune righe). A fine stagione si rifanno così, senza toccare i pezzi di Slo.

## Da guardare
In `/Volumes/SSD/Temp/NEAT/t046/`:

| File | Che cos'è |
|---|---|
| `T-046-A-strada-giorno.mp4` | tutta la strada di corsa, 24 s, 60 fps, montata dai file consegnati |
| `T-046-A-slo.mp4` | Slo in tutti gli stati e nelle tre luci, 19 s, dal vero `slo.riv` |
| `T-046-A-tre-luci.jpg` | ponte, piazza e parco di giorno, sera e notte in un foglio |
| `T-046-A-{ponte,piazza,parco}-{giorno,sera,notte}.jpg` | gli stessi nove fermi, grandi |

## Canva
Conto finale: **2 immagini generate su 10** (monti e piazza) e **1 ingrandimento su 8** (monti). L'ingrandimento della piazza è stato rifiutato per crediti finiti: la
piazza è usata alla sua grandezza, che basta. Ponte e parco sono disegnati da `ponte.py` e `parco.py`. Nessun acquisto né prova gratuita.

## Sorgenti nuovi (`T-046-citta/`)
`piazza.py`, `ponte.py`, `parco.py` i pezzi · `citta.py` i piani · `consegna_citta.py` i file per l'app · `intera.py` rimonta lo schermo da quei file ·
`slo_rive.py` i due file Rive · `prova_rive.py` prove, pose e video di Slo.

## Esito di A
Controllato, sui file consegnati e non sulle prove:
- **strada:** guardata tutta, nelle tre luci, rimontata dai pezzi per l'app; fotogrammi del video ingranditi su ponte, piazza e parco: nessun pezzo tagliato, nessuna giunta;
- **fumetto, numero, riga rossa, minuti:** si leggono su ponte e piazza di giorno, sera e notte, con l'interfaccia del video approvato;
- **piedi:** passo, corsa e velocità della strada sono quelli di oggi, non toccati;
- **file Rive:** `--verify` e `--once` senza errori né avvisi; guardati fermo, passo, corsa, sonno, saluto, festa, tocco e cenno nelle tre luci, il primo piano di giorno e di
  notte, e i passaggi da uno stato all'altro fotogramma per fotogramma.

**Non controllato:** niente è stato provato nell'app né sul simulatore. Il video della strada è senza interfaccia. La sera nel primo piano dell'avvio non esiste, come oggi.

---

# Prima consegna

## Che cosa c'è
In `/Volumes/SSD/Temp/NEAT/t046/`:

| File | Che cos'è |
|---|---|
| `T-046-home-giorno.mp4` | la Home di giorno, 10 s, 60 fps, 1178 × 2556 |
| `T-046-home-notte.png` | lo stesso punto della strada, di notte, 1178 × 2556 |

Nel video: parte da 60 passi davanti a casa, cammina, arrivano altri passi e corre, passa il primo quarto (2.512 passi), esulta, parla.

## Che cosa cambia rispetto a oggi
| Oggi | Città |
|---|---|
| monte a cono | catena di montagne innevate, due gruppi di cime irregolari |
| casa di legno e ciliegio | casa gialla a due piani, persiane, balcone, tegole; albero comune e lampione |
| casetta e pali sotto il viadotto | due botteghe basse (frutta, fiori); nessun palo |
| case bianche e nere sul torrente | palazzi con negozi al piano terra e tende a righe: cotto e salvia nel video, rosa subito dopo |
| lanterne | lampioni, accesi di sera e di notte |

Restano quelli di oggi: cielo, colline, città bianca con la torre, viadotto, treno, strada, muro con l'edera, siepi, Slo, interfaccia.
Nessuna scritta sulle insegne, nessuna persona, nessun simbolo, nessun monumento.

## Stagione
L'aspetto è **invernale e vale per tutta questa versione**: niente interruttore, niente data di fine (William, riferito dal Director).
Deve stare bene anche a febbraio: aria natalizia sì, simboli di Natale no. Le stagioni dopo arrivano con gli aggiornamenti, decise volta
per volta: per questo la città senza neve e Slo senza sciarpa restano intere nei sorgenti. Fuori stagione adesso non si prepara niente.

## Neve
- Nei sorgenti la neve posata è **fuori dai pezzi**: tre strati trasparenti (`citta`, `case`, `strada`), con le stesse misure e velocità
  dei piani che coprono. Senza quei tre strati la città resta intera: servirà per la primavera.
- All'app si consegnano **immagini uniche, con la neve già dentro** (si stende sul suo piano al momento di salvare; lo script di consegna si scrive dopo il sì).
- Sta su tetti, tende, davanzali, ringhiere, viadotto, lampioni, chiome, siepi, ciglio. Il selciato resta libero, così i piedi si leggono.
- Fiocchi: 46 su tutto lo schermo, lenti, **dietro a Slo** (sul viso sembravano macchie) e sotto l'interfaccia. Nel video sono una
  prova: quelli veri li fa T-047.

## Sciarpa
- Rossa a righe bianche, contorno nero: sul guscio rosso si legge per le righe e per il contorno.
- Due pezzi: la fascia segue il busto, fra le spalle e la testa; il capo sta fra il corpo e il braccio vicino.
- Il capo è a quattro tratti; gli angoli sono canali per stato (`sciarpa.py`, `capo`): fermo pende, al passo oscilla una volta per
  appoggio, in corsa vola dietro, nella festa segue il salto. Fra uno stato e l'altro la dissolvenza è quella di Slo, 0,24 s.
- Di notte e di sera si tinge come la testa di Slo (`TINTE`).
- È un **pezzo sostituibile**: nei sorgenti Slo si rende uguale senza (`capo=None`). Nel file Rive andrà in un gruppo suo, con due posti
  nell'ordine di disegno (capo: fra corpo e braccio vicino; fascia: fra braccio vicino e testa), così un altro vestito prende il suo posto
  senza toccare i pezzi di Slo. Una maschera vorrà un terzo posto, sopra la testa. È l'unico vestito di questa versione.

## Movimento del video
Slo ha i pezzi e i canali di `slo.riv`: passo 34,8 pt/s, corsa 98,5 pt/s, rampe di 0,24 s, camera e velocità dei piani di `mondo.json`.
I tempi sono quelli dell'app: attesa 0,35 s, festa 2,1 s, poi il fumetto con la bocca che parla. Numero, minuti, riga rossa e strada
in basso contano con la posizione. Il treno esce da dietro la casa e sparisce dietro i palazzi.

## Sorgenti (`T-046-citta/`)
`pezzi.py` ritaglia le immagini · `kit.py` compone palazzi e botteghe · `neve.py` neve posata · `citta.py` piani e scena ·
`figura_citta.py` Slo dell'app · `sciarpa.py` · `interfaccia.py` la Home di T-045 in SVG · `video.py` video e fermo.

## Canva
(Conto della prima consegna; quello finale è sopra.) **1 immagine generata** (i monti) e **1 ingrandimento** (gli stessi monti), su 10 e 8. Il resto viene dal pezzo già pronto
(casa gialla, panetteria, lampione, albero) e dai pezzi di oggi. Dopo i monti Canva ha rifiutato le altre generazioni per una pausa
a tempo; palazzi e botteghe sono composti da `kit.py`, quindi non sono servite. Nessun acquisto né prova gratuita.

## Esito
Controllato sui fotogrammi ingranditi del video finito:
- nessun pezzo tagliato né giunta fra i piani (corretti prima: la siepe finiva con un taglio netto, il vetro del lampione era sporco);
- piedi: al passo il piede a terra segue il selciato con meno di mezzo pixel di scarto in tutto l'appoggio; in corsa l'appoggio dura
  1–2 fotogrammi, scarto circa 1 pixel;
- la camera non torna mai indietro e non salta;
- fumetto, numero, riga rossa e minuti si leggono con la neve;
- la neve sta su strati suoi.

Non controllato: niente è stato provato nell'app né sul simulatore. Sera non ancora guardata. Ponte, piazza con l'orologio e parco non ci
sono ancora: si fanno dopo il sì.

Differenza voluta dal vero: nel video i piani si spostano a pixel interi, nell'app a frazioni di pixel; al passo l'app è un filo più liscia.
