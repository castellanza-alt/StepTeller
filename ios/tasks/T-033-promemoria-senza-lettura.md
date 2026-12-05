# T-033 Promemoria serale sbagliato a obiettivo raggiunto («mancano 10.000»)
**Assegnato a:** Developer **Base:** `main` **Stato:** assegnato 05/12/2026

## Perché
William, 5/12/2026, build 1.204.1 (1.3 da TestFlight), voce Senza pietà: alle 20:30, con 12.957 passi su 10.000 e
obiettivo raggiunto (widget e Home giusti), è arrivato il promemoria serale: titolo «Minuti sul tappeto», testo «Ti
servono 119 min a 4,0 km/h per chiudere i 10.000 passi (mancano 10.000).» Sue parole: «Oggi ho terminato i passi, ma
poco fa mi è uscito il pop-up che vedi, che chiaramente è sbagliato. Correggi.»

Due indizi nel testo: «mancano» è uguale all'obiettivo (piano calcolato con 0 passi) e manca la battuta di NEAT
(`voiced` falso, cioè `hasReadSteps` falso).

## Ipotesi del Director (da verificare, non darla per buona)
L'app viene avviata da iOS in background a telefono bloccato (risveglio `ReminderRefreshTask` circa 25 minuti prima
del promemoria, oppure consegna oraria di Salute). `StepsStore.start()` chiama `activate()` → `refresh()`, che a
telefono bloccato esce subito senza toccare niente (giusto), ma poi `start()` chiama comunque `updateReminders()`.
In quel momento `steps` è 0 e `origin` non è ancora `.health`, quindi:
- la protezione «mai meno dell'ultimo conteggio di oggi» (`cachedStepsToday`) non scatta, perché richiede
  `origin == .health`;
- `hasReadSteps` è falso, quindi testo senza voce;
- `ReminderScheduler.apply` toglie il promemoria di oggi (che il widget aveva già cancellato o corretto) e lo
  riscrive con 0 passi. Il widget (`WidgetReminder`) non crea mai notifiche, ma avrebbe dovuto cancellare questa al
  giro successivo: capire perché non è successo nei minuti rimasti (ordine dei risvegli, frequenza reale).

Controlla anche gli altri punti che chiamano `updateReminders()` senza una lettura riuscita (`flushSync`,
`reminderSettingsChanged`, cambio giorno) e le notifiche roast (`RoastScheduler.update`), che partono dallo stesso
punto: non devono mai parlare di passi non letti.

## Cosa fare (ramo `task/T-033-promemoria`, worktree `/Volumes/SSD/Developer/neat-dev`)
1. **Riprodurre** il caso (test nel nucleo dove possibile; per l'app, avvio in background senza lettura di Salute)
   e confermare o correggere l'ipotesi. Scrivi nell'Esito la causa vera.
2. **Regola:** il promemoria di oggi con i numeri si scrive solo con un conteggio di oggi conosciuto: letto da
   Salute in questo avvio oppure salvato oggi (`SharedStore.cachedStepsToday`, che scrive anche il widget). Se il
   conteggio di oggi non è conosciuto, il promemoria di oggi già programmato **non si tocca** (né tolto né
   riscritto); i giorni successivi (testo generico) si programmano come sempre. La regola sta nel nucleo, con test.
3. La copia salvata oggi vale sempre come minimo, anche prima della prima lettura dell'avvio (non solo con
   `origin == .health`), salvo passi inseriti a mano: decidi tu il caso e spiegalo.
4. Se l'obiettivo risulta raggiunto dal conteggio conosciuto, stasera nessun promemoria: verifica che niente lo
   possa ricreare dopo.
5. Stessa regola per le notifiche roast di oggi.
6. **Dimmi se il difetto c'è anche nella 1.2** (tag/commit della build 1.162.1, pubblicata): solo la risposta, con il
   punto del codice. Niente correzione sulla 1.2 senza mia richiesta.
7. Riga nel CHANGELOG (sezione in cima: se è «su TestFlight», riportala a «in lavorazione» come da regola);
   `swift test`, build Debug e Release; revisione indipendente; PR verso `main`, non unirla.

## Non fare
Non cambiare i testi né gli orari. Niente build TestFlight: la chiede il Director. Disco: solo SSD, niente lasciato
acceso (`CLAUDE.md`).

## Esito
**Developer, 05/12/2026.** Ramo `task/T-033-promemoria`, PR verso `main` (non unita). Nessuna build TestFlight.

**Causa vera (l'ipotesi del Director va corretta).** All'avvio lo stato dei passi è già `.health`
(`StepsState.origin`) e viene riempito con la copia di oggi (`StepsStore.init`, `seed`). Quindi un avvio in sottofondo
senza lettura, da solo, non dà «mancano 10.000»: la protezione «mai meno della copia di oggi» scatta. I due indizi (0
passi **e** niente voce) richiedono che lo stato sia «nessun dato», cioè una lettura di Salute tornata vuota
(`applyHealth(nil)`).
- **Come succede:** la lettura torna vuota mentre `UIApplication.isProtectedDataAvailable` è ancora vero. Salute si
  chiude subito al blocco del telefono, il flag cade una decina di secondi dopo. Lo stesso vale per un errore qualsiasi
  di `HKStatisticsQuery`, che `stepSum` trasforma in nil.
- **Perché il promemoria si riscrive a 0:** con `refresh()` l'app non esce (esce solo con i dati protetti non
  disponibili), mette lo stato in `.unavailable` con 0 passi e chiama `updateReminders()`. Lì la protezione
  richiedeva `origin == .health` e `hasReadSteps` pure: la copia salvata dal widget (12.957) veniva ignorata e il
  promemoria di oggi tornava «mancano 10.000», senza battuta.
- **Perché il widget non l'ha corretto:** riscrive o cancella il promemoria solo dopo una propria lettura riuscita,
  che a telefono bloccato non c'è. Se il telefono è rimasto bloccato fino alle 20:30, il testo sbagliato è partito.
- **Lo stesso stato «nessun dato» rimasto in memoria** (anche oltre la mezzanotte) faceva lo stesso con le altre
  chiamate a `updateReminders()` senza lettura: `start`, `flushSync`, `refreshCalibration`, ripristino da iCloud.
- Riproduzione: con test nel nucleo; sul Simulatore il caso «Salute bloccata» non si riproduce.

**Correzione**
1. **Regola nel nucleo (`ReminderPlanner`):**
   - `knownSteps(read:savedToday:)` dà il conteggio di oggi conosciuto: una lettura di oggi con passi, o la copia
     salvata oggi da una lettura vera dell'app o del widget (`SharedStore.cachedStepsToday`); la più alta, perché i
     passi crescono.
   - Una lettura fallita o vuota non è «0 passi».
   - `plan(...)`: con il conteggio conosciuto si comporta come sempre. Senza, il promemoria di oggi resta com'è,
     né tolto né riscritto (`keep`); i giorni successivi si programmano come sempre.
   - Test: il caso di William; obiettivo raggiunto dalla copia, quindi nessun promemoria e niente tenuto; conteggio
     sconosciuto.
2. **App:**
   - `updateReminders` usa `knownStepsToday()`.
   - `ReminderScheduler.apply` tiene il promemoria di oggi se il conteggio non è noto. Se intanto è cambiato l'orario
     lo sposta, con lo stesso testo; se l'ora è passata lo toglie.
   - Le roast usano lo stesso conteggio e senza non si ripianificano.
   - La voce del promemoria compare solo con il conteggio noto.
   - L'avviso di obiettivo usa il conteggio noto invece dello 0 di una lettura fallita.
3. **Copia di oggi come minimo, sempre:** non più solo con `origin == .health`. Unica eccezione decisa: i passi finti
   degli screenshot (`-stepteller.debugSteps`, solo Debug). Lì la copia viene ignorata, perché può venire dal conteggio
   vero del telefono; è l'unico caso di «passi inseriti a mano» nell'app.
4. **Obiettivo raggiunto:** con il conteggio noto sopra l'obiettivo non si programma niente e il promemoria in attesa si
   toglie. Niente lo ricrea:
   - il conteggio noto è il massimo tra lettura e copia, quindi non scende;
   - con il conteggio sconosciuto non c'è niente da tenere;
   - il widget non crea mai notifiche.
5. **Roast:** stessa regola (`RoastScheduler.Input.known`).
6. **La 1.2 pubblicata ha lo stesso difetto.** Build 1.162.1, commit `448ea50`, `ios/App/StepsStore.swift`:
   - righe 296–297: una lettura vuota con i dati protetti «disponibili» chiama `applyHealth(nil)`;
   - righe 465–469: la protezione della copia di oggi richiede `origin == .health`, quindi viene saltata e
     `updateReminders` programma «mancano 10.000».
   Nella 1.2 non c'è la voce, quindi il testo è identico a quello visto da William. Non corretto lì.

**Da sapere** (conseguenze della regola, segnalate dalla revisione indipendente):
- se cambia l'obiettivo mentre il conteggio non è noto, il promemoria tenuto mostra ancora il vecchio obiettivo
  finché una lettura o il widget non lo riscrivono;
- con il promemoria riacceso, o dopo un'installazione nuova, senza nessuna lettura né copia di oggi, stasera non
  c'è promemoria (non c'è niente da tenere);
- la Home, dopo una lettura vuota, mostra ancora «nessun dato» anche se il widget ha la copia: non toccato, è fuori
  da questo compito.

**Verifiche:** `swift test` 158 test verdi (3 nuovi), build Debug e Release, `registro.py` (1.3 riportata «in
lavorazione»). Revisione indipendente: ha confermato la causa e il difetto nella 1.2; corretto l'orario del promemoria
tenuto e i passi dell'avviso di obiettivo.
