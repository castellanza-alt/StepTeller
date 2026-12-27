# T-045 · «Obiettivo» al posto di «bandierina», strada dal letto al traguardo

Director, 23/12/2026. **Developer**, poi QA. Ramo `task/T-045-obiettivo`, da `task/T-041-m4b`. Decisione: D-067.

**William:** «non usiamo bandierina, è Obiettivo. E anche i simboli intermdi non hanno senso (ponte, tram, ecc) Si parte dal letto e si arriva al traguardo o
obiettivo. nel mezzo nessuna cosa così infantile.» Frasi nuove: «Vanno bene».

## Che cosa fare
1. **Parole:** la tabella «Obiettivo al posto di bandierina» in `docs/design/T-042-testi.md`, parola per parola. App, widget, notifiche, VoiceOver, notifiche già programmate
   della versione prima. Nei test nessuna frase mostrata contiene più «bandierina» o «tappa».
2. **Ultima schermata del primo avvio:** due casi, non più quattro.
3. **Strada in basso** (Home, widget medio, primo avvio): via treno, ponte, tempio e stelle; restano la parte fatta, Slo dov'è adesso e tre tacche semplici sui quarti. All'inizio un
   **letto** al posto della casa, disegnato con forme native nello stesso segno; alla fine il traguardo a scacchi. Nella schermata di blocco stesse regole.
4. Calcolo, quarti, frasi sui quarti, serie e Jolly non cambiano. Il paesaggio grande non cambia.

Lo stile può cambiare con T-044: niente lavoro in più sull'aspetto della strada oltre a questo.

## Consegna
PR in bozza sopra la #73, riga nel CHANGELOG, test verdi. Schermate in `/Volumes/SSD/Temp/NEAT/t045/`: Home, festa, widget medio, primo avvio (strada e ultima). Simulatore
solo quando lo dice il Director. Nessuna unione, nessuna build.

## Esito

### Developer, 23/12/2026 (ramo task/T-045-obiettivo, da task/T-041-m4b `26aa48a`)
**Visto nel Simulatore** (iPhone 18 Pro, iOS 27, Debug); sul telefono no. 189 test, Debug e Release riuscite, due revisioni indipendenti.
Schermate in `/Volumes/SSD/Temp/NEAT/t045/`.
- **Parole:** la tabella parola per parola. VoiceOver dice «minuti all'obiettivo», senza conto delle tappe. Un test legge i testi nel codice di app e widget e rifiuta «bandierina» e
  «tappa».
- **Notifiche già in attesa:** quelle della 1.3 e quelle delle prime build della 2.0 cambiano parole quando si apre NEAT; numeri e orario restano. Quelle già arrivate no.
- **Ultima schermata del primo avvio:** due casi, con il test. Passi non noti: prima frase.
- **Strada:** letto, tre tacche nere uguali prima e dopo Slo, traguardo a scacchi. Via anche la stella sul traguardo. Restano le orme e il tocco leggero ai quarti.
- **Schermata di blocco (rettangolare):** letto piccolo a una tinta, tacche al posto dei punti. Quella tonda non ha strada: non cambia.
- **Primo avvio, la strada:** resta la sola targa «il tuo obiettivo».
- **Lasciato com'è:** dal 21 al 25% circa (e prima degli altri quarti) la tacca bianca della schermata di blocco si confonde con la punta della barra, come i punti di prima.

**I quattro difetti minori del collaudo M4 (`comms/qa/T-041-M4.md`)**
- **1, carta del Jolly usato:** dice la serie del giorno salvato, non quella con l'obiettivo di oggi; vale anche per la notifica. Due test. La carta non l'ho riaperta a schermo.
- **2, falso zero:** finché Slo non parte, numero, minuti e fumetto non si vedono; il numero compare già in corsa. Vale anche alla prima apertura del giorno. Registrato con
  8.300 passi, e con «Riduci movimento». Uno 0 vero si vede ancora.
- **4, VoiceOver nella festa:** titolo, passi, giorni, pulsante. Letto nell'albero, non sentito con VoiceOver acceso.
- **8, foglio di Salute:** di giorno è chiaro dall'apertura alla chiusura, provato col foglio vero. Mentre è aperto l'orologio in alto è nero sul blu; poi torna bianco. Di notte
  resta scuro, letto nel codice.

**Serie persa comunque (decisione del Director):** se dopo il giorno coperto dal Jolly c'è un giorno mancato, la carta «Ci ha pensato un Jolly.» e la sua notifica non ci sono; una
notifica in attesa si ritira. Restano quando la serie si salva davvero. Con i test (un Jolly e due giorni saltati; due Jolly; serie nuova). Non rivisto a schermo.

**Non visto:** widget e schermata di blocco veri (solo l'anteprima di prova), SE e Pro Max, notifiche.
23/12, sera: 181388b visto dal Director nelle nove schermate. **Decisione del Director:** se i Jolly non coprono tutti i giorni saltati e la serie è persa, la carta «Ci ha pensato un Jolly.» e la sua
notifica non compaiono. Nessuna frase nuova.
