# T-046 · Paesaggio di città, meno Giappone; neve e sciarpa

Director, 23/12/2026. **Designer.** Ramo `design/T-046-citta`, da `design/T-041-mondo`. Decisione: D-070. Valgono D-064, D-065, D-067, D-068.

**William:** «Usiamo lo stile che abbiamo adesso, però rendiamolo meno Giappone, perché in fondo noi non viviamo in Giappone, quindi cerchiamo di usare un paesaggio urbano meno
caratteristico del Giappone. E poi, siccome siamo in periodo natalizio, io direi di mettere un po' di neve in giro, magari qualcosa addosso a Slow che sia prettamente natalizio, una
sciarpa tipo, e basta.»

## Che cosa resta
Segno, colori, interfaccia, testi e Slo di oggi. Del paesaggio: cielo, nuvole, colline, città bianca con la torre, alberi verdi, torrente, muretti, strada col muro d'edera, viadotto e treno.
Misure, piani e velocità di `mondo.json`: i pezzi nuovi entrano al posto dei vecchi.

## Che cosa cambia (piano «case» e «monte»)
| Oggi | Diventa |
|---|---|
| monte a cono isolato | catena di montagne innevate, più cime irregolari |
| casa di legno col ciliegio | casa di partenza a due piani: intonaco, persiane, balcone, tegole rosse; albero comune |
| casetta sotto il viadotto, pali di legno | case basse o botteghe di città; pali della ferrovia di metallo, o niente |
| case bianche e nere sul torrente | fila di palazzi con negozi al piano terra e tende |
| ponte rosso ad arco | ponte di pietra o mattoni |
| lanterne di pietra | lampioni, accesi di sera e di notte |
| tempio sulla roccia | piazzetta con torre dell'orologio civica |
| acero rosso e giardino | parco di città: panchina, platano, lampione |
| petali di ciliegio | neve |

Una città europea qualunque: nessun monumento riconoscibile, nessuna scritta sulle insegne, nessuna croce o altro simbolo religioso, nessuna persona. Deve sembrare **città**, non campagna.

## Inverno (D-071: vale per tutta questa versione, non si spegne)
- **Neve in giro:** su tetti, rami, parapetti, lampioni e bordi della strada, più pochi fiocchi che scendono piano. «Un po'»: si vedono ancora i colori della città. Nei sorgenti la
  neve posata sta **separata**, perché la città senza neve servirà in primavera; all'app si consegnano immagini uniche con la neve già dentro.
- **Sciarpa a Slo:** rossa a righe bianche, o un'altra soluzione se il rosso si perde contro il guscio. Un capo si muove col passo. Va bene in tutte le pose, nel primo piano dell'avvio e nei widget.
  Pezzo sostituibile: in futuro al suo posto maschera o costume.
- **E basta:** niente cappello, luci, regali, abete, slitta, icona di Natale. Deve andare bene anche a febbraio.

## Immagini
Canva funziona di nuovo (provato dal Director il 23/12). Il primo pezzo, `MAHelXl04Dc` in Canva, è nello stile giusto: casa gialla con persiane, panetteria con la tenda, lampione, albero; si può usare.
Dare come riferimento i pezzi di oggi (`t041/m3/`). **Al massimo 10 immagini e 8 ingrandimenti**; se la quota finisce ci si ferma e si dice, nessun acquisto né prova gratuita (D-035). Nei testi
mandati a Canva niente nome dell'app né di persone. Di sera e di notte si ricolora come in M3, senza generare altro.

## Consegna, in `/Volumes/SSD/Temp/NEAT/t046/`
1. **Prima un video**, 10 s, 60 fps, 1178 × 2556, sotto i 25 MB: la Home di giorno coi testi e la strada di T-045, Slo **com'è nell'app** (disegno e passo) con la sciarpa, neve, dalla casa in poi. Almeno
   tre pezzi nuovi attraversati. Più un fermo di notte dello stesso punto. Si comincia coi pezzi che si vedono nel video, gli altri dopo.
2. **Dopo il sì di William:** tutta la strada nelle tre luci con la neve, primo avvio, Storico, festa, fondali dei widget, sciarpa nei file Rive e nelle pose dei widget, specifica per il Developer.

Prima di consegnare: guardare i fotogrammi ingranditi, nessun pezzo tagliato né giunta, fumetto e numeri leggibili con la neve, piedi che non scivolano. Dire quante immagini di Canva sono state usate.
Niente simulatore: è del Developer. Nessun processo lasciato acceso.

## Seconda consegna (24/12/2026)
**William ha detto sì** al video e alla notte («Sì ok tutto»). Aspetto, neve e sciarpa restano quelli visti: non si ridisegna niente di ciò che c'è nel video. Adesso serve una build di TestFlight, quindi in due pezzi,
così il Developer comincia col primo mentre finisci il secondo.

**A. La Home intera, da consegnare per prima**
1. Tutta la strada nelle tre luci (giorno, sera, notte): i pezzi che mancano nella tabella sopra (ponte di pietra, piazzetta con l'orologio, parco di città, palazzi rosa), dalla casa al traguardo. La sera non
   l'ha ancora guardata nessuno: guardarla per prima.
2. File per l'app nello stesso formato, coi nomi, le misure e il peso di quelli di oggi; neve posata già dentro; `mondo.json` aggiornato. Se il peso totale cresce, dire di quanto.
3. Sciarpa nei file Rive: gruppo suo, due posti nell'ordine di disegno, il capo che si muove in tutti gli stati (fermo, passo, corsa, festa, sonno, primo piano dell'avvio). Solo `rive` in locale: niente login, `push`,
   `publish` né piani a pagamento.
4. Specifica per il Developer: che cosa sostituisce che cosa, e che cosa si cancella.

**B. Tutto il resto, subito dopo**
Primo avvio, fondale dello Storico e delle Impostazioni, festa e carta del Jolly, fondali dei widget nelle tre luci, pose dei widget con la sciarpa. Nessun pezzo di paesaggio giapponese deve restare nell'app: elencare
i file vecchi da togliere.

**Da consegnare in chat al Director:** un fermo per ognuna delle tre luci su ponte, piazza e parco, e un video breve della strada intera di giorno, in `/Volumes/SSD/Temp/NEAT/t046/`. Il tetto di Canva resta quello di prima: usate 1 immagine
su 10 e 1 ingrandimento su 8; nessun acquisto. Un commit e un messaggio alla fine di A, un altro alla fine di B.

## Esito
