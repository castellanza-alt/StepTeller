# T-086 · Capodanno: fuochi e «Il tuo 2026» (Designer)

29/12/2026 · decisioni D-095 e D-096 · ramo `design/T-086-capodanno`. **Pezzo 1, i fuochi: pronti da costruire.** Le vignette sono alla sezione 2.

## 1. I fuochi
Tutto in `T-086-capodanno/fuochi/` (35 file, 420 KB): da copiare com'è in `App/Strada/fuochi/`.
- `spettacolo.json`: scaletta, tipi di scoppio, figure, misure dei pezzi. **I numeri stanno lì, qui c'è come si leggono.**
- `goccia-`, `lunga-`, `tonda-`, `stella-` più colore: le scintille. `alone-` più colore: la luce nel cielo. `scoppio`: il botto. `scia`: il razzo. `fermo-1…4`: i fuochi già aperti, per «Riduci movimento».
- Le stesse formule, provate, in `fuochi.py` (`scintille` e `pezzi_al`): in caso di dubbio vale quello, perché il video è fatto da lì.

### Dove
Un `CALayer` solo, fermo sullo schermo come la luna. Unità = 1/393 della larghezza.

| | Livello | x sullo schermo | y sullo schermo | 1 unità |
|---|---|---|---|---|
| Schermi normali (`s.moon` vero) | sopra la luna, **sotto `monte`** | `x · u` | `here.feet − 621·z + y · z`, come `hangMoon` | `z` |
| Cielo basso: SE e testo grandissimo (`s.moon` falso) | **sopra `monte`, sotto `citta`** | `x · u` | `l.top + u · (94 + (y − 110) · 0,63)` | `0,62 · u` |

Su SE il cielo è quasi tutto coperto dai monti: dietro non si vedrebbe niente. Lì scoppiano sopra la valle, sempre dietro paese, case e Slo.
L'interfaccia sta già sopra il mondo, quindi numeri e fumetto sono sempre davanti.

### Lo spettacolo: 12,65 secondi
Il secondo 0 è quando la Home si vede: faccia d'apertura finita, nessuna festa, nessuna scheda davanti. A ogni apertura da capo.

| Secondo | Scoppio | x, y | Scala | Colori |
|---|---|---|---|---|
| 0,70 | peonia | 150, 142 | 1,05 | rosa, giallo |
| 1,95 | peonia | 280, 178 | 0,80 | acqua, azzurro |
| 2,85 | salice | 92, 142 | 0,95 | giallo, rosso |
| 4,15 | stella | 226, 146 | 1,05 | giallo, rosso |
| 5,15 | peonia | 338, 200 | 0,72 | viola, acqua |
| 5,80 | crepitio | 134, 156 | 1,00 | giallo, rosa |
| 6,90 | salice | 256, 130 | 0,95 | viola, giallo |
| 8,00 | peonia | 84, 158 | 0,86 | azzurro, rosa |
| 8,55 | peonia | 310, 166 | 0,86 | rosso, giallo |
| 9,10 | crepitio | 198, 128 | 1,05 | acqua, giallo |
| 9,75 | **la tartaruga** | 190, 150 | 1,10 | giallo, rosso |

**Poi**, finché la Home resta aperta: uno scoppio ogni 2-4 secondi a caso (campo `dopo`: tipi, colori, posti, scala), ad almeno 90 unità dal precedente. La tartaruga solo nel finale.
**Lampi:** mai più di due scoppi in un secondo, e l'alone più grande copre circa il 15% dello schermo. Nel «poi» il minimo è 2 secondi.

### Uno scoppio, dall'inizio
`q` = secondi dallo scoppio, `s` = scala della riga. Dal fondo in su: aloni, scintille, botto.
1. **Razzo**, da −0,62 a 0. `u = 1 + q/0,62`, `h = 1 − (1−u)²`, `pende = (x − 196) · 0,10`. Va da `(x − pende, 330)` a `(x, y)`: `x − pende·(1−h)`, `y + (330 − y)·(1−h)`. Girato verso dove sale, scala 0,85, svanisce nell'ultimo decimo di `u`.
2. **Alone** nel colore `a`: opacità 0 → 1 in 0,12 s, poi `(1 − (q − 0,10)/1,0)^1,5`. Scala da 0,7 a 1 in 0,25 s, per `min(s, 1,1)`.
3. **Botto** (non nel crepitio): scala da 0,25 a 1 in 0,10 s per `s`; opacità 1, poi a 0 fra 0,10 e 0,28 s. Girato di 0,15 radianti.
4. **Scintille.** `L` vita, `R` raggio, `g` caduta, `(ux, uy)` direzione:
   - spinta `e(t) = (1 − exp(−3,4·t)) / (1 − exp(−3,4·L))`
   - caduta `c(t) = t − (1 − exp(−1,6·t)) / 1,6`
   - posto dal centro: `(R·ux·e, R·uy·e + g·c)`, per `s`
   - scala: da 0,4 a 1 in 0,14 s; dal 55% della vita scende fino a 0,3
   - opacità: 1, poi a 0 fra il 72% e il 100% della vita
   - giro, solo `goccia` e `lunga`: `atan2(vy + 1,6·g·uy, vx + 1,6·g·ux)`, con `v` la velocità. Il pezzo in più le tiene rivolte in fuori: senza, quelle in alto si ribaltano.

I disegni guardano verso destra (giro 0). Le misure in `pezzi` sono in unità; i file hanno 4 pixel per unità, gli aloni 2.

**Peonia e salice** sono `gruppi`: `[pezzo, colore, quante N, raggio, vita, caduta, giro f, scala]`. Direzione della scintilla `i`: angolo `(i + f)·2π/N − π/2`. Nelle `goccia` le dispari vanno all'80% del raggio.
**Stella e tartaruga** sono `punti`: `[ux, uy, pezzo, colore]`, coi punti già in frazione del raggio.
**Crepitio:** 28 stelline ferme che si accendono una dopo l'altra. Per la `i`: distanza `78·√((i+0,5)/28)`, angolo `i·2,39996`; parte a `(7i mod 28)/27 · 1,08` e dura 0,62. Con `u` da 0 a 1: scala `sin(πu)^0,7` per 1,45 (1,0 ogni terza, che ha il colore `b`), giro `±0,5·(u − 0,5)`, scende di `6u`.

In Core Animation: per ogni scintilla una `CAKeyframeAnimation` per posizione, giro, scala e opacità, con 16 punti; insieme se ne vedono al massimo 123. Uno scoppio si butta quando finisce.

### «Riduci movimento»
Niente razzi, botti, aloni. I quattro `fermo-*` ai posti del campo `fermi`, dissolvenza di 0,8 s uno ogni 0,6 s nell'ordine 4, 1, 2, 3 (prima la tartaruga, a 178, 158, scala 0,95). Restano finché la Home è aperta.

### Slo
Sveglia. «È l'ultima sera del 2026. Guarda che cielo!» (o il saluto del 2027) **resta fino alla fine dello spettacolo**: 14 secondi in tutto, non 8 (`toldNews`: per il saluto `keepLine(11)`, per le altre notizie resta 5). Esulta (`.cheers`) a **1,1 s** e a **10,2 s**, sulla tartaruga. Nel «poi» non esulta più da sola; se la tocchi fa quello che fa sempre.

### Tolto
La luce dei fuochi su case e Slo: non serve, l'alone nel cielo basta e il codice è uno in meno.

## 2. «Il tuo 2026»
Il codice di riferimento è `App/Slo/WrapPanels.swift` sul ramo dello sviluppatore (f90e505), copiato dal mio disegno di prova. Misure in punti di uno schermo largo 393, tutte per `u = larghezza/393`. «SE» vuol dire iPhone col tasto Home (margine in alto sotto 30).

| | Schermi alti | SE |
|---|---|---|
| Riga del numero, dal margine in alto | 186 (copertina 158) | 134 |
| Carta bianca, dalla riga del numero | +38 | +28 |
| Piedi di Slo, dal fondo | 74 | 40 |
| Slo (1 = 280 punti) | 1,48; copertina 1,34; mesi 1,2 | 1; mesi 0,94 |
| Titolo della copertina: corpo e riga | 104, −8 | **78, 0** |
| Numero, corpo massimo | 112 | 88 |
| Fumetto, larghezza massima | 310 | **326** |
| Testo della carta e del fumetto | 20 | 18 |

- **Copertina:** blu notte, titolo in oro e anno in argento su due righe, tre fuochi fermi. Slo saluta.
- **Totale:** viola, medaglia. Slo salta di gioia.
- **Mese:** blu, dodici capsule coi colori della sera; il mese più forte coi colori del giorno e l'anello chiaro.
- **Giorno:** rosa, foglio di calendario col mese e il numero.
- **Obiettivo e saluto:** blu notte, bandiera e due fuochi ai lati del numero. Due fumetti. Niente freccia: è l'ultima.

Slo è ferma, dal disegno vero di Rive: `vignette/slo-1…5.webp`, 1120 px, circa 45 KB l'una, in `App/Strada/fuochi/`. Il testo si ferma alla misura «xLarge»: più grande, il fumetto coprirebbe il numero.

### La targhetta nella Home
Oro col retino, stella rossa, contorno d'inchiostro; angolo destro a 381, storta di −3°. **In altezza: 74u sopra i piedi di Slo** (nel codice `l.feet − 80 * u`, al posto di `l.head + 8 * u`). All'altezza della testa, a obiettivo raggiunto, copriva la bandiera. Qui non tocca bandiera, fumetto, segni in alto, numero e capsule: guardata su Pro Max e SE, in italiano, tedesco e francese, a 5.340 e a 10.400 passi, e col testo molto grande.

## 3. Entrare, passare, uscire
- **Si entra** toccando la targhetta o il fumetto che lo propone, come nelle altre pagine.
- **Si va avanti** toccando ovunque. La nuova arriva da destra e spinge via la vecchia, 0,4 s senza rimbalzo. Un secondo tocco entro 0,35 s non conta.
- **Il totale sale contando** in 1,4 s, veloce e poi piano. Idea dello sviluppatore, resta.
- **Si esce** con la X, sempre, o toccando sull'ultima.
- **«Riduci movimento»:** dissolvenza di 0,25 s, numeri già fermi.

### Tolto
Slo viva nelle vignette: la posa ferma basta, pesa poco e non rallenta il passaggio.

## 4. Che cosa è stato guardato
Il 29/12, costruendo il ramo dello sviluppatore (f90e505) in una copia fuori dal repo con le quattro correzioni di questa nota: targhetta più in basso, titolo della copertina su SE, fumetti più larghi su SE, frase del cielo che resta. I due video vengono da lì, registrati dal simulatore alle 21:04 del 31: scaletta, tartaruga, i due salti di Slo, strati (dietro monti e case, sotto numeri e segni), Pro Max e SE. Poi, sul ramo con le traduzioni (1b73874) e le stesse correzioni, le cinque vignette e la targhetta nelle dieci lingue su SE, più la Home del 31 e quella dell'1 gennaio alle 0:10 col saluto del 2027: niente si tocca, niente è tagliato. I due «a capo» brutti, in giapponese (vignetta 2) e in cinese (vignetta 5), sono a posto coi testi nuovi del Traduttore (1e9a29d), guardati su Pro Max e SE.

**Ritocco alla tartaruga finale** (sul ramo 965cf43): più piccola, tutta sotto i segni e lontana dalla luna. Registrata nell'app su Pro Max e SE a 2.100, 5.340 e 8.420 passi: intera in tutti e sei. Più in basso di così le zampe finivano dietro i monti (la cima più alta arriva a y 178). Per averla intera anche su SE il cielo basso parte da 94 invece che da 100: lì tutti gli scoppi salgono di 6 unità. In qualche punto della strada una cima o un tetto alto può ancora coprire una zampa.

**Non guardato qui:** «Riduci movimento», VoiceOver, un iPhone vero, il passaggio della mezzanotte con l'app aperta.
