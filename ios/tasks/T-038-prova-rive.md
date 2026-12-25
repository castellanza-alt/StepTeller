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
**Developer, 22/12/2026.** Ramo `task/T-038-prova-rive`, PR in bozza #67. Nessuna firma, nessuna spesa, nessun accesso a
Rive, nessuna build TestFlight avviata. **Sull'iPhone non è ancora stato provato niente: se regge i 60 lo dirà il telefono.**

**1. Il file si apre: sì.** Con `rive-ios` 6.32.1 (Swift Package, licenza MIT) nel Simulatore iOS 27, sia `b508181` sia il
nuovo `90bb9fa` (quello nel ramo: è bastato sostituirlo). Gira la macchina a stati vera, con tutti gli ingressi provati.
- **Non firmato: non conta.** La firma riguarda gli script, e la scena non ne ha. Documentazione di Rive: «A file with no
  scripts is unaffected»; anche `--publish`, senza script, scrive un file non firmato.
- **Marchio Rive: non compare** (guardato dal primo fotogramma, registrando l'avvio).
- **Da decidere prima dello store, non per la prova:** i prezzi di Rive dicono che col piano gratuito i file esportati
  mostrano la schermata Rive, e che per toglierla serve un piano a pagamento (Cadet: 17 $ al mese, o 108 $ l'anno). Il
  nostro file non passa da quell'esportazione. Se usarlo così in un'app pubblicata sia permesso non l'ho trovato scritto:
  va chiesto a Rive.

**2. Pagina di prova** (`ios/ProvaRive/`): in fondo a Impostazioni, riga «Prova animazione di Slo». Scena dal vivo a tutto
schermo al posto dell'app; comandi Avanti, Esulta, Annuisce, Notte, schermata di partenza, Nascondi, Esci.
- **Fuori dallo store:** motore, file e pagina li conosce solo `project-prova.yml`. Una build normale (`xcodegen generate`)
  non contiene niente; lo controlla la CI. Versione propria, 1.3.99: `[store-invio]` cerca le build della versione di
  `project.yml` e non può prenderla. `OnboardingView` non è toccata.

**3. Misura.** «Giro di prova»: sette schermate di giorno e sette di notte, circa 90 secondi, poi il riassunto da
fotografare: fotogrammi al secondo, persi, in ritardo e peggiore per ogni schermata, memoria, modello, calore,
risparmio energetico, impronta del file.
- Conta i fotogrammi **quando arrivano allo schermo**, come li riferisce il sistema: Rive disegna per conto suo, e
  contare quelli chiesti darebbe un bel numero anche con la scena a scatti. Il Simulatore non lo riferisce.
- La misura l'ho controllata sullo schermo del Mac con lo stesso meccanismo: 60,0 e 0 persi; bloccando apposta l'app
  per 200 ms, 11 persi. Su un iPhone non è mai girata.
- I primi 0,3 secondi dopo una ripartenza non sono contati.

**4. Riduci movimento:** scena ferma (due scatti a 3 secondi identici); Avanti mostra subito la posa finale, a occhi aperti.

**5. Peso** (Release per iPhone, senza firma): app da 33,3 a 41,5 MB, **+8,2 MB** (motore 6,1, scena 1,6, resto codice).
Da scaricare circa +3,8 MB, stima da file compresso: il valore vero lo dà App Store Connect.

**Numeri del Simulatore, che non dicono nulla sull'iPhone:** tra 59,0 e 59,9 al secondo secondo quanto è occupato il
Mac, memoria massima 33 MB. Screenshot in `/Volumes/SSD/Temp/NEAT/t038/`: `prova-pagina-simulatore.png`,
`prova-riassunto-simulatore.png`.

**Difetto nella scena, per il Designer.** Finita l'animazione di una schermata, la scena sfuma nell'attesa per 0,3 secondi:
**un «avanti» che cade lì può andare perso**, quindi un tocco sul bottone non farebbe niente. Provato su `b508181` mandando
«avanti» 0,15 s dopo la fine: dopo sei comandi la scena era alla 5 invece che alla 7; a 0,6 s nessuno perso. In
`90bb9fa` i passaggi sono gli stessi. La pagina di prova aspetta la fine della sfumatura; nell'app vera va corretto nel
file (passaggio che si può interrompere, o schermata d'arrivo data come numero invece che come scatto).

**Come arriva sul telefono**

| | TestFlight | Cavo |
| --- | --- | --- |
| Cosa serve | un comando del Director, nessun merge: `gh workflow run "iOS TestFlight" --ref task/T-038-prova-rive -f prova=true` | iPhone collegato e sbloccato, Modalità sviluppatore accesa, Xcode con l'account Apple di William |
| Firma | quella di sempre su GitHub | Xcode crea certificato e profilo di sviluppo: li fa William, non noi (D-032) |
| Passi | aggiorna da TestFlight, Impostazioni, «Prova animazione di Slo» | in `ios/`: `xcodegen generate --spec project-prova.yml`, aprire il progetto, schema su **Release**, Esegui |
| Da sapere | va a tutto il gruppo «Personale» e prende il posto dell'app; 1.3.99 è più alta della 1.3, quindi dopo la prova va fatta scadere, o una nuova 1.3 non verrebbe proposta | anche qui prende il posto dell'app installata |

Consiglio TestFlight: è la strada già usata, e la compilazione del motore sulle macchine di GitHub è verificata (CI). L'avvio
con `prova=true` non è mai stato fatto. Sul telefono: risparmio energetico spento, telefono non in carica e non caldo.

**Verifiche:** `swift test` 158 verdi, Debug (Simulatore) e Release (iPhone, senza firma), `registro.py`. Provata su iPhone 18
Pro e SE simulati. Revisione indipendente: corretti gli scatti al cambio di schermata che non venivano contati, la
ripartenza che finiva nella misura, il conto dei persi sugli schermi a 120 Hz, due giri insieme col doppio tocco,
«Riduci movimento» acceso a metà giro.
