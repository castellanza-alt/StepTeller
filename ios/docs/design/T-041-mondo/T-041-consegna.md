# T-041 · Consegna dei piani (Designer, 23/12/2026)

**Per il Developer. I piani interi sono pronti nelle tre luci**, in `/Volumes/SSD/Temp/NEAT/t041/m3/consegna/`: 60 PNG, 72 MB, fuori dal repo.
Da non cancellare. Rimontati dai soli PNG: `../consegna-prova.png` (100 oltre casa, casa, 1/4, 1/2, 3/4, arrivo, 60 oltre l'arrivo).
Si rifanno con `python T-041-mondo/consegna.py`, si controllano con `consegna.py prova`. Non provati nell'app.

## I cinque piani
`<piano>-<giorno|sera|notte>.png`, 3 pixel per punto, tutti alti 2220 pixel. Dal fondo verso chi guarda:

| Piano | Velocità v | Larghezza px | Punti prima di casa / dopo l'arrivo | Disegno, righe px | Trasparente |
| --- | --- | --- | --- | --- | --- |
| `cielo` | 0,10 | 1859 | 10 / 6 | 0–2219 | no |
| `monte` | 0,20 | 2539 | 20 / 12 | 552–1802 | 55% |
| `citta` | 0,45 | 4239 | 45 / 27 | 626–1802 | 57% |
| `case` | 0,80 | 6620 | 80 / 48 | 679–1935 | 76% |
| `strada` | 1,00 | 7980 | 100 / 60 | 1800–2219 | 81% |

- **Le righe vuote si possono tagliare:** si risparmia memoria senza toccare il disegno.
- **Strada di un giorno: 2.500 punti, non più 2.260.** Posizione della vista `cam` = avanzamento × 2.107, da −100 a 2.167 col dito.
- Sotto il trasparente il colore del bordo continua: niente rosa, contato. Trasparenza normale, non premoltiplicata.
- Finestre e lanterne accese sono già nei file di sera e notte.

## Dove si mettono, rispetto ai piedi di Slo
I piedi stanno alla **riga 1863** dei PNG. `u` = larghezza schermo / 393. Un pixel (px, py) di un piano va sullo schermo a:
- x = 112·u + 1,06·u·(px/3 − 100·v − cam·v − 112)
- y = piedi + 1,06·u·(py − 1863)/3

Punti del disegno che servono davvero (schermo diviso 1,06·u):

| | Sopra i piedi | Sotto, fino al pannello |
| --- | --- | --- |
| 393 × 852 e gli altri iPhone alti, da 375 a 440 | 594–598 | 36 |
| Pro Max 440 × 956 | 597 | 36 |
| SE 375 × 667 | 461 | 36 |
| AX1, iPhone alti | 495–499 | 15 |
| AX1, SE | 362 | 15 |
| **Consegnati** | **621** | **119** |

**Il cielo da y −60 e il muro fino a 815 non servono più:** col pannello nuovo Slo è più in alto e il fondo è coperto.
Valgono per iPhone in verticale. iPad, orizzontale e schermi pieghevoli aperti non sono calcolati.

## Pezzi a parte
Coordinate in punti: x sul piano delle case (px = (x + 80)·3), y in riga (py = (y + 20)·3).

| File | Dove e come |
| --- | --- |
| `treno-<luce>` | 440 × 222. **Tra `citta` e `case`**, velocità 0,80, bordo alto a y 293,4. Tagliato a x 688, dove l'albero è pieno: non disegnare oltre |
| `acqua-<luce>-00…11` | 290 × 77 a (925, 505), sopra `case`. 12 fotogrammi, giro continuo di 1 secondo. Solo l'acqua: rocce e resto sono trasparenti |
| `luna` | 180 × 180, centro **fermo** a (318, 126) del disegno, cioè 475 sopra i piedi. Tra `cielo` e `monte`, solo di notte; mai su SE né da AX1 |
| `petalo-<luce>` | 8 × 8, da girare e far cadere. Di giorno e di sera |
| `lucciola` | 24 × 24, di notte, in somma, si accende e si spegne piano |
| `bagliore` | 120 × 120, in somma sopra una luce accesa: opacità da 0,15 a 0,35 che trema |

**Centri delle luci per il bagliore** (x, y): lanterna del tempio (1292, 488), lanterna dell'arrivo (1717, 472); finestre della prima casa (258, 524),
(233, 422), (145, 424); casa del ponte (770, 469), (842, 415), (886, 417). Per far tremare la scena bastano le due lanterne.
Con **Riduci movimento**: acqua ferma (basta il piano), niente treno, petali, lucciole né tremolio.

## I quattro ritocchi: tutti dentro
Casa intera; viadotto e treno che finiscono dietro l'albero; luna ferma sopra la cima; lanterna del tempio libera a sinistra di Slo.
In più, il salto di verde tra le due colline ora sfuma e ai due capi c'è un cespuglio, dove prima il prato restava vuoto.

## Restano
- Fronde in primo piano: non consegnate, non sono ancora in scena.
- L'edera è a specchio nel punto x 1320 e prima di casa: la copre il pannello, tranne una striscia sottile.
- Alla ferrovia Slo copre la casetta sotto il viadotto.
- Movimento di acqua, petali e bagliore visto solo a fermi. Peso e memoria: li misura il Developer.
