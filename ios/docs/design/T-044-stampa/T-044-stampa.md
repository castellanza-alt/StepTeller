# T-044 · La Home in stile stampa, primo giro

Designer, 23/12/2026. Solo mockup. **Vale la A in piano (D-068). William ha visto il video della P2: «Troppo estremo. Troppi colori e pochi dettagli». Il passo di Slo resta («è un ottimo lavoro»). Fra i quattro fermi R1–R4 ha scelto la R3. Ora guarda il video della R3 col mondo continuo.**

In `/Volumes/SSD/Temp/NEAT/t044/`: `T-044-nove-stili.jpg` (3 × 3), `stile-01-…png` … `stile-09-…png`, `A-home-giorno.png` (1179 × 2556), `T-044-tre-intensita.jpg`.
`T-044-tavola.jpg` è la tavola con cui William ha scelto (oggi, A, B, C): lì la A pende ancora di 3°. I nove fatti prima sulla B stanno in `giro/composizione-B/`. Il video si fa dopo la scelta.

## La A in piano (D-068)
- **Strada, mondo e strada piccola a 0 gradi.** Slo cammina di profilo verso destra e non sale, non scende, non entra e non esce. B, C e la pendenza che cresce coi passi sono chiuse.
- **Il mondo scorre solo in orizzontale,** a sei piani: cielo fermo, nuvole, monte, colline, viadotto col treno, bosco con ponte e pagoda; poi strada, Slo e ciuffi davanti.
- **Il movimento viene da** passo, polvere, linee orizzontali dietro Slo, foglie, nuvole e onde in fondo. Targhe e numero restano inclinati perché sono interfaccia ferma.
- La scala con la staccionata accanto alla pagoda sale, ma è un disegno dello sfondo di oggi: Slo non ci passa.

## Correzione di William (D-067), applicata
La strada in basso va dal letto al traguardo a scacchi. In mezzo solo la parte fatta, la testa di Slo e tre tacche ai quarti: niente casa, treno, ponte, tempio, stelle o impronte.
La scritta è «34 min all'obiettivo». Tolta anche la bandierina rossa accanto a «22 GIORNI».

## La R3 scelta: mondo continuo, video, notte
`/Volumes/SSD/Temp/NEAT/t044/r3/`: `1-striscia.jpg` (la strada intera e dieci punti della giornata), `2-video.mp4` (9 s, 60 fps, 1178 × 2556), `3-notte.png`, `4-giorno.png`.

**Il mondo non si interrompe più.** La strada vicina è un anello di 2.400 punti, sei schermi: casa, staccionata, casetta, casa sul fiume, ponte, lanterna, tempio, bosco, muretto, giardino dell'acero, poi si richiude sulla casa. Fra un pezzo e l'altro bosco, cespugli, pietre e staccionate ritagliati dagli stessi disegni dell'app. Nella giornata si va dalla casa (0 passi) al giardino (obiettivo): 1.890 punti. Provata a 0, 950, 1.900, 2.850, 3.800, 4.700, 5.600, 6.500, 7.500 e 8.480 passi: nessun buco.
- Il viadotto è una mattonella di 154 punti, tutta a forme: non ha capi.
- Le colline sono una mattonella di 624 punti che si chiude su sé stessa. La copia allo specchio di prima faceva macchie simmetriche che parevano maschere.

**I quattro difetti del Director**
1. Chiome: tre toni a gruppi di foglie, luce in alto e ombra in basso, bordo frastagliato.
2. Macchia azzurra sulla neve: tolta; sotto c'è una cresta bassa a più punte.
3. Dietro la nuca, nel fermo dei 5.100 passi: solo colline, bosco e l'arco del ponte. Nel video ci passa la casa sul fiume, intera, per circa tre secondi; tetti e piloni tagliati non ce ne sono più. In altri punti della giornata ci passa il paese lontano.
4. Sotto il ponte: torrente con cascatella, schiuma e massi.

**Il video.** Stesso passo di Slo della P2. Cielo a metà velocità (circa 5 punti al secondo, erano 10). Monte grande e in scena per tutto il film; il treno passa e il fumetto ne copre un pezzo.

**Sfarfallio: come si evita.** Ogni immagine è resa a 3 pixel per punto, non si riscala mai e si sposta solo di pixel interi: per quadro colline 1, viadotto 2, strada vicina 3. Misurato fra quadri consecutivi: strada vicina identica al 100%; nel film compresso, su un secondo, cambia in modo visibile lo 0,065% dei suoi pixel. **Nell'app va tenuta la stessa regola**, altrimenti i dettagli fini tremolano. Restano da decidere gli schermi a 120 Hz (3 pixel ogni 1/60 di secondo, o velocità diverse) e quelli a 2 pixel per punto (serie di immagini a parte).

**Peso del paesaggio, per una luce: 0,83 MB** in WebP senza perdita (1,87 in PNG). Notte 0,72; le due insieme 1,55.

| Di giorno | Immagini | WebP |
|---|---|---|
| Cielo | 1 | 434 KB |
| Strada vicina | 6 tessere | 311 KB |
| Colline | 2 tessere | 43 KB |
| Monte | 1 | 39 KB |
| Treno | 1 | 4 KB |
| Viadotto | 1 | 1 KB |

Aperte tutte insieme occupano 62 MB di memoria per una luce; la strada è a tessere, quindi si possono tenere aperte solo quelle in scena.

**La notte.** Gli stessi disegni con un'altra lista di colori (`python mondo_r3.py notte`), sempre sei: blu notte `081420`, blu `1D4265`, luce di luna `6F8DA8`, crema, rosso, arancio. L'arancio è luce accesa (finestre, lanterne) e la pancia di Slo. Luna crema dietro al monte, ferma, senza raggi; onde del cielo in due blu con il filo chiaro.

**Contrasti.** Giorno: numero 14,7, rosso su crema 4,5. Notte: numero 15,8, strada fatta 3,5, monte sul cielo da 3,0 a 5,4. Il crema di Slo sulle chiome in luce fa 2,96: la stacca il contorno scuro, in mezzo.

**Non provato:** app, telefono, Simulatore, notte in movimento, sera. **Dopo il sì al video:** sera, festa, Storico, Impostazioni, primo avvio, widget, Slo di fronte e di tre quarti.

**Sorgenti:** `mondo_r3.py` (tutti i piani, giorno e notte), `r3_striscia.py` (striscia e dieci punti), `sobrio.js` (stili `R3` e `R3N`), `sobrio.py cieli`. Video: `STILE=R3 python pagina.py video film.mp4 3`. Nessun generatore, nessun credito.

## Giro sobrio: R1–R4
`/Volumes/SSD/Temp/NEAT/t044/sobrio/`: `T-044-sobrio.jpg` (2 × 3, con lo 04 e la P2 per confronto) e i quattro fermi 1179 × 2556. Stessa Home A, stessa Slo, stessi testi, di giorno.

| | Cielo | Mondo | Colori |
|---|---|---|---|
| **R1** Cielo a colori | quello dello 04, com'è | la A in campiture piatte | 5 fuori dal cielo, più i 5 del cielo dello 04 (con la sua crema e il suo inchiostro) |
| **R2** Onde sobrie | crema, blu medio, una fascia arancio | la A, con qualche ciuffo arancio | 6 |
| **R3** Ripulito | crema, sabbia, blu medio, arancio | la P1 con tegole, foglie a gruppi e pietre | 6 |
| **R4** Disegnato ricco | come R2, con una fascia sabbia | tutto a forme: tegole, finestre, assi del ponte, rami, pietre, retino | 6 |

**I sei colori:** crema `FBEBCF`, blu notte `0C1C2E`, blu medio `2F6690`, rosso `D4180E`, arancio `F09A36`, sabbia `E8C89A`. La sabbia è la crema in ombra: il Director non l'aveva in elenco. Contati sui pixel: crema 40–46%, blu notte 28–31%, blu medio 6–10%, rosso 7–8%, sabbia 1–5%, arancio circa 1%. L'isola nera e la barra di stato sono del telefono e non contano.

**Consiglio: R4.** Si legge meglio sul telefono, è tutta a forme (niente immagini del mondo, tranne il cielo) e regge in ogni punto della strada. Se manca il colore, il cielo di R1 si monta su R4 senza toccare altro: sono piani separati.

**Limite di R1, R2 e R3** (per la R3 risolto, vedi sopra). Il mondo sono immagini della A, preparate per questa inquadratura. Provate più avanti sulla strada, il viadotto finisce nel vuoto e resta una zona scura quasi vuota: per muoverle servono altri pezzi.

**Che cosa cambia rispetto alla P2.** Monte di nuovo grande, con canaloni e gole; in R4 il viadotto torna a 344 (era 286). Pannello: carta liscia, onde solo in fondo, numero con due contorni (crema e rosso). Slo ha il passo nuovo; l'ombra sotto al guscio è a retino e quella sotto al mento è sabbia, non più rosa.

**Contrasti:** numero e testi 14,6; cifre rosse nel fumetto, riga rossa e strada fatta 4,5; tratteggio 5,2.

**Non provato:** movimento, notte, app e telefono. La P5 è la notte della P2: dopo la scelta va rifatta con questi colori.

**Sorgenti:** `sobrio.py` (pezzi di R1–R3, cieli, monte in poligoni), `sobrio.js` (stili), `r4.js` e `monte-r4.js` (il mondo di R4), `sobrio_tavola.py` (fermi, conteggio dei colori, tavola).

## Il video della P2
`/Volumes/SSD/Temp/NEAT/t044/pop/video/T-044-P2-cammina.mp4`: 9 secondi, 60 fotogrammi al secondo, 1178 × 2556 (l'H.264 per telefono non accetta larghezze dispari: tagliata una colonna, niente ridimensionato). Accanto due fermi e `un-ciclo-54-quadri.png`.

**Che cosa succede.** Slo cammina sempre, due passi ogni 0,9 secondi. I passi salgono da 4.180 a 5.100: a 4.250 la targa diventa «METÀ È FATTA» e il fumetto cambia. Il treno passa tra 3,3 e 7,6 secondi circa. Quattro battiti di ciglia.

**I tre ritocchi.**
1. Neve a zig zag, spigolosa, una sola linea spezzata con sette punte in giù.
2. Il monte si sposta di 40 punti in tutta la giornata, dal letto al traguardo, poi riparte: non può uscire. Provato a 8.300 passi.
3. Viadotto alzato da 339 a 286: il treno corre sopra al fumetto e si vede per tutto il giro.

**Il passo (`passo.js`), da rifare in Rive così.** Radice → bacino → guscio → collo → testa, due gambe con caviglia e punta, due braccia, coda. Ogni cosa è funzione della fase (0–1).
- **Niente giunte:** le gambe escono da sotto l'orlo del guscio, le braccia da sotto il mento, la coda da dietro. Ogni arto è una forma sola che si piega, non due pezzi.
- **Contorno e alone** sono la stessa sagoma con un bordo più largo: nessun filtro.
- **Piede:** tocca di tallone, si appiattisce, rotola sulla punta con le dita a terra. In aria parte e arriva con la velocità della strada.
- **Peso:** il bacino scende di circa 6 punti subito dopo ogni appoggio e il corpo si schiaccia del 2%. Guscio, testa, avambracci e coda arrivano dopo.
- **Puntini** attaccati all'osso, misura fissa: non sfarfallano. **Ciglia** con la radice sulla palpebra.

**Controllato.** 54 quadri di un ciclo intero, più i particolari di collo, spalle, anche e piedi; trovate e chiuse una crepa nella fascia chiara del guscio, un buco nella coscia e le ciglia che si staccavano.
Piede fermo sulla strada: 0 punti di scivolata su tallone e pianta, 0,6 mentre rotola sulla punta. Differenza quadro contro quadro (`scatti.py`): nessuno scatto in Slo, mondo, strada e viadotto; salti solo dove cambiano frase, targa e cifre.
**Non controllato.** Rive e l'app: il passo è pensato per rifarsi lì, ma lì non è ancora stato rifatto. Il telefono. La P5 in movimento (il fermo usa già il passo e il viadotto nuovi).

**Cambiato rispetto al fermo approvato:** viadotto più alto; via le strisce orizzontali dietro Slo, la polvere nasce dalla punta del piede; il cielo scorre a circa 10 punti al secondo (a 2 sembrava fermo); nuvole più lente; mentre il numero sale ogni cifra ha un posto che cambia piano, così non balla.

## Pop: stesso cielo, meno dettagli
William: «a me piace particolarmente il cielo con questi colori… dobbiamo un filo semplificare e avere meno dettagli nelle immagini».
In `/Volumes/SSD/Temp/NEAT/t044/pop/`: `T-044-pop-semplificare.jpg` (due colonne, tre righe, nel primo riquadro lo 04 di oggi) e `P1-…png` … `P5-…png`, 1179 × 2556.

**Fisso in tutte:** cielo, sole, nuvole, numero, targhe, fumetto, Slo, strada dal letto al traguardo e fondo del numero dello 04. Il cielo delle P1–P4 è quello dello 04 punto per punto.
Nessun contrasto ha chiesto di toccarlo: le targhe sono piene, le onde non arrivano mai sotto le scritte. Unica differenza: le foglie sono spostate un po' a destra, una copriva la punta della pagoda.

| | Si legge? | Stanca? | Si anima? | Peso del paesaggio |
|---|---|---|---|---|
| **P1** Ripulito | sì, meglio di oggi; la pagoda è ancora fitta | poco | bene, a piani; i pezzi sono immagini e dentro stanno fermi | 0,65 MB (lo 04 di oggi: 1,83) |
| **P2** Disegnato | sì, Slo si stacca subito | poco | benissimo: treno, alberi e acqua si muovono da soli | quasi zero |
| **P3** A onde | sì, è molto pulita | un po': onde sopra e sotto, l'occhio non riposa | benissimo, ma le onde in movimento sono tante | quasi zero |
| **P4** Quasi vuoto | sì, la più facile da leggere | no, però annoia: metà mondo è viola liscio | benissimo | quasi zero |
| **P5** Di notte | sì, e il fondo scuro non abbaglia | poco | come la P2 | quasi zero |

Il cielo si aggiunge a tutte: 0,52 MB di giorno e 0,30 di notte come immagine; disegnato a forme non pesa quasi niente. Peso in WebP. «Stanca» e «si anima» sono giudizi miei, non prove.

**Consiglio P2, con P5 come sua notte.** È il punto in cui cielo e mondo sembrano della stessa mano e il paesaggio resta ricco: monte, case, viadotto, treno, pagoda, ponte, bosco.
**P1 se William vuole restare più vicino a oggi:** è letteralmente «un filo» più semplice, ma si vede ancora che pagoda e casa vengono da un altro disegno.
P3 è bella da ferma; la terrei per la festa. P4 è troppo: lo stile perde l'allegria.

**Contrasti.** Targa, fumetto e numero sono misurati sui pixel; gli altri sono calcolati sui colori.

| | Targa | Fumetto | Cifre rosse | Numero | Riga rossa | Strada fatta: sul bordo / sulla parte vuota |
|---|---|---|---|---|---|---|
| P1, P2, P3, P4 | 16,8 | 16,8 | 5,9 | 16,8 | 4,4 | 3,8 / 4,1 |
| P5 | 18,5 | 18,5 | 5,9 | 18,5 | 4,4 | 4,1 / 3,2 |

Riga rossa e strada stanno tra 3 e 4,5: bastano perché sono scritte e segni grandi.

**Le onde, come le muoverei (proposta, da provare nel video):**
- Solo in orizzontale, mai su e giù, mai un cambio di colore. Partono e si fermano con Slo.
- Cielo circa 10 punti al secondo (provato nel video): un giro in un minuto e venti. Nella P3 le colline a onde vanno col mondo, come oggi.
- Con Riduci movimento le onde stanno ferme.
- La mattonella è di 786 punti, due schermi: il primo è il cielo dello 04, nel secondo le onde tornano piano al punto di partenza. Si disegna una volta e si sposta.

**Provato** su immagini ferme, in uno, due o tre punti dello scorrimento per variante: nessuna giunta visibile, nemmeno nel cielo. Quella del cielo è vista nella P3 e nella P5.
**Non provato:** il movimento vero, l'app, il telefono. Nella P1 il viadotto finisce dopo circa due schermi, perché nel mockup ci sono pochi pezzi. Il monte che usciva di scena è risolto nella P2 e nella P5.
**Regole:** nessuna onda parte dal sole o gli gira attorno a raggi; nessun simbolo in mezzo alla strada; nessun richiamo a droghe né, a mio giudizio, somiglianze riconoscibili con film, dischi o artisti.

### Le sei varianti di prima (4A–4F, chiuse)
Cambiavano anche il cielo: più ordinata, coi nostri colori, anni Settanta, al massimo, mondo a forme, di notte. Stanno in `pop/sei-di-prima/`. La P1 viene dalla 4A, la P2 dalla 4E, la P3 dalla 4D, la P5 dalla 4F.

## I nove stili di William (primo giro, chiuso: scelto lo 04)
Tutti sulla A: stessi pezzi, stessi testi, stessa Slo con ciglia, guance e guscio rossi. Sono fermi veloci.

**Livelli e mattonelle, provati** facendo scorrere il mondo e guardando le giunte in due punti. «Si anima» è un giudizio mio, non una prova.

| | Si legge? | Si anima? | Slo e paesaggio separati? | Si ripete scorrendo? | Come si costruisce | Peso |
|---|---|---|---|---|---|---|
| **01** Cyber ukiyo-e | sì, meglio al buio che al sole | bene: la luce corre sulle piste | sì; l'alone di Slo va misurato sul telefono | sì | immagini riconvertite | 1,1 MB |
| **02** Sumi-e | sì, ma il numero graffiato è il più debole | il mondo sì, Slo a fatica | sì, ma il bordo a pennello di Slo **tremola** quando muove le gambe: va ridisegnato pezzo per pezzo | sì | immagini riconvertite, maschere per numero e targhe | 0,8 MB |
| **03** Street graffiti | sì | bene: spruzzi e colature | sì, ma lo spruzzo su Slo è un'immagine su ogni pezzo, non una forma | sì | immagini riconvertite, fondi spruzzati | 3,2 MB |
| **04** Pop psichedelico | sì, ma stanca | bene: le onde scorrono | sì | sì | immagini riconvertite, onde a forme | 1,5 MB |
| **05** Shonen impact | sì, è il più forte | benissimo: le linee corrono all'indietro | sì | sì, col tratteggio spento alla giunta delle colline | immagini riconvertite, linee a forme | 1,2 MB |
| **06** Mecha | sì, un po' spento | poco: le lastre del cielo stanno ferme | sì | sì | immagini riconvertite, lastre | 1,3 MB |
| **07** Noir | sì, il migliore di notte | bene: pioggia o stelle a forme | sì | sì, come lo 05 | immagini riconvertite, fondo a forme | 1,3 MB |
| **08** Costruttivista | sì, è il più pulito | benissimo: ogni pezzo è una forma | sì | sì: colline, viadotto e bosco sono già mattonelle | **tutto a forme, nessuna immagine**; il paesaggio va arricchito, qui c'è un solo bosco | quasi zero |
| **09** Risograph glitch | sì, meno degli altri | i salti possono sembrare un guasto | Slo sì. **Il paesaggio no:** i salti tagliano tutti i piani insieme, a ogni fotogramma | sì, senza i salti | immagini riconvertite, colori sovrapposti | 3,0 MB |

«Riconvertite» vuol dire che `stili.py` le ricava dal paesaggio di oggi: nessuna immagine nuova da disegnare o comprare. Il peso è in WebP, per una luce sola, fondi compresi.

**Contrasti** calcolati sui colori: numero da 10,8 (06) a 18,2 (05); fumetto da 12,5 (09) a 19,2 (05); cifre rosse almeno 5,5; riga rossa almeno 4,1; strada fatta da 2,9 (09) e 3,3 (06) a 4,4.
**Fuori dai nostri colori:** 01, 04, 06, 09. **Dentro:** 02, 03, 05, 07, 08.
**Sole e raggi:** in nessuno partono raggi dal sole. Nello 05 il sole è crema e le linee sono tutte orizzontali. Nello 04 le onde scorrono in orizzontale e non hanno un centro.

**Due giunte chiuse, da sapere quando si costruisce:** il ritaglio delle colline non combacia con sé stesso, quindi se ne mette uno dritto e uno a specchio; il viadotto va tagliato senza contorno ai capi.

### Uno stile, tre intensità
Funziona: composizione, linea e colori sono gli stessi, cambia quanto è forte. In cammino la crema è riposante; all'arrivo il rosso riempie lo schermo una volta al giorno, e quindi vale;
di notte il nero non abbaglia, con luna e stelle al posto di sole rosso e pioggia.
- Costo: tre serie dello stesso paesaggio, circa 3,8 MB in tutto. Se si possano ricavare da una sola ricolorandola sul telefono è da provare.
- Slo è una sola: cambia l'ombra, a puntini di giorno e a tratti nello 05 e nello 07.
- La sera non è disegnata. Il passaggio da uno stile all'altro nemmeno.
- Nel mockup dell'arrivo Slo dice «Obiettivo raggiunto! Che giornata.»: è la frase neutra senza il nome.

Il mio consiglio era questo; William ha scelto lo 04.

## Regole rispettate
- La parola è sempre «obiettivo».
- Quattro inchiostri, blu medio e poco giallo (stelle, finestre). Due toni di servizio: sabbia per le ombre della pelle e della pietra, rosso scuro per le ombre del rosso.
- Nessun raggio dal sole: attorno c'è solo il retino blu. Le linee di velocità sono orizzontali; la pennellata rossa dietro le targhe è ferma e non parte dal disco.
- Testi, numeri e funzioni di oggi. Il fumetto resta dritto, nel carattere di oggi, a 20 punti: il corsivo stretto dell'esempio si legge peggio.
- Contrasti calcolati sui colori: numero 16,7; fumetto 17,9; cifre rosse nel fumetto 5,6; riga rossa 4,1 e strada fatta 3,9 (bastano perché scritte e segni sono grandi).
- Il corpo del numero dipende da quante cifre ha, non da quali: non balla mentre sale e non arriva al traguardo.

## Che cosa si riusa e che cosa va rifatto
**Si riusa tutto il paesaggio:** monte, colline con la città, casa, viadotto, treno, ponte, tempio, giardino d'arrivo, ramo d'acero. `inchiostri.py` li converte da solo.
**Va rifatto:** Slo (vedi sotto), nuvole, sole, pietre della strada, ciuffi, letto e traguardo e l'aspetto di targhe e pulsanti. Qui sono già disegnati, a forme.

| Pezzo | Che cos'è | Peso |
|---|---|---|
| Paesaggio | immagini, a piani che scorrono in orizzontale come oggi | circa 1,3 MB in WebP per una luce |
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
4. **La sera non è provata.** La notte è disegnata nel noir (07) e nella P5.
5. **Testi lunghi** (tedesco) e numeri a cinque cifre: con le targhe inclinate c'è meno spazio. Da provare.
6. **Grana** sopra a tutto: da misurare sul telefono.

## Sorgenti
`inchiostri.py` (conversione), `grana.py`, `slo.js`, `stampa.js` (la scena; vale la A), `passo.js` (il passo di Slo), `regia-pop.js` (video della P2: `python pagina.py video film.mp4`), `foglio.py` (Slo sola, fase per fase, anche ingrandita), `scatti.py` (cerca gli scatti in un film), `regia.js` (video della B, chiuso), `pagina.py` e `scatta.mjs` (foto e video con Chrome), `tavola.py`;
per i nove stili `stili.py` (paesaggio e fondi), `stili.js` (colori, numero, targhe), `nove.py` (immagini, tavole, contrasti, pesi);
per le varianti Pop `pop.py` (paesaggio a pochi colori piatti, cielo a mattonella), `pop.js` (onde, mondi a forme, tavolozze), `varianti.py` (immagini, tavola, contrasti, pesi).
Nessun credito usato, nessuna immagine presa dall'esempio. Niente provato nell'app o nel Simulatore.
