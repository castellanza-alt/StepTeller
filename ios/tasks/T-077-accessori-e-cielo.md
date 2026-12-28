# T-077 · Febbraio: mascherina, cappuccio, stelle filanti, cuori e tre sfondi

Director, 28/12/2026. **Designer.** Ramo `design/T-077-febbraio`, da `main`. Decisione D-087; idea di Marketing, `docs/stagioni/proposte/2026-12-28.md`. William vede solo il prodotto finito: su questi disegni decide il Director.

## Primo pezzo (A): si può, e un assaggio in movimento
1. **Verifica prima di disegnare:** in `slo.riv` e `slo-entrata.riv` un ingresso numerico `accessorio` (0 niente, 1 mascherina, 2 cappuccio), come `luce`, può mostrare un gruppo e nascondere gli altri in tutti gli stati?
   La sciarpa resta sempre. Se non si può, dillo subito con l'alternativa: un file per accessorio pesa circa 0,3 MB.
2. **Mascherina di Carnevale**, alzata sulla fronte: occhi, ciglia ed espressioni restano liberi, anche quando dorme. Deve leggersi come una maschera anche a grandezza di Home.
3. **Cappuccio di lana dell'anno della Capra**: orecchie e cornine **arricciate all'indietro** (dritte sembrano da diavoletto). Viso, ciglia e sciarpa liberi. Vale per capra e per pecora.
   Un'idea di Marketing per la «decorazione in stile cinese» chiesta da William, da provare: i riccioli di lana disegnati come le nuvolette a spirale dei decori cinesi, bordo rosso e un filo d'oro. Se appesantisce, lana semplice.
4. **Che cosa scende**, al posto dei fiocchi e con la stessa calma: **stelle filanti** poche, lunghe, arricciate (mai pezzetti: i coriandoli sono il premio dell'obiettivo); **cuori** piccoli.
   Due o tre forme a testa, nelle tre luci, stesso contorno di Slo.

**Consegna di A:** un video di 8-10 secondi per ognuna delle tre feste, 60 fps, sulla Home di oggi con testi e capsule, più un fermo di sera e uno di notte. Guardali prima tu ingranditi: accessorio che si stacca dalla
testa, giunte, contorni di spessore diverso, tetti innevati che stonano con le stelle filanti. William ha già bocciato un cappellino appoggiato a caso (18/11, «ha messo un cavolo di cappellino») e Slo a pezzi: l'accessorio
deve sembrare indossato, e muoversi con la testa.

## Aggiunta di William, 28/12: gli sfondi (vale più del resto di questo foglio)
«Condivido il non creare altri personaggi ma semplicemente decorare SLO. però per me ok a cambiare gli sfondi (ad esempio carnevale: Venezia?). San Valentino: Parigi? Capodanno cinese; grande muraglia?).»

**Che cosa cambia:** nei giorni di festa i due piani lontani della strada, `monte` e `citta` (circa 0,9 MB a festa nelle tre luci). Cielo, case in primo piano, acqua, treno e strada restano quelli di oggi con la neve. Se in una
festa il treno o l'acqua stonano, dimmelo: si possono spegnere. Slo cammina sempre verso destra, in piano.
- **Carnevale, Venezia:** palazzi sull'acqua con le finestre ad arco, un ponticello, una gondola ferma, campanili **inventati**. Niente San Marco né Rialto copiati: l'uso commerciale dei monumenti italiani può volere un permesso.
- **San Valentino, Parigi:** tetti grigi con gli abbaini e la torre Eiffel lontana. **Di sera e di notte la torre è una sagoma scura, spenta:** niente luce dorata, scintillio né faro. Le luci
  sono protette da diritto d'autore, la torre di giorno no (verificato da Marketing il 28/12).
- **Anno della Capra, Grande Muraglia:** la muraglia che sale e scende sulle colline innevate, con due o tre torri. Al posto della città, pini e colline. Torri **quadrate coi merli**: niente tetti curvi, pagode o ciliegi, che sembrerebbero giapponesi. In **coreano e cinese tradizionale non si usa** (resta il paesaggio di oggi):
  per loro sarebbe il monumento di un altro Paese nel giorno della loro festa.

**Ordine:** nel pezzo A fai **per prima Venezia**, per intero, e dimmi quante immagini di Canva e quanto lavoro è costata: su quel numero decido se le altre due si fanno uguali o più semplici. Le regole di sempre: stesso tratto e stessi
colori della città di oggi, nessuna scritta, nessuna persona, nessun simbolo religioso (niente croci sui campanili), numeri e fumetto leggibili nelle tre luci.

**Dove mettere il monumento (misurato dal Director il 28/12, dopo gli scatti del Developer a 3.200 passi).** Le case in primo piano coprono la città lontana più di quanto sembri nei video. Quote e distanze sono quelle di `mondo.json`.
- **Piano `citta`:** tra il 35 e il 45% dell'obiettivo non se ne vede quasi niente. Si vede bene nei tratti da 240 a 470 (5-30%), da 780 a 990 (55-80%) e da 1050 a 1180 (80-100%): i disegni belli vanno lì.
- **Piano `monte`:** scorre piano. Un oggetto con il centro **intorno a 420-440** resta sullo schermo dal 15 al 90% circa. I tetti davanti arrivano al massimo a quota 266: quello che sale fino a **165-180** si vede sempre.
- **Quindi:** la torre Eiffel va su `monte`, a circa 430, con la cima a 165-180. La Muraglia corre sulla cresta di `monte` per tutta la larghezza, sopra quota 250, con la torre più grande a circa 430. Venezia resta com'è, con un campanile
  in più nello stesso punto di `monte`.
- **Riuscita:** scatti al 5, 25, 40, 60 e 95% per ogni festa. Al 25, 40 e 60% la città si riconosce senza leggere la frase. Su iPhone SE la cima non finisce sotto i pulsanti in alto.

## Il piano nuovo (28/12/2026, D-089): che cosa serve, in ordine
1. **Carnevale definitivo** con Venezia (dal 23 gennaio). 2. **Parigi** e cuori definitivi (dal 10 febbraio). 3. **Grande Muraglia** e immagini ferme col cappuccio (dal 5 febbraio, cinese; in italiano solo in TestFlight).
Tutto entro sabato 2 gennaio. Se il tempo non basta salta la Muraglia. Ogni sfondo resta acceso almeno due settimane: deve reggere un'occhiata al giorno, non solo la prima. Il tetto di 5 MB resta.

**Visto dal Director il 28/12 (d5824b9):** Venezia accettata. Due correzioni:
- **Parigi:** il mulino con la torre rossa richiama il Moulin Rouge, che è un marchio. Torre in legno chiaro o pietra, tetto grigio.
- **Grande Muraglia:** nel piano `citta` niente case coi tetti curvi, padiglione, alberi rosa, pini a strati e gru. Al loro posto colline innevate, pini a punta come quelli di `monte`, rocce, un ponte di pietra semplice. Restano le capre, l'aquilone e l'acqua.

## Secondo pezzo (B), dopo il mio sì
File definitivi: i due `.riv`, le immagini ferme di Slo che l'app mostra prima dell'animazione (`Shared/Mondo/slo/`, **solo** le pose che usa l'app, non i widget) coi due accessori nelle tre luci, le forme che scendono, una
pagina di misure per il Developer. Dimmi quanti MB si aggiungono: il tetto è 5 MB in tutto, sfondi compresi.

## Limiti
- **Widget, icona, immagini dello store: non si toccano.** Del paesaggio solo i due piani lontani, e solo nei giorni di festa.
- Spesa zero. Canva solo dentro la quota che c'è: se risponde che è finita, fermati lì e disegna a mano. Rive solo in locale: niente login, `push`, `--publish`, `--rev`, `rive update`.
- Nessuna lanterna, nessun drago, nessun simbolo religioso, nessuna scritta.
- File pesanti in `/Volumes/SSD/Temp/NEAT/t077/`. Nessuna unione, nessuna build. A fine turno niente resta acceso.

## Esito
**Pezzo A consegnato il 28/12/2026 (Designer), accettato dal Director lo stesso giorno.** Specifica, misure e pesi: `docs/design/T-077-febbraio.md`. Tre video e sei fermi in `/Volumes/SSD/Temp/NEAT/t077/consegna-a/`.
Ingresso `accessorio` in Rive: sì, in tutti gli stati. Venezia: 0 immagini di Canva usate (una scartata, poi quota finita), disegnata a mano in circa 17 minuti, 0,94 MB. Con tutte e tre le città si arriva a circa 4,5 MB su 5.

**Carnevale definitivo consegnato il 28/12/2026 (Designer).** Due file Rive, 18 pose con la mascherina, stelle filanti e Venezia al loro posto nell'app: 2,16 MB in tutto. Tabella, misure e prove in `docs/design/T-077-febbraio.md`.
Il campanile grande è su `monte` a quota 430, ma con la **cima a 222 e non a 165-180**: provato a 169, su iPhone SE finiva sotto il pulsante dello Storico al 25% e sotto i Jolly al 60%. Fra 222 e 266 c'è la fascia che si vede sempre su
ogni telefono: vale anche per le prossime città. Per reggere il 40% ci sono in più una cupola bassa e una torre sottile. Aggiunte per D-089 tre cose da scoprire: bandierine, drappi, un gatto nero.

**Parigi definitiva consegnata il 28/12/2026 (Designer).** Sfondo in `App/Strada/parigi/` e cuori in `App/Strada/cade/`: 0,99 MB. Torre a quota 437, punta a **215** e non a 165-180, per la stessa ragione del campanile; di sera e di notte è
spenta. Da scoprire: mulino all'inizio, mongolfiera, gatti e chiatta dei fiori a metà, ponticello in festa verso la fine. Scatti in `docs/design/T-077-febbraio/scatti-parigi.jpg`.

**Grande Muraglia e pose col cappuccio consegnate il 28/12/2026 (Designer).** `App/Strada/muraglia/` (0,80 MB) e 18 pose in `Shared/Mondo/slo/` (0,56 MB). La Muraglia corre su tutta la cresta e si riconosce in tutti e cinque i punti. Da
scoprire: capra e capretto all'inizio, aquilone e gru a metà, una capra fra i merli verso la fine. Scatti in `docs/design/T-077-febbraio/scatti-muraglia.jpg`.
**Tutto T-077: 4,51 MB su 5, spesa zero.** Resta una cosa al Developer: oggi `project.yml` copia le 36 pose anche nei widget e così si arriva a 5,5 MB; vanno lasciate fuori da lì.

**Correzioni del Director fatte il 28/12/2026 (Designer).** Parigi: mulino di legno chiaro, base di pietra, tetto grigio. Muraglia: `citta` rifatta con sole colline, pini a punta, rocce, lago e un ponte di pietra; al posto delle gru, a metà strada,
una capra passa il ponte. In più, a Parigi, tolte alcune finestre accese che galleggiavano sulla neve. Stessi nomi dei file; va sostituito anche `muraglia/piani.json`. Totale T-077: **4,43 MB** senza le pose nei widget, 5,4 con.
