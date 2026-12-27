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

Developer, 27/12/2026. **Fatto**, stesso ramo e stessa PR di T-070 (#98).

**Che cosa si vede.** Nella schermata 3 il nastro della Home con «IL TUO OBIETTIVO», che si riempie di giallo fino a un quarto mentre Slo cammina. Sotto, le capsule di una mattina d'esempio con 6, 12, 18, 24: crescono una dopo l'altra, l'ultima col bordo, poi i pallini scuri. Le ore sono fisse: alle 7 240 passi, alle 8 980, alle 9 180, alle 10 620, alle 11 480. Fanno 2.500, un quarto di 10.000.

**Com'è fatto.** Le capsule sono `HourStrip`, senza modifiche; il nastro è disegnato come nella Home. `DayStrip` non serviva più a nessuno: tolto, con letto e colori che usava solo lui. `DayCount` è rimasto, in un file suo.

**Diverso dal compito.**
- La camminata dura 1,5 secondi, come prima, non 2,2: a 2,2 compariva la targhetta rossa. Capsule e nastro seguono il passo di Slo.
- Col testo grande il nastro cresce, al massimo di un quinto, e il riquadro si alza fino a 10 punti: altrimenti copriva la punta delle capsule.

**Provato, simulatore.** iPhone 18 Pro (402 punti, come il 17), SE, Pro Max; giorno e notte; testo normale, grande e grandissimo; francese e giapponese sulla versione finale (il tedesco solo su iPhone); passaggio 2 → 3 → 4 in video; uscita dall'app in tre momenti e rientro; «Riduci movimento»; percorso di chi aggiorna; Home. 230 test, Debug e Release. Revisione indipendente del codice, fatta prima degli ultimi ritocchi alle distanze: nessun difetto.

**Non provato.** Un iPhone vero, VoiceOver vero, Xcode 26.3 (lo prova la CI), la schermata aperta da «Rivedi la presentazione di Slo» (stesso codice).

Immagini e video: `/Volumes/SSD/Temp/NEAT/t072/` (`T-072-giorno.jpg`, `T-072-notte.jpg`, `T-072-entra.mp4`).
