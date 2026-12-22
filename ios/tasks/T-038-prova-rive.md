# T-038 — La scena di Slo in Rive su iPhone: regge i 60 fps?

Developer · ramo `task/T-038-prova-rive` da `main` aggiornato · 22/12/2026

## Perché
William vuole la 2.0 «come un cartone animato fluidissimo (60 fps)» (D-058) e ha detto «Sì, procedi» alla prova su
iPhone. I video sono a 60 fps perché ripresi fotogramma per fotogramma: nell'app non è mai stato provato niente.
È una **prova**, non il primo avvio vero: non si sostituisce `OnboardingView`.

## Materiale
- `/Volumes/SSD/Temp/NEAT/t038/primo-avvio-b508181.riv` (1,65 MB). Il Designer sta correggendo battito e notte: arriverà
  un file nuovo con gli stessi nomi, da sostituire e basta.
- Scena e ingressi: Esito della consegna B in `tasks/T-037-primo-avvio-slo.md` sul ramo `design/T-037-primo-avvio`,
  sorgenti in `docs/design/T-037-primo-avvio/animato/` (`LEGGIMI.md`).

## Cosa fare, in quest'ordine
1. **Il file si apre?** Il `.riv` viene dalla riga di comando di Rive senza accesso, quindi non firmato. Verifica sulla
   documentazione e nel Simulatore che il motore per iOS (`rive-ios`, Swift Package, licenza MIT) lo carichi, e se
   compare il marchio Rive. Se non si apre o serve un piano a pagamento, **fermati e dimmelo**: decide William.
2. **Pagina di prova.** La scena a tutto schermo che gira dal vivo, con comandi minimi: avanti, notte, esulta, annuisce,
   schermata di partenza. Usa la grafica dentro il file: testi e bottoni nativi non servono adesso. Non deve comparire
   a chi usa l'app normale: proponi tu come tenerla fuori dalla versione dello store.
3. **Misura visibile.** Un riquadro con fotogrammi al secondo veri, fotogrammi persi, il peggiore e la memoria, e un
   riassunto a fine giro leggibile in uno screenshot: è quello che William mi manderà dal telefono.
4. **Riduci movimento** attivo: scena quasi ferma.
5. **Peso:** quanto cresce l'app con il motore e il file.

## Limiti
- I numeri del Simulatore non dicono nulla sull'iPhone: riportali come tali, non come risultato.
- Al Mac non risulta collegato nessun iPhone. Come far arrivare la prova sul telefono (TestFlight da `main` o cavo) lo
  decido io con William: tu prepara il ramo pronto per tutte e due e dimmi cosa richiede ciascuna. Niente firma,
  profili, chiavi o certificati (D-032).
- Nessuna spesa, nessun accesso a Rive. Nessuna rete dalla pagina di prova. Tutto sull'SSD.

## Consegna
Build e test verdi, revisione del tuo diff, riga nel CHANGELOG, PR in bozza, uno screenshot della pagina con il riquadro
in `/Volumes/SSD/Temp/NEAT/t038/`, Esito qui sotto. A fine turno simulatori e processi spenti.

## Esito
