# T-085 · Slo si addormenta nel guscio

Designer, 29/12/2026 · decisioni D-094 e D-096 · ramo `design/T-085-guscio`. Stato: **parte B1 consegnata.** William ha detto sì al video del terzo giro; il file per l'app è `ios/App/Slo/slo.riv` di questo ramo. Manca il codice (B2, Developer).

## Parte B1: per il Developer
**File, già al loro posto**
- `App/Slo/slo.riv`: 1,58 MB (era 506 KB). Con `guscio` a 0 è quello di oggi: 85 situazioni su 85 identiche punto per punto (`controlli/identita.py`).
- `App/Strada/slo/guscio_<giorno|sera|notte>[_mascherina|_cappuccio].webp`: nove pose ferme, 560 × 560, 13-21 KB l'una. Sono un fotogramma del file Rive, mezzo secondo dopo `guscio` = 2. **Stanno tutte in `Strada`, anche quelle senza accessori**, così i widget restano come sono: `WorldArt.slo` oggi cerca quelle senza accessori altrove, serve una riga. `dorme_*` non è toccata.

**L'ingresso nuovo: `guscio`** (numero, nel ViewModel «Slo», di fabbrica 0)

| Valore | Che cosa fa | Durata |
|---|---|---|
| 0 | In piedi, com'è oggi. Se era giù si rialza in fretta da dov'è | circa 0,9 s |
| 1 | Scena 1: sbadiglia, si sdraia, poi dorme da sola | 5,45 s, poi respira |
| 2 | Dorme già, da subito | un respiro ogni 3,40 s |
| 3 | Scena 4: si alza con calma, poi è quella di sempre | 4,40 s |
| 4 | In piedi subito, senza movimento | un fotogramma |

La scena 3 è il `tocco` di sempre, mandato mentre dorme: 2,70 s. Un altro tocco durante la scena non la fa ripartire. Dopo la scena 4 `guscio` può restare a 3.

**In che ordine**
1. `luce` e `accessorio`, come oggi. Possono cambiare anche a metà scena.
2. `cammina`, `corre`, **`dorme` e `parla` a falso**. Finché `guscio` non è 0, `dorme` resta falso: è il sonno in piedi di oggi. `parla` non serve, la bocca della scena 3 si muove già.
3. `guscio`.
4. La sera: 1 una volta, le aperture dopo 2. La mattina: 2 prima che si veda, poi 3 quando la Home è in vista.
5. Una festa mentre dorme: `guscio` a 0, **1,2 s**, poi `esulta` o `saluta`; mandati prima si perdono. Con `guscio` a 4 bastano 0,3 s.
6. `annuisce` mentre è a terra: non mandarlo, sposta tutta la figura.

Se cammina o corre, `guscio` = 1 aspetta che sia ferma.

**Da sdraiata la strada non deve scorrere.** Se la Home fa la camminata mentre `guscio` è 1, 2 o 3, Slo scivola lungo la strada dormendo (visto nell'app di prova). La sera prima cammina e poi si sdraia; se dorme già, è subito al suo posto. La mattina prima la scena 4, poi la camminata.

**Il fumetto** (punti a scala 1 nel riquadro 280 × 280; i piedi sono a 256)

| | In piedi | A terra |
|---|---|---|
| Cima della testa | 82 | 174 |
| Con la mascherina | 75,5 | 168 |
| Col cappuccio | 70 | 163 |
| «z» più alta | | 149,5; col cappuccio 134,5 |
| Centro della testa, orizzontale | 146 | 158 |

In `HomeView`, da addormentata: `head` = `feet − 95u` al posto di `187u`, e `zeds` = **28** al posto di 46. Va bene per tutti e tre i casi. Provato nell'app su Pro Max, SE e SE col testo molto grande: le «z» restano sotto il fumetto.
Durante le scene 1 e 4 il fumetto non c'è, come nel video: torna a 5,45 s e a 4,40 s. Se servisse seguirla, la cima della testa:
- scena 1: 82 fino a 3,2 s, poi 3,4 = 90 · 3,6 = 102 · 3,8 = 112 · 4,0 = 122 · 4,2 = 134 · 4,4 = 149 · 4,6 = 169 · 4,8 = 176 · ferma a 175;
- scena 4: 174 fino a 2,4 s, poi 2,6 = 160 · 2,8 = 142 · 3,0 = 126 · 3,2 = 110 · 3,4 = 94 · 3,6 = 81.

Riquadro per VoiceOver e per il tocco, da addormentata: da 61 a 201 in orizzontale, alto 95 dai piedi.

**«Riduci movimento»:** la posa `guscio_*`, ferma, con la dissolvenza breve; Rive non serve.

**Diverso dal video, apposta**
- Il lembo della sciarpa è curvo e l'orecchio del cappuccio sta davanti, com'è oggi nell'app; nel video erano dritto e dietro.
- Col cappuccio le «z» nascono più in alto e a destra: prima stavano sopra l'orecchio.
- Di sera il corpo ha la tinta della sera (nei pezzi aveva quella del giorno).
- La luce sfuma in 0,6 s anche a metà scena.

**Come è stato provato**
- Contro il video: scene 1-4 nelle tre luci, senza accessori, con la mascherina e col cappuccio. Lo scarto medio è fra l'1 e il 4%, tutto sui bordi e nei punti qui sopra.
- Interruzioni: oltre 40 punti, fotogramma per fotogramma, a metà delle scene 1, 3 e 4 e mentre dorme. Nessun salto e nessun pezzo in vista; cambiano di colpo solo occhi e bocca, come sempre. Se la si sveglia di colpo le «z» spariscono in 0,15 s.
- Dopo un giro intero torna quella di oggi: 12-14 punti diversi su 313.600 dopo la scena 4, zero negli altri casi.
- Nell'app, sul simulatore: le quattro scene in fila col cambio di luce, in pari col video al fotogramma (`T-085-confronto-app.mp4`). L'app di prova è la 2.2 con `controlli/prova-b1.diff`, che **non va nel repo dell'app**: serve solo a vedere dove si aggancia `guscio`.
- Mattina appena aperta l'app, con la mascherina: dorme e poi si alza. Dalla posa ferma all'animata, con Rive in ritardo di 4 secondi: cambia sul posto, senza salto.
- Costo sul Mac: 0,14 millesimi di secondo a fotogramma, come oggi.
- **Non provati:** iPhone vero; `annuisce` da sdraiata; una festa vera che la sveglia nell'app (provata solo in Rive).

**Rifare i file:** `slo_guscio.py <Rive di oggi> <cartella nuova>`, poi `rive <cartella> --once`. Pose ferme: due cartelle con fondo `FFFFFF` e `000000` come terzo argomento, poi `pose_ferme.py`. Prima `sdraiata.py pezzi`. Gli script in `controlli/` usano le cartelle di `/Volumes/SSD/Temp/NEAT/t085/`.

## Terzo giro: il guscio della sua misura
**Per l'app vale la parte B1 qui sopra; questa sezione spiega com'è fatta la figura. Quelle dopo (metodo, pose, quattro scene, video) descrivono il giro bocciato e restano solo come storia,** tranne occhi, ciglia e regole della sciarpa.

**Le proporzioni cambiano mentre si sdraia** (William, 29/12/2026: «il guscio si incrementa di volume del 15% e la testa si riduce del 15%»). Vale solo per queste scene e supera la regola «una misura sola».

| | In piedi, com'è oggi | Addormentata | Prima di questa decisione |
|---|---|---|---|
| Guscio intero, larghezza in px di Slo | 600 | **690** | 600 |
| Testa, con tutto quello che ci sta sopra | 1,00 | **0,85** | 1,00 |
| Guscio che si vede, px² di Slo | 65.700 | **120.000** | 71.800 |
| Cima del guscio, dall'alto della testa | | **12%** | 36% |

Il guscio è +15% in larghezza e in altezza, ma quello **che si vede** è quasi il doppio di quando è in piedi: cresce lui e intanto la testa più piccola lo scopre.

**Le misure seguono la posa, non il tempo.** Il guscio cresce con l'inclinazione (`misura` in `guscio_solido.py`: 1 fino a 7 gradi, piena a 80), la testa cala con la sua discesa (`piccola` in `sdraiata.py`). Quindi a figura ferma non cambia niente, nel respiro nemmeno, e la mattina la strada opposta viene da sé.

| Scena 1, secondi | 3,4 | 3,6 | 3,8 | 4,0 | 4,2 | 4,4 | 4,6 | 4,8 |
|---|---|---|---|---|---|---|---|---|
| Testa | 1,00 | 0,98 | 0,96 | 0,94 | 0,92 | 0,89 | 0,86 | 0,85 |
| Guscio | 1,00 | 1,00 | 1,01 | 1,04 | 1,07 | 1,10 | 1,14 | 1,15 |

Le gambe si piegano da 3,12, il mento tocca a 4,80. In un fotogramma la testa cambia al massimo dello 0,34% la sera e dello 0,29% la mattina, il guscio dello 0,29% e dello 0,42%.

- **La testa** si rimpicciolisce attorno al mento, che resta nello stesso punto a terra; il cuscino della sciarpa cala con lei.
- **Contorni:** quello della testa resta di 11 px come gli altri pezzi grazie a una sagoma nera dietro (`testa_bordo`, un file da 2 KB per tutte le luci). Le righe del guscio sono disegnate più sottili di quanto lui cresce.
- **Ciglia da chiusa** ingrossate del 15%, solo in queste scene.
- **Cuscino:** ha il giro dietro la nuca, che si vede quando alza la testa.

Il guscio è un solido visto da inclinazioni diverse: mezza sfera col bordo compreso, rosso sopra e crema sotto. `guscio_solido.py` lo disegna a qualunque inclinazione (0 in piedi, 83 a terra), con le scaglie prese dal disegno a quattro zampe di William.

**Scelta la A** (Director, 29/12/2026): bordo dietro la testa. La B è scartata e tolta dal codice; resta nelle tavole `A-e-B.jpg` e `misure.jpg`, che hanno ancora le misure di prima.

**Una figura sola per tutto il movimento** (`sdraiata.py`): ogni posa è un elenco di numeri, le braccia di oggi fanno da zampe davanti, il capo della sciarpa è lo stesso pezzo che si stende. Mascherina e cappuccio stanno sulla testa, i pezzi di oggi senza modifiche.

### Quanti disegni del guscio, e quanto pesano
**16 disegni, e a 60 fotogrammi al secondo regge.** Con 16 l'errore rispetto a un guscio perfetto (0,024) è più piccolo di quanto il guscio si sposta da un fotogramma all'altro (0,037).
**Tutti i pezzi nuovi pesano 922 KB** in tre luci (97 file; prima della crescita 823 KB); `slo.riv` passa da 506 KB a 1,57 MB con le animazioni comprese. In memoria i pezzi nuovi occupano 21 MB.

Fra un disegno e l'altro il guscio si sposta e gira rigido, e il successivo gli compare sopra in dissolvenza mentre il primo resta pieno. Il cambio secco invece si vede anche con 24. «Colpo» = il cambio più forte fra due fotogrammi, in volte il movimento vero:

| Disegni | Distanza dal perfetto | Colpo, dissolvenza | Colpo, cambio secco |
|---|---|---|---|
| 8 | 0,048 | 2,0 | 4,2 |
| 12 | 0,032 | 2,0 | 3,4 |
| **16** | **0,024** | **1,7** | 3,1 |
| 24 | 0,015 | 1,5 | 3,9 |

Provato con un file Rive vero, in locale (`prova_rive_sdraiata.py`): scene 1, 2 e 4, compilato senza errori né avvisi; fotogrammi di Rive e del video diversi in media dello 0,2-0,3%, crescita compresa. Sul Mac un fotogramma costa in media 0,17 millesimi di secondo, oggi 0,14. **Su un iPhone vero non è provato.** Il video usa gli stessi 16 file.

### Le scene del terzo giro
`scene_sdraiata.py`, tempi in secondi dall'inizio della scena.
- **1 · Si sdraia, 5,45:** sbadiglia, la testa ciondola una volta, si carica, piega le gambe, il corpo si inclina, il mento tocca a 4,80 e rimbalza appena; il guscio la segue in ritardo di 2 fotogrammi, coda e lembo della sciarpa di 4; le zampe rientrano.
- **2 · Dorme, un respiro ogni 3,40:** il primo è il sospiro, quasi doppio. Respira tutta: guscio che si alza poco, testa che segue. Una «z» che sale.
- **3 · La tocchi, 2,70:** apre un occhio solo a 0,16, la testa si alza appena, borbotta, richiude a 1,98. Il guscio non si muove e non cambia misura.
- **4 · La mattina, 4,40:** apre gli occhi, si stiracchia con le zampe davanti, a 2,30 si rialza per la strada opposta, in vista.

Come sono stati chiusi i punti del Director:
- **Bordo crema 1 → 2:** in piedi il guscio solido ha la stessa larghezza di bordo di quello di oggi e cresce con l'angolo; sotto i 3,5° c'è proprio il guscio di oggi.
- **Sciarpa 8 → 9:** la fascia sparisce sotto il mento che scende, il cuscino esce da sotto dopo che il mento ha toccato. Il lembo resta attaccato e, quando tocca, si corica sul selciato.
- **Zampe:** la destra è a terra davanti e rientra sotto il cuscino; la sinistra scivola dentro senza fermarsi.
- **Ombra** a terra anche sotto guscio e coda.

Comandi: `sdraiata.py pezzi`, `sdraiata.py <pezzi> <uscita> <luce> [posa…]`, `quanti_disegni.py 8 12 16 24`, `prova_rive_sdraiata.py <rive di oggi> <rive nuovo>`, `video_sdraiata.py prova|foglio|salti|video`. `tavole3.py` ha fatto le tavole A e B col codice di `03d7203`: con quello di adesso non è riprovato.

## Verifica tecnica
1. **`slo.riv` può averli, senza toccare nomi e ingressi di oggi.** Provato con un file vero: aggiunti un ingresso (`guscio`, di fabbrica 0), uno strato e due gruppi. Con `guscio` a 0 i quattro fotogrammi confrontati (passo col cappuccio, sonno con la mascherina, due dopo l'uscita dal guscio) sono identici a oggi, zero pixel di differenza.
2. (Solo per il giro bocciato: ora stanno sulla testa.) **Mascherina e cappuccio attaccati alla testa non reggono:** il bordo del guscio passerebbe loro sopra. Proposta: quando dorme restano fuori, addosso al guscio. La mascherina è la stessa, senza nastro; il cappuccio è ridisegnato largo, lungo il bordo. Sempre comandati da `accessorio`.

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

Non toccati: `dorme_*`, widget, icona, codice Swift dell'app.

## Esito
Vale anche come Esito di `ios/tasks/T-085-slo-nel-guscio.md`, che su questo ramo non c'è: unire `main` qui dà un conflitto in `T-082-anteprima.md`, lasciato al Director.

**29/12/2026, primo giro.** Consegnati verifica e foglio. Spesa zero, niente simulatore. Non provati: il movimento, gli accessori sul guscio dentro Rive (visti solo nel foglio), la sera nel foglio (i pezzi ci sono). Prossimo passo, dopo la risposta del Director: il video, poi l'ingrandimento rallentato delle scene 1 e 4.

**29/12/2026, secondo giro.** Corrette le pose 4, 5 e 6; consegnati in `/Volumes/SSD/Temp/NEAT/t085/` il video (`T-085-home.mp4`), il rallentato delle scene 1 e 4 (`T-085-rallentato.mp4`, un quarto di velocità) e la striscia. Spesa zero. Il file è largo 1178 e non 1179: il formato vuole lati pari, come nei video di prima. Non provati: le scene dentro Rive e nell'app, gli accessori in movimento, la luce della sera, la polvere.

**29/12/2026, William: video bocciato** («il guscio diventa immenso»).

**29/12/2026, terzo giro, prima consegna.** Pose ferme A e B, tre pose del passaggio, misura del guscio: 600 in piedi e 600 a terra. Tavole in `/Volumes/SSD/Temp/NEAT/t085/` (`T-085-A-e-B.jpg`, `T-085-misure.jpg`, `T-085-passaggio-grezzo.jpg`), copie qui. Spesa zero, niente simulatore. Non provati: il movimento coi suoi tempi, le scene in Rive, la sera, il giorno sulla Home, gli accessori in movimento.

**29/12/2026, terzo giro, video.** Scelta la A. Prova in Rive: 16 disegni, regge. Consegnati in `/Volumes/SSD/Temp/NEAT/t085/` il video della Home (`T-085-si-sdraia.mp4`) e il foglio delle scene 1 e 4 a 10 fotogrammi al secondo (`T-085-foglio-10fps.jpg`, copia qui). Spesa zero, niente simulatore. Non provati: iPhone vero, scena 3 dentro Rive, luce della sera e accessori in movimento.

**29/12/2026, terzo giro, proporzioni.** Decisione di William: a terra guscio 690 e testa 0,85. Consegnati in `/Volumes/SSD/Temp/NEAT/t085/` il video della Home (`T-085-si-sdraia-2.mp4`) e il foglio delle scene 1 e 4 a 10 fotogrammi al secondo (`T-085-foglio-10fps-2.jpg`, copia qui al posto di quella di prima). Prova in Rive rifatta. Spesa zero, niente simulatore. Non provati: iPhone vero, scena 3 dentro Rive, luce della sera e accessori in movimento.

**29/12/2026, parte B1.** Video accettato da William. Consegnati `slo.riv` definitivo, nove pose ferme `guscio_*`, misure e ordine degli ingressi (in cima a questa nota) e il video di confronto `T-085-confronto-app.mp4` in `/Volumes/SSD/Temp/NEAT/t085/`. Spesa zero, Rive solo in locale, simulatore solo coi due dispositivi già approvati e senza pannello. Non provati: vedi «Come è stato provato».
