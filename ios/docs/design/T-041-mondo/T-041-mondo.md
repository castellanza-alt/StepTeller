# T-041, la Home nel mondo illustrato (D-062)

Ramo `design/T-041-mondo`. Le immagini del video di William e tutto ciò che ne deriva restano sull'SSD
(`/Volumes/SSD/Temp/NEAT/t041/`): qui ci sono solo i sorgenti e le misure.

## M1. La testa nuova e un fermo della Home

Consegne: `M1-testa.png` (oggi e nuova: ferma, cammina, parla, occhi chiusi), `M1-home.png` (1179 × 2556).

**La testa.** Larga 805 e alta 614 pixel dell'immagine di William, rapporto 1,31 (oggi 708 × 632, 1,12). La nuca sporge
indietro di 96 pixel, la cima scende di 25, il mento resta piccolo e poco avanti. Occhi, ciglia e bocca sono gli stessi
pezzi, fermi nello stesso punto; le guance seguono la pelle e la vicina si allarga appena. Il bordo è ridisegnato
(tratto 12,5) e le due pieghe del collo spariscono: ora il mento chiude da solo sopra il corpo.
Perni e movimenti di `slo.riv` non cambiano: per portarla nell'app basta sostituire il pezzo `testa` nelle tre luci.

**La Home.** Su 393 × 852: barra y 52–98; Slo alta circa 165, piedi a y 601, x 112; fumetto col fondo a y 425; numero 72 pt,
linea y 734, bottone y 780–828 (48 di altezza). Il fumetto è carta piena col bordo nero: su uno sfondo fitto è l'unico modo
perché si legga. I comandi sono ridisegnati, non presi dal video.

**Limiti.** Il paesaggio è ingrandito 1,6 volte dal video e si vede morbido accanto a Slo; la bandierina della tappa è
dentro la striscia. Non toccati `slo.riv`, `primo-avvio.riv`, `slo-entrata.riv`.

Sorgenti: `testa.py` (sagoma e pezzi nelle tre luci), `figura.py` (Slo), `comandi.py` (barra, pannello, fumetto), `fermo.py`.
