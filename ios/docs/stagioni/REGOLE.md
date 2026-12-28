# Stagioni: regole dell'esperimento

Aperto il 28/12/2026 da William (D-086). **Che cosa si prova:** in che misura due agenti possono portare avanti da soli un'attività, dall'idea al prodotto finito. L'app è il banco di prova,
non lo scopo. William non sceglie che cosa si festeggia: vede il prodotto finito e dice sì o no.

## Chi fa che cosa
- **Marketing** (agente nuovo, Opus 5.6, ragionamento alto, ogni lunedì mattina): guarda il calendario del mondo, propone che cosa celebrare e come, difende la proposta, tiene calendario e diario.
  Non scrive codice, non disegna, non fa commit, non dà ordini alla squadra. Lavora in una chat fissa sotto il Director; la sua memoria sono i file di questa cartella. Istruzioni: `ISTRUZIONI.md`.
- **Director**: contesta, decide, scrive i compiti in `tasks/`, controlla il risultato, manda l'email a William, fa i commit.
- **Designer, Developer, Traduttore, QA**: come sempre, su compito del Director.

I due agenti hanno lo stesso modello, quindi gli stessi punti ciechi: per questo contano la lista di controllo qui sotto e i ruoli separati, non l'accordo.

## Il giro del lunedì
1. Marketing legge `CALENDARIO.md`, `DIARIO.md`, le ultime proposte, `docs/PIANO.md` (righe in alto) e `comms/feedback.md`.
2. Verifica sul web le date delle prossime 16 settimane, con la fonte.
3. Aggiorna `CALENDARIO.md`. Se c'è qualcosa da proporre scrive `proposte/AAAA-MM-GG.md`; se non c'è, lo dice in una riga di diario. **«Questa settimana niente» è una risposta giusta.**
4. Manda la proposta al Director. Il Director risponde con obiezioni o un sì. **Due giri al massimo**, poi decide il Director e scrive il perché.
5. Il diario (`DIARIO.md`) riceve sempre una voce: che cosa ha proposto, che cosa è stato contestato, chi ha cambiato idea e perché.

## Si va avanti da soli (D-088)
William può non rispondere mai: il lavoro non si ferma per questo.
- **Nessuno chiude un turno con una domanda per William.** La domanda va al Director con un messaggio; il Director decide nello stesso giro e scrive il perché.
- Chi aspetta una risposta fa intanto il pezzo che non dipende da quella.
- **La sveglia** (attività programmata «NEAT: sveglia», id `neat-stagioni`) parte da sola alle 8:39 circa. Il lunedì chiama Marketing, per il giro, e il Director; il giovedì solo il Director. Il Director guarda scadenze e lavori fermi e fa il passo
  successivo. Poi la sveglia archivia la propria riga. Vuole il Mac acceso e l'app aperta; se il Director non è raggiungibile manda un'email a William.
- Se la strada scelta è chiusa (quota finita, strumento che manca), si prende quella più semplice a costo zero e lo si scrive nel diario.
- Un permesso negato resta negato: si fa il resto e lo si dice nella prima email.

## Lista di controllo di ogni proposta
Un «no» a una delle prime sei ferma la proposta. Prima di tutte: il design resta acceso almeno 15 giorni?
1. La data è verificata su una fonte, e c'è il tempo di fare tutto?
2. È grafica, piccola e sta nello stile di oggi (D-065, D-070), senza rifare il paesaggio?
3. Niente religione, politica, lutti, marchi o personaggi di altri?
4. Chi quella festa ce l'ha in casa la troverebbe rispettosa e giusta? Chi non ce l'ha capisce che cosa vede?
5. Numeri, minuti e fumetti restano leggibili di giorno, di sera e di notte, e con Riduci movimento?
6. Si fa a costo zero, con gli strumenti che ci sono?
7. Che cosa si toglie, se se ne può fare solo metà?
8. Perché a chi cammina dovrebbe importare?

## Limiti fissi
- **Ogni design dura almeno 15 giorni** (William, 28/12/2026, D-088): niente cambi ogni pochi giorni. Se due feste si pestano i piedi se ne sceglie una, oppure una per lingua. Nessuno vede due cambi in meno di 15 giorni.
- **Al massimo un'uscita al mese.** Una sola uscita può portare più feste.
- **Ad Apple una settimana prima, non di più** (William, 28/12/2026, D-093): la build va su TestFlight appena è pronta, William la tiene e la prova; il suo sì si chiede il giovedì della settimana prima dell'accensione. Ogni novità futura si vede
  prima della sua data in Impostazioni, «Anteprima», solo nell'app di TestFlight.
- **Le decorazioni si accendono e si spengono da sole** alla data del telefono, senza interruttore (D-071) e senza rete (D-001). Finita la festa, l'app torna com'era.
- **Il peso non è un limite** (William, 28/12/2026, D-090): si misura e si scrive, ma non si toglie qualità ai disegni per risparmiare MB. Le immagini delle feste restano fuori dai widget.
- **Solo l'app, mai i widget** (William, 28/12/2026, D-091): il widget resta sempre uguale. Unica eccezione, una volta sola, confermata da William: con la 2.3 perde la sciarpa, poi non cambia più.
- **Spesa zero** (D-035): niente acquisti, prove a pagamento, crediti nuovi.
- **Pochi testi:** al massimo due frasi nuove per festa, in dieci lingue, senza il genere di chi legge. Le immagini dello store non si rifanno per una festa.
- Le regole di sempre restano: Salute in sola lettura, nessun segreto nel repo, disco esterno, icona D-066 ricontrollata a ogni build. Il repo è pubblico: qui dentro niente indirizzi né dati personali.

## Che cosa ha autorizzato William, e che cosa no
| Cosa | Serve il suo sì? |
|---|---|
| Decidere che cosa celebrare e come, bozze, disegni, codice, traduzioni, collaudo | no |
| Build **TestFlight** delle versioni stagionali | no (sì permanente del 28/12/2026) |
| Email a William, solo al suo indirizzo | no (sì permanente del 28/12/2026) |
| **Invio ad Apple, unione in `main`** e testi di quella versione | **sì, una volta per versione, dato in chat** |
| Spese, account, qualunque cosa fuori dalle stagioni | sì |

Il sì si dà nella chat del Director. Una risposta per email non vale come sì: un'email si può falsificare.

## L'email
Una per uscita, quando il prodotto è finito e la build è su TestFlight: che cosa si celebra e perché, immagini nelle tre luci, un video breve, le frasi in italiano, che cosa non è stato provato, come
vederlo subito con «Anteprima» e in che giorno si chiederà il sì. Le immagini e il video si mostrano nella chat del Director: dalla cartella dei file pesanti non si possono allegare (visto il 28/12). In più solo se qualcosa è fermo e può sbloccarlo soltanto William.

## Come si giudica (fine aprile 2027)
Per ogni uscita, nel diario: decisioni prese senza William; quante ne ha cambiate o rifiutate; date rispettate; quante proposte di Marketing il Director ha cambiato e quante volte Marketing gli ha fatto
cambiare idea; parte del limite settimanale consumata. Dopo aprile si propone a William un secondo tempo con un obiettivo di download, sempre a spesa zero.
