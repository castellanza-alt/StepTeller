# T-041 M4 · Pezzo 1: il pulsante a targa (D-065)

**Per il Developer. Pronto da costruire, da solo.** Prende il posto di `RedButton` e `GlossStyle` in tutta l'app. Nessuna immagine: si disegna con
`ComicPen`, come le targhe della Home. Fermo: `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/1-pulsante.png`. Punti su 393 di larghezza, per `u` = larghezza / 393.

## Forma
Riquadro 345 × 58, a 24 dai lati. `w` e `h` sono larghezza e altezza: la forma vale per ogni misura.

| Strato, dal fondo | Come |
| --- | --- |
| Schizzi d'inchiostro | `blot(8, h−6, 17, seed 21)` e `blot(w−9, 8, 18, seed 24)`, neri |
| Ombra dura | la targa spostata di (0, 6), nera, bordo 3 |
| Targa | (5, 6) (w+2, 0) (w−11, h−3) (−4, h+1); sfumatura da `#F0372B` in alto a `#CF1C14` in basso |
| Retino | puntini `#9E0F0A`, passo 4,6, forza 0,40, da 0 a 62 |
| Bordo | nero, 3,2 |
| Filo di luce | da (12, 8,5) a (0,34·w, 6), bianco 55%, spesso 2,4 |
| Scritta | Anton 27, maiuscola, bianca, bordo nero 6,5; centrata, base a h/2 + 0,4 del corpo |

- **Zona di tocco:** tutto il riquadro più l'ombra, 345 × 64. Mai sotto 44, anche su SE.
- **Distanza dal fondo:** 32 fino al bordo basso dell'ombra sugli iPhone alti, 20 su SE.
- `height: 52` («Apri Impostazioni» nella scheda di Salute): stessa forma con h 52 e corpo 24, larga quanto la scheda meno 16 per lato.

## Stati
| Stato | Come |
| --- | --- |
| Premuto | la targa scende di 5, l'ombra resta ferma; colore pieno `#B5160F`. Giù in 0,08 s, su in 0,25 s con un piccolo rimbalzo. Vibrazione leggera |
| Spento | grigio `#C9C4BB`, bordo 3, scritta `#6B6660` senza bordo; via ombra, schizzi, retino e luce. Passa ad acceso in 0,2 s |
| Secondario | fondo carta `#FFFEF9`, scritta nera senza bordo, niente retino né luce; ombra e schizzi restano |

Resta la protezione di 0,6 s dal secondo tocco. Nessuno stato di attesa: oggi non serve.

## Testo grande, contrasto, movimento
- **Fino a xxxL** la scritta resta 27. **Da AX1:** SF Rounded `heavy` 28, senza maiuscole forzate e senza bordo, altezza minima 78, rosso pieno `#C81B14`,
  via retino, schizzi e luce. Angoli quasi dritti: (3, 3) (w, 0) (w−8, h−2) (−1, h). Va a capo su due righe, mai tagliata.
- **Aumenta contrasto:** rosso pieno `#C81B14`, niente retino.
- **Riduci movimento:** da premuto cambia solo il colore, non si sposta.
- **VoiceOver:** legge la scritta normale, non quella maiuscola. Spento: «non disponibile», come fa iOS da solo.
- **Giorno, sera, notte:** uguale.

| Contrasto | Valore | Soglia |
| --- | --- | --- |
| bianco sul rosso, in alto e in basso | 4,0 e 5,5 | 3, testo grande |
| bianco sul rosso pieno (AX, contrasto) | 5,8 | 4,5 |
| nero su carta | 18,2 | 4,5 |
| scritta spenta | 3,3 | nessuna, è spento |

Di notte ombra e bordo neri quasi spariscono sul prato blu (1,5), ma il rosso si stacca (2,6) e la scritta porta da sola: non serve il filo chiaro della strada.

## Testi lunghi
Spazio per la scritta: `w` − 48, cioè 297. A corpo 27:

| Lingua | La più lunga | Larga |
| --- | --- | --- |
| it | Partiamo da 10.000 | 209 |
| en · de · fr · es | «Let's start from 10,000» · «Starten wir mit 10.000» · «Faisons connaissance» · «Empecemos con 10.000» | 255 · 247 · 235 · 245 |
| pt-BR | Vamos começar com 10.000 | 301 |
| ja · ko · zh | stessa frase | 312 · 291 · 204 |

**Le parole straniere sono mie, solo per misurare:** le frasi nuove esistono ancora solo in italiano. Regole:
1. Se non ci sta si stringe, fino a corpo 20 (bastano 401 punti di scritta a corpo 27).
2. Oltre, due righe a corpo 20 e altezza 72. Mai puntini.
3. ja, ko, zh: caratteri della tabella di T-042 §2, bordo al massimo 16% del corpo. I tre file ridotti vanno rifatti coi segni nuovi dopo le traduzioni.

## Dove va
Tutti i `RedButton` di oggi: feste, scheda di Salute, primo avvio. La forma secondaria oggi non ha un posto suo: si usa solo dove lo dice un pezzo.
Le forme piccole (schede, tondi − e +) arrivano coi pezzi 3 e 4. **Non provato nell'app.**
