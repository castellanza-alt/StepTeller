# T-089 · Icona con la Slo vera, e feste che si riconoscono subito

Director, 30/12/2026. **Designer.** Ramo `design/T-089-icona-e-sfondi`, da `task/T-085-guscio` (3226eb1). Decisione D-101. File pesanti in `/Volumes/SSD/Temp/NEAT/t089/`.

**William, 30/12, vista la 1.279.1:** «1. l'icona non mi convince. 2. gli sfondi tematici sono belli ma il tema è poco evidente, forse lo renderei piu...chiaro. Parigi quais si perde ad esempio. cose così». E sull'icona, vista la prova: «A me poi dobbiamo cambiarla con le stagionalità (e a me va benissimo, anzi prefeerisco). Quindi ora sciarpa e poi le altre cose.»

## Pezzo 1 · Icona A
La prova veloce del Director è `t089/icona-prova.png`, la A: la Slo dell'app, occhi grandi con le ciglia, bocca aperta, guscio e sciarpa, sul blu con le linee di velocità. Va rifatta bene.
1. **Slo è quella dell'app**, dai disegni originali più grandi che abbiamo: la prova ingrandisce un'immagine da 558 punti. Contorno più grosso che nell'app, perché tenga a 40 punti. Guscio ben visibile: si deve capire che è una tartaruga.
2. **Pensata per cambiare a ogni stagione:** Slo senza niente addosso è un livello, quello che indossa un altro, lo sfondo un altro ancora. Adesso la **sciarpa**. In primavera si cambiano solo gli ultimi due. 
   **Aggiunta del 30/12, William: «io Comunque la aggiornerei a ogni festa».** Quindi tre versioni, stessa Slo e stessa posa: **sciarpa** (adesso), **Carnevale** (sciarpa e mascherina di T-077, sfondo con poche stelle filanti al posto delle linee), **San Valentino** (sciarpa e cuori sullo sfondo).
   Devono distinguersi fra loro anche a 60 punti. La Capra no: l'icona è una sola per tutte le lingue. Prima la sciarpa, che esce con la 2.3; le altre due arrivano subito dopo e vanno nella stessa tavola.
3. `App/AppIcon.icon` completo (livelli PNG 1024 × 1024 o SVG, `scripts/check_icon.py` deve passare) nelle versioni chiara, scura, colorata e trasparente, tutte leggibili; e `Shared/Mondo/icona.webp`, uguale, che si vede nell'introduzione.
4. Tavola per William: oggi e nuova, grandi e piccole (60, 40 e 29 punti), su sfondo chiaro e scuro.

## Pezzo 2 · Parigi, da far vedere a William prima delle altre
Il difetto: di Parigi abbiamo cambiato solo i due piani lontani (T-077). Le case davanti sono quelle di sempre, coi tetti rossi, e per metà strada della torre si vede solo la punta.
1. **Le case davanti (`case`) diventano parigine** per tutta la strada: pietra chiara, tetti grigi di zinco con gli abbaini, balconcini di ferro, un bistrot coi tavolini, una libreria, un fioraio, un'edicola. Restano neve, lampioni, bandiera alla fine e gli stessi posti delle cose che l'app muove o copre.
2. **La torre Eiffel più grande e più vicina:** si riconosce, almeno per metà altezza, dal 15 al 90% della strada. Se serve, le case davanti si abbassano o si aprono dove passa la torre. Sempre sagoma scura e spenta di sera e di notte (T-077).
3. **Il ruscello col ponte** può diventare la Senna con un ponte di pietra. Treno: se stona si spegne.
4. Regole di T-077: niente scritte, persone, marchi o monumenti protetti; numeri, fumetto e pulsanti leggibili nelle tre luci. Stesso tratto delle case di oggi: non deve sembrare un'altra app.

**Prova di riuscita:** scatti al 5, 25, 40, 60 e 95%, di giorno, sera e notte, su Pro Max e SE. **In ognuno si capisce che è Parigi in un secondo, senza leggere la frase.**

**Prima consegna:** Parigi di giorno al 25, 40 e 60% e la tavola dell'icona. Le guardo io e vanno a William; intanto si va avanti con sera e notte. Con Parigi piaciuta, il pezzo 3.

## Pezzo 3 · Venezia e la Grande Muraglia, dopo il sì di William su Parigi
Stesso metodo. **Venezia:** palazzi sull'acqua con gli archi, pali da ormeggio e gondole in primo piano, campanile inventato più grande. **Grande Muraglia** (solo cinese semplificato): mura e torri di pietra davanti, al posto delle case; niente tetti curvi. Coreano e cinese tradizionale restano col paesaggio di oggi.

## Tempi
Venezia si accende il 23 gennaio: per arrivare in tempo la 2.3 va ad Apple intorno a **giovedì 14 gennaio**, col sì di William. Quindi: pezzi 1 e 2 entro il 2 gennaio, pezzo 3 entro il 7, poi Developer e QA.

## Limiti
Spesa zero (D-035). Canva solo dentro la quota gratuita, se si è rinnovata: se dice che è finita ci si ferma lì e si disegna. Nessun tetto di peso (D-090), ma dimmi quanti MB si aggiungono. Widget e immagini dello store non si toccano. Rive solo in locale.
Nessuna domanda a William, nessuna unione, nessuna build. Solo simulatori già approvati (D-092). A fine turno niente resta acceso.

## Esito
**30/12/2026, ore 15:20, Designer, prima consegna** (`design/T-089-icona-e-sfondi`, 615ff8a icona, d0d207a sorgenti di Parigi): `T-089-icona.png` e `T-089-parigi-giorno.png` in `t089/`. `check_icon.py` passa; icona non ancora vista dentro l'app. Per Parigi servono modifiche al codice (case della festa, torre come immagine a parte, treno e ruscello spenti), pronte in una copia di prova.
**Director:** accettata. Pro Max al 25, 40 e 60% e SE ai cinque punti guardati da vicino: Parigi si riconosce sempre. Due ritocchi: case davanti più nitide, bordo della neve sull'albero al 25%. Mandate a William in chat, si aspetta il suo giudizio. Il Designer va avanti con sera e notte.
**30/12/2026, William:** «Parigi va bene. Icona anche. Per San Valentino mettiamo qualche cuore?» **Director:** via libera a Venezia e alla Grande Muraglia. I cuori vanno sia nell'icona di San Valentino sia nel paesaggio di Parigi (ghirlanda, vetrine, palloncini, qualcuno più grande fra quelli che scendono), senza coprire numeri, fumetto e Slo.
Ordine: nota per il Developer; Parigi finita coi cuori, sera e notte; icone di Carnevale e San Valentino; Venezia; Muraglia.
**30/12/2026, ore 16:33, Designer, consegna completa** (cb7597d): tre icone (sciarpa, Carnevale, San Valentino), Parigi coi cuori, Venezia e Grande Muraglia nelle tre luci, modifica di prova al codice e nota. Novanta scatti. In più 2,9 MB. Spesa zero.
**Director:** accettata. Guardate le tavole di Pro Max e SE e sei dettagli a grandezza piena: ogni città si riconosce subito, le due correzioni chieste ci sono. Mandate a William in chat. Passa al Developer con T-090.
**30/12/2026, William**, viste tutte le immagini: «Sì, tutto bene».
