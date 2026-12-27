# T-061 · Collaudo breve del faccione, prima di TestFlight (2.0)

Director, 24/12/2026. **QA.** Ramo `qa/T-061`. Codice: `task/T-059-faccione` (PR #90), il commit che il Director scrive nel messaggio. A collaudo senza difetti gravi parte la build che William ha già approvato (D-078).
Il resto dell'app è quello di T-058: qui si prova solo ciò che T-059 ha toccato.
**Commit: 61856bb.** `debugTestFlight` non esiste più: l'avvio vero coi passi finti si vede con `-stepteller.debugLaunch 1` insieme a `-stepteller.debugSteps`.

## Che cosa provare
1. **Aggiornamento sopra la 1.265.1** (0010139, quella che William ha sul telefono): obiettivo, serie, Jolly, nome e avvisi conservati. Al primo avvio la faccia si vede? Dire quante volte su cinque aggiornamenti da 0010139 e su cinque installazioni
   da zero, in Release. Lì può farsi aspettare fino a 1 secondo, poi Home senza faccia: non è un difetto grave, ma William lo deve sapere prima.
2. **Avvio da zero**, dieci di fila: faccia, passo indietro, Home; mai uno schermo vuoto, mai due Slo, mai uno scatto quando arriva al suo posto. Giorno, sera, notte; iPhone grande e SE.
3. **Prima volta:** app nuova e app che viene dalla 1.3: apertura intera e presentazione, **una volta sola**, anche come da TestFlight; dal secondo avvio il faccione.
4. **Niente faccia:** rientro da sfondo, widget e notifica toccati ad app chiusa, Riduci movimento, VoiceOver acceso. In tutti questi casi Home subito, usabile.
5. **Un tocco** durante la faccia la chiude e non apre altro per sbaglio (serie, Jolly, Impostazioni). Blocco schermo e Centro di Controllo a metà faccia: al ritorno la Home è a posto.
6. **Festa, regalo di Natale (25/12 simulato: la build arriva la vigilia) e carta del Jolly** dopo la faccia, una volta sola. Difetto noto e accettato: chiudendo del tutto l'app durante la faccia la carta non torna, il Jolly sì. Dire se succede
   anche solo mettendo l'app in sfondo: quello sarebbe grave.
7. **Salute lenta o senza dati, obiettivo già raggiunto, zero passi:** la faccia non li aspetta e il numero giusto arriva.
8. **«Siamo a metà!»** e le altre tappe solo entro il 5% dopo la tappa.
9. **Icona** nuova (D-066).

## Regole
Rapporto breve in `ios/comms/qa/T-061.md`, stessa forma di T-058, PR in bozza. Niente unito, nessuna build, nessuna correzione al codice. Un bloccante si scrive subito. Un simulatore alla volta, spento a fine turno. File in `/Volumes/SSD/Temp/NEAT/t061/`.

## Esito
(QA)
