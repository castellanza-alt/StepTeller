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

## C. Dopo il sì di William (D-078)
Sullo stesso ramo, sopra c9679bf. Deve restare un cambio piccolo: dopo viene solo un collaudo breve.
1. **In TestFlight come nello store:** apertura intera la prima volta, poi il faccione corto. La regola speciale di TestFlight non serve più a nessuno: toglila (`isTestFlight`, `comesAgain`, `seeingAgain` e quello che vive solo per loro), se il risultato è
   un taglio pulito. Se toglierla obbliga a riscrivere l'avvio, spegnila soltanto e scrivi perché. L'argomento di prova per vedere l'avvio vero coi passi finti deve restare, anche con un altro nome: scrivilo nell'Esito.
2. **Primo avvio dopo l'installazione o l'aggiornamento:** nelle tue prove l'animazione non era pronta e la faccia non si vedeva. È proprio l'avvio che William guarda. Solo lì, l'attesa può arrivare a **1 secondo** in più; negli altri resta 0,35. Se nemmeno così
   è pronta, Home subito. Misura e scrivi i tempi.
3. Test, Debug e Release, revisione indipendente del solo cambio, CHANGELOG aggiornato, push. Poi scrivi al Director il commit.

## Regole
Stesse di T-057: test, Debug e Release, revisione indipendente, riga nel CHANGELOG, PR in bozza sopra la #88. Un simulatore alla volta: **il simulatore ora è tuo**, spegnilo appena hai finito, poi lo usa il Designer. Niente unito, nessuna build.

## Esito
(Developer)
