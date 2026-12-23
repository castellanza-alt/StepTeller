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

23/12, sera: 181388b visto dal Director nelle nove schermate. **Decisione del Director:** se i Jolly non coprono tutti i giorni saltati e la serie è persa, la carta «Ci ha pensato un Jolly.» e la sua
notifica non compaiono. Nessuna frase nuova.
