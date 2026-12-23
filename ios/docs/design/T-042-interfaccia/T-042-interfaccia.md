# T-042, l'interfaccia a fumetto (D-063)

**Per il Developer. I2 consegnata il 23/12/2026**, allineata a D-064 lo stesso giorno. Strada **B, onde larghe**, dappertutto (William).
I movimenti si giudicano nell'app, senza video (Director). I testi (`T-042-testi.md`, su `main`) aspettano ancora il sì di William.
Immagini in `/Volumes/SSD/Temp/NEAT/t042/I2-*.png`, 3 pixel per punto. Unità: punti su 393 × 852; `u` = larghezza / 393.

> **Fermi e testi.** Con le parole nuove ci sono solo 02 e 03. **Il 07 è superato.** Gli altri valgono per misure, colori e stati, non per le scritte
> con «Capitolo» o col nome di un posto.

## 1. Tappe e scritte (D-064)
- **Sempre tre tappe:** 1/4, 1/2 e 3/4, più casa a 0 e bandierina a 1, qualunque sia l'obiettivo, anche sotto 4.000.
- **Nella striscia sempre cinque disegni piccoli,** senza scritte: casa, treno, ponte, tempio, bandiera. Nessun testo li nomina, nemmeno VoiceOver.
- **Riga rossa sotto i giorni:** quanta strada è fatta, secondo la tabella di `T-042-testi.md`. Corpo 14, tutto maiuscolo.
  La più lunga è «Quasi a tre quarti»: 133 punti di targhetta, su 245 disponibili. Cambia insieme alla strada, in dissolvenza (0,2 s).

## 2. Caratteri
Titolo, Jolly, numero e nastri usano caratteri con licenza **SIL Open Font License**, libera per le app; il testo della licenza va incluso.
Sono in `ios/App/Fonts` su `main` e su questo ramo, ma **T-039 li ha tolti dal ramo dell'app**: vanno rimessi. Fumetto di Slo: resta SF Rounded, di sistema.

| Lingue | Carattere |
| --- | --- |
| it, en, de, fr, es, pt-BR | Anton |
| ja | Dela Gothic One |
| ko | Black Han Sans |
| zh-Hans, zh-Hant | Noto Sans SC Black, Noto Sans TC Black |

- **Cifre sempre in Anton.** Nei quattro file asiatici, ridotti ai segni che servivano, mancano «0», «2» e «.»: «目標 20.000» uscirebbe rotto.
- Ogni scritta nuova in ja, ko, zh richiede di rifare quei file ridotti. Segno mancante: carattere di sistema, peso massimo.
- Le lingue sono dieci; il finlandese non c'è. Le frasi nuove di Slo e della Home per ora sono solo in italiano.

## 3. Larghezze misurate (punti, senza bordo né margini)
- Numero a 80: «5.053» 177, «12.480» 203, «20.000» 216, «100.240» 243.
- «Passi di oggi» a 27: il più lungo è il tedesco «HEUTIGE SCHRITTE», 175; l'italiano 134.
- Jolly a 18,5, senza il numero: «COMODINES» 79, «おまもり» 74, «JOLLY» 41.
- «Obiettivo raggiunto» a 12,5: italiano 96, il più lungo; spagnolo 94.
- «Su 20.000» a 14,5: al massimo 130, in giapponese e cinese, coi segni mancanti contati; con le cifre in Anton è meno.

## 4. Contrasto, calcolato sui colori pieni
Soglie: 4,5 per il testo, 3 per testo grande e segni.

| Coppia | Giorno | Sera | Notte |
| --- | --- | --- | --- |
| parte fatta (rosso) contro parte da fare | 4,16 | 3,87 | 3,01 |
| rosso della strada contro il prato in basso | 1,49 | 1,13 | 2,69 |
| contorno nero contro il prato in basso | 6,02 | 4,55 | **1,50** |

| Scritta | Contrasto | Esito |
| --- | --- | --- |
| nero su carta (nastri) | 18,2 | bene |
| bianco su rosso (riga sotto i giorni) | 5,8 | bene |
| bianco su giallo, su arancio | 1,8 | regge solo per il bordo nero (18,4): **bordo obbligatorio**, mai toglierlo |
| bianco su Jolly grigio | 3,4 | bene col bordo nero |

- Il rosso non si stacca dal prato da solo: lo separa il contorno nero, che di notte sparisce. **Di notte serve un filo chiaro fuori dal nero**
  (`#C9D1EA`, 2 punti, 8,1 sul prato): c'è nel fermo 06.
- La parte fatta non si riconosce solo dal colore: ha anche le orme e le stelle.
- **Ora e batteria sul cielo:** con l'ombra di I1 il bianco scendeva a 1,4 sopra nuvole e neve. Ombra nuova: `#051233` al 58%, piena fino a
  12 punti sopra la fine della zona sicura (SE: fino a 20), poi a zero in 46 punti. Peggiore misurato: 4,6.
- Retino del numero: il grigio più scuro (`#A9ACB8`) contro il bordo nero fa 8,1. Titolo, Jolly e tondi hanno fondo e bordo propri: il paesaggio non conta.

## 5. Misure
**Regola.** Il pannello sta attaccato al fondo e l'alto alla zona sicura; tutto si scala con `u`. In mezzo cresce il paesaggio.
Le quote qui sotto sono su 393 × 852.

| Pezzo | Dove |
| --- | --- |
| Piedi di Slo | y 631, x 112; testa a y 444; Slo 6% più grande che in T-041 |
| Bordo del pannello | da (0, 669) a (393, 641), bianco 7 con nero 3 per lato |
| Numero | base a (22, 729), corpo 80, ruotato −4°, inclinato −6°; bordo nero 9 |
| «PASSI» | 14 dopo il numero, 34 sopra la base, corpo 27 |
| Nastro «su 10.000» | sotto «PASSI», corpo 14,5 |
| Strada | larga 17, più 2,5 di nero per lato, lunga 346; ombra 4 più in basso |
| Nastro dei minuti | (24, 812), corpo 12,5, ruotato −1,5° |
| Titolo | (20, 70), −5°; giorni corpo 29, riga rossa corpo 14 |
| Jolly | (23, 146), −4°, corpo 18,5 |
| Storico, Impostazioni | centri (303, 82) e (355, 78), diametro 44 |

**Punti della strada** (curva liscia che passa per questi): (28, 784) (68, 792) (112, 782) (154, 770) (198, 780) (240, 794) (282, 786) (320, 766) (358, 758).
Le posizioni si misurano **sulla lunghezza della curva**, non su x:
0 → (28, 784) · 1/4 → (112, 782) · 1/2 → (195, 779) · 3/4 → (278, 788) · 1 → (358, 758).

**SE** (375 × 667, u 0,954): il pannello scende di 11, la barra dell'ora è alta 20, il fumetto ha al massimo tre righe. I tondi si disegnano a 42
ma **la zona di tocco resta 44 × 44**. **Pro Max** (440 × 956, u 1,12): stesse regole.

**Cifre.** Corpo 80 finché il numero è largo al massimo 200; oltre, si rimpicciolisce per starci («20.000» a 74, «100.240» a 66). Così il
nastro non tocca mai la bandiera. «PASSI» si rimpicciolisce per lasciare 16 punti a destra.

## 6. Stati della strada
| Stato | Che cosa si vede | Fermo |
| --- | --- | --- |
| 0 passi | strada crema tratteggiata, casa accesa, testina di Slo sulla casa, gli altri posti grigi | 01 |
| tra due tappe | rosso con le orme fino alla testina; stelle sui posti presi, cerchio bianco sugli altri | 02 |
| tappa appena presa | il posto si colora, la testina è sopra la stella | 03 |
| obiettivo | tutta rossa, stella alla base dell'asta, testina ferma a 0,925 accanto alla bandiera; nastro rosso «Obiettivo raggiunto!» | 04 |
| oltre | la strada non si allunga: crescono il numero e la frase di Slo | 05, 08 |
| Slo dorme (22:30) | strada con filo chiaro, «Zzz», occhi chiusi; dopo mezzanotte Slo è sveglia | 06 |
| guardato altrove | «Torna da Slo» | 12 |

La bandiera è sempre a colori: la meta si vede dal primo passo. Senza lettura di Salute: numero e testina assenti, strada tutta grigia, mai uno 0 non vero.

**«Torna da Slo»:** compare solo quando ci si è allontanati col dito, al posto di Slo e del fumetto. 184 × 50, a x 16, 14 punti sopra la linea dei piedi;
freccia, testina, scritta corpo 18. Entra ed esce in 0,15 s in dissolvenza. La striscia in basso non si tocca e resta dov'è.
Con VoiceOver «Guarda avanti» resta come azione su Slo.

## 7. Movimenti
| Movimento | Come |
| --- | --- |
| La strada si riempie | insieme alla camminata di Slo: stesso inizio (0,35 s), stessa durata, stessa curva. Va dall'ultima posizione vista a quella di oggi, anche se nel mondo Slo parte più avanti (`longestWalk`) |
| La testina avanza | sul bordo del rosso, sempre dritta, sale e scende di 1,5 a ogni passo |
| Le orme | compaiono una alla volta sotto la testina, 0,12 s |
| La stella scatta | quando la testina passa sul posto: da 0 a 1,35 a 1 in 0,35 s; il posto passa da grigio a colore in 0,2 s e salta di 4; vibrazione leggera |
| La bandiera | ferma finché l'obiettivo manca. All'arrivo sale di 6 e torna in 0,4 s, poi sventola piano: un'onda ogni 1,8 s |
| Il numero | conta insieme alla strada |

**Riduci movimento:** niente camminata, onda, salti o conto. Strada, stelle, testina e numero passano al valore nuovo con una dissolvenza di 0,3 s; la vibrazione resta.
Più tappe prese insieme: scattano una dopo l'altra mentre la testina passa, con una vibrazione sola.

## 8. Testo grande e lingue
- **Fino a xxxL:** la composizione resta quella; i nastri crescono al massimo del 20%.
- **Da AX1** (fermo 11): via inclinazione, retino e caratteri stretti. SF Rounded dritto, corpo 28 ad AX2, su una carta sola con «su 10.000» e i minuti.
  In alto due targhe, «22» e «3». La riga rossa non si vede, la legge VoiceOver. Resta Anton solo nel numero. Il pannello comincia a y 542 e Slo sale con lui.
- **Aumenta contrasto:** niente retino. **Testo in grassetto:** i caratteri sono già al massimo.
- **ja, ko, zh:** sotto i 20 punti il carattere di sistema in peso massimo, perché quello di marca si impasta; bordo al massimo 16% del corpo (fermo 14).
- **Scritte lunghe:** titolo al massimo 245, nastri al massimo 340; poi si rimpiccioliscono fino a 0,75. Tedesco provato nel fermo 13 con parole mie, da tradurre davvero.
- VoiceOver: una sola voce per numero, obiettivo, minuti e tappe, come oggi; la striscia è nascosta.

**Luna (T-041):** ferma sullo schermo a (330, 128), non scorre col cielo. Dove Slo sta più in alto (SE, testo grande) il monte sale e la luna non si disegna.

## 9. Non provato
Coreano e cinese nel disegno, francese e spagnolo, AX su SE, movimenti (nell'app).
La frase del fermo 14 in giapponese è un segnaposto. «BANDIERINA!» è un testo da far vedere a William.

Sorgenti: `fumetto.py` (comandi), `stati.py` (fermi I2), `fermi.py` (fermi I1), `misure.py` (§3 e §4).
