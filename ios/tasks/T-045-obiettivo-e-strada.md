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
**Non ancora visto nell'app: il simulatore è del QA.** Strada, letto, titolo della festa e scritte lunghe disegnati fuori dall'app col codice vero, nelle tre luci. 186 test,
Debug e Release riuscite, revisione indipendente.
- **Parole:** la tabella parola per parola. VoiceOver dice «minuti all'obiettivo», senza conto delle tappe. Un test legge i testi nel codice di app e widget e rifiuta «bandierina» e
  «tappa».
- **Notifiche già in attesa:** quelle della 1.3 e quelle delle prime build della 2.0 cambiano parole quando si apre NEAT; numeri e orario restano. Quelle già arrivate no.
- **Ultima schermata del primo avvio:** due casi, con il test. Passi non noti: prima frase.
- **Strada:** letto, tre tacche nere uguali prima e dopo Slo, traguardo a scacchi. Via anche la stella sul traguardo. Restano le orme e il tocco leggero ai quarti.
- **Schermata di blocco (rettangolare):** letto piccolo a una tinta, tacche al posto dei punti. Quella tonda non ha strada: non cambia.
- **Primo avvio, la strada:** resta la sola targa «il tuo obiettivo».
- **Lasciato com'è:** dal 21 al 25% circa (e prima degli altri quarti) la tacca bianca della schermata di blocco si confonde con la punta della barra, come i punti di prima.

**Da vedere a schermo:** Home, festa, widget medio, primo avvio (strada e ultima), schermata di blocco.
