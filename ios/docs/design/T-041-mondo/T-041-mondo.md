# T-041, la Home nel mondo illustrato (D-062)

> **Aggiornamento 23/12/2026.** Vale `M3-immagini.md` dove contrasta con questo testo: strada lunga 2.500 punti, luna ferma, treno sul viadotto,
> ramo di ciliegio nuovo (non più dal video). L'interfaccia è quella di `../T-042-interfaccia/`.


Ramo `design/T-041-mondo`. Immagini e video stanno sull'SSD (`/Volumes/SSD/Temp/NEAT/t041/`): qui ci sono solo sorgenti, testi e misure.

## M1. La testa nuova: scartata da William il 23/12/2026

«Testa usiamo la vecchia.» **Slo tiene la testa di oggi**: in `slo.riv`, `primo-avvio.riv` e `slo-entrata.riv` non cambia nulla.
La proposta (testa larga 1,31 volte l'altezza, contro 1,12) resta in `testa.py`, che serve ancora perché scrive anche i pezzi di oggi
nelle tre luci (`slo/oggi`). Tavole: `M1-testa.png`, `M1-home.png`.

## Il paesaggio: approvato da William il 23/12/2026

`gen/canva-1-4x.jpg`, 7104 × 3584, fatto dal Director con Canva: 1 immagine e 1 ingrandimento di 4 volte. Il Designer non ha
generato nulla. Riferimento: ritaglio 1968 × 984 della striscia ricostruita dal video. Testo usato:

> Redraw the reference landscape as a clean, finished side-scrolling game background, in the same Japanese anime illustration style: crisp black ink outlines, saturated cel-shaded colors, deep blue sky with big white cumulus clouds, snow-capped volcano in the distance, small white town on green hills, red arched wooden bridge over a rocky stream, traditional wooden houses with grey tiled roofs, an elevated railway with a red and white train on the left, a red stone lantern on the right. Keep the same composition and the same places, seen straight from the side. A flat pale stone walkway runs perfectly horizontal across the whole width near the bottom, with a dark grey stone retaining wall with hanging green leaves below it. The walkway is empty. No characters, no animals, no people, no flags, no text, no letters, no interface, no frame, no blurred foreground leaves. Everything in sharp focus, very detailed, clean edges.

I piedi di Slo stanno a 0,882 dell'altezza dell'immagine; 5,26 pixel dell'immagine fanno un punto dello schermo.

## M2. La prova animata

`M2-prova.mp4`, 1080 × 2340, 60 fotogrammi al secondo, 15 secondi, senza audio.

| Secondi | Che cosa succede |
| --- | --- |
| 0–3,6 | giorno: Slo cammina e guarda le case; la bandierina si accende di rosso all'arrivo |
| 3,6–6,1 | si ferma, guarda chi guarda, parla, poi guarda il ponte |
| 6,1–13 | riparte; fra 6,6 e 8,6 viene sera, fra 9,7 e 11,8 notte: luna, stelle, finestre, lanterna, lucciole |
| 13–15 | si ferma alla lanterna, che la scalda di lato, e parla |

**Piani e velocità** (strada = 1): cielo 0,10, monte 0,20, città 0,45, case 0,80, strada 1, fronde davanti 1,45–1,6.

**Passo:** 2,4 cicli al secondo, 23,7 pt per ciclo; la strada scorre quanto il piede a terra, e le due camminate finiscono col piede
sotto il corpo: la fermata non scivola.

**Sera e notte** sono ricolorate in locale dalla stessa immagine, non rigenerate con Canva: con i piani separati il disegno deve combaciare
punto per punto, e un'immagine nuova non lo garantisce. Ogni piano ha tre colori e si passa dall'uno all'altro sfumando. Le luci accese
stanno nel piano, l'alone si somma.

**Fumetto:** 172 pt di testo invece di 258 e fondo a y 411 invece di 425. Così resta staccato dalla testa di oggi, che è più alta di
3,4 pt, e lascia vedere il ponte. Le frasi vanno su due righe corte; sono provvisorie, i testi li approva William.

**Bandierina:** oggetto a parte, 74 pt davanti al centro di Slo quando la tappa è presa, così non le finisce dietro.

**Che cosa è provvisorio.** Dietro case e monte il disegno mancante è riempito con pezzi dello stesso paesaggio. Il ramo di ciliegio
davanti viene ancora dalla striscia del video. Il treno non passa: resta fuori dal tratto mostrato, e sotto non c'è disegno. È un filmato, non codice:
nell'app non è stato provato. **Per l'app** mancano Riduci movimento (piani e Slo fermi, cambia solo la luce), testo grande,
VoiceOver, SE e Pro Max.

Sorgenti: `piani.py` (piani e luci), `prova.py` (regia), `figura.py` (Slo), `comandi.py` (barra, pannello, fumetto), `fermo.py`.
Le immagini che servono per tutta la strada: `M3-immagini.md`.
