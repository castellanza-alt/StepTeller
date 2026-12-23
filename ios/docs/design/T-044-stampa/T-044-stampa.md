# T-044 · La Home in stile stampa, primo giro

Designer, 23/12/2026. Solo mockup di giorno. **Consigliata: B, tutto in salita.**

Immagini e video in `/Volumes/SSD/Temp/NEAT/t044/`: `T-044-tavola.jpg` (oggi, A, B, C), `A-home-giorno.png`, `B-home-giorno.png`, `C-home-giorno.png` (1179 × 2556),
il video si rifà dopo che William ha scelto lo stile.

## Le tre versioni
| | Pendenza | Slo | Che cosa si muove |
|---|---|---|---|
| **A** calma | 3° | alta come oggi, passo tranquillo | vicina all'esempio: fasce quasi dritte, onde in fondo |
| **B** diagonale | 11° | più grande, piegata in avanti di 22° | strada, mondo e numero salgono insieme; il traguardo sta in cima; foglie grandi davanti a tutto |
| **C** al massimo | 17° | corre, i piedi escono sul numero | un'onda la rincorre, le cifre crescono verso destra |

**Perché B.** Il movimento si vede anche da ferma, e ha un senso: si cammina in salita verso l'obiettivo. Il numero resta la cosa più grande e non c'è niente davanti ai testi.
A è bella ma il movimento lo fa solo Slo, come nell'esempio. C stanca se la si guarda ogni giorno: l'onda copre il monte, il fumetto copre il sole. La terrei per la festa.

**Il dinamismo che cresce col cammino:** la pendenza può seguire i passi, 3° alla partenza, 11° a metà, 17° all'obiettivo. Le tre versioni sono già tre assetti dello stesso
disegno. Il passaggio graduale fra l'uno e l'altro però non è stato provato.

## Correzione di William (D-067), applicata
La strada in basso va dal letto al traguardo a scacchi. In mezzo solo la parte fatta, la testa di Slo e tre tacche ai quarti: niente casa, treno, ponte, tempio, stelle o impronte.
La scritta è «34 min all'obiettivo». Tolta anche la bandierina rossa accanto a «22 GIORNI».

## Regole rispettate
- La parola è sempre «obiettivo».
- Quattro inchiostri, blu medio e poco giallo (stelle, finestre). Due toni di servizio: sabbia per le ombre della pelle e della pietra, rosso scuro per le ombre del rosso.
- Nessun raggio dal sole: attorno c'è solo il retino blu. Pennellate e linee di velocità sono parallele alla salita e non partono dal disco.
- Testi, numeri e funzioni di oggi. Il fumetto resta dritto, nel carattere di oggi, a 20 punti: il corsivo stretto dell'esempio si legge peggio.
- Contrasti calcolati sui colori: numero 16,7; fumetto 17,9; cifre rosse nel fumetto 5,6; riga rossa 4,1 e strada fatta 3,9 (bastano perché scritte e segni sono grandi).
- Il corpo del numero dipende da quante cifre ha, non da quali: non balla mentre sale e non arriva al traguardo.

## Che cosa si riusa e che cosa va rifatto
**Si riusa tutto il paesaggio:** monte, colline con la città, casa, viadotto, treno, ponte, tempio, giardino d'arrivo, ramo d'acero. `inchiostri.py` li converte da solo.
**Va rifatto:** Slo (vedi sotto), nuvole, sole, pietre della strada, ciuffi, letto e traguardo e l'aspetto di targhe e pulsanti. Qui sono già disegnati, a forme.

| Pezzo | Che cos'è | Peso |
|---|---|---|
| Paesaggio | immagini, a piani che scorrono come oggi, più inclinate | circa 1,3 MB in WebP per una luce |
| Grana della carta | un'immagine ferma sopra a tutto | 1,2 MB in PNG, da ridurre con una mattonella ripetuta |
| Slo | animazione: 100% forme, nessuna immagine | pochi KB in Rive, da misurare |
| Polvere, linee, foglie, nuvole, sole | forme | niente |
| Targhe, numero, strada, fumetto | forme native e testo vero | niente |

## Slo
Di profilo, disegnata da capo: testa e contorno vengono dall'icona B; occhi grandi, ciglia, guance e guscio rosso sono quelli di oggi. Ogni pezzo ruota sul suo perno e i piedi, a conti,
appoggiano senza scivolare (`slo.js`): è già pensata per Rive.

## Rischi
1. **Slo va rifatta in tutta l'app.** Quella di oggi è di fronte e sfumata, e nello stile stampa stonerebbe. Serve anche di fronte: quando parla, saluta, esulta, nel primo avvio e nei widget.
   È il lavoro più grande.
2. **Quasi tutto M4 cambia aspetto** (targhe, feste, Storico, Impostazioni, primo avvio, widget). Le strutture restano, i disegni no.
3. **Il paesaggio è fitto.** Dietro Slo regge grazie al bordo crema; su un telefono piccolo va provato.
4. **Notte e sera non sono provate.** Con quattro inchiostri il cielo diventa blu notte e il monte rischia di sparirci dentro.
5. **Testi lunghi** (tedesco) e numeri a cinque cifre: con le targhe inclinate c'è meno spazio. Da provare.
6. **Mondo inclinato e grana** sopra a tutto: da misurare sul telefono.

## Sorgenti
`inchiostri.py` (conversione), `grana.py`, `slo.js`, `stampa.js` (le tre versioni), `regia.js` (video), `pagina.py` e `scatta.mjs` (foto e video con Chrome), `tavola.py`.
Nessun credito usato, nessuna immagine presa dall'esempio. Niente provato nell'app o nel Simulatore.
