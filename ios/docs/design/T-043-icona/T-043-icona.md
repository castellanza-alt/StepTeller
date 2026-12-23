# T-043 · Quattro proposte per l'icona (Designer, 23/12/2026)

**Consiglio la A, il muso.** Aspetta la scelta di William. Tavole in `/Volumes/SSD/Temp/NEAT/t043/`: `1-proposte.png` e `2-a-grandezza-vera.png`
(3 pixel per punto: a tutta larghezza su un iPhone da 393 punti le icone sono a grandezza vera).

| | Che cosa si vede | A favore | Contro |
| --- | --- | --- | --- |
| **A. Muso** | il viso di Slo che ride, rosso coi raggi della festa | a 29 punti si leggono ancora occhi e sorriso; il rosso è quello del guscio e dei pulsanti; tiene in tutte le versioni | è la strada più classica |
| **B. Spunta** | Slo sale dal bordo e guarda in su, sul blu | la più curiosa, molto pulita | a 29 punti restano una cupola e due occhi: chi non conosce Slo non capisce che è una tartaruga |
| **C. Mondo** | Slo intera davanti al monte | racconta l'app e si vede il guscio | a 29 punti il viso si perde; è la più piena, e William ha già scartato un'icona «troppo confusa» |
| **D. Bandierina** | la bandierina a scacchi della Home, su oro | si legge benissimo piccola, dice «obiettivo» | senza Slo può sembrare un'app di corse |

**Provato e scartato:** il guscio rosso visto dall'alto. Da piccolo sembrava una ruota o un pallone.

## Come sono fatte
- Testa di oggi (D-062), disegno vettoriale per il resto. Nessun credito, nessun acquisto, nessuna scritta.
- Quattro pacchetti `.icon` a livelli, `A-muso` … `D-bandierina`: soggetto, sfondo disegnato, sfumatura. Senza vetro sul soggetto. Bordi e angoli li mette iOS.
- Attorno a Slo il contorno nero è più spesso che nell'app, 13–16 pixel su 1024 in più: quello normale a 29 punti sparisce.
- Nella A il collo è tolto e il mento chiuso con un contorno nuovo.
- **Versioni** chiara, scura, colorata e trasparente: rese con `ictool`, lo strumento di Apple dentro Icon Composer, non simulate. Nella colorata il viola è solo il colore di
  prova: lo sceglie chi usa il telefono.

## Non provato
Su un telefono o in un simulatore. Icona di Natale non toccata. Dopo la scelta: rifinitura della vincente, poi il pacchetto va nell'app al posto di `AppIcon.icon`.

Sorgenti: `icone.py` (pacchetti e rese), `tavole.py`. Usano i pezzi di Slo di `T-041-mondo`: per questo il ramo parte da `design/T-041-mondo`.
