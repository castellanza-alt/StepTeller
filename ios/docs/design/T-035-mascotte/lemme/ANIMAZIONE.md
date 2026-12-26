# Lemme: pezzi, stadi e stati dell'animazione (T-035, quarto giro)

Proposta del Designer per il Developer. Vale sia per Rive sia per un'animazione scritta nell'app: la scelta è aperta.
I tempi sono una proposta di partenza, non provati su un telefono.

## File
- `svg/lemme-s1…s5-manga.svg` e `…-pastello.svg`: un file per stadio e per stile, tela 480×400, terra a y=330.
- `svg/lemme-s3-<stile>-anteprima.svg`: lo stadio 3 con il riposo che si muove (CSS), solo per farsi un'idea nel browser.
- `svg/lemme-stadi-<stile>.svg`: i cinque stadi insieme, da guardare. Non è da animare (gli id hanno il prefisso `s1-`…).
- `build_lemme.py`: genera tutto. Misure degli stadi e colori dei due stili sono in cima al file.

## Pezzi (uguali in tutti i file, stesso ordine dal fondo alla cima)
| Gruppo | Dentro | Perno per ruotare o scalare |
|---|---|---|
| `scia` | `scia-linea` (tratteggio) | nessuno: si anima il tratteggio |
| `ombra` | ellisse | centro |
| `corpo` | `corpo-base`, `corpo-orlo` (dallo stadio 4) | centro in basso |
| `guscio` | `guscio-base`, `guscio-spirale`, `guscio-disegno` (dallo stadio 4), `guscio-bordo` (stadio 5), `guscio-luce` | centro in basso, dove tocca il corpo |
| `testa` | `antenna-sx`, `antenna-dx` (ognuna `-stelo` e `-punta`), `testa-base`, `guance`, `occhi`, `palpebre`, `bocca` | centro in basso (il collo) |
| `occhio-sx`, `occhio-dx` | `-pupilla`, `-luce`, `-luce2` | centro della pupilla |
| `palpebra-sx`, `palpebra-dx` | copertura + linea dell'occhio chiuso; spente (`display="none"`) | si accendono per il battito e per il sonno |

I pezzi che a uno stadio non ci sono ancora restano nel file, spenti con `display="none"`: lo scheletro è lo stesso.

## Cosa cambia nel corpo a ogni stadio
| Stadio | Guscio | Antenne | Corpo |
|---|---|---|---|
| 1 neonata | piccolo, molle (rosa chiaro, bordo tratteggiato), un puntino al centro | due gemme, non ancora spuntate | corto, senza coda; la testa è più grande del guscio |
| 2 piccola | si indurisce (colore pieno), primo giro di spirale | spuntano, corte | spunta la coda |
| 3 ragazzina | quasi due giri | medie | più lungo |
| 4 giovane | due giri e mezzo, puntini chiari sul giro esterno | lunghe | orlo ondulato al piede |
| 5 adulta | più di tre giri, più puntini, bordo spesso all'apertura | le più lunghe | il più lungo; occhi un po' più piccoli rispetto alla testa |

## Ingressi della macchina a stati
- `stadio` (numero, 1–5): quale corpo mostrare.
- `umore` (numero): 0 giù di morale, 1 normale, 2 contenta. Lo decide l'app (indietro, in linea, avanti rispetto all'ora).
- `notte` (sì/no).
- `avanzamento` (numero, 0–1): passi ÷ obiettivo di oggi. Muove Lemme lungo la strada e allunga la scia.
- Scatti: `saluto`, `passiSaliti`, `festa`, `stadioSu`, `stadioGiu`.

## Stati
| Stato | Cosa si muove | Quanto dura | Da cosa parte |
|---|---|---|---|
| **Riposo** | Guscio che si gonfia del 3% e torna (respiro). Testa su e giù di 2–3 punti. Antenne che oscillano di ±6°, sfasate. Battito di ciglia: palpebre accese per 0,15 s. | Ciclo: respiro 3,2 s; ciglia ogni 4–6 s, a caso | Stato di base, `umore` = 1 |
| **Contenta** | Come il riposo, più: antenne dritte e aperte (+10°), bocca più larga, guance più grandi del 15%, piccolo rimbalzo della testa ogni 2 s. | Ciclo 2 s | `umore` = 2 |
| **Giù di morale** | Antenne piegate in avanti di 35°, testa più bassa di 6 punti, palpebre a metà, bocca dritta, respiro più lento. Ogni tanto una nuvoletta di sospiro. Niente lacrime. Guarda verso chi usa l'app, non a terra. | Ciclo 4,5 s; sospiro ogni 8–10 s | `umore` = 0 |
| **Saluto** | Esce la testa dal guscio (da scala 0,6 a 1 con un piccolo rimbalzo), le antenne si srotolano una dopo l'altra, un battito di ciglia, poi l'antenna destra fa due cenni. | 1,2 s, una volta | Scatto `saluto`, all'apertura dell'app |
| **Cammina** | Il corpo si allunga del 6% e si riaccorcia (un'onda da coda a testa), il guscio dondola di ±3°, il tratteggio della scia scorre all'indietro, Lemme avanza lungo la strada fino al nuovo `avanzamento`. | 0,8 s per onda; da 2 a 4 onde secondo quanti passi sono arrivati | Scatto `passiSaliti`, quando i passi letti sono più di prima |
| **Festa** | Salto corto (il corpo si schiaccia, poi su di 14 punti), guscio che fa un giro completo su sé stesso, occhi chiusi a mezzaluna, 6–8 scintille attorno, la scia si illumina tutta di rosso. Poi torna a Contenta. | 1,8 s, una volta | Scatto `festa`, la prima volta che `avanzamento` arriva a 1 nella giornata |
| **Dorme** | Testa dentro il guscio per metà, palpebre accese, antenne abbassate, respiro lento e più ampio (5%), una «z» piccola ogni respiro. Niente scia in movimento. | Ciclo 5 s | `notte` = sì. Se si tocca: apre un occhio, 0,6 s, poi torna a dormire |
| **Stadio in su** | Lemme rientra nel guscio (0,3 s), il guscio trema e si gonfia fino alla misura nuova mentre la spirale si allunga di un giro (0,8 s), Lemme esce con il corpo nuovo: antenne più lunghe, pezzi nuovi che compaiono (0,5 s). Poi una piccola festa. | 1,6 s + festa corta | Scatto `stadioSu`, alla prima apertura della mattina |
| **Stadio in giù** | Lemme sbadiglia, rientra nel guscio piano (0,5 s), il guscio si fa più piccolo e la spirale si accorcia di un giro senza tremare (0,8 s), esce con il corpo dello stadio prima e fa un battito di ciglia. Nessun suono triste, nessun segno rosso. | 1,8 s | Scatto `stadioGiu`, alla prima apertura della mattina |

## Passaggi
- Riposo, Contenta e Giù di morale si scambiano in dissolvenza di 0,4 s quando cambia `umore`.
- Saluto, Cammina, Festa e i cambi di stadio si suonano una volta e poi tornano allo stato dato da `umore` (o a Dorme se `notte`).
- Di notte gli scatti `passiSaliti` e `festa` non svegliano Lemme: restano per la mattina.
- I cambi di stadio hanno la precedenza su Saluto: la mattina si vede prima il cambio, poi il saluto corto.
- Con «Riduci movimento» attivo: niente salti né giri, solo dissolvenze tra le pose.

## Il camminare: come si vede
- **La scia è la barra di oggi.** Sotto Lemme c'è una linea: parte dal bordo sinistro e finisce a una bandierina a destra. Lemme sta nel punto `avanzamento`; dietro di lei la scia è piena, davanti è tratteggiata. Non serve un'altra barra.
- **Il passo.** Quando arrivano passi nuovi, Lemme fa strada davvero: avanza sulla linea con l'onda del corpo.
- **La strada fatta.** A obiettivo raggiunto tocca la bandierina e parte la festa. La mattina dopo riparte da sinistra.

## Quando decresce
«Lemme ha posato un giro di guscio per viaggiare leggera: lo rifà camminando.» Rientra, esce più piccola e serena.
Le lumache ritirano davvero le antenne e il corpo quando riposano: è un gesto loro, non una punizione. Mai sotto lo stadio 1.
