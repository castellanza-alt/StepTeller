# T-041 M4 · Pezzo 3: Storico, «La strada fatta»

**Per il Developer. Pronto da costruire dopo il pezzo 1.** Cambia l'aspetto di `HistoryView`, `PageHeader`, `BarChart` e `SloTabs`; dati, conti e testi restano quelli.
Fermi `4-storico-*` in `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/`, 3 pixel per punto. **Immagini definitive in `consegna/pagine/`:** `storico-giorno|sera|notte`, WebP.
Punti su 393 × 852. Sugli altri telefoni **non si ingrandisce niente**: cambiano solo le larghezze. Tutto ciò che sta sopra le schede si sposta di `su` = zona sicura − 59, mai meno di −30 (SE).

## 1. SE: il giorno più vecchio ci sta intero
Oggi il passo tra i giorni è fisso a 52: su SE la striscia è larga 398 su 375 e il primo giorno resta tagliato. Da ora **il passo si adatta, il margine no**:

- `n` = parte intera di (L − 133) / 48 · `passo` = (L − 133) / n
- il giorno i sta a x 28 + passo · i; oggi sta sempre a L − 43. Il primo che si vede è **sempre a 28 dal bordo**.

| | n | passo | giorni che si vedono a riposo |
| --- | --- | --- | --- |
| SE, 375 | 5 | 48,4 | 6 + oggi |
| 393 | 5 | 52 | 6 + oggi, come adesso |
| Pro Max, 440 | 6 | 51,2 | 7 + oggi |

Con più giorni la striscia continua a sinistra con lo stesso passo e si apre ancorata a oggi. Scorrendo si ferma sempre su un giorno a x 28 (`scrollTargetBehavior`), così nessuno resta mai a metà.
Ogni giorno si tocca in un'area larga quanto il passo (almeno 48) e alta 130. Il minimo passa da 6 a **7 giorni prima di oggi**, per riempire Pro Max.

## 2. La testata, da y 0 a 372
| Pezzo | Dove e come |
| --- | --- |
| Paesaggio | immagine 440 × 266, centrata, fondo a y 262; ai lati si taglia. Ferma: non scorre coi giorni. Sopra, l'ombra dietro l'ora della Home |
| Tondo indietro | centro (38, 82), raggio 22, quello della Home |
| Titolo | targa oro della Home, Anton 27, da x 72, y 61, ruotata −4°. Si stringe fino a L − 88 |
| Prato | due verdi della Home; bordo bianco e nero da (0, 258) a (L, 236). In basso riga nera 3 a y 370 |
| Strada | onda y = 312 + 6 · sen(2π x / 208 + 2,4), larga 17 più bordo: è `ribbon` della Home. Rossa con le orme fino a oggi, poi crema. **Scorre coi giorni** |
| Giorno preso | gagliardetto rosso con la stella, asta 34 |
| Jolly | carta rossa 27 × 38 con la stella, ruotata 6° |
| Non preso | gagliardetto bianco floscio |
| Non se ne sa niente | solo un tondino bianco 9 col bordo. Prima del primo giorno noto la strada resta crema (`4-storico-vuoto`) |
| Oggi | la testina di Slo nel tondo bianco, raggio 20 |
| Nomi dei giorni | SF Rounded 15 `bold`, y 354. **Il giorno scelto ha la targhetta rossa** con la scritta bianca: sostituisce il riquadro tratteggiato |
| Fumetto | quello della Home, largo 259, fondo a y 236; con un giorno scelto a 250. Segue il giorno, mai a meno di 16 dai lati; la coda resta sul giorno |

## 3. Le schede, da y 384
Fondo pagina `#FFF6E3` giorno e **sera**, `#1B2C50` notte. Schede: carta `#FFFEF9` (notte sfumata `#EFE4CF` → `#DCCDB1`), bordo nero 2,6, angolo 12, ombra nera dritta 3. A 16 dai lati, 14 fra l'una e l'altra.

| Pezzo | Come |
| --- | --- |
| Serie, Serie più lunga | due schede affiancate, distanza 12. Titolo 15 `bold` al 75%, numero **Anton 43**: rosso la serie, nero il record |
| Prossimo Jolly | carta piccola 29 × 41, testo 18 `heavy` col numero rosso, «Jolly pronti» 15; 15 caselle alte 15, bordo 2 |
| Titoli di sezione | SF Rounded 20 `heavy`, 24 sopra e 9 sotto |
| Voci (`SloTabs`) | cornice a scheda alta 44, voce scelta su targa rossa `#C81B14` a quattro angoli storti, bianca. La targa scivola in 0,25 s. **Vale in tutta l'app** |
| Periodo | frecce in aree 44 × 44; quella che non si può usare al 30% |
| Totale | Anton 52, sotto 16 `bold` |
| Grafico | alto 150 più le lettere. Barra **rossa col retino se l'obiettivo è preso, bianca se no**, bordo 2,6 (1,5 nel mese). Mai il colore da solo: c'è la linea dell'obiettivo a puntini con la targhetta |
| Barra toccata | targa nera col valore in Anton 17, sopra la barra; la targhetta dell'obiettivo si nasconde, come oggi |
| Il tuo meglio | gagliardetto 54 × 62, numero Anton 50 rosso, sotto 17 `bold`. Senza dato «—» e gagliardetto bianco |

Rosso sulla carta di notte: `#A8120C`. In fondo la pagina sfuma nei 26 punti sopra la barra di iOS; quando scorre, sfuma nei 12 sotto l'ora e l'ora prende il colore della pagina.

## 4. Testo grande, movimento, accessibilità
- **Da AX1** (`-testo-grande`, `-testo-grande-giu`): Serie e record uno sotto l'altro, voci in colonna coi pallini, «Media al giorno» e valore su due righe. Titolo, strada e nomi dei giorni restano fissi:
  li ripetono fumetto e VoiceOver. Il fumetto si ferma a xLarge, come oggi, e cresce verso l'alto; se tocca il titolo, il titolo sparisce sotto.
- **Riduci movimento:** la strada scorre solo col dito; fumetto, targa delle voci e barre cambiano in dissolvenza 0,2 s. Altrimenti le barre salgono in 0,35 s, tutte insieme.
- **Aumenta contrasto:** via i retini, testi al 75% pieni.
- **VoiceOver:** ogni giorno è un pulsante e dice la frase del fumetto; il resto come oggi. Paesaggio, prato e strada nascosti.
- **Contrasti:** nomi dei giorni 6,0 di giorno, **4,5 di sera (al limite: non schiarire il prato)**, 12,3 di notte · giorno scelto 5,8 · rosso su carta 5,7, di notte almeno 4,9 · testi al 75% almeno 6,4 · titoli di notte 12,5.

## 5. Non provato
Niente nell'app. Da guardare lì: lo scorrimento che si ferma sui giorni e il fumetto che lo segue. **Nessun testo nuovo.** Sorgente: `m4_pezzi.py`.
