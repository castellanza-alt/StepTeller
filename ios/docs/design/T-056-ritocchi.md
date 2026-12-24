# T-056 · Ritocchi alla Home e widget più semplice: bozze

Designer, 24/12/2026. Compito `tasks/T-056-ritocchi-home-e-widget.md`, decisione D-076. **William ha scelto Home B e widget 2.** Le misure per il Developer (T-057, parte B) sono qui sotto; le bozze scartate stanno in fondo.

# Misure per il Developer

Unità: Home in punti di uno schermo da 393 × 852 (`u`), widget in punti di un riquadro alto 158 (`k`). «Bordo» = `edge` di `letters`. Coordinate dentro `placed`, y verso il basso.

## File da copiare
Da `ios/docs/design/T-056-ritocchi/file/`:

| File | Dove | Note |
|---|---|---|
| `Mondo/slo/vicino_giorno.webp` | `Shared/Mondo/slo/` | nuova: Slo da vicino |
| `Mondo/slo/vicino-festa_giorno.webp` | `Shared/Mondo/slo/` | nuova: da vicino, obiettivo raggiunto |
| `svg/fiamma.svg`, `svg/fiamma-spenta.svg` | da non copiare se si usa la penna | per confronto |
| `svg/jolly.svg`, `svg/jolly-finiti.svg` | da non copiare | **è già `jollyCard(full:)`**, identica |

**Perché due Slo nuove:** `saluta` ed `esulta` sono 560 pixel per 280 punti; qui Slo è grande fino a 1,05 e servono 3,4 pixel per punto, quindi verrebbe sfocata. Le nuove sono solo la parte che si vede, 558 × 462 pixel.
**Dove va:** l'immagine è il pezzo x 60…224, y 70…206 del solito quadro 280 × 280 coi piedi in (140, 256). Quindi: misura **164 × 136 × scala**, angolo in alto a sinistra in **(x − 80 × scala, piedi − 186 × scala)**.
Solo di giorno: anche sul blu notte Slo resta coi colori del giorno.

**Fiamma per la penna** (solo M, Q, Z; riquadro 40 × 48, piede in (20, 47)):
```
fuori   M21,1 Q21.72,5.36 25.11,8.89 Q28.50,12.42 31.89,16.78 Q35.28,21.14 36.00,28.00 Q36.45,33.55 34.52,37.81 Q32.58,42.08 28.81,44.52 Q25.05,46.95 20.00,47.00 Q14.95,46.95 11.19,44.69 Q7.42,42.42 5.48,38.48 Q3.55,34.55 4.00,29.50 Q4.31,26.31 5.44,23.91 Q6.58,21.50 7.89,19.09 Q9.19,16.69 10.00,13.50 Q11.24,14.50 12.09,15.52 Q12.93,16.54 13.44,17.65 Q13.96,18.75 14.20,20.00 Q15.87,17.75 17.32,14.85 Q18.77,11.96 19.75,8.48 Q20.73,5.00 21.00,1.00 Z
dentro  M20.5,21.5 Q21.12,24.18 23.02,26.28 Q24.92,28.38 26.65,30.72 Q28.38,33.07 28.50,36.50 Q28.48,39.01 27.41,40.80 Q26.33,42.58 24.43,43.54 Q22.52,44.49 20.00,44.50 Q17.48,44.49 15.57,43.56 Q13.67,42.62 12.59,40.94 Q11.52,39.26 11.50,37.00 Q11.55,35.03 12.31,33.55 Q13.08,32.07 14.02,30.72 Q14.95,29.37 15.50,27.80 Q16.34,28.40 16.89,28.95 Q17.44,29.50 17.77,30.05 Q18.11,30.60 18.30,31.20 Q18.95,29.95 19.40,28.46 Q19.86,26.98 20.13,25.24 Q20.40,23.50 20.50,21.50 Z
```
| | Fuori | Dentro |
|---|---|---|
| Accesa | sfumatura dall'alto in basso `buttonTop` → `orangeLeft`, bordo `ink` 2,6 | `yellow`, senza bordo |
| Spenta (0 giorni) | `grey`, bordo `ink` 2,6 | `greyStar` |

**Colori:** uno solo nuovo, il blu del widget **`0x1767DE`**. Il blu notte è `nightPage`. Il giallo è `yellow`, l'arancio `orangeLeft`: nelle bozze erano due tinte quasi uguali, a occhio non cambia.

## Home, in alto
Via `title`, `pennant` in alto, `ticket` e le due `plate`. Tutto dentro `placed(20, 60, turn: -4, slant: -5)`. `a` = larghezza del numero dei giorni in Anton 38.

| Pezzo | Dove | Come |
|---|---|---|
| Ombra della fiamma | (2,2; 3,2) | la stessa sagoma tutta `ink` |
| Fiamma | (0; 0) | scala 1 |
| Giorni, ombra | (46,5; 43,5) | Anton 38, `ink`, bordo 8 |
| Giorni | (44; 40) | Anton 38, bianco, bordo 7,5 |
| Carta | (64 + a; 7), `turn: 6` | `jollyCard`; ombra `ink` spostata di (2,5; 3,5) |
| Jolly, ombra | (97 + a; 42,5) | Anton 29, `ink`, bordo 7 |
| Jolly | (95 + a; 39,5) | Anton 29, bianco, bordo 6,5 |

- Numeri da `LocalFormat.integer`. Nessuna parola, quindi è uguale in tutte le lingue.
- **Zero giorni:** fiamma spenta e «0». **Zero Jolly:** carta grigia e «0». Uno non dipende dall'altro.
- **365 giorni e 12 Jolly:** finisce a x 195, il primo tondo comincia a 279. Con 1.095 e 24 finisce a 221. Nessun rimpicciolimento; per sicurezza scala = min(1, 255 / larghezza).
- **Serie non ancora nota** (niente Salute): non si disegna niente, come oggi.
- **Salto:** due tele separate. Perno della fiamma (39; 106), della carta il suo centro.
- **`s.ticket`, dove vola il Jolly:** ora è il centro della carta, **(93,5 + a; 80 − 0,07 a)** più `l.top`. Con 22 giorni: (131; 77,5).
- **Fumetto:** i segni finiscono a y 114, quindi `over` diventa **122 sempre** (oggi 186 col testo normale): Slo ha 64 punti in più per parlare.
- **VoiceOver:** due elementi, `st.streak.vo` in (16; 60) largo 50 + a, `st.jolly.vo` in (76 + a; 60) largo 64, alti 50. Il valore con la vecchia fascetta («Ancora all'inizio») si toglie.
- **iPhone SE:** stesse misure per `u`, appese a `l.top` come i tondi. La punta della fiamma resta sotto l'ora. Niente di speciale.

**Testo molto grande** (`large`): gli stessi segni, dritti e più grandi, senza targhe. `placed(18, 60)`, `b` = larghezza dei giorni in Anton 44.

| Pezzo | Dove | Come |
|---|---|---|
| Fiamma | (0; 0) | scala 1,15, ombra (2; 3) |
| Giorni | (52; 44), ombra (54,5; 47,5) | Anton 44, bordo 8, ombra 8,5 |
| Carta | (70 + b; 9) | scala 1,15, dritta, ombra (2; 3) |
| Jolly | (105,5 + b; 42), ombra (107,5 + b; 45) | Anton 36, bordo 7,5, ombra 8 |

Con 365 e 12 è largo 201, con 1.095 e 24 è 232; oltre 255 si rimpicciolisce tutto insieme. Centro della carta: (102 + b; 88,5).

## Home, in basso
- `ribbon` di oggi, stessa posizione (24; 812), 12,5 × `ribbonScale`: «113 minuti di camminata all'obiettivo» è largo 227 con le code, e 264 alla grandezza massima. Ci sta anche in tedesco. Il limite di 340 resta.
- **Testo molto grande:** nella carta resta la frase corta di oggi (`w.togo`, «113 min all'obiettivo»). Quella lunga alle ultime grandezze verrebbe troncata.
- Quando manca (regola A3) non si sposta niente. Raggiunto: nastro rosso «Obiettivo raggiunto!», come oggi.

## Widget piccolo e medio
`w` = larghezza del riquadro in punti (158; il medio 338, su SE 343). Slo prima, scritte sopra.

| | Piccolo | Medio |
|---|---|---|
| Slo: x, piedi, scala | w − 52; 213; 0,76 | w − 64; 213; 1,05 |
| Slo, obiettivo raggiunto | uguale | w − 68; 209; 1, così la zampa alzata sta tutta dentro |
| Numero: x, base, grandezza | 14; 47; 48 | 20; 82; 62 |
| Numero largo al massimo | 128 | 144 |
| Ombra del numero | (+1,5; +3), bordo 0,13 × grandezza | (+2; +4), uguale |
| Bordo del numero | 0,125 × grandezza | uguale |
| «PASSI» | non c'è | x = 20 + numero + 9; base 82; 22; bordo 5,5 |
| Riga: x, base, grandezza | 14; 69; 15,5 | 21; 118; 21 |
| Riga larga al massimo | 132 | 192 |
| Bordo della riga | 0,30 × grandezza | uguale |

**Fondo:** `0x1767DE` col telefono chiaro, `nightPage` col telefono scuro. Lo decide solo il telefono (`colorScheme`), non l'ora né il tema dell'app. Di conseguenza il cambio di luce non serve più negli aggiornamenti del widget; quello di mezzanotte sì.

**Stati**
| Stato | Numero | Riga | Slo |
|---|---|---|---|
| Indietro / avanti | passi | «{n} meno del solito» / «{n} più del solito», `{n}` in `yellow`, il resto bianco | `vicino` |
| Come al solito | passi | «Come al solito», bianco | `vicino` |
| Solito non noto | passi | nessuna; il resto non si sposta | `vicino` |
| Raggiunto | passi | «Obiettivo raggiunto!», bianco | `vicino-festa` |
| Senza dati | non c'è | «APRI NEAT» al centro (w / 2; base 34), 25, bordo 6, largo al massimo w − 28 | `vicino`, x w / 2, piedi 214, scala 0,98 |
| Telefono bloccato, dati nascosti | «—» | nessuna | `vicino` |

**Che cosa si rimpicciolisce, in quest'ordine**
1. Il numero dei passi, solo oltre il suo massimo (da cinque cifre in su).
2. «PASSI»: grandezza min(22, 22 × (w − 119 − x) / larghezza). In tedesco («SCHRITTE») con cinque cifre scende a circa 15.
3. La riga, da sola: grandezza × massimo / larghezza. Mai a capo e mai coi puntini, perché sotto c'è la testa di Slo.

Slo, posizioni e fondo non cambiano con la lunghezza delle scritte.

**Riga nelle altre lingue** (frasi di prova mie, non traduzioni):

| | it | en | de | es | pt | fr | ja | ko |
|---|---|---|---|---|---|---|---|---|
| Piccolo | 15,2 | 15,3 | 13,7 | 12,4 | 11,1 | 10,7 | 11,8 | 13,0 |
| Medio | 21 | 21 | 19,9 | 18 | 16,2 | 15,5 | 17,1 | 18,9 |

- **Per il Traduttore:** al massimo 26 caratteri compreso il numero, 15 in giapponese. Oltre, nel piccolo si scende sotto 12 punti. Francese e portoghese vanno accorciati.
- **Giapponese, coreano, cinese:** il numero sta **in mezzo** alla frase, quindi il giallo va sul pezzo `{n}`, non sull'inizio.
- Prima tutti i bordi, poi tutte le lettere: senza spazi il bordo di un pezzo coprirebbe la lettera accanto. Bordo al massimo 0,16 × grandezza per gli ideogrammi, come fa già `letters`.
- Nel widget c'è solo Anton: gli ideogrammi escono col carattere di sistema più pesante. Va bene così, non serve aggiungere caratteri.

**Trasparente e colorato** (`accented`): stesse posizioni e grandezze, senza bordi né ombre.
- Tutto bianco; `widgetAccentable` solo sul numero dei passi. La riga resta tutta bianca, anche `{n}`.
- Slo grigia (`desaturated`), stesse due immagini. Il fondo lo mette iOS.

**Contrasto aumentato:** come trasparente, su `nightPage`, con Slo a colori.

**StandBy** (senza fondo, a colori): stesse scritte bianche senza bordi, ma **Slo intera**, perché sul nero quella da vicino sembrerebbe tagliata. `saluta_giorno` o `esulta_giorno`, x w − 52, piedi 152, scala 0,42.

**VoiceOver:** come oggi, più la riga del confronto quando c'è.

## Che cosa si toglie
- **Tutte e 30 le immagini di `LiveActivity/Sfondi/`** (1,9 MB), con la cartella e le sue due voci in `project.yml`. Le usa solo `WidgetArt`; i nomi stanno anche nell'elenco di `TextsTests.swift`.
- `testina.png` **solo dall'estensione** (`project.yml`): lì serviva alla stradina. Nell'app resta.
- Restano tutte le pose di `Shared/Mondo/slo/`: le usa l'app, e StandBy.
- I widget della schermata di blocco non cambiano, `w.togo` compreso.

## Prove fatte sui disegni
Ho rimontato i widget coi due file consegnati e con le formule qui sopra: coincidono con la bozza approvata.

In `/Volumes/SSD/Temp/NEAT/t056/`:
- `T-056-prove-home.png`: iPhone, SE di giorno e di notte, 365 e 12, testo grande.
- `T-056-prove-widget.png`: otto lingue e StandBy.
- `T-056-widget-casi-piccolo.png` e `-medio.png`: tutti gli stati nelle quattro versioni (chiaro, blu notte, trasparente, colorato).

**Da guardare nell'app, qui non provato:** cinese, Slo grigia fatta da iOS, StandBy vero.

---

# Le bozze del 24/12

## Le due immagini per William
In `/Volumes/SSD/Temp/NEAT/t056/` (non nel repo, pesano):
- `T-056-home.jpg`: la Home com'è oggi, A, B, C. Sotto ognuna, di notte, 22 giorni e 3 Jolly.
- `T-056-widget.jpg`: piccolo e medio su una vera schermata Home, com'è oggi, 1, 2. A sinistra i suoi numeri col telefono chiaro, a destra 6.240 passi col telefono scuro.

Due colonne e non quattro in fila: in chat, in fila, ogni telefono sarebbe largo due centimetri.

## Home in alto (via bandiera e fascetta in tutte e tre)
| | Serie | Jolly |
|---|---|---|
| **A** (consigliata) | la targa d'oro di oggi con la fiamma, «2 GIORNI DI FILA» su una riga | una carta con la stella e il numero su un bollino, accanto alla targa |
| **B** | solo fiamma e numero, senza parole | solo carta e numero |
| **C** | fiamma grande col numero dentro, «GIORNI DI FILA» su due righe | tante cartine quanti sono; da 6 in su una carta e il numero |

- **Perché la A:** dice a parole di che cosa si parla, che è la cosa che a William mancava, e resta la targa che c'è già in Storico e Impostazioni.
- **Rischio della B:** è la più piccola, ma chi non conosce la fiamma delle serie deve indovinare, e la carta con lo 0 ancora di più.
- Zero Jolly: carta grigia con 0 in A e B; in C il posto vuoto della carta. Zero giorni: fiamma grigia.
- Parole: in A «giorni di fila» esiste già tradotto (`st.best.streak`). In C serve l'a capo dentro la frase, da fissare lingua per lingua.

## In basso
«Ancora 113 minuti di camminata» ci sta intera (159 punti su 393), non serve abbreviare. Quando Slo dice già i minuti all'obiettivo la fascetta manca e la strada resta com'è.

**Da decidere:** stamattina a schermo ci sono due conti di minuti, «Cammina 27 minuti e sei in pari» e «Ancora 113 minuti di camminata». Senza «all'obiettivo» possono sembrare in contrasto.
Proposta: «113 minuti di camminata all'obiettivo». È una frase nuova da tradurre in ogni caso.

## Widget
| | Fondo | Numero | Confronto | Slo |
|---|---|---|---|---|
| **1** (consigliata) | carta chiara; blu notte col telefono scuro | nero o crema, senza bordo | SF Rounded; nel piccolo su tre righe | intera, accanto |
| **2** | blu del cielo; blu notte col telefono scuro | bianco col bordo, come nella Home | Anton, su una riga | da vicino, tagliata dal bordo |

- **Perché la 1:** è la più semplice, il numero è la prima cosa che si vede e la riga del confronto è più grande.
- Obiettivo raggiunto: «Obiettivo raggiunto!» e Slo che esulta. Nessun dato: «Apri NEAT». Solito non ancora conosciuto: la riga manca.
- «Meno del solito», «più del solito» e «Come al solito» sono frasi nuove del widget: da tradurre (oggi ci sono solo dentro le frasi di Slo).
- Trasparente e colorato: tutto bianco, oppure i numeri nella tinta scelta; Slo grigia coi contorni, come oggi.

## Controlli
- `T-056-home-casi.jpg`: 365 giorni con 12 Jolly, tedesco, inglese con 5 Jolly, 1 giorno e 1 Jolly, zero e zero, sulle tre luci; e la sera senza fascetta. Niente tocca i due pulsanti a destra.
- `T-056-widget-casi-piccolo.jpg` e `-medio.jpg`: indietro, avanti, in linea, obiettivo, nessun dato, tedesco a cinque cifre, per chiaro, scuro, trasparente e colorato. Trasparente e colorato sono simulati da me, non presi da iOS.
- I 27 minuti nel fumetto li ho calcolati io col suo passo (9.672 passi in 113 minuti): il numero vero può differire di poco.

## Come si rifanno
`T-056-ritocchi/home.py [casi]`, `T-056-ritocchi/widget.py [casi [due]]` e `T-056-ritocchi/consegna.py file | prove | numeri`, col Python di `t037-animato/venv`. Solo disegni nostri; la fiamma è un tracciato in `home.py`. Nessun credito, nessuna generazione.

## Esito
Bozze pronte il 24/12/2026. **William ha scelto Home B e widget 2** lo stesso giorno; in basso «113 minuti di camminata all'obiettivo». Misure e file consegnati per T-057.
