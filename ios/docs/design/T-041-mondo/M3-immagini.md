# M3. Le immagini di tutta la strada

**Piani consegnati al Developer il 23/12/2026:** file, quote e pezzi a parte in `T-041-consegna.md`, che vale più di questo foglio dove i due non coincidono.

## Esito, 23/12/2026

**La strada è montata nelle tre luci, treno compreso. I crediti AI di Canva sono finiti: mi sono fermato (D-035).**
Tavola `m3/M3-strada.png`; le 15 schermate 1179 × 2556 sono `m3/tappa-1…5-giorno|sera|notte.png` (SSD, `t041/`).

**Conto Canva:** 15 immagini (12 previste, treno, due colline rifatte), 9 ingrandimenti riusciti e 1 rifiutato per crediti finiti,
1 foglio di lavoro («Magenta Background», `DAHei_CE-0A`). Due ingrandimenti sono andati persi: le fronde (Canva aveva tolto il fondo, e
ingrandendo lo riempie di sfumature) e la prima collina 3b. Nessun acquisto.

| Pezzo | Stato |
| --- | --- |
| 1 cielo, 2 monte, 3a città, 4c ponte, 4d tempio, 5a strada, 7 treno | ingranditi 4 volte, bastano per tutti gli iPhone |
| 4a casa, 4b ferrovia, 4e arrivo | grandezza originale, 3,0 pixel per punto: giusti a 3x, 11% sotto il Pro Max |
| 3b città | grandezza originale, 2,7 pixel per punto: un po' morbida, è sfondo |
| 6 fronde (ciliegio, acero, edera, ortensia) | ritagliate, non ancora messe nella scena; il ciliegio nuovo sostituisce quello del video |
| 5b strada | di riserva: ingrandita come serve sarebbe sfocata. Si usa 5a e il suo specchio |

**Ritocchi del Director, fatti in locale il 23/12 (nessun credito):**
- **Casa intera:** `casa.py` la prende dal paesaggio approvato (`gen/canva-1-4x.jpg`), la allinea alla scena 4c (errore mediano 4 pixel) e la cuce sulla
  facciata, con il suo albero vero. Nuovo pezzo `4c-ponte-intero.png`. La scena 4c non va più rifatta.
- **Viadotto e treno** finiscono dietro la chioma piena di quell'albero, a x 688 del piano delle case. Nell'app il treno va ritagliato lì.
- **Luna** ferma sullo schermo a (318, 126): 20 punti sopra la cima (monte abbassato di 24). Non può toccarlo in nessuna tappa.
- **Lanterne** del tempio e dell'arrivo a sinistra di Slo, libere.
- Per far stare la casa **la strada di un giorno passa da 2.260 a 2.500 punti** (`LUNGA`): il Developer deve usare questa misura.

**Da finire:** le fronde in primo piano (ciliegio nuovo) non sono in scena; un piccolo gradino fra le due colline; l'edera è simmetrica dove la strada
si specchia, al ponte (la copre il pannello); alla ferrovia Slo copre la casetta sotto il viadotto; finestre della città approssimate.
Non provati: movimento, peso e memoria.

**Cambiato nei testi:** in ogni scena «empty magenta margin on the left and on the right: nothing touches the side edges»; per le colline
il riferimento è il ritaglio della sola città, con «not big detailed tree crowns, no bright yellow-green leaves».
Se Canva toglie il fondo da sola, l'immagine si posa su un foglio magenta e si esporta: non usa crediti.
Sorgenti: `ritaglia.py` (toglie il magenta), `casa.py` (casa intera), `strada.py` (misure, luci, montaggio).

---


**In breve:** le facciamo noi con Canva, solo di giorno, un piano alla volta: 12 immagini, più il treno se lo vogliamo far passare.
Sera, notte, luci, acqua e petali li aggiungiamo noi, come nella prova M2. Si parte dopo il sì di William alla prova.

Perché a piani: la prova taglia un'immagine sola, e dove una cosa ne copre un'altra il disegno manca e va inventato. Nel tratto
della prova regge; su tutta la strada no.

## Misure

La strada di un giorno è lunga 2260 pt, 5,75 schermi: è una misura del mondo, uguale per chi ha 3.000 o 20.000 passi. Le quote y sono
su uno schermo 393 × 852, coi piedi di Slo a 601. I pixel sono per il caso peggiore, il Pro Max: 3,37 per punto.

| Piano | Si muove a | Da y a y (pt) | Largo (pt) | Pixel che servono | Immagini |
| --- | --- | --- | --- | --- | --- |
| 1 Cielo | 0,10 | 0–560 | 580 | 1955 × 1890 | 1, quadrata |
| 2 Monte | 0,20 | 125–450 | 770 | 2595 × 1095 | 1, 2:1 |
| 3 Colline con la città | 0,45 | 220–500 | 1235 | 4160 × 945 | 2, 2:1 |
| 4 Case, ponte, tempio, arrivo | 0,80 | 60–581 | 1890 | 6370 × 1755 | 5, quadrate |
| 5 Strada e muro | 1,00 | 581–720 | 2260 | 7620 × 470 | 2, 2:1 |
| 6 Fronde davanti | 1,60 | sparse | – | 700 × 500 l'una | 1 foglio con 4 |

Con l'ingrandimento di 4 volte usato per il primo tratto (7104 × 3584) i pixel bastano per tutti i piani.

## Testi

Riferimento da allegare sempre: il ritaglio di `gen/canva-1-4x.jpg` che contiene quella parte, così lo stile resta quello approvato.
Il fondo magenta serve per ritagliare: nel paesaggio quel colore non c'è.

**Comune, in testa a ogni richiesta**
> Same Japanese anime illustration style as the reference: crisp black ink outlines of the same thickness, saturated cel-shaded colors, midday light. One isolated layer for a side-scrolling game, seen straight from the side. No characters, no animals, no flags, no text, no letters, no interface, no frame, no blur. Sharp focus, very detailed, clean edges.

**1. Cielo**
> Only the sky, filling the whole image to the bottom edge: deep blue at the top, lighter towards the bottom, big white cumulus clouds and a few thin diagonal streaks. No mountains, no trees, no wires.

**2. Monte**
> Only the snow-capped volcano, whole and symmetrical, its blue slopes reaching both side edges and continuing solid down to the bottom edge. No town, no green hills. Flat pure magenta #FF00FF background above the mountain.

**3a, 3b. Colline con la città**
> Only green forested hills with a small white town climbing them, small dark windows, a tower. Below the houses the dark green forest continues solid to the bottom edge. No foreground houses. Flat pure magenta #FF00FF background above the hills.

**4a–4e. Le cinque scene** (il testo è lo stesso, cambia la scena)
> Only this scene, standing on a horizontal ground line at the very bottom edge, with no walkway in front: [SCENE]. The left and right ends are whole bushes and trees, not cut by the edges. Everything behind, above and seen through openings is flat pure magenta #FF00FF. Windows are unlit.

- 4a casa: *a wooden house with grey tiled roof, climbing purple morning glories, a glass wind chime under the eaves, a tall cherry tree in bloom behind, potted plants*
- 4b ferrovia: *an elevated concrete railway with railing and a pillar with red and white stripes, two wooden power poles, a small house below, no train on the tracks*
- 4c ponte: *two houses with grey tiled roofs on the left, a low stone wall, a red arched wooden bridge over a rocky stream with small waterfalls and big round rocks*
- 4d tempio: *a red stone lantern, stone stairs with a wooden fence, a small red shrine on top of the rocks, a red pagoda behind among the trees*
- 4e arrivo: *a grassy cliff with an empty wooden flagpole on top, a red maple, pink flower bushes, a second red stone lantern*

**5a, 5b. Strada e muro** (due, con pietre ed edera diverse, da alternare)
> Only a pale stone walkway, perfectly horizontal, in the upper quarter of the image, with a dark grey stone retaining wall with hanging green leaves below it down to the bottom edge. Flat pure magenta #FF00FF above the walkway. The right edge continues seamlessly into the left edge.

**6. Fronde davanti**
> Four separate elements, well spaced, on a flat pure magenta #FF00FF background: a cherry blossom branch hanging from the top, a red maple branch hanging from the top, a tuft of light green ivy leaves rising from the bottom, a blue hydrangea bush rising from the bottom.

**7. Treno, facoltativo**
> Only a red and white three-car train, whole, seen exactly from the side, perfectly horizontal, on a flat pure magenta #FF00FF background.

## Come si attaccano senza salto

- Ogni scena del piano 4 finisce con cespugli interi: si sovrappongono di 40–60 pt, quindi non c'è un bordo da far combaciare.
- Il piano 3 si unisce dietro un albero del piano 4, che copre la giunta per tutto il tratto in cui è visibile.
- La strada si ripete: se i bordi non combaciano, si taglia lungo una fuga fra due lastre e la giunta si copre con l'edera.
- La linea di terra delle cinque scene va portata alla stessa quota, e lo spessore dei contorni alla stessa misura.

## Che cosa si controlla quando arrivano

- Il piano è pieno anche dove quello davanti lo copre, e le aperture sono davvero magenta.
- Una scena non riuscita si rifà da sola. Si contano le generazioni; se la quota finisce ci si ferma (D-035).
- Peso e memoria si misurano sulle immagini vere, con la prova tecnica del Developer.

Oggetti nuovi e frasi del giorno arrivano dopo: si aggiungono sui piani 4 e 5 come pezzi a sé, senza rifare lo sfondo.
