# T-072 · Primo avvio, schermata 3: le capsule al posto della vecchia strada

Director, 27/12/2026. **Developer. Urgente: la 2.1 va ad Apple stasera (D-085).** Stesso ramo e stessa PR di T-070: `task/T-070-serie-jolly`, PR #98.

**William:** «Sì. Usiamo le nuove capsule.»

## Che cosa cambia
Nel riquadro della schermata «Tu cammini, io vado avanti.» escono letto, strada, testina, bandiera e targhetta rossa. Al loro posto, i pezzi veri della Home:
- **Il nastro dell'obiettivo**, con dentro il testo che c'è già (`first.road.goal`, «IL TUO OBIETTIVO») al posto di «su 10.000»; si riempie di giallo fino a un quarto mentre Slo cammina.
- **Sotto, le capsule di una mattina d'esempio** (`HourStrip`), con 6, 12, 18, 24: crescono una dopo l'altra mentre Slo cammina (2,2 secondi), l'ultima col bordo, poi i pallini scuri. Ore verosimili e non tutte uguali, fisse.
- Niente numero di passi e niente minuti: l'obiettivo non è ancora stato scelto.

## Che cosa non cambia
- **Nessun testo nuovo**, in nessuna lingua. VoiceOver come oggi (`first.road.goal`).
- Fumetto, camminata di Slo, prato, bottone, le altre schermate, la Home.
- Vale per tutti e tre i percorsi, che la 3 ce l'hanno tutti. «Riduci movimento»: tutto già al suo posto, dissolvenza.
- Se `DayStrip` non serve più a nessuno, togli il codice morto. Se lo usa ancora qualcun altro, lascialo.

## Da guardare
Giorno e notte; iPhone 17, SE, Pro Max; testo molto grande; tedesco e francese (il nastro col testo più lungo); passaggio 2 → 3 → 4.

CHANGELOG: sistema la riga di T-068, che dice «Il primo avvio tiene la strada». Test, Debug, Release, revisione del diff; espressioni corte per Xcode 26.3. **Mandami subito uno scatto e un video** in `/Volumes/SSD/Temp/NEAT/t072/`, prima di finire. Poi il commit su GitHub: appena c'è, parte il collaudo finale.

## Esito
