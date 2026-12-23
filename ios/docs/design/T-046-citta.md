# T-046 · La strada in città, con la neve e la sciarpa

**Stato:** prima consegna, da far giudicare a William in movimento. Il resto (tutta la strada, tre luci, primo avvio, Storico,
feste, widget, file Rive, specifica per il Developer) si fa dopo il suo sì.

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
**1 immagine generata** (i monti) e **1 ingrandimento** (gli stessi monti), su 10 e 8. Il resto viene dal pezzo già pronto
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
