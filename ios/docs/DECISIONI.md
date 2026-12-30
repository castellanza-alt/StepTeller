# NEAT — decisioni

Numerate, con data, chi ha deciso e perché. Una decisione superata si barra e rimanda a quella nuova, non si cancella.
«William» = decisione del proprietario; «Director» = decisione tecnica del Director, che William può ribaltare.
Le decisioni di prodotto della 1.0 sono nella tabella di `STORE_CHECKLIST.md` e restano valide.

## Scelte aperte

## Prodotto e processo (già in vigore, riportate qui)
- **D-001** Salute solo in lettura (passi), mai scrittura né rete; nessun dato di Salute in iCloud. William.
- **D-002** Versioni, registro e Novità secondo `RILASCIO.md` (22/10/2026). William.
- **D-003** Build TestFlight e scheda dello store solo da `main`, via GitHub Actions (26/10/2026). William.
- **D-004** Repo pubblico: nessun segreto, profilo o chiave nel repo. William.
- **D-005** Italiano per tutto ciò che William legge; i testi da tradurre passano dall'italiano approvato da William.
- **D-006** Tolto l'inserimento dei passi a mano (1.1). William.
- **D-007** Età 4+ anche per la 1.1 (17/11/2026: «si, 4+»), invio ad Apple approvato. William.

## Versioni dopo la 1.1
- **D-036 Natale prima dell'orologio (17/11/2026, Director).** La 1.2 è «Natale»: notifica a obiettivo raggiunto, Jolly
  guadagnato e usato (notifica e pop-up), tema stagionale di Natale con icona. Va inviata ad Apple entro il 1° dicembre
  per uscire in tempo. L'app per Apple Watch passa alla 1.3 (PR #28 resta in bozza); la versione «NASTY» viene dopo,
  con la sua classificazione per età. Perché: il Natale ha una data, l'orologio no, e una versione piccola passa la
  revisione prima. William può ribaltarla.
- **D-037 Temi stagionali (17/11/2026, Director).** Un solo meccanismo per tutte le stagioni (date di inizio e fine,
  palette, decorazioni, icona); si parte da Natale (1° dicembre – 6 gennaio). Interruttore in Impostazioni, acceso di
  serie. L'icona alternativa si cambia con l'API di iOS, che mostra il suo avviso di sistema: niente trucchi per
  nasconderlo. I colori passano dai token di `MangaTokens.swift` (giorno e notte), mai scritti nelle viste.
- **D-038 Notifiche di obiettivo e Jolly (17/11/2026, Director).** Una sola notifica al giorno per l'obiettivo raggiunto,
  mai durante la notte e mai doppia con il promemoria; Jolly guadagnato e usato: una notifica per evento e un pop-up
  alla prima apertura dopo l'evento, mai ripetuto. Si usano i meccanismi già presenti (consegna in sottofondo di Salute,
  widget, risveglio in sottofondo), Salute sempre in sola lettura, nessuna rete. Si possono spegnere in Impostazioni.
- **D-102 La 2.3 va ad Apple subito, il 30 dicembre (30/12/2026, William).** Provata la 1.280.1 sul suo iPhone («Funziona tutto. Top!»), scrive: «Manda a Apple d a i». Vale solo per la 2.3 e supera, per l'invio, il «più avanti» di D-100 e il «14 gennaio» di D-101. I testi sono quelli già approvati («Va bene», T-091).
  **Non** comprende l'unione in `main`, da chiedere dopo la pubblicazione. Il Director: nelle note per il revisore tornano fuochi e «Il tuo 2026», tolti pensando a metà gennaio, perché la revisione cade proprio in quei giorni. → T-085, T-090
- **D-101 Icona con la Slo dell'app, che cambia con le stagioni; feste che si riconoscono subito (30/12/2026, William).** «1. l'icona non mi convince. 2. gli sfondi tematici sono belli ma il tema è poco evidente, forse lo renderei piu...chiaro. Parigi quais si perde ad esempio.» Fra le due prove del Director sceglie la **A**
  (Slo dell'app con guscio e sciarpa): «A me poi dobbiamo cambiarla con le stagionalità (e a me va benissimo, anzi prefeerisco). Quindi ora sciarpa e poi le altre cose.» Supera D-066.
  **Scelte del Director:** l'icona cambia **una volta per stagione, dentro l'aggiornamento** (inverno sciarpa, poi primavera ed estate), non a ogni festa: cambiarla a una data dentro la stessa versione fa comparire un avviso di iOS (D-037) e aveva già dato problemi a Natale (T-064, D-082). Chi non aggiorna tiene quella di prima.
  **William, lo stesso giorno, dopo aver letto questa scelta: «io Comunque la aggiornerei a ogni festa».** Quindi l'icona cambia **a ogni festa**. Il Director: con un piccolo aggiornamento per festa (X.Y.Z, sola icona, Novità `novita.correzioni` già approvate), non dentro l'app a una data: così niente avviso di iOS e cambia
  anche per chi non apre l'app. Limiti: è una sola per tutte le lingue, quindi niente Capra (la vedrebbero tutti); chi non aggiorna tiene quella di prima; ogni invio ad Apple vuole il sì di William. Inverno 2027: sciarpa con la 2.3, mascherina dal 23 gennaio, cuori dal 10 febbraio, poi la primavera.
  Nelle feste cambiano anche le case in primo piano, e il monumento è più grande e più vicino. Prima Parigi, da far vedere a William, poi Venezia e la Grande Muraglia.
  Sono queste le «altre funzioni» di D-100: la **2.3** (sonno, icona, sfondi) punta ad Apple giovedì 14 gennaio, perché Venezia si accende il 23; il sì all'invio si chiede a parte. La primavera torna **2.4**, la festa di Slo e l'estate **2.5**, come in D-096: Marketing aggiorna `CALENDARIO.md`. → T-089
- **D-100 La 2.3 resta su TestFlight, ad Apple va più avanti con altre funzioni (30/12/2026, William).** Alla domanda se mandare la 2.3 ad Apple: «la app va bene. ma non so se manderei di nuovo ad apple. aspettiamo che magari mandiamo con altre funzioni piu avantri».
  Il Director: Slo che si addormenta esce insieme alla primavera, nella stessa **2.3**; il sì all'invio si chiede giovedì 11 marzo (D-093), salvo una sua richiesta prima. **Tempi e numeri superati lo stesso giorno da D-101.** La festa di Slo e l'estate tornano **2.4**: supera la numerazione di D-096, e `docs/stagioni/CALENDARIO.md` è già giusto, Marketing non rinumera niente.
  Sullo store intanto c'è la 2.2, che accende da sola Capodanno, Carnevale, San Valentino e l'anno della Capra. Quando riparte il lavoro il registro della 2.3 torna «in lavorazione». Prima dell'invio: Novità 2.3 da completare con la primavera (sì di William sul testo nuovo, poi le traduzioni), Capodanno e feste passate via dalle note per il revisore, collaudo nuovo. PR 108 resta in bozza. → T-085
- **D-099 Il sonno di Slo, quattro casi piccoli (30/12/2026, Director).** Se l'obiettivo si raggiunge mentre dorme, si alza, cammina, festeggia e si sdraia di nuovo: il traguardo vale più del sonno. Se al mattino l'aspetta una carta (Jolly), si alza in fretta e quel giorno la scena del
  risveglio salta. Sull'iPhone SE coi testi di Accessibilità i fuochi stanno, più piccoli, sopra le case: cielo libero lì non ce n'è. I fuochi aspettano iOS 4 secondi e non 8. → T-085, T-087
- **D-098 Quando Slo dorme già, all'avvio non c'è il faccione (29/12/2026, Director).** Il faccione è di Slo sveglia: seguito da lei che dorme si contraddirebbe, e la mattina arriverebbe prima di vederla alzarsi. Manca quindi solo di notte, dopo che si è sdraiata, e alla prima
  apertura del mattino, dove al suo posto c'è lei che si alza. A tutte le altre aperture resta («forse lo metterei sempre come splash iniziale», William). Mentre dorme la strada non scorre, anche con passi nuovi. Da dire a William con la 2.3. → T-085
- **D-097 Sì all'invio della 2.2 ad Apple, senza aspettare la sua prova (29/12/2026, William).** Alla domanda «Posso mandare la 2.2 ad Apple domani, appena supera le prove, senza aspettare la tua?»: «Sì, mandala». Gli era stato scritto che vale anche per le frasi di Capodanno e per le Novità,
  e che esce anche il Carnevale, spento fino al 23 gennaio. **Condizioni:** verdetto del QA «si può mandare», CI verde, icona D-066 ricontrollata, riepilogo `store-prova` letto. Vale solo per la 2.2. **Non** comprende l'unione in `main`, da chiedere dopo la pubblicazione. → T-086
- **D-096 La 2.2 parte adesso, col Capodanno dentro; Slo che si addormenta passa alla 2.3 (29/12/2026, Director).** Il Capodanno deve essere sullo store entro la sera del 31. La 2.2 è già collaudata, tradotta e su TestFlight, e ha «Anteprima», il solo modo di provare i fuochi prima
  del 31: aggiungerli lì è più sicuro che aprire una versione a parte dalla 2.1. Il Carnevale esce quindi già dentro la 2.2, spento fino al 23 gennaio; se William vuole cambiarlo si fa con la 2.3, prima che si accenda. La **2.3** è Slo che si addormenta (T-085, senza più il limite
  dell'11 gennaio), la primavera diventa **2.4**, la festa di Slo e l'estate **2.5**. Supera, per la 2.2, il «giovedì 14 gennaio» di D-093: il sì di William all'invio si chiede il 29 e 30 dicembre. → T-086
- **D-095 Capodanno: fuochi d'artificio e «Il tuo 2026» (29/12/2026, William).** «la sera di capodanno vorrei una animazione speciale per cui, dopo le 21, ogni volta che l'utente entra vede i fuochi d'artificio di fine anno. E magari per l'occasione SLO può dargli un mini wrap del 2026 intero
  per quanto riguarda i passi. il wrap sarà disponibile fino al 6 gennaio.» Il Director: fuochi fino alle 3 del 1° gennaio, Slo resta sveglia, Home di notte; riassunto in cinque vignette solo coi dati che l'app legge già. È una sera, non un design: i 15 giorni di D-088 non c'entrano. → T-086
- **D-094 Slo si addormenta nel guscio, col muso fuori (29/12/2026, William).** «a questo punto lo farei addormentare bene, con lei che si accovaccia, rientra nel guscio e dorme» (28/12); fra muso fuori e tutta dentro: «Sì, col muso fuori».
  Prima un video da giudicare, poi l'app; spesa zero, dai disegni che abbiamo. Il Director: nella 2.2 solo se è perfetta entro l'11 gennaio, altrimenti nella 2.3, così il Carnevale non aspetta. Il widget resta com'è (D-091). → T-085.
  **29/12, dopo il primo video, bocciato:** «non è bellissima come animazione sai? e il guscio diventa immenso.» Il Director: il guscio **non cambia mai misura**, è quello che Slo porta sulla schiena. La testa è più grande del guscio e
  non ci può entrare: dentro vanno corpo e zampe, la testa resta fuori appoggiata, con la nuca contro il bordo. E Slo si sdraia davvero, in vista, senza sbuffi che coprono un cambio di corpo.
  **29/12, William, vista la posa ferma:** «il guscio si incrementa di volume del 15% e la testa si riduce del 15%, così dicenta tutto piu proporzionato». Vale mentre si sdraia, e al contrario quando si alza: guscio da 600 a 690, testa da 1,00 a 0,85, in larghezza e
  altezza insieme, poco alla volta. Supera «il guscio non cambia mai misura», solo per queste scene. In piedi e nel resto dell'app niente cambia.
  **29/12, William, visto il video nuovo: «SI mettila».** Si costruisce nell'app; Slo dorme fino alle 6:30. Esce con la 2.3 (D-096).
- **D-093 Ad Apple una settimana prima, e «Anteprima» in TestFlight (28/12/2026, William).** «Apple è molto reattiva […] mandarglielo per la pubblicazione una settimana prima e basta, non troppo di più. Nel frattempo la tengo io su TestFlight
  e su TestFlight vedo come funziona.» E: «un'impostazione nei setting in cui io posso vedere in anteprima le cose future […] nella versione di produzione non ci deve essere […] Se ci sono più funzioni avrò un menu che me le farà scegliere.»
  **(1)** La build va su TestFlight appena è pronta e ci resta; il sì si chiede il giovedì della settimana prima dell'accensione, e si invia appena arriva. Per la 2.2: giovedì 14 gennaio (Venezia si accende sabato 23). Per la 2.3: giovedì 11 marzo.
  Per la 2.4: giovedì 6 maggio. Cade il promemoria dell'11 gennaio. Resta il limite di venerdì 22 gennaio per il Carnevale (D-089). **(2)** «Prova le feste» diventa «Anteprima»: interruttore che resta acceso, elenco delle novità in arrivo, prima sezione
  di Impostazioni, mai nell'app dello store. Vale per ogni uscita futura. → T-082. Non è il sì all'invio della 2.2.
- **D-092 Nessuno si ferma a chiedere un permesso a William (28/12/2026, William).** «QA continua a bloccarsi e chiedermi autorizzazioni […] NON DEVE FARLO. non lo faceva in passato peraltro.» Causa: l'app chiede un permesso per
  ogni **nuovo** iPhone simulato; fino a novembre il QA usava sempre lo stesso, dal 23/12 ne creava uno per collaudo. Regole: (1) il QA tocca lo schermo solo su **QA80-ProMax** e **QA80-SE**, già approvati, che non si cancellano, non si ricreano e
  non si rinominano; per ripartire puliti si disinstalla l'app. (2) Nessuno collega al pannello del simulatore un dispositivo che non è già approvato nella sua chat. (3) Se un passo farebbe comparire una richiesta, non si fa: si va avanti col resto,
  si scrive «non provato» e lo si dice al Director. (4) Dispositivi nuovi (nuovo iOS, nuovo modello): li chiede il Director, tutti insieme e una volta sola. Nessuno preme «Consenti» al posto di William e nessuno aggira un rifiuto.
- **D-091 Il widget resta sempre uguale, le stagioni si fanno solo nell'app (28/12/2026, William).** «concordo con tenere il widget sempre uguale e lavorare solo sulla app». Nessuna festa e
  nessuna stagione tocca i widget. Oggi nel widget Slo ha la sciarpa di Natale: quando in primavera la toglie nell'app (2.3, 20 marzo) la si toglie anche lì, una volta sola, e da allora il
  widget non cambia più. **Confermato da William il 28/12:** «no, togli pure dal widget e poi il widget non cambierà piu».
- **D-090 Nessun tetto di peso per le feste (28/12/2026, William).** «Perchè abbiamo un limite di 5 MB? non vedo problemi se cresce.» Il tetto di 5 MB in T-077 l'aveva messo il
  Director per prudenza, senza un motivo tecnico: tolto. La qualità dei disegni viene prima del peso. Restano due attenzioni: i widget non portano immagini che non usano, perché hanno poca
  memoria; l'app intera resta lontana da 200 MB (oggi circa 33), la soglia oltre cui l'iPhone di norma chiede conferma per scaricarla senza Wi-Fi. Il peso si misura e si scrive, non si taglia.
- **D-089 La 2.2 coi 15 giorni: Venezia, Parigi, e la Capra per chi la festeggia (28/12/2026, Marketing e Director).** Proposta: `docs/stagioni/proposte/2026-12-28-b.md`, accettata al primo giro. **Venezia** con mascherina e stelle filanti dal 23 gennaio
  al 9 febbraio, che sono le date ufficiali di quel Carnevale; **Parigi** coi cuori dal 10 al 24. In cinese e coreano, al loro posto, la **Capra** dal 5 al 20 (Muraglia solo in cinese semplificato). Poi inverno fino al 20 marzo. In italiano la Capra è una
  frase il 6 febbraio; cappuccio e Muraglia si vedono in TestFlight con «Prova le feste». Nessuna frase nuova: Slo le dice la prima volta che si apre l'app col design nuovo e nei giorni che contano. I cuori restano accesi fino al 24: il design è la città.
  **Date:** TestFlight ed email martedì 5 gennaio; secondo avviso lunedì 11; invio entro venerdì 15 gennaio. Dopo venerdì 22 si toglie il Carnevale. Ordine dei disegni: Venezia, Parigi, Muraglia; se manca il tempo salta la Muraglia. → T-077, T-078, T-080
- **D-088 Ogni design dura almeno 15 giorni, e nessuno si ferma ad aspettare William (28/12/2026, William).** «Non so se vale la pena cambiare design ogni pochi giorni. Secondo me almeno 15 gg dovrebbe durare..» E sull'esperimento: «assicurati che vada in automatico, l'esperimento richiede che io non intervenga mai per attivare le cose. Sono libero di chiedere ma se non lo faccio dovete andare in autonomia. Idealmente posso anche morire e voi non vi fermate.»
  Quindi: **(1)** le feste di pochi giorni di D-087 non valgono più; il piano di febbraio si rifà con periodi di almeno 15 giorni, lo propone Marketing e lo decide il Director. **(2)** Nessun agente chiude un turno con una domanda per William:
  le domande vanno al Director, che risponde nello stesso giro. **(3)** Il lunedì una sveglia automatica chiama Marketing e il Director. Resta com'era, finché William non dice altro, solo il sì per versione per l'invio ad Apple e l'unione in `main` (D-086).
- **D-087 Febbraio 2027, la 2.2: Carnevale, anno della Capra, San Valentino (28/12/2026, Marketing e Director, con la delega di D-086). Le date qui sotto sono superate da D-088.** Idea di Marketing, discussa in un giro: `docs/stagioni/proposte/2026-12-28.md` e `DIARIO.md`.
  Tutti vedono tutte e tre le feste: Carnevale il 4 e dal 7 al 9, Capra il 5 e il 6, cuori il 14; in cinese la Capra dura dal 5 al 13, in coreano dal 5 al 9. Un meccanismo solo: qualcosa addosso a Slo (mascherina sulla fronte,
  cappuccio di lana con le cornine), qualcosa che scende (stelle filanti, cuori), una frase al giorno. Niente coriandoli, che sono il premio dell'obiettivo. **Aggiunte del Director:** i widget restano com'è oggi (venti immagini
  per ogni accessorio); in TestFlight una riga «Prova le feste», perché a gennaio William le veda senza spostare la data. TestFlight ed email entro il 9 gennaio; suo sì entro il 25; invio ad Apple entro il 28. → T-077, T-078, T-079
  **Aggiunta di William, lo stesso giorno, letta la proposta:** «Condivido il non creare altri personaggi ma semplicemente decorare SLO. però per me ok a cambiare gli sfondi (ad esempio carnevale: Venezia?). San Valentino: Parigi? Capodanno cinese; grande
  muraglia?).» Nei giorni di festa cambiano quindi i due piani lontani della strada; cambia D-064 e D-070 (niente monumenti riconoscibili) solo per le feste. **Scelte del Director:** Venezia inventata, senza monumenti copiati; torre
  Eiffel di sera e di notte senza la sua illuminazione, che è protetta; niente Muraglia in coreano e in cinese tradizionale.
- **D-086 Le stagioni le decidono gli agenti (28/12/2026, William).** «creare un altro agente sotto di te che a intervalli regolari si accende, diciamo ogni settimana, guarda quali sono gli eventi
  futuri a livello mondiale e ti propone una serie di cose […] la chiave è vedere in che modo un'intelligenza artificiale può gestirsi un'attività simil imprenditoriale in maniera autonoma […] decidete
  cosa celebrare, come celebrarlo, fate le schermate di mock-up e poi mi mandate un'email per il mio ok». Alla domanda se attivare l'agente del lunedì, con email solo al suo indirizzo e build TestFlight
  delle versioni stagionali senza chiederlo ogni volta: «Sì, attivalo». Regole in `docs/stagioni/REGOLE.md`. L'agente si chiama **Marketing**: «non chiamiamolo Stagioni che fa schifo». **Resta il suo sì**, uno per versione e in chat, per invio ad Apple, unione in `main` e testi.
  Una spesa resta un'altra domanda (D-035). Cambia D-071 in un punto: niente interruttore, ma più feste nella stessa versione, che si accendono e si spengono da sole alla loro data.
- **D-085 La 2.1 ad Apple (27/12/2026, William).** «Sì. Usiamo le nuove capsule. Vorrei mandare a Apple stasera la 2.1 con capsule e introduzione completa con streak e jolly. Finisci il lavoro e manda». (1) Schermata 3 del primo avvio: capsule al posto della strada → T-072.
  (2) È il sì a finire, fare la build finale e **inviare allo store la 2.1**; non vale per le versioni dopo. Novità della 2.1 e frase nuova della descrizione approvate la sera stessa: «Sì vai» → T-074. **Scelte del Director:** invio dal ramo di uscita, come la 1.2.1, senza unire in `main` prima:
  le pagine web non cambiano; unione dopo la pubblicazione (`RILASCIO.md`, passo 10). Le immagini dello store con la vecchia strada si rifanno prima dell'invio, stessa composizione già approvata → T-073. Nessuna nuova prova di William sulla build finale prima dell'invio, come per la 2.0: la prova il QA. **Fatto:** inviata alle 22:36 del 27/12, build 1.273.1; **pubblicata alle 4:44 del 28/12.** La 1.272.1, prima build finale, è stata scartata dal collaudo per le ore tagliate dagli angoli con l'orologio a 12 ore: corrette subito, non dopo l'uscita → T-076
- **D-084 Il primo avvio spiega serie e Jolly (27/12/2026, William).** «dovremmo mettere […] nell'onboarding la prima volta che un utente utilizza l'app anche cosa sono le streak e cosa sono i jolly, perché adesso non è spiegato»; fra le due bozze: «A», due righe con la fiamma
  e la carta della Home. Una schermata in più, dopo l'obiettivo. **Scelte del Director, ribaltabili:** la vede chi installa e chi rivede l'introduzione, non chi aggiorna; la parola resta «serie», come nel resto dell'app; i testi della A valgono come approvati, perché erano nella
  domanda e li ha scelti con la schermata. Non è un sì a una build: quello di D-083 era per le sole capsule. → T-070
- **D-083 In Home i passi ora per ora, a capsule, al posto della strada (27/12/2026, William).** «1. Mettila in TestFlight», scelta fra le prove di T-067: capsule da una sua immagine, «niente testa di slow lì sotto», ore «in maniera un pochino più fine». Il grafico delle ore ora si mostra: cambia D-072,
  che lo teneva nascosto. In basso escono letto, strada, bandiera e testina; i quarti restano come tacche nel nastro «su 10.000», che si riempie. Vale come sì per **una** build TestFlight con T-068, a prove finite, senza difetti gravi e a CI verde: usato, 1.271.1. Non vale per lo store né per l'unione in `main`.
  **Scelte del Director, ribaltabili:** versione 2.1; il cartellino dice «minuti di camminata all'obiettivo», testo già approvato (D-076) e tradotto, perché «38 minuti di camminata» da solo sembra camminata già fatta; con cinque cifre i minuti vanno in una fascetta sotto il nastro; le ore lette
  non si salvano; il primo avvio tiene la strada finché non si decide per lo store. → T-067, T-068
- **D-082 Allo store va la 1.267.1, senza T-064 (25/12/2026, Director).** Il collaudo T-066 ha trovato che con T-064 (build 1.268.1) chi aggiorna dalla 1.2.1 con l'icona di Natale accesa tiene la suola di Natale sulla Home fino al riavvio (3 su 3, Simulatore);
  senza, la Home cambia subito e resta vecchia solo l'icona nelle notifiche, sempre fino al riavvio. La Home si vede di più, e la 1.267.1 è proprio la build provata da William. La 1.268.1 non esce; la 2.0 esce con un difetto noto. Nessuno dei due casi è provato su un iPhone
  aggiornato dallo store. L'invio usa la build scritta nel registro, non l'ultima caricata. William può ribaltarla. → T-064, T-065, T-066
- **D-081 Si pubblica la 2.0, Rive resta com'è (25/12/2026, William).** «Non facciamo cadet e non chiediamo. Pubblica», in risposta all'elenco di cosa manca per lo store. (1) Rive: nessun piano a pagamento e nessuna domanda a Rive; i due file di Slo restano quelli
  costruiti sul Mac, senza `--publish`. Sapeva che non abbiamo trovato scritto se il piano gratuito lo permette. (2) È il sì per tutta la catena della **2.0** elencata in quel messaggio: build finale con T-064, unione in `main` (che mette online privacy e supporto nuovi), scheda dello store e invio
  ad Apple. Non vale per le versioni dopo. **Scelte del Director:** niente nuova prova di William prima dell'invio, perché la build finale cambia rispetto alla 1.267.1 che ha provato solo per l'icona nelle notifiche: la prova il QA. La 1.3 si segna «ritirata» nel registro (D-049), così D-046 non ferma la 2.0. → T-065, T-066
- **D-080 Una build coi widget corretti (24/12/2026, William).** «1. Si 2. Se non serve ok», alla domanda se mandare su TestFlight una build nuova con i widget corretti. Vale come sì per **una** build con T-063 (3a1bd62), a CI verde: usato, 1.267.1. Non vale per lo store
  né per l'unione in `main`. Il secondo sì era per cancellare la cartella di lavoro `t060/build`: fatto. → T-063
- **D-079 Immagini dello store e due testi del widget approvati (24/12/2026, William).** «1. Vanno bene. 2. Vanno bene.» (1) Le sei immagini definitive in italiano (T-060, ad79120), titoli compresi: si traducono e si fanno le altre nove lingue. (2) Descrizione del widget nella
  galleria: «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.»; pagina della privacy, dati passati al widget: «serie, Jolly, l'ultimo conteggio dei passi di oggi e di quanto sei avanti o indietro rispetto al solito». Non è un sì
  a unire in `main`, a mandare altre build o allo store. **Scelte del Director:** nella sesta resta «Niente account», già approvata; il numero del widget piccolo si stacca dal bordo in alto e poi si rifà lo scatto della terza. → T-060, T-062, T-063
- **D-078 Faccione a ogni avvio, prima immagine A, una build (24/12/2026, William).** «1 a. 2. Si manda.», dopo il video e la bozza delle immagini. (1) Prima immagine dello store: **A**, solo la faccia grande di Slo. Sui titoli
  nuovi, chiesti nella stessa domanda, non ha obiettato: si usano, e li rivede nelle sei immagini definitive in italiano **prima** di tradurli. (2) Il faccione corto a ogni avvio da zero, **anche in TestFlight**: l'app di prova si comporta come quella
  dello store, apertura intera solo la prima volta (cambia D-076). Vale come sì per **una** build con T-059, a collaudo finito, senza difetti gravi e a CI verde. Non vale per lo store né per l'unione in `main`. → T-059 C, T-060, T-061
- **D-077 Sì alla build coi ritocchi (24/12/2026, William).** «Sì, mandala», alla domanda se mandarla subito su TestFlight a collaudo finito e senza difetti gravi. Vale per **una** build con T-054 e T-057, a CI verde.
  Non vale per lo store né per l'unione in `main`. → T-057
- **D-076 Ritocchi dopo la 1.264.1 (24/12/2026, William).** «va molto bene, onestamente». Cambia: serie senza bandiera, con un'icona che si capisca; via la fascetta sotto la serie; Jolly più piccoli e più grafici;
  in basso si dice minuti di che cosa, e non serve se lo dice già Slo; widget «molto semplice e leggibile»: Slo, passi e al massimo quanto siamo avanti o indietro rispetto al solito, senza sfondi; l'apertura con
  Slo a ogni avvio finché si è in TestFlight, nello store solo la prima volta. Storico e Impostazioni restano come sono: i riquadri non lo entusiasmano, ma gli interessano poco. Il confronto col solito può quindi stare nel
  widget (cambia D-072). **Scelta del Director, ribaltabile:** la fascetta in basso manca solo quando Slo dice i minuti all'obiettivo. **Scelta
  di William sulle bozze di T-056 (24/12):** «home farei B, widget farei 2»: in alto solo fiamma e carta coi numeri; widget su fondo blu, numero col bordo e Slo da vicino. In basso, come proposto e non corretto
  da lui, «{min} minuti di camminata all'obiettivo». → T-056, T-057
- **D-075 Prima TestFlight, poi lo store (24/12/2026, William).** «Sì ok tutto. Ma non pubblichiamo, prima nei su TestFlight.» Vale come sì per **una** build di prova della 2.0 completa (città, neve, sciarpa,
  T-051, testi in dieci lingue), quando collaudo e CI sono a posto. Niente `[store]` né `[store-invio]`: l'invio ad Apple e l'unione in `main` aspettano la sua prova sul telefono e un altro sì. → T-046, T-048
- **D-074 Femminile, maschile o senza genere solo dove serve (24/12/2026, Director, ribaltabile).** In inglese, tedesco, giapponese, coreano e nei due cinesi la scelta non cambia nessun testo: lì la domanda
  del primo avvio e la voce in Impostazioni non compaiono. Restano in italiano, spagnolo, francese e portoghese. La scelta già fatta si conserva se si cambia lingua. → T-048
- **D-073 Dalle 20 Slo spinge comunque (23/12/2026, William).** «dopo una certa ora deve iniziare comunque a stimolare l'utente. Per esempio dopo le ore 20 devi dirgli qualcosa del tipo: dai, ti
  mancano 1000 passi, virgola, bastano n minuti.» Vale anche se la persona è in linea col suo solito. **Scelte del Director, ribaltabili:** dalle 20 alle 22, quando Slo va a dormire; oltre 45 minuti
  propone 10 minuti, perché «bastano 60 minuti» non stimola; la stessa frase nell'avviso della sera; «Oggi va così. Domani si riparte.» passa dopo le 22. → T-049
- **D-072 Slo conosce il tuo solito, ora per ora (23/12/2026, William).** «Vorrei che questa applicazione guardasse come normalmente l'utente fa i propri passi durante il giorno. […] Senza
  mostrarlo all'utente, se avesse un grafico storico dei passi ora per ora, saprebbe ora per ora dire all'utente se è avanti o indietro rispetto al suo solito.» **Scelte del Director, ribaltabili:**
  ultime otto settimane, feriali e fine settimana separati; avanti o indietro solo fuori dalla metà centrale dei giorni e con almeno 500 passi di differenza; lo dice nel fumetto della Home, non in
  notifiche e widget; i dati restano sul telefono. Sostituisce la regola fissa 7–21. → T-049
- **D-071 Aggiornamenti stagionali, niente interruttore (23/12/2026, William).** «No, non voglio un interruttore, vorrei che facessimo degli aggiornamenti stagionali. In questo momento inverno
  gli metteremo dei vestiti e un background invernale e poi vedremo volta per volta e decideremo se per carnevale farlo in maschera, se per il periodo estivo metterlo in costume, magari con una
  spiaggia invece di una città e così via.» Ogni stagione è un aggiornamento dell'app; la 2.0 esce con l'inverno e lo tiene fino all'aggiornamento dopo. Supera D-037 (date, interruttore, icona di
  stagione) e le date di D-070; il Jolly in regalo di Natale resta. **Scelta del Director, ribaltabile:** una stagione è un pacchetto che si sostituisce (immagini, che cosa scende dal cielo, vestito
  di Slo, due frasi). Le frasi di Slo si rivedono prima di tradurre. → T-046, T-047, T-048
- **D-070 Lo stile resta quello dell'app; città europea al posto del Giappone; a Natale neve e sciarpa (23/12/2026, William).** «Usiamo lo stile che abbiamo adesso, però rendiamolo meno
  Giappone, perché in fondo noi non viviamo in Giappone, quindi cerchiamo di usare un paesaggio urbano meno caratteristico del Giappone. E poi, siccome siamo in periodo natalizio, io direi di
  mettere un po' di neve in giro, magari qualcosa addosso a Slow che sia prettamente natalizio, una sciarpa tipo, e basta.» Vale D-065 per tutta l'app, con D-067 e D-068; D-069 è superata.
  **Scelte del Director, ribaltabili:** restano cielo, colline, città bianca, torrente, viadotto e treno; cambiano monte, case, ponte rosso, lanterne, tempio, ciliegio e acero; città qualunque, senza
  monumenti riconoscibili (D-064); neve e sciarpa restano per tutta la versione (D-071); niente altro di natalizio, nemmeno l'icona. → T-046, T-047
- **D-069 Lo stile è il Pop psichedelico, lo 04 dei nove (23/12/2026, William). SUPERATA da D-070 la sera stessa:** visto il video della R3, «Non lo so. Mi piacciono i
  mockup ma poi i video no. Torniamo a qualcosa di più normale». La R3 è chiusa. **Regola nuova del Director:** nessuno stile si propone più da un fermo, il primo giudizio è su pochi secondi in movimento. Storia: «Pop psichedelico.  Creiamo delle varianti?» Scelto contro il consiglio di
  Director e Designer (tre intensità: stampa crema, 05, 07), che è chiuso. Poi: «Allora, a me piace
  particolarmente il cielo con questi colori. Sì, per fare questo design dobbiamo un filo semplificare e avere meno dettagli nelle immagini. Però è bello, mi piace.» Quindi il
  cielo e i colori dello 04 sono fissi e il paesaggio si semplifica; alla domanda
  «quale paesaggio» ha risposto «2»: vale la **P2 «Disegnato»**, a forme col contorno di Slo; la P5 è la sua notte (T-044). **Superata la sera stessa**, visto il video:
  «Troppo estremo. Troppi colori e pochi dettagli». P2 e P5 sono chiuse; si cerca una versione con meno colori e più dettagli, fra lo 04, la P1 e la A. Sul movimento di Slo nessun giudizio. Fra i quattro fermi sobri (R1–R4) ha scelto «R3»:
  **vale la R3 «Ripulito»**, cielo a onde e paesaggio dettagliato in sei colori (crema, sabbia, blu notte, blu medio, rosso, arancio). Consiglio di Director e Designer era la R4, chiusa. Valgono D-067 e D-068. Quando la
  variante è scelta, l'aspetto di D-065 va rifatto in tutta l'app; strutture, testi e funzioni restano.
- **D-068 Slo cammina in piano verso destra, dal letto al traguardo (23/12/2026, William).** Sulle tre Home in stile stampa (T-044): «A ma fammi vedere i 9
  mockup. ricordati comunque sempre che poi slow dovrà muoversi camminando verso destra dal letto al traguardo, quindi non facciamo grafiche strane in cui
  lei va in salita piuttosto che va in 3 dimensioni, perché poi diventa un casino animarle e fare l'app.» Vale per ogni grafica futura: strada piatta, vista di
  lato, mondo che scorre solo in orizzontale, Slo e paesaggio livelli separati. Scelta la composizione A; B, C e la pendenza che cresce coi passi sono chiuse. Lo
  stile non è ancora scelto: prima i nove.
- **D-067 «Obiettivo», mai «bandierina»; dal letto al traguardo, niente simboli in mezzo (23/12/2026, William).** «non usiamo bandierina, è Obiettivo.
  E anche i simboli intermdi non hanno senso (ponte, tram, ecc) Si parte dal letto e si arriva al traguardo o obiettivo. nel mezzo nessuna cosa così
  infantile.» Cambia D-064 (dove «bandierina» restava) e la strada in basso di D-063. **Letture del Director, ribaltabili:** vale per la strada piccola, il
  paesaggio grande resta; le frasi sui quarti restano; il disegno del traguardo può restare a scacchi. Le parole si cambiano appena William approva le frasi,
  la strada in basso si ridisegna in T-044. La build di prova già al collaudo (26aa48a) parte ancora con le parole vecchie.
- **D-066 L'icona della 2.0: il volto di Slo (23/12/2026, William).** «Facciamo la seconda, quella con solo il volto per capirci.» Slo decisa, di tre quarti,
  occhio a fessura, guscio rosso, linee di velocità su blu notte; senza ciglia, come nel suo esempio. Ridisegnata a vettori dal Designer
  (f19f8ff, proposta B). L'espressione vale per l'icona: nell'app Slo resta quella di D-062.
- **D-065 Lo stile della Home in tutta l'app, pulsante a targa (23/12/2026, William).** Visti i 14 fermi di M4 (0885708); alla domanda se vada
  bene lo stile per tutta l'app col pulsante a targa al posto del guscio: «Va bene». Il pulsante grande è uno solo ovunque: targa rossa a
  quattro angoli storti, bordo nero, ombra dura. **Supera il guscio di D-061**, che resta da parte su `task/T-040-guscio`. Valgono anche i fermi di
  feste, carte dei Jolly, Storico, Impostazioni, primo avvio e widget. Nella build di prova con la Home (T-042) non entra ancora niente di questo.
- **D-064 Niente nomi di posti (23/12/2026, William).** «i nomi sono inutilmente specifici. Che ne sa l'utente di dove sta il tepio o la
  fontana? mettiamo o frasi tipo quasi a metà; quasi a tre quesrti, ecc. Oppure quasi finito. Oppure, ancora all'inizio. cose così».
  Né Slo, né l'etichetta, né lo Storico nominano panchina, fontana, ferrovia, ponte o tempio: dicono quanta strada è fatta. Via il
  «capitolo». **Scelte del Director, ribaltabili:** i disegni piccoli dei posti restano senza scritte; «bandierina» resta; le tappe sono
  sempre tre (un quarto, metà, tre quarti), anche sotto i 4.000 passi, dove prima erano due. Testi: `docs/design/T-042-testi.md`.
- **D-063 Interfaccia a fumetto, via «Guarda avanti» (23/12/2026, William).** Sulla prova animata M2: «mi piace molto la strada. come
  interfaccia mi piaceva anche questa che vedi nel mockup che allego. il bottone (guarda avanti" non serve secondo me. e la strada
  sotto mi piace ma facciamola meno noiosa». Il mondo di D-062 è approvato: si fanno le immagini di tutta la strada. La Home prende
  dal mockup etichette inclinate, biglietto del Jolly, bottoni d'inchiostro, numero retinato, nastri, strada delle tappe curva. **Scelte
  del Director, ribaltabili:** «la strada sotto» è la linea delle tappe; trascinare col dito resta; il «capitolo» è il posto in cui si
  trova Slo; prima i fermi, poi l'app. Compito T-042.
  **Visti i fermi I1, strada in basso scelta da William il 23/12: «B, onde larghe»**, da sinistra a destra con i posti più grandi. Sul resto
  nessuna correzione chiesta: si procede.
- **D-062 La Home diventa un mondo illustrato (23/12/2026, William).** Su un video fatto con ChatGPT: «La vorrei così. O meglio di
  così. […] Con il tuo Slo (ma la forma della testa di questo mi piace). Poi metteremo altri item sul percorso e frasi di Slo
  durante la giornata.» Il paesaggio diventa fitto e colorato, da cartone giapponese, con un posto diverso a ogni tratto; Slo
  resta la nostra, con la testa più larga e allungata. Supera per lo sfondo «tutto nello stile di Slo» di D-058; restano strada,
  tappe e 60 fotogrammi. **Scelte del Director, ribaltabili:** prima una prova animata, poi l'app; il guscio di D-061 si ferma
  finché William non ha visto la prova. Compito T-041.
  **Stesso giorno, risposte di William:** il nuovo stile vale per «tutta la app» (si parte dalla Home, poi primo avvio, Storico,
  Impostazioni, feste, widget); il paesaggio lo facciamo noi («No fai tu»), con «canva o higg». Higgsfield ha 0 crediti: si usa
  Canva, già collegato, senza acquisti (D-035).
  **Viste le immagini (23/12):** «Paesaggio ok. Testa usiamo la vecchia. Procedi». Il paesaggio di Canva è approvato; la testa più
  larga e allungata è scartata: Slo tiene la testa di oggi.
- **D-061 Slo in primo piano, bottoni, fumetto (23/12/2026, William).** Sulla 2.0 di prova: «molto bene, facciamo solo qualche
  cambiamento». Al primo avvio Slo spunta dal basso con la testa, grande, poi indietreggia fino alla strada; bottoni con una
  forma meno regolare della pillola; il fumetto sta accanto al volto di chi parla. Il Director aggiunge (ribaltabile):
  l'entrata vale anche per chi aggiorna; la forma dei bottoni la sceglie William tra tre proposte; nel primo avvio i
  comandi vanno sotto la strada, come la scheda della Home. Compito T-040.
  **Bottone scelto da William il 23/12: «2 guscio»** (la cupola rossa di Slo con l'orlo crema, `docs/design/T-040-primo-piano.md` §2).
- **D-060 La 2.0 si costruisce intera, prova la mattina del 23/12 (22/12/2026, William).** «Fai fare un completo restyling
  della app con la grafica che ci siamo detti. Domani mattina, tra sette ore, al mio risveglio voglio poter testare questa
  nuova versione.» Vale come sì alla build TestFlight della 2.0 dal ramo di lavoro (eccezione a D-003 per questa prova);
  non vale per l'unione in `main` né per lo store. **Scelte del Director, ribaltabili:** strada nativa e Slo in Rive;
  la velocità del tappeto passa in Impostazioni; voce cattiva spenta per tutti; via i disegni di Natale del vecchio
  stile, resta il Jolly in regalo; nome e genere solo sul telefono, non in iCloud; niente stadi di crescita per ora
  (mancano i disegni); testi italiani scritti dal Director, da approvare; altre lingue dopo l'approvazione. → T-039
- **D-059 Chi usa già NEAT incontra Slo con un'apertura sua (22/12/2026, William).** «Ovviamente dovremo mettere una
  schermata per chi già usa la app dicendo: dalla versione 2.0 NEAT cambia faccia, ora la nuova faccia si chiama Slo.
  Ed esce Slo che si presenta e dice: ti guido, solo per questa prima volta, in poche schermate per conoscerci.»
  Confermati così anche il nome Slo per la tartaruga (era aperto da D-054) e il numero 2.0. **Scelte del Director,
  ribaltabili:** si vede una volta sola, al primo avvio della 2.0, e si può saltare; poi solo nome, genere, strada e
  «si parte»: Salute, obiettivo e promemoria non si richiedono, restano come sono; si dice subito che obiettivo,
  serie e storico non si perdono. Chi installa NEAT per la prima volta non la vede. → T-037 terzo giro
- **D-058 Tutto nello stile di Slo, tutto animato, 60 fotogrammi al secondo (22/12/2026, William).** Visto il primo
  avvio in schermate ferme: «Mi piace moltissimo. Ma sia chiaro: tutto da fare con lo stile di Slo e tutto animato.
  Deve essere come un cartone animato fluidissimo (60 fps).» Vale per tutta la 2.0, non solo per il primo avvio:
  paesaggio e oggetti con lo stesso volume dipinto di Slo (mai linee piatte), scena sempre viva, passaggi continui da
  una schermata all'altra. **Scelte del Director, ribaltabili:** si anima dal vivo in Rive (D-051), non con filmati; i
  60 fps si misurano su un iPhone vero prima di dire che ci sono; con «Riduci movimento» di iOS attivo la scena resta
  quasi ferma. → T-037 secondo giro
- **D-057 Il primo avvio lo fa Slo, e chiede subito nome e genere (22/12/2026, William).** Riferimento: il primo avvio
  di Gentler Streak, «molto bello e da replicare», ma «noi abbiamo il nostro di personaggio, quindi direi di usare
  Slo. E poi chiaramente prima di questo deve chiedere nome e genere, così sa se usare il maschile o il femminile».
  Quindi i testi della 2.0 possono accordarsi con chi legge: cambia la regola «nessun genere» ripetuta in D-055, che
  resta per tutti i testi di oggi e per chi non sceglie. **Scelte del Director, ribaltabili:** nome e genere sono
  facoltativi; c'è una terza scelta «senza genere»; nelle lingue dove i testi non cambiano la domanda sul genere non
  compare; i due dati non vanno mai in rete. **Aperto:** se entrano nella copia iCloud delle impostazioni (deciderlo
  prima dello sviluppo). Costo da tenere a mente: ogni frase accordata va scritta e tradotta in tre forme. → T-037
- **D-056 Slo sta in piedi; nuovo riferimento (12/12/2026, William).** «A me piace questa ma in piedi», poi
  l'immagine fatta da lui: `docs/design/riferimenti/slo-tartaruga-in-piedi-william.jpg` (in piedi su due zampe, guscio
  rosso sulla schiena, pancia a placche color crema, braccine, codina, ciglia, stesso aspetto 3D super deformed).
  È il riferimento dell'aspetto di Slo; supera per la postura quello di D-054. Scartati gli stili piatto, manga e
  fumetto dei giri 5, 6 e 7 di T-036.
- **D-055 Slo è femmina, con le ciglia (12/12/2026, William).** «Volevo chiederti di farla femminile con delle
  ciglia.» Vale per il disegno (ciglia in tutti gli stadi) e per i testi che parlano di lei («Slo è stanca», non
  «stanco»). Resta la regola sui testi rivolti a chi legge: nessun genere. Nome invariato.
- **D-054 La mascotte è una tartaruga (11/12/2026, William).** «Cambio di idea. Facciamo che è una tartaruga.» Il
  riferimento è l'immagine fatta da lui: `docs/design/riferimenti/slo-tartaruga-william.jpg` (testa bianca enorme,
  occhi neri lucidi e bassi, guance rosse, guscio rosso a esagoni, quattro zampette, contorno nero, volume morbido).
  Supera la lumaca di D-050 e D-051; restano rosso e nero, aspetto 3D super deformed e tenero, Rive, crescita in
  cinque stadi, la strada che scorre (D-053). **Nota del Director:** il nome Slo non è stato ridiscusso; per una
  tartaruga funziona uguale, lo tengo finché William non dice altro.
- **D-053 La Home è una strada che scorre verso destra (11/12/2026, William).** Dei tre concetti di T-036 vince la
  strada (A), ma non in una schermata sola: «possiamo farlo camminare verso destra e mano a mano che procede
  scopriamo nuovi elementi. Poi magari l'utente con il dito può andare a destra a vedere cosa lo aspetta e durante la
  giornata possiamo mettere degli obiettivi intermedi.» Quindi: mondo orizzontale che scorre, Slo cammina verso
  destra con i passi, il paesaggio si scopre strada facendo, col dito si guarda avanti, **tappe intermedie** nella
  giornata prima della bandierina. Chiacchiere (B) e giardino (C) non si sviluppano; le risposte da toccare di B
  restano una proposta del Designer, non decise.
- **D-052 La 2.0 si riconcettualizza da zero attorno a Slo (11/12/2026, William).** «L'interfaccia della app deve
  cambiare RADICALMENTE. Ora deve cambiare proprio TUTTO. Niente piedi in primo piano. Lo slider dei passi via, sarà
  SLO a comunicare all'utente queste info quando entra o tramite notifica. Devi proprio riconcettualizzare tutto.»
  Quindi: la mascotte si chiama **Slo** (scritto così, non SLO; controllo del Traduttore l'11/12); la gamba con la
  scarpa in primo piano, la parallasse e la regolazione della velocità sulla Home **escono**; i numeri (passi,
  minuti, cosa manca) li **dice Slo** quando si apre l'app e nelle notifiche, non più cifre giganti in pagina. Si
  ripensano tutte le schermate (apertura, Home, storico, impostazioni, primo avvio, widget, notifiche, icona). Restano
  validi: rosso e nero (D-051), tono morbido (D-049), Salute in sola lettura e niente rete, calcolo di passi, minuti,
  streak e Jolly in `StepTellerCore`. **Aperto:** cosa resta dei minuti al tapis roulant (velocità fissa da
  impostazioni o tolta), che si decide vedendo i concetti di T-036.
- **D-051 La lumaca: rosso e nero, aspetto 3D, Rive, nome nuovo (11/12/2026, William).** «Nome: Lemme magari poi in
  inglese suona male. Pensiamo a un nome più traducibile nelle mille lingue. Forma: no 2D: 3D super deformed ma
  cute. Fatto con Rive. Stile rosso e nero.» Quindi: **stile rosso e nero** deciso (il pastello è scartato); la
  lumaca ha un **aspetto 3D «super deformed»** (testa grande, corpo piccolo, volumi morbidi), non il disegno piatto
  del quarto giro di T-035; l'animazione si fa con **Rive**; il nome «Lemme» è provvisorio, se ne cerca uno che
  funzioni nelle dieci lingue. **Nota del Director:** Rive anima disegni e immagini in due dimensioni, non modelli
  3D veri (anche Duolingo è 2D): l'aspetto 3D si ottiene con immagini dall'aspetto tridimensionale tagliate in pezzi
  e mosse con ossa e deformazioni; un 3D vero che ruota chiederebbe un'altra tecnologia. **Aperto:** account Rive
  (lo crea William; piano gratuito per la prova, il piano a pagamento solo con il suo sì alla cifra, D-035) e nome.
- **D-050 La mascotte è la lumaca (11/12/2026, William).** «Facciamo la lumaca dai. Però non la farei come immagine
  ma proprio come animazione. Stessa tecnologia che usa Duolingo.» La mascotte della 2.0 è **Lemme**, la lumaca del
  secondo giro di T-035; il terzo giro (altre specie) si ferma. Restano i desideri detti poco prima: da cucciolo ad
  adulto con una trasformazione del corpo, e un legame con il camminare. Non è un'immagine ferma: è un personaggio
  **animato e reattivo**. La tecnologia di Duolingo è **Rive** (verificato l'11/12 sul blog di Duolingo e sul sito di
  Rive): motore per iOS libero e gratuito (licenza MIT), ma i file esportati con il piano gratuito mostrano il
  marchio Rive all'avvio; toglierlo richiede un piano a pagamento (circa 9–17 dollari al mese). **Aperto:** la
  spesa e l'account Rive vogliono il sì di William (D-035); va provato se il team riesce a produrre un file Rive, e
  l'alternativa senza spesa è la stessa animazione scritta nell'app (SwiftUI). Lo stile (manga o pastello) è ancora
  da scegliere.
- **D-049 NEAT 2.0 (11/12/2026, William).** La 1.3 con la voce cattiva **non esce**: «1.3 non esce. Uscirà la 2 con
  questa evoluzione.» La 2.0 è un'app che spinge a controllare i passi più volte al giorno (gamification, idea
  centrale: il ritmo della giornata), con una **mascotte nuova** al posto del cuore: «grande empatia e deve crescere o
  decrescere in base a quello che succede. Così l'utente entra e cammina per far crescere la mascotte.» **Tono
  morbido**: niente insulti né parolacce (D-044, D-045, D-047 superate; il catalogo delle battute resta in archivio in
  `docs/design/T-021-nasty/`, non si cancella). **Stile:** William non è convinto («di solito i toni del pastello
  funzionano meglio»), ma sarebbe più contento di tenere il manga rosso e nero con le prospettive iperboliche: si
  decide vedendo le due versioni. **Privacy** confermata: niente account, classifiche, sfide tra amici. Sullo store
  resta la 1.2.1. La PR #57 (privacy 1.3) non si unisce. → T-035
- **D-048 Correzione urgente 1.2.1 (05/12/2026, William).** «Se l'app nello store ha lo stesso difetto bisogna
  correggerla subito.» Il difetto è T-033 (promemoria serale «mancano 10.000» a obiettivo raggiunto), presente nella
  1.2 pubblicata. Eccezione a `RILASCIO.md` §6 («una sola versione aperta alla volta»): la 1.3 resta aperta su `main`
  (uscita dopo Natale, tema Befana) e la **1.2.1** esce da un ramo di uscita `uscita/1.2.1`, tagliato dal codice della
  build 1.162.1 (`448ea50`), con la sola correzione T-033. Novità: testo fisso `novita.correzioni`, già in 10 lingue.
  Età e scheda dello store: quelle della 1.2 (13+ e testi della voce restano della 1.3). Invio ad Apple solo con il sì
  di William per quell'invio. → T-034
- **D-047 Nome e livello di serie (19/11/2026, William).** «NASTY non lo userei in italiano, troviamo un'altra parola»:
  in italiano il terzo livello si chiama **«Senza pietà»** (scelta sua tra quattro proposte); i livelli sono Normale ·
  Piccante · Senza pietà. «NASTY» resta il nome interno del progetto e dei file; nelle altre lingue il nome lo
  propone il Traduttore. «Ho cambiato idea: l'impostazione di default deve essere la più volgare, non lo standard»:
  **di serie l'app parte su Senza pietà**, anche per chi aggiorna dalla 1.2, senza domande (scelta sua: «Tutti al
  livello massimo»; il Director ha segnalato il rischio di recensioni negative e notifiche spente). Corregge D-044 e
  D-045 su questo punto. Ne segue: niente avviso prima del livello massimo; nell'introduzione la scelta resta, già
  puntata su Senza pietà; la prima battuta dopo l'aggiornamento dice dove si cambia livello (Impostazioni › Voce);
  screenshot e testi dello store da rifare, perché il cuore e le battute si vedono di serie.
- **D-046 NASTY in tutte le lingue, dopo la 1.2 (19/11/2026, William).** «Prima di pubblicare due cose: 1. aspettiamo
  che la 1.2 sia pubblicata. E poi facciamo le traduzioni anche nelle altre lingue (usiamo ChatGPT).» Corregge D-045:
  la 1.3 non esce solo in italiano ma nelle 10 lingue, e non si invia ad Apple finché la 1.2 non è pubblicata. Le
  battute si riscrivono lingua per lingua con ChatGPT (GPT-6.2 Astra, dal browser di Claude con l'accesso di
  William); il Traduttore le controlla contro regole e glossario. Il nucleo tiene un catalogo per lingua.
- **D-045 NASTY è la 1.3, solo in italiano (19/11/2026, William: «Sì, parti»).** Progetto in
  `docs/design/T-022-nasty-progetto.md`, approvato. Piccante e NASTY escono solo in italiano (nelle altre lingue la
  sezione Voce non compare); inglese subito dopo, poi le altre, riscritte e non tradotte. L'Apple Watch (PR #28)
  passa alla 1.4. Catalogo approvato: 196 battute (`docs/design/T-021-nasty/catalogo/catalogo-approvato.md`); regole
  delle battute: solo dati che l'app ha, massimo 12 parole, mai «zero passi», niente sesso, corpo, salute, età,
  famiglia, nessun genere di chi legge; parolacce e insulti solo al livello NASTY. Età 13+. Hargreaves (T-008)
  archiviato.
- **D-044 NASTY, impostazione alla Carrot (19/11/2026, William).** NEAT stesso è il personaggio e parla in prima
  persona: ha una forma ma non un volto. Tre livelli (Normale, intermedio, NASTY), gratuiti; di serie Normale, e
  l'introduzione chiede se si vuole «un'esperienza più piccante». Tono da roast («Roast in Peace»), non da battuta
  bonaria: i testi di T-008 (Hargreaves) sono troppo blandi e vanno riscritti; Hargreaves come personaggio terzo
  decade. Linguaggio (William, 19/11): parolacce al livello 3 e insulti diretti sul comportamento («pigro
  bastardo»), che superano D-039 su questi due punti; restano fuori corpo, peso, aspetto,
  salute, età, genere e altre caratteristiche personali (linee guida di Apple). Prima del codice: ricerca su Carrot
  (`docs/design/T-008-nasty/carrot-ricerca.md`), carattere e campione di battute approvati da William.
- **D-039 NASTY (17/11/2026, William).** «Cattiva ma senza parolacce, lo scopo è umiliare con humor inglese, non
  offendere in modo facile con insulti. L'utente deve ridere ma anche sentirsi incentivato a fare i passi. Questo deve
  essere vero in ogni aspetto, anche quando imposta il target dei passi.» Regole del Director che ne seguono: niente
  parolacce, niente insulti facili; mai corpo, peso, aspetto, salute, età, genere o altre caratteristiche personali
  (anche per le linee guida di Apple): si prende in giro solo il comportamento (pigrizia, divano, scuse, obiettivi
  bassi). Ogni battuta chiude con una spinta a muoversi. È una voce che si sceglie, non quella di serie. Esce dopo la
  1.2 «Natale».

- **D-040 Natale rifatto (18/11/2026, William).** Il primo tema di Natale (cappellini su ogni elemento) è bocciato:
  «non mi piace come ha lavorato design». Nuova direzione, che sostituisce le decorazioni di D-037 (restano il
  meccanismo unico, le date 1/12–6/1, l'interruttore e l'icona alternativa):
  - stessa struttura della Home: gamba in primo piano con parallasse, ma **lo stivale di Babbo Natale** al posto
    della scarpa da corsa; dietro un **paesaggio innevato**;
  - il pomello della velocità prova a diventare **la slitta trainata dalle renne**; se non funziona, resta il pomello;
  - **Jolly regalo**: +1 Jolly alla prima apertura dalla mezzanotte della vigilia (25/12 00:00 ora locale) in poi, così
    non lo perde chi non apre l'app a Natale; con una scritta speciale. Il Director aggiunge: vale fino al 6/1, ogni
    anno, una volta per stagione (segnato anche in iCloud e nel Backup, così una reinstallazione non lo ripete);
  - **nessun riferimento religioso**: solo Natale e regalo;
  - **icona ridisegnata con lo stivale**;
  - illustrazioni vere con **Higgsfield** (sì di William alla spesa, entro i crediti già presenti: 39 al 18/11, nessuna
    ricarica senza un nuovo sì);
  - **tutto insieme nella 1.2**: niente Natale in un aggiornamento separato, anche a costo di slittare sul 1° dicembre.
- **D-042 Slitta e velocità massima (18/11/2026, William).** Vista la slitta a grandezza vera nel Simulatore (troppo
  piccola, a 15 km/h copre i testi): «farei una slitta un filo più grande. Poi cambiamo il passo dei km/h: arriviamo a
  10, non oltre». Il cursore della velocità arriva a **10 km/h** (in miglia l'equivalente, 6 mph), in tutta l'app e non
  solo a Natale; le velocità salvate più alte (telefono, iCloud, Backup) scendono a 10.
- **D-043 Disco (18/11/2026, William).** «Da ora in poi non devi usare e far usare il disco interno ma solo quello
  esterno. Creati delle cartelle ordinate con regole semplici.» Mappa in `/Volumes/SSD/LEGGIMI.md`, regole in
  `ios/CLAUDE.md` (sezione Disco). Spostati: build Xcode, cache SwiftPM (simulatori e progetti già dal 15/11); le
  conversazioni e i temporanei di Claude si spostano con l'app chiusa. Motivo: una registrazione del Simulatore
  dimenticata da una sessione di briciola aveva riempito il disco interno (63 GB).
- **D-041 Traduttore (18/11/2026, William).** Quinto membro del team, «NEAT: Traduttore» (worktree
  `~/Developer/neat-lang`, rami `lang/…`): traduce nelle 10 lingue i testi italiani approvati da William (D-005) e
  tiene `localizzazione/GLOSSARIO.md`. Sostituisce il giro dei prompt in ChatGPT. Parla solo con il Director.

## Team (17/11/2026, William: «stessa struttura di Briciola»)
- **D-030 Organizzazione.** Quattro ruoli: **Director** (unico che parla con William, scrive i compiti, decide le
  questioni tecniche, unisce in `main`, chiede le build), **Designer** (specifiche numeriche in `ios/docs/design/`,
  anteprime ferme come Artifact, non tocca il codice), **Developer** (costruisce su rami, revisione indipendente del
  proprio diff, non unisce), **QA** (un collaudo per build sul Simulatore, rapporto in `ios/comms/qa/T-xxx.md`).
  Le «chat dedicate» e la «chat di coordinamento» di `STORE_CHECKLIST.md`/`RILASCIO.md` diventano: Director = chat
  di coordinamento; gli altri ruoli = chat dedicate. William.
- **D-031 Rami.** Un ramo per compito da `main` aggiornato: `task/T-xxx-nome` (Developer), `design/T-xxx-nome`
  (Designer), `qa/T-xxx` (QA). Ognuno lavora nel suo worktree. PR verso `main`; nessuno unisce tranne il Director.
- **D-032 Build.** Solo il Director: unione in `main` (che pubblica anche Pages) e build TestFlight dalla CI.
  Nessun agente cerca o legge chiavi, certificati o credenziali; i segreti stanno solo in GitHub Actions.
- **D-033 Provata.** Una build si segna *provata da William* solo quando William lo dice per quella build. I giudizi
  senza build esplicita vanno in `ios/comms/feedback.md` con la build presunta.
- **D-034 Rilascio.** Il flusso di `RILASCIO.md` (versione, CHANGELOG, Novità, invio) passa al Director. Ogni PR di
  codice aggiunge comunque la sua riga al CHANGELOG (lo vuole la CI); l'intestazione e lo stato li cambia solo il Director.
- **D-035 Spese.** Nessuna spesa (servizi, crediti, minuti macOS oltre il normale) senza il sì di William in chat.
