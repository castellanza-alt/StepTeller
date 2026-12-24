# T-059 · Il faccione di Slo a ogni avvio (prova da vedere), più due minori

Director, 24/12/2026. **Developer.** Ramo `task/T-059-faccione`, da `task/T-057-ritocchi` (fd9c032). William sulla 1.265.1: «Molto molto bella. Il faccione di Slo è proprio bello, forse lo metterei sempre come splash iniziale.»
Dice «forse»: prima vede un **video**, poi decide. Nessuna build.

## A. Il faccione, corto
Oggi l'entrata dura 4 secondi, dopo qualche istante di mondo vuoto, ed è attaccata alla presentazione. A ogni avvio serve solo la faccia:
1. A ogni **avvio da zero**, sopra la Home: il blu si scioglie **già sulla faccia grande** (niente mondo vuoto), Slo sorride o strizza gli occhi, indietreggia e finisce **al suo posto nella Home**, nella stessa posa, senza salti. Passi, serie e fumetto entrano mentre indietreggia.
2. **Al massimo 2 secondi** da quando si vede la faccia a quando la Home è pronta e toccabile. Un tocco la chiude subito. Se il numero arriva dopo, la faccia non lo aspetta.
3. Niente faccione: al rientro da sfondo, aprendo da widget o notifica (chi tocca vuole il numero), con Riduci movimento, con VoiceOver, se Rive non è pronta in tempo: in quel caso Home subito, mai un'attesa in più.
4. Festa, regalo e carta del Jolly dopo il faccione, una volta sola, come in T-057.
5. **La prima volta resta com'è:** entrata intera e presentazione, poi il faccione corto dal secondo avvio.
6. In TestFlight oggi torna ogni volta l'apertura intera (D-076). Nel ramo lascia la regola com'è e metti il faccione corto dietro `-stepteller.debugTestFlight 0` (come dallo store): la regola di TestFlight la decide William col video.

Come farlo lo scegli tu: tratto di `slo-entrata.riv` o immagine animata dall'app. Conta che sia fluida e leggera: di' quanto dura l'avvio col faccione e senza, e quanta memoria resta dopo.

**Consegna:** `/Volumes/SSD/Temp/NEAT/t059/faccione.mp4`, due avvii di fila dall'icona, uno di giorno e uno di sera, tagliato stretto, 60 fps, in verticale. Più un foglio di fotogrammi per me.

## B. Due minori di T-058
1. **«Siamo a metà!»** solo a chi è davvero lì: dal 50% al 55% dell'obiettivo; più avanti si passa alla frase che verrebbe dopo. Controlla che le altre tappe abbiano lo stesso limite. Test.
2. **Descrizione dei widget nella galleria:** non cambiarla ancora. Il testo nuovo lo approva William, poi lo traduce il Traduttore. Proposta: «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.»

## Regole
Stesse di T-057: test, Debug e Release, revisione indipendente, riga nel CHANGELOG, PR in bozza sopra la #88. Un simulatore alla volta: **il simulatore ora è tuo**, spegnilo appena hai finito, poi lo usa il Designer. Niente unito, nessuna build.

## Esito
**24/12/2026, Developer.** Fatto. Ramo `task/T-059-faccione`, PR in bozza sopra la #88. Niente unito, nessuna build.

**A. Il faccione**
- Dal blu si passa direttamente alla faccia. Slo ride, strizza gli occhi, indietreggia e si ferma dove sta la Slo della Home: 1,8 s da quando
  il blu comincia a sciogliersi, più una dissolvenza di 0,12 s. È lo stesso film dell'ingresso (`slo-entrata.riv`, non modificato): parte da
  1,45 s e nel ritorno va una volta e mezza più veloce. Di sera ha la luce della sera, di notte quella della notte.
- Serie, Jolly e passi entrano mentre indietreggia; il fumetto quando è quasi al suo posto. **Se ci sono passi nuovi**, il conto parte dopo
  che è arrivata, con la pausa di 0,35 s che c'era già. **Alla prima apertura del giorno** il numero compare solo allora, perché non si mostra mai «0 passi».
- Un tocco lo chiude subito. Festa, regalo e carta del Jolly vengono dopo, una volta sola.
- Non c'è da widget o notifica, al ritorno dallo sfondo, con Riduci movimento, con VoiceOver o se Rive non è pronta. In quest'ultimo caso
  il blu dura al massimo 0,35 s in più.
- Prima volta e regola di TestFlight invariate: la faccia corta si vede con `-stepteller.debugTestFlight 0`. Su TestFlight oggi non
  comparirebbe: **decide William col video**.

**Avvio e memoria** (simulatore iPhone, dall'inizio del processo; 3 avvii per caso)

| | Senza faccione | Con il faccione |
|---|---|---|
| Debug: il blu comincia a sciogliersi | 1,90–1,91 s | 1,94–2,01 s |
| Debug: Home pronta | 2,36 s | 3,75–3,80 s |
| Release: il blu comincia a sciogliersi | 2,01–2,06 s | 2,19–2,23 s |
| Release: Home pronta | 2,46–2,51 s | 3,98–4,02 s |
| Memoria dopo 10 s, Debug | 88–90 MB | 88–89 MB |
| Memoria dopo 10 s, Release | 94–96 MB | 94–95 MB |

In Release sono due avvii col faccione: al primo dopo l'installazione Rive non era pronta in tempo e la Home è comparsa senza.
Le misure sono precedenti agli ultimi ritocchi (motore della Home caricato prima, attesa massima scesa da 0,5 a 0,35 s) e non sono state rifatte.
Su un iPhone vero non è stato provato niente.

**Fluidità.** All'inizio c'erano due scatti di circa un decimo mentre indietreggiava: due Slo animate insieme. Ora quella della Home si prepara
sotto e sta ferma finché non si vede; nelle registrazioni resta al massimo qualche fotogramma isolato.

**B. Due minori**
1. «Siamo a metà!» solo dal 50% al 55% dell'obiettivo; un quarto e tre quarti avevano lo stesso difetto e ora hanno lo stesso limite. Test ai bordi.
2. Descrizione dei widget nella galleria: non toccata.

**Prove.** 223 test, Debug e Release. Registrati nel simulatore: giorno, sera, notte, SE, Pro Max, testo molto grande, passi cresciuti, obiettivo
raggiunto, giorno nuovo, tocco, widget, ritorno dallo sfondo, Riduci movimento, apertura intera di TestFlight. **Non provati a mano:** VoiceOver
e apertura da notifica (stessa strada del widget, letta nel codice), app già svegliata da Salute in background.

**Revisione indipendente** (Opus): nessun difetto grave. Corretti: il film restava in memoria aprendo da una notifica, il faccione poteva mancare
se iOS aveva già svegliato l'app, il tocco agiva solo alzando il dito, tempi del film senza test, commenti superati. Restano come scelte
la soglia di 0,35 s e il numero che alla prima apertura del giorno arriva dopo.

**Consegna:** `/Volumes/SSD/Temp/NEAT/t059/faccione.mp4` (giorno e sera, 60 fps) e `faccione-fotogrammi.jpg`. Il video è di poco precedente agli
ultimi ritocchi, che non cambiano quello che si vede in quei due avvii.
