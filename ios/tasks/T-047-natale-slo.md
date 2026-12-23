# T-047 · Natale nella 2.0: neve e interruttore

Director, 23/12/2026. **Developer**, poi QA. Ramo `task/T-047-natale`, da `task/T-045-obiettivo` (9639d9d). Decisione: D-070; meccanismo e date di D-037.

William ha chiesto «un po' di neve in giro» e una sciarpa a Slo, «e basta». Il paesaggio nuovo, la neve posata e la sciarpa li disegna il Designer (T-046) e arrivano dopo. **Qui si prepara tutto ciò che
non dipende dai disegni.**

## Che cosa fare
1. **Neve che scende** nel mondo illustrato (`RoadLife`), al posto dei petali quando la stagione è attiva: pochi fiocchi, lenti, di due o tre grandezze, alcuni dietro Slo e alcuni davanti. Mai sopra fumetto,
   numeri, targhe o pulsanti. Giorno, sera e notte. Con Riduci movimento nessun fiocco. Ferma quando l'app non è in vista, come il resto.
2. **Stagione:** `Season.christmas` già esiste (1/12–6/1). Un punto solo che dice «Natale sì o no», usato da neve, neve posata, sciarpa e widget. Si aggiorna a mezzanotte e al ritorno nell'app.
3. **Interruttore** in Impostazioni, nello stile di oggi, sulla chiave `stepteller.seasonal` che c'è già (Backup e iCloud compresi), acceso di serie. Titolo di prima («Temi stagionali» o com'è nel catalogo).
   Descrizione **da approvare da William**: «Dal 1° dicembre al 6 gennaio: neve e sciarpa per Slo.»
4. **Posto per i disegni:** strati di neve posata per piano, facoltativi, sopra le immagini di `mondo.json`; ingresso «sciarpa» per Slo. Se il file non c'è, tutto resta com'è.
5. Il Jolly in regalo di Natale non cambia. Nessuna icona di Natale. Petali di ciliegio e lucciole: i petali spariranno col paesaggio nuovo, per ora restano fuori stagione.

## Consegna
PR in bozza sopra la #75, riga nel CHANGELOG, test (date, interruttore, mezzanotte). Un video breve della Home con la neve in `/Volumes/SSD/Temp/NEAT/t047/` e fotogrammi al secondo misurati, con e senza neve.
Un simulatore alla volta, spento alla fine se acceso da te. Nessuna unione, nessuna build.

## Esito
