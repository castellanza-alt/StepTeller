# T-089 · Icona con la Slo dell'app, e tre città che si riconoscono subito

Designer, 30/12/2026 · decisione D-101 · ramo `design/T-089-icona-e-sfondi`. Stato: icona e Parigi di giorno approvate da William il 30/12; **Parigi coi cuori, Venezia e Grande Muraglia consegnate** nelle tre luci, da giudicare.

## Icona
- **`App/AppIcon.icon`** è già quella nuova, con la sciarpa. `scripts/check_icon.py` passa. `Shared/Mondo/icona.webp` è uguale (7 KB).
- **Livelli:** `slo` (Slo senza niente addosso, non si tocca più), `addosso` (quello che indossa), `linee` (le figure dietro); il colore dello sfondo sta in `icon.json`. `slo` e `addosso` hanno anche una versione `-mono`, più chiara, per l'icona colorata e quella trasparente.
- **Le due delle feste:** `carnevale.icon` (mascherina, stelle filanti) e `san-valentino.icon` (cuori), nella cartella delle sorgenti. Stessa Slo e stessa posa. Si distinguono anche a 60 punti. Per usarne una si copia al posto di `App/AppIcon.icon`, e `<festa>-icona.webp`, lì accanto, al posto di `Shared/Mondo/icona.webp`. La Capra non ne ha una: l'icona è unica per tutte le lingue.
- `App/AppIcon.icon/Assets/slo.svg` non serve più. È ancora lì perché non cancello niente: lo toglie il Developer.
- Peso: circa 0,8 MB di livelli, prima erano 12 KB.

## I tre paesaggi
Stesso metodo per tutti: cambiano anche le case davanti, e il monumento è un'immagine a parte, grande e lenta, che resta sullo schermo dal principio alla fine.

| | Davanti (`case`) | In mezzo (`citta`) | Lontano (`monte`) | Monumento |
|---|---|---|---|---|
| **Parigi** | otto botteghe basse, banchi dei libri, ponte di pietra coi globi, edicola, giardino | palazzi bassi e viali | tetti e mulino di legno | `torre` |
| **Venezia** | palazzi sull'acqua con finestre a punta, balconi e portici, pali a strisce, gondole grandi, ponte a schiena d'asino, pozzo, banco delle maschere | palazzi sulla riva di là e gondole piccole | la laguna con le isole | `campanile`, con cupola e torre sottile |
| **Grande Muraglia** (solo cinese semplificato) | Slo ci cammina sopra: merli che salgono e scendono, torri di guardia basse e larghe, una porta ad arco, pini, una capra col capretto | colline e bosco, con la Muraglia che ci corre sopra | la cresta di prima, col solo muro in cima | `vetta`, il monte grande con la torre |

- **I cuori di San Valentino:** ghirlande fra i lampioni e sul ponte, cuori nelle vetrine, due mazzi di palloncini, e due cuori grandi fra quelli che scendono. Di sera e di notte restano rossi.
- **Regole tenute:** nessuna scritta, persona o marchio. Venezia è inventata. La torre di Parigi è spenta di sera e di notte. Alla Muraglia niente tetti curvi, lanterne, draghi, alberi in fiore; le bandierine non hanno segni.
- Il treno e il ruscello si spengono in tutti e tre.

**Peso (tre luci):**

| | Oggi | Nuova | In più |
|---|---|---|---|
| Parigi | 0,98 MB | 2,19 MB | 1,22 MB |
| Venezia | 0,98 MB | 1,89 MB | 0,90 MB |
| Grande Muraglia | 0,72 MB | 1,54 MB | 0,82 MB |
| Cuore grande | – | 0,01 MB | 0,01 MB |
| **Totale** | **2,68 MB** | **5,62 MB** | **2,94 MB** |

## Per il Developer
I pezzi pronti sono in `T-089-icona-e-sfondi/`: `parigi/`, `venezia/`, `muraglia/` (60 immagini e `piani.json` ciascuna) e `cade/` (tre immagini). **Non li ho messi in `App/Strada/`:** col codice di oggi la nuova `piani.json` viene rifiutata e si vedrebbe la strada di sempre. Vanno insieme al codice, al posto dei file con lo stesso nome; `cade/` si aggiunge a `App/Strada/cade/`.

1. **`strada.patch`** è la modifica che ho usato nella copia di prova, a `PaintedRoad.swift`, `RoadLife.swift` e `Snow.swift`. Si applica a questo ramo e a `main` del 30/12. È una prova da rileggere, non codice finito.
2. **`piani.json`** adesso è un oggetto: `planes`, `monument`, `train`, `water`. La forma vecchia, una lista, continua a valere.
3. **`case` può venire dalla festa**, con la stessa velocità, larghezza e numero di pezzi di oggi. Se manca, restano le case di sempre.
4. **Il monumento (`monument`)** ha un nome diverso per ogni festa: `torre`, `campanile`, `vetta`. Sta fra la luna e il piano `monte`, velocità 0,12. Poggia sulla quota 404 e si rimpicciolisce dalla base finché la punta sta 116 punti sotto l'inizio dei segni in alto (su uno schermo largo 393). Sul Pro Max resta quasi intero, sull'SE scende a circa il 60%.
   Da sistemare: nella prova si legge subito, sul filo principale, e quando cambia la luce passa alla nuova un attimo prima degli altri piani. Deve aspettarli.
5. **I cuori grandi** (`cuore-4_<luce>.webp`, 47 punti con l'orlo vuoto attorno): il primo dei cuori delle due distanze più vicine è quello grande. Se l'immagine manca, tutto resta com'è.
6. **La lanterna che brilla** (`lamps`) non cambia: in ogni paesaggio, proprio lì, c'è un lume dipinto (a Parigi e Venezia una lanterna di ferro, alla Muraglia un lume a olio in una nicchia).
7. **`FeastTests.testThePicturesAreThere`** legge `piani.json` come lista e vuole solo `monte` e `citta`: va aggiornata.

## Rifare i disegni
Nella cartella. Parigi: `botteghe.py`, `davanti.py giorno sera notte`, `lontano.py giorno sera notte`, `cuori.py`. Venezia: `davanti_venezia.py`, `lontano_venezia.py`. Muraglia: `davanti_muraglia.py`, `lontano_muraglia.py`. Poi `taglia.py <interi> <uscita>`: la cartella degli interi deve chiamarsi come la festa. `prova.py` compone uno schermo senza app, `scatti.sh` fa gli scatti nella copia di prova (giorno e lingua si scelgono con `GIORNO`, `LINGUA`, `PAESE`). Icone: `icona.py`, poi `icona_feste.py`.
Leggono e scrivono in `/Volumes/SSD/Temp/NEAT/t089/` e leggono le sorgenti in `t077/`, `t046/` e `t040/`: queste cartelle non vanno cancellate.
Tre botteghe di Parigi vengono da un'immagine fatta con Canva dentro la quota gratuita; finita quella, il resto è disegnato a mano. Spesa zero.

## Esito
**Provato, 30/12/2026:** copia dell'app con `strada.patch`, compilata qui. Per ogni città scatti al 5, 25, 40, 60 e 95%, di giorno, sera e notte, su iPhone 17 Pro Max e iPhone SE: novanta in tutto (Parigi il 12 febbraio, Venezia il 30 gennaio, Muraglia l'8 febbraio in cinese semplificato). Guardati tutti da me: la città si riconosce in ognuno, e numeri, fumetto e pulsanti si leggono. Le tre icone sono state compilate nell'app e viste nella schermata del Pro Max simulato; `check_icon.py` passa per tutte e tre.
**Corretto strada facendo:** i palloncini del 25% finivano dietro la testa di Slo e sembravano un cappello; il cuore grande di notte era quasi nero; a Venezia la luce delle finestre passava sopra i pali; le prime torri della Muraglia sembravano di un castello europeo; sull'SE il monte grande della Muraglia spariva dietro la cresta; il cuore grande, girando, aveva il bordo seghettato; la neve sulla tenda del bistrot era sbavata; nell'icona le ciglia di destra erano a 23 px dal bordo su 1024, adesso a più di 40.
**Dopo la consegna (segnalato dal Developer in T-090):** via gli anelli d'ormeggio dal muro della riva lontana di Parigi. Erano larghi 3 punti, fra le case se ne vedeva uno solo e sembrava una macchia. Cambiano solo i 18 file `parigi/citta_<luce>_<n>.webp`, stesse misure; `piani.json` e tutto il resto sono uguali. Confrontato pixel per pixel col disegno di prima, non rifotografato nell'app.
**Da sapere:** sull'SE del monte della Muraglia si vede solo la cima con la torre: lo spazio fra i segni e la cresta è poco. La capra col capretto e l'aquilone si incontrano fra il 10 e il 20% della strada (visti in uno scatto al 15%): al 25% li copre Slo.
**Non provato:** la strada in movimento (solo scatti fermi), un telefono vero, i test automatici, il passaggio da una luce all'altra, le immagini dell'introduzione dentro l'app.
**Tavole** in `/Volumes/SSD/Temp/NEAT/t089/`: `T-089-icona.png` e `T-089-icona-schermata.png` (le tre sul telefono); per ogni città `T-089-<città>-confronto.png` (oggi e nuova), `-promax.png` e `-se.png`.
