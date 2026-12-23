# T-043 · L'icona (Designer, 23/12/2026)

**Consiglio la B, il muso, senza ciglia.** Vale questo secondo giro, nato dai due esempi di William («Una cosa così»). Aspetta la sua scelta.
Tavole in `/Volumes/SSD/Temp/NEAT/t043/`: `3-proposte-decisa.png` e `4-decisa-a-grandezza-vera.png` (3 pixel per punto: a tutta larghezza su un iPhone da 393 punti
le icone sono a grandezza vera).

| | Che cosa si vede | A favore | Contro |
| --- | --- | --- | --- |
| **A. Cammina** | Slo sale su una roccia, piede alzato con la suola; una nuvola sola | è l'unica che dice «camminare» | a 29 punti viso e gambe diventano minuti |
| **B. Muso** | testa grande, guscio rosso in basso, linee di velocità su blu notte | a 29 punti si leggono occhio, guancia e guscio: non è più un uovo | il cammino lo suggeriscono solo le linee |
| **C. Insieme** | la testa della B sul corpo che cammina della A | ha viso e passo | a 29 punti il corpo si impasta; è la più piena |
| **B2. B con le ciglia** | la B con due ciglia | riprende Slo dell'app (D-055) | da piccola le ciglia allungano l'occhio e basta; un po' meno calma |

## Come sono fatte
- Tutto disegnato da noi a vettori (`decisa.py`), nessuna immagine dentro, nessun ricalco, nessun credito, nessuna scritta.
- Occhio pieno con la palpebra che scende appena (B e C), fessura sottile (A). Contorno nero di 30–44 unità su 1024. Retino, crema, rosso, blu.
- Dagli esempi cambiano: guscio ben visibile col bordo crema, bocca dentro la zona sicura, sfondo della A ridotto a cielo, una nuvola e una roccia.
- Pacchetti `.icon` a livelli: soggetto, sfondo disegnato, sfumatura. Bordi e angoli li mette iOS.
- Versioni chiara, scura, colorata e trasparente rese con `ictool`, lo strumento di Apple dentro Icon Composer. Il viola della colorata è un colore di prova: lo sceglie chi usa il telefono.

## Non provato
Su un telefono o in un simulatore. Icona di Natale non toccata. Dopo la scelta il pacchetto vincente va nell'app al posto di `AppIcon.icon`.

## Primo giro, superato
Muso tenero, spunta dal basso, mondo, bandierina: `icone.py`, tavole `1-` e `2-`. Provato e scartato anche il guscio dall'alto: da piccolo sembrava una ruota.

Sorgenti: `decisa.py` (usa i mattoni di `icone.py`), `tavole.py`. Il ramo parte da `design/T-041-mondo`.
