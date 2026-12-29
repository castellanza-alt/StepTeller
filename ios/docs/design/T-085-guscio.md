# T-085 · Slo si addormenta nel guscio (parte A)

Designer, 29/12/2026 · decisione D-094 · ramo `design/T-085-guscio`. Stato: **video bocciato da William, terzo giro in corso: pose ferme A e B in attesa della scelta.** Nell'app e in `slo.riv` non c'è ancora niente.

## Terzo giro: il guscio della sua misura
**Vale questa sezione. Quelle dopo (metodo, pose, quattro scene, video) descrivono il giro bocciato e restano solo come storia,** tranne occhi, ciglia e regole della sciarpa.

**Una misura sola, per costruzione.** I due disegni di William, in piedi e a quattro zampe, sono lo stesso solido visto da due inclinazioni: mezza sfera di 600 px di Slo col bordo compreso, rosso sopra e crema sotto. `guscio_solido.py` lo disegna a qualunque inclinazione, con le scaglie prese dal disegno a quattro zampe. Mentre si sdraia cambia solo l'angolo (0 in piedi, 83 a terra).

| | Guscio intero | Guscio che si vede (px² di Slo) |
|---|---|---|
| In piedi, com'è oggi | 600 | 65.700 |
| Addormentata A | 600 | 71.500 (+9%) |
| Video bocciato | 1146 | |

A terra la cima del guscio sta al 36% della testa dall'alto; nel disegno di William a quattro zampe al 37%.

**Le due versioni** (`A-e-B.jpg`, `misure.jpg`). A: bordo dietro la testa. B: il bordo sale dalla sciarpa e passa sulla nuca, si ferma prima della guancia. **Consiglio la A:** è il disegno di William sdraiato, e il bordo non deve passare davanti alla testa durante il movimento. Nella B il bordo sulla nuca è un pezzo inventato, che nei suoi disegni non c'è, e dovrebbe comparire a metà strada.

**Il passaggio si può fare** (`sdraiata.py`). Una figura sola per tutto il movimento, ogni posa è un elenco di numeri: gambe piegate, corpo inclinato, mento a terra, dorme. Provato con fotogrammi in mezzo alle pose, senza tempi né rimbalzi (`passaggio-grezzo.jpg`): il guscio è sempre in vista, il centro scende di 260 px e quasi non si sposta di lato, le braccia di oggi fanno da zampe davanti, il capo della sciarpa è lo stesso pezzo che si stende. Chi copre chi, fra guscio, zampa e pancia, lo decide la profondità del solido, quindi non scatta.

Da risolvere animando:
- La fascia della sciarpa diventa cuscino fra i fotogrammi 8 e 9: oggi è un cambio secco, va fatto scivolare dietro il mento.
- Il primo fotogramma passa dal guscio dipinto a quello solido: il bordo crema è un poco più largo, va raccordato.
- In Rive il guscio che gira è una fila di disegni, uno ogni pochi gradi. Quanti ne servono e quanto pesano: da provare.

**Mascherina e cappuccio tornano sulla testa**, i pezzi di oggi senza modifiche (visti da fermi nella A, di notte). Il cappuccio largo e la mascherina sul guscio non servono più.

Comandi: `sdraiata.py <pezzi> <uscita> <luce> [posa…]`; `tavole3.py pulita|misure|striscia`.

## Verifica tecnica
1. **`slo.riv` può averli, senza toccare nomi e ingressi di oggi.** Provato con un file vero: aggiunti un ingresso (`guscio`, di fabbrica 0), uno strato e due gruppi. Con `guscio` a 0 i quattro fotogrammi confrontati (passo col cappuccio, sonno con la mascherina, due dopo l'uscita dal guscio) sono identici a oggi, zero pixel di differenza.
2. **Mascherina e cappuccio attaccati alla testa non reggono:** il bordo del guscio passerebbe loro sopra. Proposta: quando dorme restano fuori, addosso al guscio. La mascherina è la stessa, senza nastro; il cappuccio è ridisegnato largo, lungo il bordo. Sempre comandati da `accessorio`.

`dorme` resta com'è: dice se dorme. Con `guscio` si distingue «guardala addormentarsi» da «dorme già»; numeri e nomi degli stati si fissano col video.

## Metodo
- Il guscio nuovo è fatto di pezzi rigidi: cupola col bordo crema, interno, fondo, ombra dell'arco. In mezzo c'è **la testa vera di Slo**, stessa grandezza, ritagliata sull'apertura. Niente si schiaccia e niente si rimpicciolisce.
- L'arco è appena più largo della testa. Quando il bordo è sopra la cima della testa, averlo davanti o dietro è la stessa immagine: lì si cambia l'ordine, e non si vede. Poi il guscio cala rigido sulla fronte.
- Occhi solo aperti o chiusi, mai a metà: la palpebra che taglia la pupilla nera fa uno sguardo cattivo (già visto in T-037). Per «un occhio aperto» il guscio si alza di circa 8 punti, così l'occhio è intero.
- Ciglia da chiusa ridisegnate, due per occhio verso la guancia: quelle di oggi a grandezza di Home spariscono. Per ora solo in queste scene.

## Sciarpa
Quando la testa rientra, la fascia si posa a terra e fa da cuscino sotto il mento; il capo resta steso davanti a sinistra. È un pezzo a parte: dal 20 marzo si toglie (posa 9).

## Le pose
`T-085-guscio/foglio-pose.jpg`: ingrandite e, sotto, a grandezza di Home davanti alla strada vera.
Nessuna posa da far generare. Dopo il primo giro sono cambiate la 4 e la 5 (l'ombra dell'arco scende sulla fronte e sull'angolo destro; sotto il guscio alzato si vede lei) e la **6: la stiracchiata si fa a terra**, come un gatto, non più in piedi.

## Le quattro scene
Tutto in `T-085-guscio/scene_guscio.py`: solo pezzi rigidi che si spostano, girano, cambiano ordine o vengono ritagliati. Niente cresce, si schiaccia o sfuma, tranne le palle di neve e le «z». Misure in px di Slo (1 px = 0,1375 pt a scala 1), tempi in secondi dall'inizio della scena.

**1 · Si addormenta, 3,40**
| Quando | Che cosa |
|---|---|
| 0–1,12 | sbadiglia, occhi chiusi da 0,10 |
| 1,08–1,30 | si carica: va su di poco |
| 1,30–1,43 | si lascia cadere, 8 fotogrammi. La testa scende di 424 e passa **davanti** al corpo; la fascia della sciarpa la segue |
| 1,40 | sbuffo di neve ai lati e davanti ai piedi |
| 1,47 | dietro a testa e neve si cambia corpo: via quello in piedi, dentro quello a terra |
| 1,48–1,92 | il guscio grande sale da dietro, **sempre della sua misura**, con una molla corta |
| 1,92–2,18 | colpo di sonno: il mento cade sulla sciarpa e la copre, le zampe scivolano sotto |
| 2,18 | il bordo del guscio è tutto sopra la testa: passa davanti, e non si vede (sale a 172, giro −6°; controllato con `bordo.py`) |
| 2,18–2,42 | il guscio cala sulla fronte; la sciarpa si apre a cuscino da sotto la testa |
| 2,42–3,40 | dondola e si ferma |

**2 · Dorme, ciclo di 3,60:** il guscio si alza di 19 e torna giù, 1,5 dentro e 2,1 fuori; una «z» ogni mezzo respiro. Il primo e l'ultimo fotogramma coincidono.

**3 · La tocchi, 2,75:** il guscio si alza di 52, a 0,14 si apre un occhio solo, a 0,42 borbotta per un secondo, a 1,95 richiude. Le «z» spariscono al tocco. Fumetto di oggi (`slo.night`), abbassato fino alla cima del guscio.

**4 · La mattina, 2,95:** la 1 al contrario fino a quattro zampe (0–0,50); stiracchiata 0,60–1,66: zampe davanti distese, mento basso, guscio che sale, bocca aperta; si dà la spinta a 1,72 con uno sbuffo più piccolo ed è in piedi a 1,95; apre gli occhi a 2,12, un battito, sorriso di sempre.

**Il passaggio 1 → 2 al rallentatore.** I due gusci non si vedono mai insieme e nessuno dei due cambia misura: quello piccolo sparisce dietro la testa, per due fotogrammi di guscio non se ne vede, poi quello grande spunta da sotto. Striscia: `T-085-guscio/passaggio-1-2.jpg`, un riquadro per fotogramma.

**Neve o polvere.** Lo sbuffo è neve d'inverno e polvere da marzo: stesse palle, cambia solo la coppia di colori `NEVE`. Le tinte della polvere sono da scegliere.

## Il video
Girato fuori dall'app: due schermate vuote della Home vera (`home.sh`, app di prova con le modifiche di `prova-app.diff`, che non vanno nel repo) e Slo montata sopra, alla misura e nel punto presi da uno scatto dell'app. Ordine: sveglia 0,8 · scena 1 · due respiri · scena 3 · alba durante un respiro · scena 4 · posa di sempre. In tutto 22 secondi. Il cerchio chiaro del tocco serve solo a capire il video.

## File
- `guscio.py <pezzi>`: disegna i pezzi nelle tre luci. `cappuccio.py`: il cappuccio largo (usa `disegni.py` di T-077 e Chrome senza finestra).
- `pose.py <pezzi> <uscita> <luce> [posa…]`: monta le pose. `foglio.py <pezzi> <uscita.jpg>`: il foglio.
- `prova_rive.py <pezzi> <cartella di oggi> <cartella nuova>`: la prova della verifica, solo la posa «addormentata». Non è il file per l'app.
- `scene_guscio.py`: le quattro scene. `bordo.py`: da che altezza il bordo del guscio non tocca più la testa.
- `video_guscio.py prova|video|striscia|lento`: fotogrammi singoli, video, striscia, rallentato. `home.sh`, `allinea.py`, `prova-app.diff`: le schermate e la misura di Slo.
- Pezzi, pose, video e prova Rive in `/Volumes/SSD/Temp/NEAT/t085/`. La prova porta `slo.riv` a 681 KB, 165 dei quali sono i pezzi nuovi.

Non toccati: `dorme_*`, widget, icona, codice dell'app.

## Esito
Vale anche come Esito di `ios/tasks/T-085-slo-nel-guscio.md`, che su questo ramo non c'è: unire `main` qui dà un conflitto in `T-082-anteprima.md`, lasciato al Director.

**29/12/2026, primo giro.** Consegnati verifica e foglio. Spesa zero, niente simulatore. Non provati: il movimento, gli accessori sul guscio dentro Rive (visti solo nel foglio), la sera nel foglio (i pezzi ci sono). Prossimo passo, dopo la risposta del Director: il video, poi l'ingrandimento rallentato delle scene 1 e 4.

**29/12/2026, secondo giro.** Corrette le pose 4, 5 e 6; consegnati in `/Volumes/SSD/Temp/NEAT/t085/` il video (`T-085-home.mp4`), il rallentato delle scene 1 e 4 (`T-085-rallentato.mp4`, un quarto di velocità) e la striscia. Spesa zero. Il file è largo 1178 e non 1179: il formato vuole lati pari, come nei video di prima. Non provati: le scene dentro Rive e nell'app, gli accessori in movimento, la luce della sera, la polvere.

**29/12/2026, William: video bocciato** («il guscio diventa immenso»).

**29/12/2026, terzo giro, prima consegna.** Pose ferme A e B, tre pose del passaggio, misura del guscio: 600 in piedi e 600 a terra. Tavole in `/Volumes/SSD/Temp/NEAT/t085/` (`T-085-A-e-B.jpg`, `T-085-misure.jpg`, `T-085-passaggio-grezzo.jpg`), copie qui. Spesa zero, niente simulatore. Non provati: il movimento coi suoi tempi, le scene in Rive, la sera, il giorno sulla Home, gli accessori in movimento.
