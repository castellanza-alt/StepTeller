# T-064 · Nelle notifiche c'è ancora l'icona vecchia (la suola col cappello di Natale)

Director, 25/12/2026. **Developer.** Ramo `task/T-064-icona-notifiche`, da `task/T-063-widget` (3a1bd62), PR in bozza sopra la #92.

**William, 25/12/2026, con una schermata del Centro Notifiche:** «Però l'icona della notifica è ancora vecchia». È la notifica di Slo delle 20:30 del 24/12 («Dai, ti mancano 3.732 passi»): testo
della 2.0, icona di Natale della 1.x (`AppIconNatale`). Quando è arrivata sul telefono c'era una build della 2.0 (la 1.267.1 è delle 21:11), e l'icona col volto di Slo è nelle build dalla 1.262.1.

**Perché conta:** la versione sullo store è la 1.2.1 e ha la stessa icona alternativa, accesa di serie dal 1° dicembre al 6 gennaio. Se è come penso, succede a chiunque aggiorni avendola accesa.

## Ipotesi del Director, da verificare e non da dare per buona
- La 1.x chiama `setAlternateIconName("AppIconNatale")` (`SeasonIcon`): la scelta resta nel telefono anche dopo l'aggiornamento.
- La 2.0 ha tolto `AppIconNatale.icon` e `ASSETCATALOG_COMPILER_ALTERNATE_APPICON_NAMES`: nel pacchetto non ci sono più icone alternative.
- `OldVoice.retireIcon()` chiama `setAlternateIconName(nil)`, ma senza icone alternative iOS può rifiutare, e l'errore viene buttato via (`{ _ in }`). Oppure `alternateIconName` è già `nil` e non si fa nulla.
- Resta possibile che sia solo la memoria delle icone di iOS, che un riavvio svuota.

## Da fare
1. **Riprodurre.** Simulatore con la 1.3 (`main`) o la 1.2.1 (`uscita/1.2.1`), icona di Natale accesa davvero (`-stepteller.debugIcon 1`), una notifica; poi aggiornamento **sopra**, senza disinstallare, con 3a1bd62 e
   un'altra notifica. Guardare l'icona in: Centro Notifiche, blocco schermo, banner, Home, Spotlight, Impostazioni › Notifiche. Scrivere nell'Esito cosa danno `supportsAlternateIcons`, `alternateIconName` e l'errore di
   `setAlternateIconName(nil)`. Riprovare dopo un riavvio del Simulatore.
2. **Correggere.** Strada che preferisco, se la prova la conferma: rimettere nel pacchetto un'icona alternativa **con lo stesso nome `AppIconNatale` ma col disegno di Slo** (gli stessi livelli di `AppIcon.icon`), così il
   telefono che ricorda quel nome trova Slo ovunque. Poi, se serve, il ritorno all'icona normale, sapendo che iOS mostra il suo avviso: se le due icone sono identiche e l'avviso si può evitare, meglio evitarlo.
   Se trovi una strada più semplice o più sicura, usala e scrivi perché. Niente API private.
3. L'errore di `setAlternateIconName` non si butta: nel log, come faceva `SeasonIcon`.
4. **Due percorsi da provare:** 1.x con icona di Natale → build corretta; **1.x → 3a1bd62 → build corretta**, che è il telefono di William. In più: chi non ha mai avuto l'icona di Natale, e l'installazione nuova, non vedono
   avvisi né cambi.
5. `scripts/check_icon.py` controlli anche l'icona alternativa, se resta nel pacchetto.

Se nel Simulatore non si riproduce, dillo chiaramente: scrivi cosa hai visto e se la strada del punto 2 è comunque innocua. La prova vera sarà sul telefono di William.

Regole di sempre: test, Debug e Release, revisione indipendente del solo cambio, riga nel CHANGELOG, CI verde. Solo SSD esterno, un simulatore alla volta, spento alla fine. Niente unito, nessuna build su TestFlight: il sì alla
build lo chiedo io a William.

## Esito
**Developer, 25/12/2026: riprodotto nel Simulatore (iPhone 17, iOS 27.0). Corretto per chi aggiorna dalla 1.x con l'icona di Natale accesa. Sul telefono di William l'aggiornamento da solo non basta: serve un riavvio.**

### Causa
- È la memoria delle icone di iOS: dopo un aggiornamento le notifiche tengono il disegno di prima. Banner e Centro Notifiche mostrano la suola; Home, Spotlight e Impostazioni › App hanno subito Slo.
- Con 3a1bd62 l'app legge `supportsAlternateIcons = false` e `alternateIconName = nil`: `retireIcon()` usciva subito, senza chiamare `setAlternateIconName(nil)`. Nessun errore da leggere, e non poteva correggere nulla.
- iOS **non** ricorda la scelta dopo la 2.0 senza icona alternativa: rimessa la 1.3 sopra, la Home ha la suola normale.
- Succede anche a chi aveva l'icona **normale** della 1.x: il Natale non c'entra, c'entra che l'icona è cambiata.

### Cosa si vede nelle notifiche
| Percorso | Dopo l'aggiornamento e la prima apertura | Dopo un riavvio |
|---|---|---|
| 1.x con Natale → 3a1bd62 | suola (sempre) | Slo (1 su 1) |
| 1.2.1 o 1.3 con Natale → build corretta | **Slo, 9 su 9** (fino all'apertura, suola) | Slo (4 su 4) |
| 1.3 con Natale → 3a1bd62 → build corretta (William) | suola, 4 su 4 | **Slo, 1 su 1** |
| 1.3 con icona normale → 3a1bd62 o build corretta | suola normale, 4 su 4 | non provato |
| Installazione da zero | Slo in Home, nessun avviso | |

### Cambiato
- `App/AppIconNatale.icon`, copia di `AppIcon.icon`, di nuovo fra le icone alternative: il nome che iOS ricorda ora porta a Slo. Pesa qualche MB in più nella build di prova (`Assets.car` da 3,6 a 7,2 MB).
- Tolto `OldVoice.retireIcon()`: con due disegni uguali il ritorno all'icona normale non cambia nulla e mostra l'avviso di iOS. Senza chiamate non c'è errore da scrivere nel log (punto 3).
- `check_icon.py`: le due icone devono essere uguali, l'impostazione deve esserci, nessun `setAlternateIconName` nell'app. README e CHANGELOG aggiornati.

### Provato e scartato
- **Cambio d'icona fatto dall'app:** mostra l'avviso di iOS e non è affidabile. Sul percorso di William 2 riusciti su 3; nel terzo è tornata la suola di Natale **anche nella Home**. Fallito anche con l'icona normale (1 su 1) e sulla 1.3 (3 su 3).
- **Nome nuovo per l'icona principale:** nessun effetto, 2 percorsi su 2.

### Verifiche
222 test, Debug e Release (simulatore e dispositivo), `registro.py`, `check_icon.py`, revisione indipendente (nessun difetto bloccante).

### Non provato
- iPhone vero: la memoria delle icone può comportarsi in modo diverso, e lì non so se il riavvio basta.
- Notifiche mandate con `simctl push`, non il promemoria vero delle 20:30. Blocco schermo con telefono bloccato non guardato (visto il Centro Notifiche); «Impostazioni › Notifiche» nel Simulatore non c'è.

### Per il Director
- **William:** riavviare l'iPhone e guardare la prossima notifica. Si può fare già con la 1.267.1, senza build nuova.
- `store/note_revisore.txt` parla ancora del tema di Natale e di `setAlternateIconName`: da riscrivere prima di inviare la 2.0.

### Director, 25/12/2026: tolta dalla 2.0
Il collaudo T-066 ha trovato che, aggiornando dalla 1.2.1 con l'icona di Natale accesa, con questa correzione la suola di Natale resta sulla **Home** fino al riavvio (3 su 3, iPhone 17 Pro Max, iOS 27); con 3a1bd62 la Home cambia subito. La Home si vede di più:
si invia la 1.267.1, cioè 3a1bd62, provata da William, e l'icona vecchia nelle notifiche fino al riavvio resta un difetto noto (D-082). Causa probabile, non dimostrata: se il nome dell'icona alternativa non cambia, la Home tiene il disegno vecchio.
