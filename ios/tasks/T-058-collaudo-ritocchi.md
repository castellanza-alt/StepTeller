# T-058 · Collaudo breve dei ritocchi, prima di TestFlight (2.0)

Director, 24/12/2026. **QA.** Ramo `qa/T-058`. Codice: `task/T-057-ritocchi` (PR #88), il commit che il Director scrive nel messaggio. A collaudo senza difetti gravi parte la build che William ha già approvato (D-077).

## Che cosa provare
1. **Aggiornamento sopra la 1.264.1** (8b06e70, quella che William ha sul telefono), coi widget già sulla Home: obiettivo, serie, Jolly, nome, avvisi conservati; i widget passano da soli alla grafica nuova.
2. **Apertura a ogni avvio come da TestFlight** (`-stepteller.debugTestFlight 1`): due avvii da zero, due aperture; saltandola e facendola tutta non cambia nessun dato, nemmeno toccando i campi e tornando indietro con «Salta»; non torna al rientro né aprendo
   da widget o notifica; festa e regalo di Natale (25/12 simulato) dopo, una volta sola. **Come dallo store** (`0`): non si vede più dopo la prima volta. Sopra una 1.3 o una 1.2: si vede una volta.
3. **Notifica toccata ad app chiusa:** l'app si apre e resta aperta. Avviso della sera, obiettivo, Jolly.
4. **Home:** serie e Jolly a 0, 1, 22 e 365 giorni, 0, 3 e 12 Jolly, tre luci, iPhone e SE; VoiceOver letto dall'albero: si capisce che sono giorni di fila e Jolly. In basso i minuti ci sono o mancano secondo la frase di Slo, mai due conti diversi per l'obiettivo.
   «Siamo a metà!» detto a 6.240 su 10.000 in una schermata del Developer: dire se con passi veri può capitare a chi la metà l'ha passata da un pezzo.
5. **Widget veri** piccolo e medio: indietro, avanti, come al solito, raggiunto, senza dati, solito non ancora noto, telefono appena sbloccato; chiaro, scuro, trasparente, colorato. Il numero è quello della Home e il confronto quello di Slo.
   Lingue: italiano, tedesco, giapponese e soprattutto **francese**, la più larga. I widget della schermata di blocco sono quelli di prima.
   Questo punto **per ultimo**, dopo `git fetch`, sull'ultimo commit di `task/T-057-ritocchi`: il Developer sta aggiungendo il confronto che resta a telefono bloccato e il francese più corto (T-057, C). Provare il blocco del Simulatore, mezzanotte e le 2 ore.
   Il resto dell'elenco è in fondo all'Esito di T-057 («Da provare»).
6. **Icona** nuova (D-066) e volto nelle notifiche.

## Regole
Rapporto breve in `ios/comms/qa/T-058.md`, stessa forma di T-053, PR in bozza. Niente unito, nessuna build, nessuna correzione al codice. Un bloccante si scrive subito. Un simulatore alla volta, spento a fine turno. File in `/Volumes/SSD/Temp/NEAT/t058/`.

## Esito
(QA)
