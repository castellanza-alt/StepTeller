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
