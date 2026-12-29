# T-085 · Slo si addormenta nel guscio (parte A)

Designer, 29/12/2026 · decisione D-094 · ramo `design/T-085-guscio`. Stato: **verifica e foglio delle pose consegnati, niente ancora animato.**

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
Nessuna posa da far generare. La meno espressiva è la **stiracchiata**: la testa grande copre le spalle e le braccia non possono andare in alto senza sembrare staccate. Le darà forza il movimento.

## Punti delicati per il video
- **Dalla 1 alla 2:** in piedi il guscio si vede di scorcio ed è piccolo, a terra è di fronte e grande. È il passaggio più difficile: il guscio grande deve salire da dietro mentre lei si abbassa, coperto da testa e corpo.
- **Dalla 2 alla 3:** la sciarpa passa dal collo al cuscino mentre le zampe rientrano; il cambio va coperto dalla testa che scende.

## File
- `guscio.py <pezzi>`: disegna i pezzi nelle tre luci. `cappuccio.py`: il cappuccio largo (usa `disegni.py` di T-077 e Chrome senza finestra).
- `pose.py <pezzi> <uscita> <luce> [posa…]`: monta le pose. `foglio.py <pezzi> <uscita.jpg>`: il foglio.
- `prova_rive.py <pezzi> <cartella di oggi> <cartella nuova>`: la prova della verifica, solo la posa «addormentata». Non è il file per l'app.
- Pezzi, pose e prova Rive in `/Volumes/SSD/Temp/NEAT/t085/`. La prova porta `slo.riv` a 681 KB, 165 dei quali sono i pezzi nuovi.

Non toccati: `dorme_*`, widget, icona, codice dell'app.

## Esito
Vale anche come Esito di `ios/tasks/T-085-slo-nel-guscio.md`, che su questo ramo non c'è: unire `main` qui dà un conflitto in `T-082-anteprima.md`, lasciato al Director.

**29/12/2026, primo giro.** Consegnati verifica e foglio. Spesa zero, niente simulatore. Non provati: il movimento, gli accessori sul guscio dentro Rive (visti solo nel foglio), la sera nel foglio (i pezzi ci sono). Prossimo passo, dopo la risposta del Director: il video, poi l'ingrandimento rallentato delle scene 1 e 4.
