# T-092 · Collaudo della 2.3: icona nuova e tre città

Director, 30/12/2026. **QA.** Ramo `qa/T-092`, da `origin/task/T-085-guscio` (9257a22, PR 108). Compiti di partenza: `tasks/T-089-icona-e-sfondi.md`, `tasks/T-090-citta-nel-codice.md`, nota `docs/design/T-089-icona-e-sfondi.md`; decisione D-101. Il termine di paragone è la build 1.279.1 su TestFlight (c298b9a), già collaudata in T-087.
Sullo stesso ramo entreranno i testi di T-091 (foglio, `metadata.json`, note): non toccano l'app, il collaudo resta su 9257a22.
**Questo file lo modifica solo il Director.** Rapporto in `comms/qa/T-092.md` sul tuo ramo.

**Simulatori: solo `QA80-ProMax` e `QA80-SE`** (D-092), mai cancellati né ricreati; per ripartire da zero si disinstalla l'app. Il foglio di Salute dentro il simulatore si può accettare, con dati finti. Quello che farebbe comparire una richiesta a William non si fa: «non provato», e avanti.

## Primo giro: quello che decide la build
1. **Icona** con la sciarpa sulla Home del simulatore: chiara, scura, colorata, trasparente; nelle notifiche, in Impostazioni e dentro l'app. Anche **aggiornando dalla 1.279.1**: quella vecchia non deve restare in nessun posto. `slo.svg` non serve più a nessuno.
2. **Le tre città a date simulate vere**, non da «Anteprima», nelle tre luci, su Pro Max e SE: Venezia, Parigi, e Muraglia in cinese semplificato. Strada da 0 a 100%, obiettivo raggiunto compreso: nessuna giunta, nessun buco, numeri, fumetto e pulsanti sempre leggibili.
3. **I giorni di confine:** 22→23 gennaio, 9→10, 24→25 febbraio; in cinese 4→5 e 20→21 febbraio. Con l'app aperta a mezzanotte e riaperta il giorno dopo. In coreano e cinese tradizionale: cappuccio sì, Muraglia no.
4. **Cambio di luce e rientri** dentro una città: giorno, sera, notte con l'app aperta; app in secondo piano a metà del cambio; ritorno dopo ore; avviso di memoria scarsa. Mai mezza città, mai il monumento che scivola o cambia luce da solo.
5. **Fluidità e memoria rifatte su 9257a22**, camminata e trascinamento veloce della strada, a confronto con la 1.279.1 sullo stesso telefono. Le misure del Developer sono di prima delle ultime correzioni. Il Mac deve essere scarico: se non lo è, scriverlo.
6. **La strada di sempre non si è mossa:** un giorno normale identico alla 1.279.1, treno, ruscello, lampioni e lucciole compresi, mattina, sera e notte. `PaintedRoad.swift` è cambiato molto: è il punto dove può nascondersi un danno.
7. **Sonno dentro e fuori dalle città:** discesa, notte, risveglio e la mattina del difetto 1 di T-087, che era legata al paesaggio.
8. **Fuochi del 31 dicembre** e «Il tuo 2026» come nella 1.279.1.

## Secondo giro: intorno
9. **«Anteprima»:** le tre città a qualunque data e col telefono in italiano; la scelta lasciata accesa finisce con la festa; niente nella Release e nell'app come dallo store.
10. **Introduzione:** `IntroView` ora dà alla strada il posto dei segni in alto. Pagine identiche a prima, in un giorno normale e in uno di festa.
11. **«Riduci movimento»**, testo di Accessibilità, SE; fumetto sopra il monumento nelle dieci lingue, almeno quelle col testo più lungo.
12. **Un pezzo mancante**, una volta sola e su una copia: resta la strada di sempre.
13. **Widget** identici alla 1.279.1. I 297 test. Peso dell'app contro la 1.279.1.

## Già deciso, non è un difetto
- Cerchietto grigio sul muro a Parigi: è un anello d'ormeggio disegnato.
- Quando una festa si accende con l'app aperta, cuori e mascherina arrivano un attimo prima della città.
- Sul SE del monte della Muraglia si vede solo la cima con la torre; capra e capretto si vedono solo al 10-20% della strada.
- In «Anteprima» le feste restano in elenco anche dopo la fine.
- Le tre inezie di T-087.

## Consegna
Un messaggio al Director dopo il primo giro, col verdetto in testa: «si può mandare su TestFlight» oppure che cosa correggere, distinguendo bloccante e minore. Se è un sì la build parte subito e il secondo giro continua. Un altro messaggio alla fine. Rapporto, PR in bozza, scatti in `/Volumes/SSD/Temp/NEAT/t092/`. Simulatori e registrazioni spenti alla fine. Nessuna domanda a William.

## Esito
**Primo giro (30/12/2026, su 9257a22): «si può mandare su TestFlight».** Nessun difetto, né bloccante né minore. Tutto su simulatore.
- Strada di sempre: 100 immagini ferme su 100 uguali alla 1.279.1. Lucciole non provate: con la neve non escono in nessuna delle due versioni.
- Fluidità: 60 fotogrammi al secondo, al massimo 1 perso in 66 s di corsa. Memoria in corsa nelle città 85-93 MB contro 103-109 (Pro Max), 86-87 contro 101-105 (SE); strada normale pari sul Pro Max, circa 5 MB in più sul SE.
- Icona, tre città in tre luci, giorni di confine, cambi di luce e rientri, sonno (solo Pro Max), fuochi e «Il tuo 2026»: giusti. 297 test. App 46,9 MB contro 41,0.
- Build 1.280.1 su TestFlight il 30/12 alle 20:37, da b421db9 (verifica GitHub verde).

**Secondo giro (30/12/2026): superato, nessun difetto. Accettato dal Director, T-092 chiuso.** Rapporto in PR 110 (bozza), `ios/comms/qa/T-092.md` su `qa/T-092`.
- «Anteprima», introduzione, «Riduci movimento», testi grandi, dieci lingue, pezzo mancante e widget: a posto. Nella Release la sezione «Anteprima» non c'è. Sonno provato anche sul SE.
- **Inezia, resta così nella 2.3:** nell'introduzione dei giorni di festa, sul telefono grande, la punta del campanile e della Torre Eiffel finisce sotto l'orologio. Non copre testi né pulsanti e la vede solo chi installa l'app durante la festa.
- **Voluto:** «Anteprima» lasciata accesa, finita la festa, passa a «Slo si addormenta» (solo TestFlight).
- **Non provato:** iPhone e orologio veri, la build TestFlight, lucciole, widget messi sulla Home, notifica della sera all'ora vera.
