# T-047 · Inverno nella 2.0: neve che scende, stagione come pacchetto

Director, 23/12/2026. **Developer**, poi QA. Ramo `task/T-047-natale`, da `task/T-045-obiettivo` (9639d9d). Decisioni: D-070, D-071.

**Riscritto la sera del 23/12.** William: «No, non voglio un interruttore, vorrei che facessimo degli aggiornamenti stagionali.» Quindi niente interruttore, niente date, niente testo in Impostazioni.
Paesaggio con la neve posata e sciarpa li disegna il Designer (T-046) e arrivano dopo, già dentro le immagini e i file di Slo.

## Che cosa fare
1. **Neve che scende** nel mondo illustrato (`RoadLife`) al posto dei petali, sempre: pochi fiocchi, lenti, di due o tre grandezze, alcuni dietro Slo e alcuni davanti. Mai sopra fumetto, numeri, targhe o
   pulsanti. Giorno, sera e notte. Con Riduci movimento nessun fiocco. Ferma quando l'app non è in vista.
2. **Una stagione è un pacchetto:** immagini, `mondo.json` (dice anche che cosa scende: neve, foglie, niente) e file di Slo. Cambiare stagione vuol dire sostituire quei file. Nessuna struttura in più.
3. Il Jolly in regalo di Natale resta com'è, con le sue date. Nessuna icona di stagione.

## Consegna
PR in bozza sopra la #75, riga nel CHANGELOG, test. Un video breve della Home con la neve in `/Volumes/SSD/Temp/NEAT/t047/` e fotogrammi al secondo misurati, con e senza neve.
Un simulatore alla volta, spento alla fine se acceso da te. Nessuna unione, nessuna build.

## Esito
Developer, 23/12/2026. Fatto. Ramo `task/T-047-natale`, PR in bozza sopra la #75.

**Neve.** `App/Slo/Snow.swift`: 35 fiocchi in tre distanze (dietro le case, dietro Slo, davanti a lei), ognuna con la sua velocità quando la strada scorre. Sta tutta nel mondo, sotto l'interfaccia:
fumetto, numeri, targhe e pulsanti le passano sempre davanti. Con una carta del Jolly aperta i fiocchi davanti spariscono. Con Riduci movimento nessun fiocco; con l'app fuori vista stanno fermi.
C'è anche nel primo avvio, che usa la stessa strada. Con la neve niente petali e niente lucciole.

**La stagione è questo pacchetto.** Per cambiarla si sostituiscono i file, il codice non cambia:
- `App/Strada/`: immagini e `mondo.json`, rifatti da `scripts/strada.py <consegna>`. Che cosa scende si sceglie lì, in `CADE`: neve, foglie (o petali: `petalo-<luce>.png` e il riquadro
  dell'albero da cui cadono) oppure niente. In `mondo.json` è `falls`;
- Slo: `slo.riv`, `slo-entrata.riv`, i fermi in `Shared/Mondo/slo/`;
- widget: `LiveActivity/Sfondi/`;
- le due frasi d'inverno di T-048 arrivano con T-049.

**Tolto:** `Season` (date del tema di Natale, D-037) coi suoi test, non serviva più a nessuno; petali e lucciole da `App/Strada`, che con la neve non si usano (restano nella storia di git e nella
consegna di T-042). L'interruttore non è mai uscito dal mio ramo. La chiave `stepteller.seasonal` resta in iCloud e nei Backup, solo per non perdere nulla nei file della 1.2.
Nel catalogo restano, inutilizzati, i due testi vecchi `set.season.*`: si tolgono con T-048.

**Prove.** `swift test`: 185, nessuno fallito. Debug e Release compilate. Sul simulatore iPhone 18 Pro: giorno, sera e notte, cammino, festa, carta del regalo, primo avvio, Riduci movimento acceso e
spento, più uscite e rientri, luglio (nevica lo stesso), pacchetti finti «foglie» e «niente».
**Fotogrammi al secondo** (simulatore, solo processore, tre giri per parte): fermo 59,8–60,3 con la neve e 60,2–60,4 senza; corsa su tutta la strada 60,0–60,1 e 60,0–60,1; saltati al massimo 1 su
2.600 in entrambi i casi; memoria uguale. Su un iPhone vero non è misurato.
**Revisione indipendente:** tre rilievi, tutti corretti. All'inizio e alla fine della festa di un Jolly i fiocchi saltavano di posto (ora seguono la strada); la dissolvenza con Riduci movimento
poteva restare ferma a metà (tolta: spariscono subito); per qualche decimo un fiocco poteva passare sopra la carta. Riprovati sul simulatore l'arrivo della carta e Riduci movimento con l'app
davanti; della chiusura ho guardato solo com'è dopo.
**In `/Volumes/SSD/Temp/NEAT/t047/`:** `home-neve.mp4` (16 secondi), `home-giorno.png`, `home-sera.png`, `home-notte.png`, `festa.png`, le misure `giro-*.json`.
