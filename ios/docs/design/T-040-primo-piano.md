# T-040 · Slo in primo piano, bottoni, fumetto vicino al volto

Designer · 23/12/2026 · ramo `design/T-040-primo-piano` · immagini in `/Volumes/SSD/Temp/NEAT/t040/` · sorgenti in `T-040-primo-piano/`

## 1. Nitidezza del primo piano
**Regge, ma non ingrandendo e basta.** Il volto nell'immagine di William è largo 711 pixel; in primo piano ne servono 1280,
più dello schermo (427 punti su 393: la nuca esce). Ingrandito così com'è i contorni neri si sfumano su una decina di pixel e si vede. `nitida.py` ricalcola gli stessi contorni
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

## 2. Il bottone: il guscio (scelto da William il 23/12)
La cupola rossa di Slo con l'orlo crema, piantata nel prato. Cartello e bandiera non si costruiscono (`D1-a-tre-bottoni.png` resta come storia).
**Tutti i numeri qui sotto sono in `T-040-primo-piano/guscio.json`**, ed è da lì che nascono le immagini: se tabella e file non coincidono, vale il file.

### 2.1 Disegno
Cornice **345 × 96** (SE **327 × 76**, Pro Max 392 × 96), origine in alto a sinistra. **x si moltiplica per larghezza/345, y per altezza/96. Spessori, caratteri e ciuffi d'erba non si scalano.**
Si disegna in quest'ordine. `C` = curva con due punti di controllo e arrivo.

| # | Pezzo | Punti | Colore |
|---|---|---|---|
| 1 | ombra a terra | ellisse, centro (172,5, 92), raggi 170 × 6 (il 6 non si scala) | giorno e sera `#3C4A1C` 22%, notte `#141A44` 28% |
| 2 | cupola | `M16,76 C14,32 68,3 166,2 C286,3 332,35 329,76 Z` | sfumatura ellittica, centro (0,36, 0,12), raggi 0,72 della larghezza e 0,92 dell'altezza: `#F2483E` 0, `#E5231B` 0,45, `#A50F0A` 1 |
| 3 | scaglia in ombra a sinistra | `M10,80 L10,49 L50,51 L60,80 Z` | nero 13% |
| 4 | scaglia in luce in alto | `M52,-2 L52,8 L64,29 L104,17.5 L111,-2 Z` | bianco 13% |
| 5 | scaglia in ombra a destra | `M340,80 L340,49 L294,51 L283,80 Z` | nero 15% |
| 6 | luce | ellisse, centro (108, 13), raggi 60 × 8,5, ruotata di −3° | bianco 62% al centro, 0 al bordo |
| 7 | righe delle scaglie | `M52,8 L64,29 L50,51 L60,74` · `M50,51 L12,49` · `M64,29 L104,17.5 L111,0` · `M104,17.5 L232,17 L238,0` · `M232,17 L278,29 L293,10` · `M278,29 L294,51 L283,74` · `M294,51 L333,49` | `#141414`, 2,1, estremi e angoli tondi |
| 8 | contorno della cupola | come 2 | `#141414`, 2,9 |
| 9 | orlo | `M10,75 C70,69 265,70 335,75 C341,77 340,90 328,90 C255,94 80,93 18,90 C6,90 5,77 10,75 Z` | da `#FBEBC6` (alto) a `#DDBE84` (basso), contorno `#141414` 2,7 |
| 10 | tacche dell'orlo | `M52,73 C50,78 49,84 48.5,91` · `M106,72 C104.5,78 104,85 103.5,92` · `M170,71.5 L170,92.5` · `M226,72 C227,78 227.5,85 228,92` · `M284,73 C286,78 287,84 287.5,91` | `#9A7B4B`, 1,7 |
| 11 | scritta | § 2.3 | `#FFF8EC`, sotto la stessa scritta 1,4 punti più giù `#5A0000` 55% |
| 12 | quattro ciuffi d'erba, davanti a tutto | base e grandezza: (24, 95) 1,1 · (36, 96) 0,85 · (245, 96) 0,9 · (313, 95,5) 1,1 | giorno e sera `#7DB04A`, notte `#597553`; contorno `#141414` 1,5 |

- I pezzi 3-7 sono **ritagliati dentro la cupola**.
- Un ciuffo, con la base in (0, 0): `M-4.6,0 Q-5.2,-4.8 -7.6,-8 Q-3.5,-3.2 -0.6,0 Z` · `M-2,0 Q-1.5,-7.2 0.6,-12 Q1.9,-4.8 2,0 Z` · `M0.6,0 Q2.2,-4.8 8.6,-8 Q7.2,-3.2 4.6,0 Z`.
- Ombra ed erba escono di 2-4 punti dalla cornice: non ritagliarle. **Si tocca tutta la cornice**, non solo la sagoma.
- Di notte il guscio resta dello stesso rosso: cambiano solo erba e ombra.
- Il fondo nero spostato di 4 punti di `GlossStyle` qui non serve: lo fa l'orlo.

### 2.2 Movimento
Un valore solo, **`p`**: 0 a riposo, 1 premuto, negativo se si allunga. La terra è `y = 91`, il centro `x = 172,5`.
`x' = 172,5 + (x − 172,5)·(1 + 0,037·p)` per tutto · `y' = 91 − (91 − y)·(1 − 0,205·p)` per cupola, scaglie, luce e centro della scritta. **L'orlo si allarga e basta**; la scritta si sposta ma non si schiaccia.
Premuto, il guscio è 16 punti più basso e 12 più largo.

| Quando | Cosa | Tempo e curva |
|---|---|---|
| dito giù | `p` 0 → 1, i ciuffi si aprono: punte 3 punti più in fuori e più basse | 0,08 s, easeOut |
| dito su | `p` → 0 con rimbalzo | molla 0,35 s, bounce 0,45 |
| entra: erba | i ciuffi crescono dalla base, da 0,3 a 1 | 0 – 0,10 s, easeOut |
| entra: sale | tutto il guscio, scritta compresa, sale da 95 punti più giù (76 su SE), **ritagliato alla riga y = 95**: sotto quella riga non si vede. Intanto `p` = −0,2 | 0,06 – 0,30 s, curva (0,2, 0,8, 0,3, 1) |
| entra: si posa | `p` −0,2 → 0 | da 0,30 s, molla 0,30 s, bounce 0,3 |
| esce | riscende sotto la stessa riga, poi l'erba svanisce | 0,18 s, easeIn |
| si accende (spento → attivo) | i colori cambiano; `p` −0,15 → 0 | colori 0,2 s; molla 0,30 s, bounce 0,3 |

- Si può toccare dal primo istante, anche mentre sale. Vibrazione e attesa di 0,6 s tra due tocchi restano come oggi.
- **Riduci movimento:** niente salita, discesa, molla o schiacciata. Entra ed esce in dissolvenza, 0,2 s; premuto, un velo nero al 16% su cupola e orlo.

### 2.3 Scritte lunghe
**Campo di testo: x 62 – 282, y 25 – 67** (220 × 42; su SE 208 × 33). Sta tutto nella scaglia centrale; la scritta è centrata lì, su (172, 46). Prima arrivava fino all'orlo: ora la scaglia centrale è più larga di 20 punti.
SF Rounded heavy. In ordine, si prende il primo che ci sta:

1. **una riga a 22**, che si stringe fino a **17** (su SE fino a **15**);
2. **due righe a 17** (SE **14**), interlinea stretta (1,09), a capo tra le parole;
3. solo se ancora non basta, le due righe si stringono fino a 0,8. Mai i puntini.

- **Dieci lingue.** Le scritte nuove non sono ancora tradotte: ho misurato traduzioni mie, solo per la lunghezza. A 22 punti l'italiano più lungo, «Partiamo da 10.000», è 211.
  Tedesco, francese, spagnolo, giapponese e coreano arrivano a 235-265: una riga a 18-20, su SE a 17-19. Solo il portoghese, «Vamos começar com 10.000» (305), va su due righe; su SE sta in una riga a 15.
  Per chi traduce: **meglio non oltre 20 lettere** (10 in giapponese, coreano e cinese).
- **Testo grande.** La scritta segue «Testo più grande» (`title3`) fino a **xxxLarge**, sempre dentro il campo; il guscio non cresce, così le misure del § 3 restano vere.
  Oltre, tenendo premuto compare la scritta ingrandita di sistema (`accessibilityShowsLargeContentViewer`).

### 2.4 Spento
Pietra chiara con la scritta scura, invece della scritta chiara sul grigio: **contrasto da 5,0 a 6,5** (era 2,2). Non sembra attivo perché perde rosso, luce, ombra della scritta e contorno nero.

| Pezzo | Colore |
|---|---|
| cupola | stessa sfumatura, `#D9D0C3` 0 → `#C2B7A8` 1 |
| orlo | `#EDE6D8` → `#D6CCBA` |
| contorni | `#6B6257` |
| righe delle scaglie · tacche | `#A3988A` · `#A99E8E` |
| scaglie in ombra e in luce | metà forza (6,5%, 6,5%, 7,5%) |
| scritta | `#4A4238`, senza ombra |

- Niente luce. Erba e ombra a terra come da acceso. Via l'opacità 0,5 di oggi: farebbe vedere il prato attraverso.
- **Grigio solo quando manca una risposta** (la 2, finché non si sceglie). Mentre l'app lavora (`busy`) il guscio non risponde ma **resta rosso**, se no lampeggia.
- Contrasto da acceso: scritta crema su rosso 3,5 nel punto più chiaro, 4,3 al centro; sopra il 3 richiesto per scritte grandi e pesanti.

### 2.5 Dove non c'è l'introduzione
| Posto | Come sta | Misure |
|---|---|---|
| **Feste** («Evviva!», «Grazie, Slo!») | guscio **intero, con erba e ombra**: sotto Slo c'è già il prato | stessa cornice e stesso posto dell'introduzione: margini 24, fondo a **20 dal bordo dello schermo** (SE 8, o l'area di sicurezza se è di più), alto 96 (76). In `PartyView` l'altezza massima della scheda toglie 96 (76) al posto di 58. I piedi di Slo restano sopra il guscio, anche con il testo molto grande |
| **Home, «Apri Impostazioni»** | **versione bassa, senza erba né ombra a terra**: dentro la carta il prato non c'è. Sotto ha il fondo nero degli altri bottoni | larga quanto la scheda dentro, alta **56**; il margine sotto della scheda scende da 18 a **14**, così la scheda resta alta uguale |

**Versione bassa**, cornice **321 × 56**, stesse regole di § 2.1 (in `guscio.json` è `bassa`):

- cupola `M13,43 C11,17 34,3 120,2 C270,2 310,14 308,43 Z`, contorno 2,5 · orlo `M8,42 C70,38 250,38.5 313,42 C318,43 317,52 307,52 C240,54 80,54 14,52 C4,52 3,43 8,42 Z`, contorno 2,4
- righe `M40,-1 L52,22 L43,44` · `M52,22 L8,25` · `M281,-1 L269,22 L278,44` · `M269,22 L313,25`, spessore 1,9
- ombre: sinistra `M0,46 L0,25 L52,22 L43,46 Z` nero 13%, destra `M321,46 L321,25 L269,22 L278,46 Z` nero 15% · luce (104, 8), raggi 52 × 5,5
- tacche, 1,5: `M50,41 L48,52.5` · `M104,39.5 L103,53` · `M160,39.3 L160,53.3` · `M216,39.5 L217,53` · `M270,41 L272,52.5`
- fondo nero: l'orlo stesso, `#141414`, 3 punti più giù, disegnato per primo; sparisce da premuto
- scritta: campo x 56 – 265, y 6 – 38; una riga da **19** fino a **15**, poi due righe a **14**
- terra `y = 53`; premuto: si allarga di 0,02 e si abbassa di 0,14 (al posto di 0,037 e 0,205). **Niente salita dal prato**: compare con la scheda.

### 2.6 I piccoli
**Freccia rossa accanto al nome: guscio visto dall'alto.** Resta tonda, 48 × 48, stesso posto. Cerchio con la sfumatura della cupola e contorno 2,6; dentro un esagono coricato (punte a sinistra e destra)
di raggio **15,5** e sei righe dalle punte al bordo, `#141414` 1,8. La freccia di oggi, larga 16, sta tutta nell'esagono. Fondo nero 3,5; premuto scende di 3 come oggi, senza schiacciarsi.

**Bottoni di carta: una scaglia**, cioè un esagono coricato con gli angoli morbidi. **Stesso ingombro di oggi**, quindi nessuna schermata si muove. **Si tocca tutto il quadrato**, non la sagoma: `contentShape(Rectangle())`.

| Bottone | Cornice | Scaglia | Punta | Angolo | Contorno · fondo |
|---|---|---|---|---|---|
| `RoundButton` 44 (Storico, Impostazioni, Indietro) | 44 × 44 | 44 × 42, 1 punto più su | 10,5 | 6 | 2,5 · 2,5 |
| `RoundButton` 48 (− e +) | 48 × 48 | 48 × 45, 1,5 più su | 11 | 6 | 2,5 · 3 |
| `SmallButton` (Guarda avanti, 5.000, Fine…) | come oggi, alto 36, tocco 44 | tutta la cornice | 10 | 5 | 2 · 2,5 |

- Scaglia larga L e alta A: vertici (0, A/2) · (punta, 0) · (L − punta, 0) · (L, A/2) · (L − punta, A) · (punta, A). A ogni vertice ci si ferma «angolo» punti prima e si curva fino ad «angolo» punti dopo, col vertice come punto di controllo.
  Il contorno sta dentro la cornice.
- Colori, disegni interni, margini della scritta (14) e tocco restano quelli di oggi. `SmallButton` ha oggi un'area di 44 in altezza: tenerla.
- **Provate e scartate** le righe del guscio dentro i bottoni di carta: dietro le barrette e i cursori fanno confusione.
- **Restano tondi:** targhette della serie e dei Jolly (non si toccano: ora la forma dice cosa si tocca e cosa no), interruttori, pallini delle scelte, tappe della barra, selettore dell'ora di sistema, «Salta» e «No, grazie».

### 2.7 Il posto
**Nessuna scheda e nessun comando si sposta:** le misure del § 3 contavano già 96 punti (76 su SE). Ho rifatto tutte le schermate col guscio vero.

- Cornice del guscio = posto del bottone, bordo per bordo: **736–832** su iPhone, **583–659** su SE, **840–936** su Pro Max, in 0, 2, 3, 4, 5 e 7. Nella 6: **704–800**, **551–627**, **808–904**.
  Nel codice di oggi il bottone alto 58 è centrato lì dentro: lo scarto `(slotHeight − 62) / 2` va tolto.
- Su SE tra scheda e guscio restano 8 punti, nella 2, nella 5 e nella 6; e la cupola è curva, quindi agli angoli sembrano di più. Nella 6 «No, grazie» sta 5 punti sotto l'orlo.
- Nella 3 su SE «la bandierina: il tuo obiettivo» finisce appena sopra la cupola, senza toccarla. È il punto più stretto.

**Tavola unica:** `/Volumes/SSD/Temp/NEAT/t040/D3-guscio.png`. Sorgenti: `guscio.json`, `guscio.py`, `piccoli.py`, `foglio_guscio.py`; schermate da `fermi.py`.
**Non provato:** dentro l'app e su un telefono vero. Le molle le ho disegnate a pose ferme, non in movimento.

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
| 0 | 0 | 451 | 431 | 350 | 161 | – | 736–832 |
| 1, tastiera chiusa | 0 | 451 | 431 | 350 | 161 | 658–718 | – |
| 1, tastiera aperta | 210 | 241 | 221 | 140 | 161 | 446–506 | – |
| 2 | 108 | 343 | 323 | 242 | 161 | 548–724 | 736–832 |
| 3 | 0 | 451 | 431 | 350 | 99 | – | 736–832 |
| 4 | 18 | 432 | 412 | 332 | 184 | 652–724 | 736–832 |
| 5 | 92 | 358 | 338 | 258 | 184 | 578–724 | 736–832 |
| 6 | 116 | 334 | 314 | 234 | 184 | 554–692 | 704–800 |
| 7 | 0 | 451 | 431 | 350 | 134 | – | 736–832 |

**iPhone SE 375 × 667** (titolo 22, frase 14, margini del fumetto 11 e 15)

| Schermata | S | cima della testa | fondo del fumetto | fumetto, altezza massima | coda (dal bordo del fumetto) | comandi | posto del bottone |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 357 | 343 | 304 | 156 | – | 583–659 |
| 1, tastiera chiusa | 0 | 357 | 343 | 304 | 156 | 556–608 | – |
| 1, tastiera aperta | 198 | 159 | 145 | 106 | 156 | 351–403 | – |
| 2 | 130 | 227 | 213 | 174 | 156 | 419–575 | 583–659 |
| 3 | 24 | 333 | 319 | 280 | 97 | – | 583–659 |
| 4 | 60 | 297 | 283 | 244 | 179 | 503–575 | 583–659 |
| 5 | 126 | 231 | 217 | 178 | 179 | 437–575 | 583–659 |
| 6 | 142 | 215 | 201 | 162 | 179 | 421–543 | 551–627 |
| 7 | 0 | 357 | 343 | 304 | 130 | – | 583–659 |

**Pro Max 440 × 956**

| Schermata | S | cima della testa | fondo del fumetto | fumetto, altezza massima | coda (dal bordo del fumetto) | comandi | posto del bottone |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 506 | 486 | 397 | 183 | – | 840–936 |
| 1, tastiera chiusa | 0 | 506 | 486 | 397 | 183 | 737–797 | – |
| 1, tastiera aperta | 195 | 311 | 291 | 202 | 183 | 540–600 | – |
| 2 | 83 | 423 | 403 | 314 | 183 | 652–828 | 840–936 |
| 3 | 0 | 506 | 486 | 397 | 113 | – | 840–936 |
| 4 | 0 | 506 | 486 | 396 | 209 | 756–828 | 840–936 |
| 5 | 68 | 437 | 417 | 328 | 209 | 682–828 | 840–936 |
| 6 | 92 | 413 | 393 | 304 | 209 | 658–796 | 808–904 |
| 7 | 0 | 506 | 486 | 397 | 152 | – | 840–936 |

Tutti i numeri, con testa e bocca, sono in `T-040-primo-piano/misure.json`. Altezza dei comandi: nome 60 (SE 52), scelte 176 (156), Salute 72, obiettivo 146 (138),
ora e notifica 138 (122). La tastiera è contata alta 336 su 393 × 852 e 260 su SE: usare quella vera.

- **3 (cambiata dopo D1):** «una tappa a 2.500 passi» sta sotto la linea della collina e sopra la panchina, così nessuna riga la taglia. Angolo in alto a sinistra
  `X(207)`, `Y(478) − S`, corpo 18·k, ruotata di −4°: (207, 478) su iPhone, (197,5, 359) su SE, (232, 536) su Pro Max. La freccia parte da `X(202)`, `Y(510) − S` e scende a sinistra
  sulla bandierina della tappa. Le altre misure non cambiano. «la bandierina» resta sotto la strada, sopra il bottone.
- **4:** la scritta a mano sta tra il fumetto e la bandiera, a destra della testa, corpo 17 (16 su SE). Non copre più la scheda.
- **2 e 7:** Slo salta. Il fumetto entra a salto finito, oppure sale con la testa come già fa la Home.
- **Feste, Storico, avvisi:** stessa regola, fondo del fumetto a 16-24 punti dalla testa e coda sulla bocca.

## 4. L'entrata (D2)
Video a 60 fps in `/Volumes/SSD/Temp/NEAT/t040/`: `D2-installa-giorno.mp4`, `-notte`, `D2-aggiorna-giorno.mp4`, `-notte`. File per l'app in `T-040-primo-piano/consegna/`.
Fermi a grandezza vera: `D1-c-2-primo-piano.png` (giorno), `-notte`, `-sorride`.

| Secondi | Cosa si vede |
|---|---|
| 0 – 0,40 | mondo fermo e vuoto: niente Slo, niente scritte; solo «Salta» |
| 0,40 – 1,08 | la testa spunta dal bordo in basso fino agli occhi, guarda a sinistra e a destra |
| 1,08 – 1,45 | si sporge verso chi legge: sale e cresce. Volto largo 427 punti su 393, occhi a metà schermo (y 426), nuca e guscio fuori dai bordi; occhi, ciglia e bocca interi |
| 1,52 – 2,08 | batte gli occhi, ride |
| 2,14 – 3,52 | cinque passi all'indietro, in prospettiva: ogni passo ha il suo peso, l'ombra la segue |
| 3,52 – 4,00 | si ferma al suo posto (158, 626); da 3,75 è immobile e le due scene si scambiano |
| 4,00 | trattini e fumetto: parla |

**Due file, uno sopra l'altro.** `slo-entrata.riv` ha solo Slo, grande, su sfondo trasparente (tavola e macchina `Entrata`, modello `Entrata`,
ingresso `notte`). Pesa 530 KB; le sue immagini aperte occupano 40 MB, che si liberano buttando via la vista. `primo-avvio-app.riv` sostituisce quello di oggi.

Per il Developer:
1. Si parte con `entrata = true` insieme a `schermata = 1` (chi installa) o `schermata = 0` e `gia_utente = true` (chi aggiorna). È l'unico ingresso nuovo; di base è
   falso e la scena parte senza sorpresa. Gli altri nomi non cambiano.
2. `slo-entrata.riv` sopra, stessa cornice, stesso riempimento, S = 0, fatta partire nello stesso istante. Si toglie a **3,87 s**: da 3,77 a 4,00 sotto c'è già lo stesso Slo,
   nella stessa posa, quindi un ritardo fino a un decimo non si vede. Se il file grande non è pronto si aspetta: il mondo è già lì, fermo.
3. **Un tocco qualsiasi, o VoiceOver acceso:** si toglie la vista di sopra in 0,15 s e si manda **un** `avanti`: la scena va alla fine dell'entrata, non alla schermata dopo. Dopo i 4 s `avanti` torna quello di sempre.
4. **Una volta sola.** Dal secondo avvio, e con **Riduci movimento**, `entrata = false`: Slo è già al suo posto; con Riduci movimento la si fa apparire in dissolvenza, 0,3 s.
5. `volto.json`: cima della testa e bocca ogni 0,05 s, per ogni schermata, in punti sulla tavola 393 × 852 (poi `X`, `Y`, S come al § 3). Nella **2**, nella **7** e nella **0** Slo salta
   di 13-19 punti: il fumetto sale con la testa di altrettanto.
6. La scena non si solleva più da sola con la tastiera: S è tutto dell'app, compresi i 112·k della 1 di prima.

**Cosa cambia nelle schermate.** La **1** dura 5,10 s (era 8,65): via la camminata d'ingresso, Slo è già lì e saluta. La **0** dura 7,60 s (era 12,60), dopo i 4 dell'entrata:
«Dalla versione 2.0 NEAT cambia faccia.» 0,10 – 2,23 · «La nuova faccia si chiama Slo.» 2,35 – 4,43, e sul suo nome salta di gioia · il fumetto a 4,55 · il bottone a 5,70.
Le altre durate sono quelle di prima.

**Per il Director.**
- Testi della 0: parole e ordine approvati. «La nuova faccia si chiama Slo.» dopo la sorpresa funziona, secondo me meglio: prima la vedi, poi sai come si chiama.
- Le lettere NEAT che cadevano le ho tolte: nascondevano Slo dietro le tessere proprio dopo che si era fatta vedere.
- I due cartelli della 0 non hanno la coda: li dice l'app, non Slo. Stanno nello stesso posto del fumetto.

**Prove.** `--verify` senza errori sulle due scene. Tocchi: 64 prove e 51 corse, nessuno perso, compresi quelli durante l'entrata. Non provato: dentro l'app e su un telefono vero.

Sorgenti: `entrata.py` (movimento), `rive_entrata.py` (scena sopra), `riprendi_entrata.py` (video), `../T-037-primo-avvio/animato/rive_avvio.py` (scena di sempre).
