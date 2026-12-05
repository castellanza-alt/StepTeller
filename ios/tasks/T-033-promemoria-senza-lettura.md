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
