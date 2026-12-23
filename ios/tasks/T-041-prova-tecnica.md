# T-041 · Prova tecnica del mondo illustrato (Developer, 23/12/2026)

**Conclusione.** La strada illustrata a pezzi regge: 60 aggiornamenti al secondo, nessun pezzo mancante, apertura uguale a oggi. Costa circa 100 MB di memoria in più a 3x, 20 a 2x.
**Da provare su un iPhone vero prima di decidere il formato:** il Simulatore non dice i 60 fotogrammi di un telefono, né la sua memoria grafica, né i suoi tempi di lettura.

## Che cosa c'è
Ramo `task/T-041-prova`, solo Debug: `App/Slo/PaintedRoad.swift` e gli agganci in `RoadWorld.swift`. Strada di 6 schermi, 5 piani a velocità diverse, pezzi larghi 267 pt. In memoria i pezzi sullo
schermo più uno per lato; si leggono fuori dal filo principale. Al cambio di luce si preparano tutti e si scambiano insieme. Con poca memoria restano solo quelli visibili.
- `-stepteller.debugMondo <cartella>` mette il mondo illustrato al posto di quello di oggi; `-stepteller.debugMondoGiro <nome>` fa il giro e scrive i numeri.
- Le immagini sono fuori dal repo, in `/Volumes/SSD/Temp/NEAT/t041/prova-dev/`. I ritagli tra i piani sono grossolani, fatti solo per misurare.
- Mancano tappe, bandierina e impronte: il costo vero sarà un po' più alto.

## Numeri (Simulatore, iPhone; Debug ottimizzato)
Giri fatti senza altri lavori pesanti, carico prima e dopo ogni giro tra 2,6 e 6,8. Un giro disturbato è stato scartato e rifatto; quelli delle 11:53 buttati.

| | Oggi (3 giri) | HEIC 3x (3) | WebP 3x (1) | JPEG 3x (1) | HEIC 2x (1) |
| --- | --- | --- | --- | --- | --- |
| Aggiornamenti al secondo, Slo corre 24 s | 59–60 | 60 | 60 | 60 | 60 |
| Memoria massima mentre corre | 77 MB | 172–180 | 103 | 172 | 97 |
| Memoria massima al cambio di luce | 72–90 MB | 246–252 | 143 | 247 | 121 |
| Immagini aperte, contate a mano | – | 69 MB | 69 | 69 | 31 |
| Lettura di un pezzo, mediana (sul Mac) | – | 8 ms | 7 | 5 | 6 |
| Pezzi mancanti sullo schermo | – | 0 | 0 | 0 | 0 |

- Nessun pezzo mancante nemmeno attraversando i 6 schermi in 1,6 s, avanti e indietro.
- Gli «aggiornamenti» sono quelli del filo principale: scheda grafica e filo di Rive non si vedono.
  In un giro intero (circa un minuto) la strada illustrata ne ha saltati da 0 a 2; quella di oggi 7, 86, 23 nei tre giri.
- A parità di immagini aperte, WebP pesa meno di HEIC nel conto di iOS. È un giro solo: da confermare sul telefono.

**Apertura**, 8 volte per caso, alternate: primo fotogramma, mediana, 1,88 s oggi, 1,77 HEIC 3x, 1,81 WebP, 1,79 HEIC 2x, 1,93 caricando subito i pezzi. Il mondo è intero insieme al primo fotogramma, al
peggio 55 ms dopo. Qualche apertura lenta (fino a 3,1 s; 4,7 e 5,4 s in due giri HEIC) capita in tutti i casi, oggi compreso. Qui il carico era alto all'inizio (65, appena acceso il Simulatore) e 13 alla fine.

**Peso del tratto di prova** (1335 pt, 5 piani):

| | Giorno | Giorno, sera e notte | Fedeltà del piano case (dB, più è alto meglio è) |
| --- | --- | --- | --- |
| HEIC 3x, qualità 0,6 | 3,0 MB | 8,3 MB | 35,2 |
| HEIC 3x, qualità 0,45 | 2,4 | 6,5 | 34,0 |
| WebP 3x, qualità 80 | 2,5 | 6,9 | 33,9 |
| JPEG 3x, qualità 0,7 + ritaglio a parte | 5,4 | 15,2 | – |
| HEIC 2x, qualità 0,6 | 1,7 | 4,7 | non misurata |

A pari fedeltà HEIC e WebP pesano uguale; JPEG il doppio. **Tutta la strada del Designer, stima dalle sue misure:** HEIC 3x 9,6 MB
per le tre luci, WebP 3x 8,3, HEIC 2x 5,4, JPEG 18. L'app per dispositivo oggi pesa 29 MB, non compressa.

## Il piano delle immagini (`M3-immagini.md`, `8fa8aea`): va bene, con queste richieste
Piani, velocità e larghezze vanno bene per il caricamento a pezzi. I pezzi li taglio io con uno script: dal Designer serve **un PNG intero per piano**, trasparente, già unito.

**Da cambiare prima di generare**
1. **Cielo più alto: da y −60, non da 0.** Oggi i piedi di Slo su iPhone e Pro Max stanno a circa 643–646, non a 601: in alto mancano una quarantina di punti. Nella prova si vede.
2. **Strada e muro fino a y 815, non 720**, oppure un pannello che copre tutto il fondo. Oggi ai lati e sotto la scheda si vede una fascia vuota. Dipende da T-042.
3. **Margine ai due capi.** Col dito si va oltre casa di 100 pt e oltre l'arrivo di 60: ogni piano va allungato di 100 e 60 per la sua velocità (strada +160, case +130, colline +70, monte +32, cielo +16).
   Oggi la vista passa l'arrivo di altri 131 pt: nella Home nuova la fermo all'arrivo.
4. **Niente magenta sotto le parti trasparenti.** Tolto il fondo, il colore del bordo va esteso sotto il trasparente, altrimenti la compressione lascia un filo rosa.

**Da sapere**
- Bastano 3 pixel per punto, non 3,37. Per cielo, monte e colline ne bastano 2: sul tratto di prova, ingrandito 4 volte, 3x e 2x a occhio quasi non si distinguono. Meglio consegnare tutto a 3x e ridurre dopo.
- Sera e notte: file già pronti per ogni piano, con le finestre accese disegnate dentro. Luci che tremano, acqua, petali e treno: pezzi piccoli a parte.
- Fronde davanti: pezzi singoli, non una striscia, e mai sopra il fumetto o i comandi.
- Il formato si sceglie dopo, sul telefono: con i PNG come originali non si rifà niente.

## Per la Home vera
- Le immagini vanno solo nell'app: la cartella `Shared/Mondo` finisce anche nel widget e il peso raddoppierebbe.
- Prima di costruire: prova su iPhone (60 fotogrammi, memoria, dito lanciato veloce, prima apertura a freddo). Serve un'app installata sul telefono di William: decide il Director.
- Mancano ancora: liberare i pezzi in secondo piano e la scelta per «Riduci movimento» al cambio di luce.

## Verifiche
170 test, Debug, Release, Release per dispositivo senza firma. Nella Release non resta traccia della prova. La Home senza interruttore è come prima. Guardate SE e Pro Max di notte.
Revisione indipendente in sola lettura, sulla prima versione: impianto buono; corretti il misuratore, il cambio di luce a pezzi e il caricamento immediato lontano da casa. Le correzioni non sono state riviste.
