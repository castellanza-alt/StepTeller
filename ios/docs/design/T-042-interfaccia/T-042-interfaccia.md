# T-042, l'interfaccia a fumetto (D-063)

**I1:** consegnata; il 23/12/2026 William ha scelto la **strada B, onde larghe**, dappertutto.
**I2: iniziata, ferma sui disegni della strada.** Aspetta il sì del Director al §1. Misure nel §2, §3 e §4 già valide.

## 1. I cinque posti e le tappe vere (proposta, da confermare)
Il modello (`Road.swift`) ha le stesse posizioni dei fermi, ma nomi diversi; sotto i 4.000 passi ha una tappa in meno.

| Punto della strada | Oggi nell'app | Proposta |
| --- | --- | --- |
| 0 | casa | casa |
| 1/4 | panchina | ferrovia |
| 1/2 | fontana | ponte |
| 3/4 | ponte | tempio |
| 1 | bandierina | bandierina |
| obiettivo sotto 4.000: 1/3 e 2/3 | panchina, fontana | ferrovia, ponte (il tempio resta paesaggio, senza tappa) |

- Nessun dato nuovo: posizioni e passi restano del modello. Il «capitolo» è l'ultimo posto raggiunto (`lastPlace`).
- Conseguenze: frasi di Slo coi nomi dei posti (William), `SloTests`, «Lo vedo!» anche per il tempio. Lo Storico ricalcola i giorni
  passati: a 3/4 direbbe «fino al tempio» invece di «fino al ponte».
- Nel fermo I1 Slo diceva «Metà strada! Ora il ponte.»: col modello dice già «Il ponte! Siamo a metà strada.»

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
- «Su 20.000» a 14,5: al massimo 130, in giapponese e cinese (col segno mancante contato: da rimisurare con le cifre in Anton).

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
| bianco su rosso (capitolo) | 5,8 | bene |
| bianco su giallo, su arancio | 1,8 | regge solo per il bordo nero (18,4): **bordo obbligatorio**, mai toglierlo |
| bianco su Jolly grigio | 3,4 | bene col bordo nero |

- Il rosso non si stacca dal prato da solo: lo separa il contorno nero, che di notte sparisce. **Di notte serve un filo chiaro fuori dal nero**
  (`#C9D1EA`, 8,1 sul prato), da provare nel disegno.
- La parte fatta non si riconosce solo dal colore: ha anche le orme e le stelle.
- Non misurato: il paesaggio dietro titolo e tondi, e il retino.

## 5. Mancano
Strada B nei cinque stati e da 3.000 a 20.000 passi, posizioni in punti, SE e Pro Max, testo grande, scritte lunghe nel disegno, movimenti e
Riduci movimento, «Torna da Slo», notte alle 22:30 (il fermo alle 03:55 non vale: dopo mezzanotte Slo è sveglia). Video solo dopo il via del Director.

Fermi I1 in `/Volumes/SSD/Temp/NEAT/t042/`. Sorgenti: `fumetto.py` (comandi), `fermi.py` (schermate), `misure.py` (§3 e §4).
