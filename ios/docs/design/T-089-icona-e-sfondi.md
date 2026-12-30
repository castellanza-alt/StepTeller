# T-089 · Icona con la Slo dell'app, e Parigi che si riconosce subito

Designer, 30/12/2026 · decisione D-101 · ramo `design/T-089-icona-e-sfondi`. Stato: **icona e Parigi consegnate**, si aspetta il giudizio di William. Venezia e la Grande Muraglia solo dopo il suo sì su Parigi.

## Icona
- **`App/AppIcon.icon`** è già quella nuova, con la sciarpa. `scripts/check_icon.py` passa. `Shared/Mondo/icona.webp` è uguale (7 KB).
- **Livelli:** `slo` (Slo senza niente addosso, non si tocca più), `addosso` (quello che indossa), `linee` (le figure dietro); il colore dello sfondo sta in `icon.json`. `slo` e `addosso` hanno anche una versione `-mono`, più chiara, per l'icona colorata e quella trasparente.
- **Le due delle feste:** `carnevale.icon` e `san-valentino.icon`, nella cartella delle sorgenti. Stessa Slo e stessa posa. Per usarne una si copia al posto di `App/AppIcon.icon`; `icona.webp` va rifatta con lei.
- La coda della sciarpa non c'è: copriva il guscio.
- `App/AppIcon.icon/Assets/slo.svg` non serve più. È ancora lì perché non cancello niente: lo toglie il Developer.
- Peso: circa 0,8 MB di livelli, prima erano 12 KB.

## Parigi: che cosa cambia
| Piano | Prima | Adesso |
|---|---|---|
| Case davanti (`case`) | quelle di sempre | otto botteghe parigine basse, lungosenna coi banchi dei libri, ponte di pietra coi lampioni a globo, edicola, colonna dei manifesti, giardino |
| Riva di là (`citta`) | palazzi alti | palazzi bassi, viali d'alberi e varchi dove passa la torre |
| Lontano (`monte`) | tetti, mulino, torre | tetti e mulino; la torre non c'è più |
| Torre | dentro `monte`, si vedeva la punta | immagine a parte, grande e lenta: resta sullo schermo dal principio alla fine |

Niente scritte, persone o marchi: su riviste e manifesti solo sole, barche, fiori e monti. Di sera e di notte la torre è scura e spenta. Il treno e il ruscello si spengono: l'acqua è quella della Senna, dipinta e ferma.

**Peso:** 2,1 MB contro 1,0 di oggi, quindi **1,1 MB in più**.

## Per il Developer
I pezzi pronti sono in `T-089-icona-e-sfondi/parigi/` (60 immagini e `piani.json`). **Non li ho messi in `App/Strada/parigi`:** col codice di oggi la nuova `piani.json` viene rifiutata e si vedrebbe la strada di sempre. Vanno insieme al codice.

1. **`strada.patch`** è la modifica che ho usato nella copia di prova, a `PaintedRoad.swift` e `RoadLife.swift`. Si applica a questo ramo e a `main` del 30/12. È una prova da rileggere, non codice finito.
2. **`piani.json`** adesso è un oggetto: `planes`, `monument`, `train`, `water`. La forma vecchia, una lista, continua a valere per Venezia e la Muraglia.
3. **`case` può venire dalla festa**, con la stessa velocità, larghezza e numero di pezzi di oggi. Se manca, restano le case di sempre.
4. **La torre (`monument`)** sta fra la luna e il piano `monte`, velocità 0,12. Poggia sulla quota 404 e si rimpicciolisce dalla base finché la punta sta 116 punti sotto l'inizio dei segni in alto (su uno schermo largo 393). Sul Pro Max resta quasi intera, sull’SE scende a circa il 60%.
   Da sistemare: nella prova la torre si legge subito, sul filo principale, e quando cambia la luce passa alla nuova un attimo prima degli altri piani. Deve aspettarli.
5. **La lanterna che brilla** (`lamps`) non cambia: a Parigi c'è una lanterna dipinta proprio lì.
6. **`FeastTests.testThePicturesAreThere`** legge `piani.json` come lista e vuole solo `monte` e `citta`: va aggiornata.

## Rifare i disegni
Nella cartella, nell'ordine: `botteghe.py`, `davanti.py giorno sera notte`, `lontano.py giorno sera notte`, `taglia.py <interi> <uscita>`. `prova.py` compone uno schermo senza app, `scatti.sh` fa gli scatti nella copia di prova. Icone: `icona.py`, poi `icona_feste.py`. Leggono e scrivono in `/Volumes/SSD/Temp/NEAT/t089/` e leggono le sorgenti in `t077/`, `t046/` e `t040/`.
Le tre botteghe di partenza vengono da un'immagine fatta con Canva dentro la quota gratuita; finita quella, il resto è disegnato a mano. Spesa zero.

## Esito
**Provato, 30/12/2026:** copia dell'app con `strada.patch`, compilata qui. Scatti al 5, 25, 40, 60 e 95%, di giorno, sera e notte, su iPhone 17 Pro Max e iPhone SE: trenta su trenta, Parigi si riconosce in tutti, e numeri, fumetto e pulsanti si leggono. L'icona con la sciarpa è stata vista anche nella schermata del telefono simulato.
**I due ritocchi del Director:** fatti. Case più nitide, col contorno nero più grosso e la neve orlata come sulle case di oggi; neve degli alberi pulita, senza puntini.
**Non provato:** la strada in movimento (solo scatti fermi), un telefono vero, i test automatici, il passaggio da una luce all'altra, le icone di Carnevale e San Valentino dentro l'app.
**Tavole** in `/Volumes/SSD/Temp/NEAT/t089/`: `T-089-icona.png`, `T-089-parigi-giorno-2.png` (oggi e nuova), `T-089-parigi-promax.png`, `T-089-parigi-se.png`.
