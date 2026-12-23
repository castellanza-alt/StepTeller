# T-040 · Slo in primo piano, bottoni, fumetto vicino al volto

Designer · 23/12/2026 · ramo `design/T-040-primo-piano` · immagini in `/Volumes/SSD/Temp/NEAT/t040/` · sorgenti in `T-040-primo-piano/`

## 1. Nitidezza del primo piano
**Regge, ma non ingrandendo e basta.** Il volto nell'immagine di William è largo 711 pixel; in primo piano ne servono 1090 su
1206 (355 punti su 393). Ingrandito così com'è i contorni neri si sfumano su 8-9 pixel e si vede. `nitida.py` ricalcola gli stessi contorni
come curve, a misura piena: tornano netti, forme e colori restano quelli dell'immagine. Nessuna forma nuova. Restano appena
morbide le righe sottili della pancia e le pieghe sotto il mento. Tolto un segnetto grigio sul braccio, che da vicino sembrava sporco.

Se William vuole comunque un originale nato grande, questo è il testo da usare, **allegando la sua immagine di Slo in piedi**:

> Use the attached character exactly as it is: same turtle, same face, same proportions, same three-quarter view facing right,
> same thick black outline, same soft cartoon shading. Redraw only the head and shoulders as a close-up. The head fills 85% of the
> image width. Cream-white round bald head, two big black oval eyes with one large white highlight at the upper left and one small
> grey highlight at the lower right, two short eyelashes on the outer side of each eye, two coral-red oval cheeks, small closed smile
> with tiny curled corners. Under the chin show the neck, the top of the cream plastron and the top of the red shell on the left.
> Eyes open, looking forward. Plain pure white background, no shadow, no text, no border. Crisp clean edges, no texture, no grain.
> Square image, 4096 × 4096 pixels, PNG.

## 2. I tre bottoni (sceglie William): `D1-a-tre-bottoni.png`
| | Com'è | Come entra | Al tocco | Piccoli di carta, di conseguenza |
|---|---|---|---|---|
| 1 Il cartello | asse di legno con la punta rossa su due pali | si pianta: cade di 40 punti e affonda, 0,35 s | batte in giù di 9 punti, l'erba si apre, rimbalza | assicelle con un chiodo |
| 2 Il guscio | la cupola rossa di Slo con l'orlo crema | sbuca dal prato, 0,4 s | si accuccia di 18 punti e si allarga di 12, poi torna su | scaglie esagonali di carta |
| 3 La bandiera | stoffa rossa su un'asta bianca | si srotola dall'asta, 0,45 s | un colpo di vento gonfia l'onda dall'altra parte | bandierine di carta |

- Sono piantati nel prato appena sotto la strada. **Posto uguale per tutti e tre: larghezza schermo meno 48, alto 96 punti** (76 su iPhone SE).
- Spento, scritta più lunga del 40% e notte: `D1-a-tenuta.png`. Spento è grigio e senza rosso. Una scritta lunga si rimpicciolisce fino a 0,7.
- Consiglio: il **2**. È l'unico che è già Slo, resta rosso come oggi e la zona di tocco è la più grande.

## 3. Fumetto e comandi: `D1-b-iphone.png`, `D1-b-se.png`, fermi singoli in `fermi/`
Una regola sola, **dal basso in su**: bottone, comandi, strada, Slo, fumetto. La scena sale di **S** quanto serve.

1. `k = max(larghezza/393, altezza/852)`; `X(v) = larghezza/2 + (v − 196,5)·k`; `Y(v) = altezza/2 + (v − 426)·k`.
2. Slo, a schermata ferma (x, piedi, scala): **0, 1, 2** (158, 626, 1) · **3** (96, 626, 1) · **4, 5, 6** (178, 650, 1,14) · **7** (131, 626, 1).
3. Cima della testa `Y(piedi − 175·scala) − S`; testa da `X(x − 44·scala)` a `X(x + 56·scala)`; bocca `X(x + 25·scala)`, `Y(piedi − 108·scala) − S`.
4. Fumetto: fondo **20 punti sopra la testa** (14 su SE), cresce verso l'alto, largo quanto lo schermo meno 36 (28 su SE). Punta della coda sulla x della bocca.
5. Comandi 12 punti sotto la strada (8 su SE); sotto di loro il bottone, a 12 (8). Fine della strada: `Y(644)`, nelle 4-5-6 `Y(658)` perché i piedi escono dalla strada.
6. S è quanto manca perché i comandi stiano sotto la strada; mai meno di zero. **S è la salita totale**: nella scena di oggi la 1 sale già
   da sola di 112·k con la tastiera; nella scena nuova (D2) no, la sposta solo l'app. Sotto la scena sollevata si continua il colore del prato.
7. Se il fumetto non sta nell'altezza massima si rimpicciolisce prima la frase piccola, poi il titolo (fino a 0,8). Mai sopra il volto, mai sotto i trattini.

**iPhone 393 × 852** (punti)

| Schermata | S | cima della testa | fondo del fumetto | fumetto, altezza massima | coda (dal bordo del fumetto) | comandi | posto del bottone |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 451 | 431 | 350 | 161 | – | 654–750 |
| 1, tastiera chiusa | 0 | 451 | 431 | 350 | 161 | 658–718 | – |
| 1, tastiera aperta | 210 | 241 | 221 | 140 | 161 | 446–506 | – |
| 2 | 108 | 343 | 323 | 242 | 161 | 548–724 | 736–832 |
| 3 | 0 | 451 | 431 | 350 | 99 | – | 736–832 |
| 4 | 18 | 432 | 412 | 332 | 184 | 652–724 | 736–832 |
| 5 | 92 | 358 | 338 | 258 | 184 | 578–724 | 736–832 |
| 6 | 116 | 334 | 314 | 234 | 184 | 554–692 | 704–800 |
| 7 | 0 | 451 | 431 | 350 | 134 | – | 654–750 |

**iPhone SE 375 × 667** (titolo 22, frase 14, margini del fumetto 11 e 15)

| Schermata | S | cima della testa | fondo del fumetto | fumetto, altezza massima | coda (dal bordo del fumetto) | comandi | posto del bottone |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 357 | 343 | 304 | 156 | – | 552–628 |
| 1, tastiera chiusa | 0 | 357 | 343 | 304 | 156 | 556–608 | – |
| 1, tastiera aperta | 198 | 159 | 145 | 106 | 156 | 351–403 | – |
| 2 | 130 | 227 | 213 | 174 | 156 | 419–575 | 583–659 |
| 3 | 24 | 333 | 319 | 280 | 97 | – | 583–659 |
| 4 | 60 | 297 | 283 | 244 | 179 | 503–575 | 583–659 |
| 5 | 126 | 231 | 217 | 178 | 179 | 437–575 | 583–659 |
| 6 | 142 | 215 | 201 | 162 | 179 | 421–543 | 551–627 |
| 7 | 0 | 357 | 343 | 304 | 130 | – | 552–628 |

**Pro Max 440 × 956**

| Schermata | S | cima della testa | fondo del fumetto | fumetto, altezza massima | coda (dal bordo del fumetto) | comandi | posto del bottone |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 506 | 486 | 397 | 183 | – | 733–829 |
| 1, tastiera chiusa | 0 | 506 | 486 | 397 | 183 | 737–797 | – |
| 1, tastiera aperta | 195 | 311 | 291 | 202 | 183 | 540–600 | – |
| 2 | 83 | 423 | 403 | 314 | 183 | 652–828 | 840–936 |
| 3 | 0 | 506 | 486 | 397 | 113 | – | 840–936 |
| 4 | 0 | 506 | 486 | 396 | 209 | 756–828 | 840–936 |
| 5 | 68 | 437 | 417 | 328 | 209 | 682–828 | 840–936 |
| 6 | 92 | 413 | 393 | 304 | 209 | 658–796 | 808–904 |
| 7 | 0 | 506 | 486 | 397 | 152 | – | 733–829 |

Tutti i numeri, con testa e bocca, sono in `T-040-primo-piano/misure.json`. Altezza dei comandi: nome 60 (SE 52), scelte 176 (156), Salute 72, obiettivo 146 (138),
ora e notifica 138 (122). La tastiera è contata alta 336 su 393 × 852 e 260 su SE: usare quella vera.

- **3:** «una tappa a 2.500 passi» sta 12 punti sotto il fumetto, a destra della testa; la freccia si accorcia. «la bandierina» resta sotto la strada, sopra il bottone.
- **4:** la scritta a mano sta tra il fumetto e la bandiera, a destra della testa, corpo 17 (16 su SE). Non copre più la scheda.
- **2 e 7:** Slo salta. Il fumetto entra a salto finito, oppure sale con la testa come già fa la Home.
- **Feste, Storico, avvisi:** stessa regola, fondo del fumetto a 16-24 punti dalla testa e coda sulla bocca.

## 4. L'entrata: `D1-c-entrata.png`; a grandezza vera `D1-c-2-primo-piano.png` (giorno), `-notte`, `-sorride`
Mondo vuoto, poi la testa spunta dal basso; il volto occupa 355 punti su 393, mento a 738; batte gli occhi, sorride; indietreggia a passi
fino a (158, 626) e lì parla. Movimento, tempi e video: D2.
