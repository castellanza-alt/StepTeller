# T-039 · NEAT 2.0, specifica numerica

Designer, 22/12/2026. Misure in **punti** su base 393 × 852. Fermi: `/Volumes/SSD/Temp/NEAT/t039/fermi/*.png` (2x), li
rifà `T-039-neat-2/fermi/fermi.py`. Il fermo mostra l'aspetto, **questo file dà i numeri**: se non tornano, vale il file.
Testi: `T-039-testi.md`.

## 1. Regole che valgono ovunque
- Un solo stile: carta crema con contorno nero, rosso lucido, mondo dipinto. Niente vetro, niente obliquo, niente Anton,
  niente maiuscolo, niente barre di navigazione di sistema. I grandi e piccoli titoli sono in minuscolo normale.
- `k = larghezza schermo / 393`. **k scala solo il mondo e Slo**; testi, carte e bottoni restano in punti.
- Le carte restano crema anche di notte, solo più spente («carta al lume»): così contorno nero, testi e bottoni sono gli
  stessi in tutte le luci e cambia solo la tabella dei colori.
- Luce, col tema **Sistema**, segue l'ora vera (deciso dal Director il 22/12, non più l'aspetto chiaro o scuro del telefono):
  **giorno** 6:30–18, **sera** 18–20:30, **notte** 20:30–6:30. Tema Notte: sempre notte. Tema Giorno: giorno, e sera tra le 18 e le
  20:30. Carte, testi e barra di stato seguono la luce, non il telefono. Il cambio a schermo aperto è una dissolvenza di 0,8 s.

## 2. Colori
| Nome | Giorno | Sera | Notte | Uso |
|---|---|---|---|---|
| `cieloAlto` | FFFBF2 | F7C9A6 | 141A44 | sfumatura verticale, da 0 |
| `cieloBasso` | FDEDD9 | E9A08E | 3E4884 | sfumatura, a 62% dell'altezza, poi pieno |
| `prato` | E6E5C4 | E3CE9F | 8798AE | pieno, sotto le strisce fino al fondo |
| `cartaChiara` | FFFEF9 | = giorno | EFE4CF | carta, centro della luce (30%, 20%) |
| `carta` | FFF8EA | = giorno | E6D9C0 | carta, a 60% |
| `cartaOrlo` | F6ECD8 | = giorno | DCCDB1 | carta, bordo; coda del fumetto |
| `inchiostro` | 141414 | 141414 | 141414 | contorni e testo sulla carta |
| `tenue` | 665E53 | = giorno | 564E44 | testo secondario sulla carta |
| `rossoTesto` | C81B14 | = giorno | A8120C | numeri e parole rosse sulla carta |
| `suCielo` | 141414 | 141414 | F3ECDD | titoli fuori dalle carte, ora e batteria |
| `suCieloTenue` | 665E53 | 5A332D | DCDDF0 | note fuori dalle carte |
| `tratteggio` | E2D6BE | = giorno | C9B998 | righe tra le voci |
| `vuota` | F3E8D2 | = giorno | D3C5A9 | fondo di barre, schede, interruttore spento |
| `lucidoAlto / lucido / lucidoBasso` | F2483E / D21F18 / B5150F | uguale | uguale | rosso lucido |
| `suRosso` | FFF8EC | uguale | uguale | testo sul rosso |

Strada nelle scene piccole (Storico, widget): F3E3BB / EBC68F / 8D93A8.

Contrasti misurati (minimo): inchiostro su cartaOrlo 11,8; tenue su cartaOrlo 5,4 (notte 5,2); rossoTesto 4,9 (notte 4,9);
suRosso su lucido 5,0; suCieloTenue 5,1 o più in tutte le luci. **E5231B non si usa per i testi** (3,9).

## 3. Caratteri
**SF Rounded di sistema**, `.system(<stile>, design: .rounded, weight:)`: nessun file da aggiungere, tutte le lingue, segue
«Testo più grande». Nell'app non si usa Arial Rounded (era solo nei disegni di T-037). Numeri con `.monospacedDigit()`.

| Nome | Stile di sistema | Misura base | Peso |
|---|---|---|---|
| `numeroGrande` (feste, storico) | `.largeTitle`, scalato | 52–60 | heavy |
| `numero` (passi in Home) | `.largeTitle` | 34 | heavy |
| `titolo` | `.largeTitle` | 30 | heavy |
| `titoloFesta` | `.largeTitle` | 32 | heavy |
| `sezione` | `.title3` | 20 | heavy |
| `fumetto` | `.title3` | 20, interlinea 1,24 | bold |
| `bottone` | `.title3` | 20 | heavy |
| `voce` | `.body` | 17 | semibold |
| `targhetta` | `.callout` | 16 | bold |
| `piccolo` | `.subheadline` | 15 | semibold (schede e bottoni piccoli: bold) |
| `nota` | `.footnote` | 14, interlinea 1,36 | medium |

**Testo molto grande** (`dynamicTypeSize.isAccessibilitySize`):
- Home: limite `.accessibility2`. La carta della giornata diventa una colonna: passi, «su», barra, minuti, bottone a tutta
  larghezza. Cresce verso l'alto e la linea dei piedi sale con lei (§5). Fumetto limitato a `.accessibility1`, `lineLimit(4)`.
  Le targhette perdono la parola e tengono icona e numero.
- Impostazioni e Storico: nessun limite. Valore sotto l'etichetta; schede in colonna, una riga per scelta (come `scelta`).
- Feste: la carta scorre dentro (`ScrollView`), il bottone resta fermo in basso.

## 4. Componenti
Contorno sempre `inchiostro`, dentro la forma (`strokeBorder`), angoli `.continuous`.

| Componente | Misure |
|---|---|
| **Carta** | contorno 2,5; raggio 24 (Home), 22 (liste), 28 (feste). Fondo radiale: centro (0,30; 0,20), `cartaChiara` 0 → `carta` 60% → `cartaOrlo` 100%, raggio 1,1 × lato lungo. Ombre: nera 12% y 4 sfumata 0; 503214 14% y 10 raggio 11 |
| **Fumetto** | carta raggio 24, margini interni 13 sopra, 14 sotto, 18 ai lati. Largo quanto il testo, massimo `W − 32`. Coda 30 × 19 in `cartaOrlo`, contorno 2,5, sovrapposta di 2 al bordo sotto; tracciato in `fermi.py` (`CODA`) |
| **Bottone** | alto 58, raggio 29, contorno 2,5, testo `bottone` in `suRosso`. Fondo radiale centro (0,32; 0,12): `lucidoAlto` 0 → `lucido` 48% → `lucidoBasso` 100%. Base nera: stessa forma piena, 4 più in basso. Riflesso: ellisse bianca 60% → 0, larga 30% e alta 34%, a 7% / 8%. **Premuto:** scende di 3 in 0,08 s, risale con molla 0,25 s |
| **Bottone piccolo** | alto 36, area toccabile 44, raggio 18, contorno 2, testo `piccolo`, margini 14, sfumatura `cartaChiara` → `cartaOrlo`, base nera 2,5 |
| **Bottone tondo** | 44 × 44, contorno 2,5, base nera 2,5, simbolo SF 18 semibold: `chart.bar.fill`, `slider.horizontal.3`, `chevron.left` |
| **Targhetta** | alta 36, raggio 18, contorno 2, niente base (non è un bottone), icona 22, testo `targhetta`, margini 9 e 13, spazio 6 |
| **Interruttore** | 54 × 32, contorno 2,5; acceso `lucidoBasso` → `lucido`, spento `vuota`; pallina crema 25 con contorno 2, a 1 dal bordo; molla 0,25 s. È un `ToggleStyle` |
| **Campo** (nome) | in Impostazioni è una riga della carta, testo a destra; da solo: alto 60, raggio 30, margini 20. Cursore `rossoTesto`. Segnaposto `tenue` |
| **Scelta** | righe da 54 in una carta; cerchio 26 con contorno 2,5, pallino rosso lucido 14; tutta la riga si tocca |
| **Stepper** | carta, − e + tondi 48 (contorno 2,5, base nera 3), numero 36 heavy, unità sotto `piccolo` `tenue`. Tenuto premuto, ripete ogni 0,15 s dopo 0,4 s. Il numero si tocca per scriverlo, come oggi |
| **Schede** | alte 44, raggio 22, contorno 2,5, fondo `vuota`, margine interno 2; scelta: capsula rossa D21F18 → B5150F, testo `suRosso`; le altre 3A342C. La capsula scivola in 0,25 s |
| **Riga** | minimo 54, margini 12 / 16, `voce` a sinistra, valore `tenue` a destra; tra le righe tratteggio 2 (6 pieno, 5 vuoto) in `tratteggio` |
| **Barra della giornata** | alta 14, raggio 7, contorno 2,5, fondo `vuota`, pieno EE4A40 → C81B14. Tappe: cerchi 18, contorno 2,5, crema o rossi se presi. Finisce 12 prima del bordo, con la bandierina alta 32: bianca, rossa a obiettivo fatto |
| **Jolly** | immagine `jolly` di D2, tessera rossa con stella crema: alta 22 in targhetta, 44 in scheda, 76 nelle feste. In `festa-4` si usa `regalo` |

Icone dentro le righe: SF Symbols 17 semibold `inchiostro` (`chevron.right`, `chevron.down`, `arrow.up.right`,
`square.and.arrow.up`, `square.and.arrow.down`). Vibrazione leggera su bottoni, schede, stepper.

## 5. Home
**Mondo**, in punti prima di `k`:
- Scorrimento `s = 1572 · p + dito`, con `p = passi / obiettivo` limitato a 1. Slo sta ferma a x schermo **131**; nel mondo è a
  `131 + 1572 · p`. x a schermo di un oggetto `X` = `(X − s · f) · k`.
- Parallasse `f`: primo piano 1; colline vicine 0,55; colline lontane 0,25; nuvole da 0,03 a 0,10 più una deriva lenta.
- **Cielo** (voce `cielo` di `mondo.json`): sole di giorno (alto) e di sera (basso, più grande), luna di notte, sei nuvole. `A` = altezza
  libera tra il bordo basso della testata (`S + 62k`) e 290k sopra i piedi, in punti; il centro sta a `−290 − q · A`. Così fumetto e
  testata restano liberi su ogni telefono. Le nuvole rientrano dall'altro lato:
  `x = ((x0 − s · f + deriva · t + 90) mod 573) − 90`, col modulo sempre positivo. Ordine: cielo, stelle, sole o luna, nuvole, colline.
  Sole e luna non scorrono; l'alone del sole è già nell'immagine.
- Tappe (x di Slo quando arriva): **524, 917, 1310** (25, 50, 75%). Con obiettivo sotto 4.000, due: **655 e 1179** (33⅓ e 66⅔%):
  panchina e fontana. Bandierina: Slo a **1703**, asta a +75 (x 1778).
- Oggetto della tappa col centro a **+115** dalla x della tappa, gagliardetto a **+50**: bianco, rosso se presa.
- **Strada fatta: orme rosse**, da x 78 fino a 34 dietro Slo. Due file, a −4 e +5 dalla linea dei piedi, un'orma ogni 13 punti
  alternando. A zero passi non ce ne sono.
- Il dito va da `s = 0` a `s = 1572 + 131`, con resistenza elastica ai bordi. Slo si muove con la strada e può uscire dallo schermo.

**Verticale** (`H` altezza, `S` area sicura sopra, `G` = massimo tra area sicura sotto e 12):

| Elemento | Posizione | 393×852 | SE 375×667 | Pro Max 440×956 |
|---|---|---|---|---|
| k | W / 393 | 1 | 0,954 | 1,120 |
| Barra in alto (alta 44) | y `S + 8`, margini 16, spazi 8 | 67 | 28 | 70 |
| Carta della giornata (136) | fondo a `H − G`, margini 16 | 682–818 | 519–655 | 786–922 |
| **Linea dei piedi** | `H − G − 178k` | 640 | 485 | 723 |
| Testa di Slo | piedi − 176k | 464 | 317 | 526 |
| Fondo del fumetto | testa − 20, x 16 | 444 | 297 | 506 |

La carta con testo grande può essere più alta: la linea dei piedi è il più piccolo tra la formula e `alto della carta − 42k`.
Il fumetto cresce verso l'alto e la coda sta a `131k`. Se il suo bordo sopra arriverebbe a meno di 8 dalla barra, il testo si
stringe fino a 0,8.

**Carta della giornata**, margini 12 / 16: riga 1, passi (`numero`) + «passi» (`voce`), a destra il bottone piccolo; poi 4; barra
(26 in tutto); poi 9; riga 3, «su {obiettivo}» `tenue` a sinistra, «{min} min alla bandierina» a destra, `piccolo`.

**Stati**
| Fermo | Slo | Note |
|---|---|---|
| `home-1-mattina` | `saluta` all'apertura | niente orme |
| `home-2-a-meta-strada` | cammina fino al punto, poi ferma | la camminata d'apertura dura 1,2–3,5 s secondo la strada |
| `home-3-tappa-presa` | `esulta` | gagliardetto da bianco a rosso con uno scatto (scala 1 → 1,25 → 1, 0,35 s) |
| `home-4-bandierina` | `esulta` | coriandoli dietro Slo e fumetto, 2,5 s; «Obiettivo raggiunto» al posto dei minuti |
| `home-5-sera` | ferma | `luce` 1, finestre accese |
| `home-6-notte` | `dorme` dalle 22 alle 6:30 con qualunque tema, o a obiettivo fatto | `luce` 2, luna 48k al posto di `luna_notte` in `cielo`, 26 stelle |
| `home-7-guarda-avanti` | fuori scena | fumetto nascosto (0,15 s), bottone «Torna da Slo» con freccia a sinistra |
| `home-8-senza-dati` | ferma | carta con la strada in Salute e il bottone rosso; Slo a casa, niente barra |

«Guarda avanti» porta la prossima tappa a due terzi dello schermo in 0,9 s; a obiettivo fatto si torna verso casa. Si torna da
soli dopo 6 s senza tocchi, in 0,7 s.

## 6. Storico (`storico`, `storico-notte`)
Pagina che scorre, fondo cielo fisso, margini 16. Testata: bottone tondo indietro + `titolo`, da `S + 8`.
1. **Strada dei giorni**, alta 280, da bordo a bordo, scorre in orizzontale e parte da oggi. Un giorno ogni **52**; tra ieri e oggi **72** (52 + 20), con Slo a scala 0,5 e piedi a 214. Strada: `strada_giorni` di D2 ripetuta, a 0,8. Gagliardetti di D2 a 0,8: rosso preso,
   bianco no; `sasso` a 0,8 per il Jolly; niente se mancano i dati. Nome del giorno a y 250 (`piccolo`). Area toccabile 52 × 110.
   Scelto: ovale tratteggiato 54 × 84, linea 3 (`rossoTesto`, notte FFD9C8) e fumetto a 18 con la coda sul giorno, fondo a y 104;
   vicino ai bordi si sposta il fumetto, non la coda. Di suo è scelto oggi.
2. **Serie** e **Serie più lunga**: due carte affiancate, spazio 12, numero 44 heavy.
3. **Prossimo Jolly**: Jolly 44, testo 18 heavy, «Jolly pronti: n», 15 tacche alte 14, raggio 5, spazio 3.
4. **I tuoi passi**: schede periodo, schede Passi/Chilometri (o Miglia), periodo con frecce da 44 (0,3 se non si può), numero 52,
   etichetta, grafico, riga con la media (o il totale). Grafico alto 196: barre con raggio 9, larghe 69% del passo, contorno 2,5;
   rosse se obiettivo preso, crema se no; oggi col nome in `inchiostro`; mese e anno: raggio 4, contorno 1,5. Linea
   dell'obiettivo a puntini 2,2 con il numero in una capsula. Una barra toccata mostra il valore sopra, nella stessa capsula.
5. **Il tuo meglio**: schede, bandierina 74, numero 52 `rossoTesto`, unità e data. Senza dati «—».

## 7. Impostazioni (`impostazioni`, `impostazioni-notte`)
Stessa testata, a tutto schermo (niente foglio dal basso). Sezioni con titolo `sezione`, 26 sopra e 10 sotto; nota a 9 dalla carta.
Ordine: Tu (nome, come mi rivolgo a te) · Obiettivo giornaliero · Passo per contare i minuti (stepper, stessi limiti e scatti di
oggi, km/h o mph) · Notifiche · Tema · Unità di misura · Serie e Jolly · Backup · Informazioni con la versione. Fuori: Voce e
Temi stagionali. L'ora usa il selettore di sistema, `tint` `lucido`. Con testo grande le schede del Tema diventano una `scelta`.

## 8. Feste (`festa-1` … `festa-4`)
A tutto schermo sopra la Home: stesso mondo e stessa luce, spariscono barra e carta della giornata. Slo va al centro (x 196,5k) a scala **1,25** in
0,45 s, stessa linea dei piedi. In `festa-1` la strada scorre intanto di −84, così la bandierina resta visibile accanto a lei. Carta da y `S + 33`, margini 20, raggio 28, interni 22 / 20 / 24, testi al centro; entra da scala 0,9 con
molla 0,35 s. Bottone a 24 dai lati, 24 sopra l'area sicura. Coriandoli (60 obiettivo, 34 Jolly guadagnato e in regalo, nessuno
Jolly usato): rettangolini 9 × 14 e tondi 10, contorno 1,8, colori D8262B, FFF8EA, A8CC6C, F2B53C; cadono in 2,5 s.
Su SE Slo a scala 1 e Jolly 56. Slo: `esulta`, `esulta`, `saluta`, `esulta`. Più feste insieme: una dopo l'altra, come oggi.

## 9. Widget (`widget`, `widget-notte`)
Piccolo 158 × 158 e medio 338 × 158 (si adattano). Fondo sfumatura del cielo; notte con l'aspetto scuro. Piedi a 18 dal fondo; `strada_giorni` di D2 ripetuta a 0,42, che ha già le sue colline dipinte.
- **Piccolo:** passi 27 heavy, «su {obiettivo}» 13; Slo a scala 0,42. Slo da x 34 (p 0) a x 104 (p 1), gagliardetto di D2 a 0,62 a 32 dal bordo destro.
- **Medio:** passi 32, «su» 15, minuti in alto a destra 15 bold; Slo a scala 0,46 da x 34 a x 280.
- Orme rosse dietro Slo ogni 9. A obiettivo fatto bandierina rossa e «Bandierina presa!». Senza dati: Slo a casa e «Apri NEAT».
- **Blocco schermo tondo:** anello 7 con i passi 19 heavy. **Rettangolare:** passi 24, minuti 15, barra alta 9. Solo bianco e trasparenze.

## 10. Avvio (`splash`, `splash-notte`)
1. Schermata di lancio di iOS: colore pieno `cieloAlto` (chiaro FFFBF2, scuro 141A44). Nessuna immagine.
   iOS la sceglie dall'aspetto del telefono: se la luce dell'app è un'altra, il primo fotogramma parte da quel colore e sfuma in 0,25 s.
2. Il primo fotogramma dell'app è già la Home, col suo cielo e il suo mondo: nessun salto di colore. In 0,2 s compare il mondo; le
   quattro tessere cadono (0,08 s una dall'altra, 0,35 s ognuna, un rimbalzo di 20) a x 66, 152,5, 239 e 325,5, tutto per `k`.
   Immagini `consegna/tessere/tessera_{N,E,A,T}_{giorno,sera,notte}.png` (2x, 100 × 190 punti): x è il centro, il lato alto sta 164 sopra i piedi.
3. A 1,1 s saltano via verso destra in 0,45 s mentre arrivano Slo, barra e carta. In tutto **1,6 s**; un tocco salta.

## 11. Movimento ridotto e VoiceOver
**Riduci movimento:** niente parallasse né deriva; la strada va al punto con una dissolvenza di 0,3 s; Slo respira e basta; niente
coriandoli in caduta (12 fermi); splash senza caduta, 0,6 s; bottoni con sola opacità.

**VoiceOver**, ordine in Home: fumetto → carta della giornata → Slo → «Guarda avanti» → serie → Jolly → Storico → Impostazioni.
- Il mondo è nascosto; Slo è un bottone «Slo», suggerimento «Tocca per farla parlare»; la frase nuova si annuncia.
- Carta letta in una volta: «3.800 passi su 10.000, 62 minuti alla bandierina, una tappa su tre».
- Giorno dello Storico: un bottone con la frase del suo fumetto. Grafico: una voce per barra, come oggi.
- Feste: fuoco sul titolo, sfondo nascosto. Interruttori, schede e scelte dicono stato e «selezionato».

## 12. Scelte del Designer (ribaltabili)
Orme rosse e non strada rossa · carta crema anche di notte · SF Rounded · Impostazioni a tutto schermo · minuti con stepper e non
cursore · Slo dorme dalle 22 · con due tappe restano panchina e fontana · splash con le tessere.

## 13. Slo e mondo, numeri di D2
**`slo.riv`** (263 KB, 4,7 MB di immagini aperte). Tavola `Slo`, macchina `Slo`, modello `Slo` (istanza `Base`), fondo trasparente.
- Tavola 560 × 560 unità = **280 × 280 punti** a scala 1. Piedi a **(140, 256)**: il riquadro va messo con l'angolo a
  `x piedi − 140·scala, y piedi − 256·scala`. Slo è alta circa 177; il salto di `esulta` resta dentro la tavola.
- L'ombra a terra è dentro `slo.riv`. Le zeta del sonno pure.

| Ingresso | Tipo | Che cosa fa |
|---|---|---|
| `luce` | numero 0 / 1 / 2 | giorno, sera, notte; sfuma in 0,6 s |
| `cammina` | sì/no | passo sul posto: **20,87 punti** di strada per ciclo di 0,6 s = **34,8 punti/s** |
| `corre` | sì/no | vale solo con `cammina`: 42,68 punti per ciclo di 0,433 s = **98,5 punti/s**, per i tratti lunghi all'apertura |
| `dorme` | sì/no | vince su `cammina`; testa bassa, respiro lento, zeta |
| `parla` | sì/no | muove la bocca sopra qualunque posa |
| `saluta` `esulta` `tocco` | scatti | 2,6 s, 2,1 s, 1,3 s; poi torna da sola allo stato degli interruttori |
| `annuisce` | scatto | si somma a quello che sta facendo |

- Le velocità valgono a scala 1 e si moltiplicano per la scala di Slo. La strada scorre a quella velocità finché l'interruttore è
  acceso; all'accensione e allo spegnimento sfuma in 0,24 s: accelerare e frenare la strada nello stesso tempo.
- Tratto corto (sotto 120 punti): `cammina`. Più lungo: `cammina` + `corre`. Oltre 400 punti: partire già a 400 dalla meta.
- Ogni comando può arrivare in qualunque momento, anche a metà di un'altra animazione. Uno scatto nuovo interrompe quello in corso.

**Mondo:** `mondo.json` ha tutte le posizioni in punti (x 0 = bordo sinistro dello schermo con Slo a casa, y 0 = linea dei piedi, negativo
in su); un esempio che lo legge è `fermi/mondo_d2.py`. Una luce tiene in memoria circa 18 MB; le tre luci pesano circa 1 MB su disco.
- **Pale:** girano attorno a `mulino` (x, y), un giro in 14 s. **Fiori:** ±2,2° attorno al loro perno in `perni`, periodo 3,4 s, sfasati.
- **Bandiera grande:** è già una stoffa ondulata, ferma va bene. Se la si fa ondeggiare: strisce verticali da 2 punti, x dall'asta,
  u = x / larghezza, dy = 3 · u^1,2 · sin(2π·x/70 − 2π·0,8·t).
- **Fumetto:** con `esulta` e con `dorme` sale di 16k (0,2 s) e poi torna: altrimenti copre la testa nel salto e le zeta.
- **Slo ferma** (widget, avvio, movimento ridotto): `slo/slo_<posa>_<luce>.png`, stessa tavola e stessi piedi di `slo.riv`; pose
  `ferma cammina saluta esulta felice dorme`.
- **Coriandoli:** `coriandoli/coriandolo_{rett,tondo}_{rosso,crema,verde,giallo}.png`, 3x, tela 18 × 18 punti col pezzo al centro.
- **Icona:** `icona/AppIcon.icon` prende il posto di `ios/App/AppIcon.icon`: un livello con Slo, fondo verde prato (chiara), cielo di
  notte (scura); colorata e trasparente le fa iOS. In più tre PNG 1024 senza trasparenza (`chiara`, `scura`, `colorata`).

Tutti i file di questo capitolo sono in `docs/design/T-039-neat-2/consegna/` (uguali a quelli in `/Volumes/SSD/Temp/NEAT/t039/`); si
rifanno con `sorgenti/`: `mondo_home.py` → `taglia_mondo.py`, `slo_sola.py` → `prova_slo.py` e `slo_ferme.py`, `icona.py`, `coriandoli.py`.
