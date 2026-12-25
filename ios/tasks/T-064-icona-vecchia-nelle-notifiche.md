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
(Developer)
