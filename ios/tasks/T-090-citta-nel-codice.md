# T-090 · Icona nuova e tre città dentro l'app (2.3)

Director, 30/12/2026. **Developer.** Si continua su `task/T-085-guscio` (3226eb1, PR 108): è il ramo della 2.3. Decisioni D-100 e D-101. File pesanti in `/Volumes/SSD/Temp/NEAT/t090/`.

**Da portare dentro:** `design/T-089-icona-e-sfondi` (cb7597d). La nota è `docs/design/T-089-icona-e-sfondi.md`: si parte da «Per il Developer».
**William, 30/12:** icona e Parigi approvate («Parigi va bene. Icona anche. Per San Valentino mettiamo qualche cuore?»). Lo stesso giorno, viste Parigi coi cuori, Venezia, Grande Muraglia e le icone delle feste: «Sì, tutto bene».

## Da fare
1. **Icona con la sciarpa:** `App/AppIcon.icon` e `Shared/Mondo/icona.webp`. Togliere `slo.svg`, che non serve più. Nessun'altra icona nel pacchetto: quelle di Carnevale e San Valentino restano nelle sorgenti, usciranno con un aggiornamento ciascuna.
2. **Le tre città e i cuori grandi** in `App/Strada/`, al posto dei file con lo stesso nome; via i pezzi vecchi che nessuno usa più.
3. **`strada.patch` è una prova, non codice finito.** Va riletta e sistemata:
   - il monumento si legge fuori dal filo principale, e quando cambia la luce passa alla nuova **insieme** agli altri piani; lo stesso all'accensione e allo spegnimento di una festa con l'app aperta;
   - se manca o non si legge anche un solo pezzo (case, monumento, luce), resta tutta la strada di sempre, mai mezza città;
   - il cuore grande si legge una volta per luce, non a ogni disposizione;
   - la memoria: fuori dallo schermo si lascia andare, monumento compreso.
4. **Treno, ruscello e lanterna:** treno e ruscello spenti nelle tre città, tornano a festa finita. La lanterna che brilla deve cadere sul lume dipinto in tutte e tre.
5. **Un cerchietto grigio** si vede sull'argine di là dal fiume a Parigi, al 40 e al 95% di giorno (`t089/scatti/cuori-giorno-95.png`, a destra sotto l'argine). Capire se è un fiocco, un pezzo della strada di sempre o un difetto del disegno; se è del disegno lo dici al Designer.
6. **«Anteprima»** (solo TestFlight): William deve poter vedere **tutte e tre** le città da lì, a qualunque data, Grande Muraglia compresa, anche col telefono in italiano. Se oggi in italiano la Capra non mostra la Muraglia, si aggiunge. Nell'app dello store niente di tutto questo.
7. **CHANGELOG** 2.3 di nuovo «in lavorazione», con le righe di questo compito.

## Prove
- Test del nucleo e dell'app, `testThePicturesAreThere` aggiornata alla forma nuova di `piani.json`, la forma vecchia che continua a valere, il ritorno alla strada di sempre con un pezzo mancante.
- **La strada in movimento**, che il Designer non ha provato: camminata dal 5 al 95% nelle tre città, il monumento lento e fermo sulla sua linea, nessun salto fra i pezzi, 60 fps, memoria a confronto con oggi.
- Passaggio giorno → sera → notte con l'app aperta; «Riduci movimento»; testo molto grande; SE e Pro Max.
- Slo che si addormenta e i fuochi di Capodanno devono restare com'erano.
- Un video breve per ogni città (camminata dal 25 al 60%), per William, in `t090/`.

Simulatori: solo quelli già approvati nella tua chat (D-092). Se il Mac segnala PosterBoard, il rimedio è in `ios/CLAUDE.md`. Niente build TestFlight e niente unioni: le chiede il Director dopo il collaudo del QA. Se il Designer deve rifare un pezzo glielo scrivi tu. A lavoro finito: commit inviato, verifica GitHub verde, Esito in fondo a questo file.

## Esito

**30/12/2026, ore 17:48, Developer, 9257a22:** icona, tre città e cuori grandi dentro l'app. Monumento letto fuori dal filo principale; festa e luce cambiano tutte insieme; con un pezzo mancante resta la strada di sempre. Almeno 59 fotogrammi al secondo sul simulatore, memoria 82-90 MB contro 100-109. 297 test. Difetto trovato e corretto dalla revisione: il monumento scivolava da sinistra quando la festa si accendeva.
**Director:** accettato, codice riletto e tre video guardati (`t090/`), mandati a William. Il cerchietto grigio di Parigi è un anello d'ormeggio disegnato, uno ogni 58 punti lungo il muro: resta. Accettati anche: feste sempre in elenco in «Anteprima», cuori e mascherina un attimo prima della città se la festa si accende con l'app aperta. Le misure di fluidità sono di prima delle ultime correzioni: le rifà il QA (T-092). Non provato: iPhone vero.
