# T-085 · Slo si addormenta nel guscio

Director, 29/12/2026 · decisione D-094. **Parte A: Designer, solo il video.** La parte B (l'app) si apre dopo il sì di William al video.

## Perché
William, 28/12: «Visto che stiamo dicendo che Slow si addormenta, a questo punto lo farei addormentare bene, con lei che si accovaccia, rientra nel guscio e dorme.» Il 29/12, fra muso fuori e tutta dentro: «Sì, col muso fuori».
Oggi dorme in piedi, con gli occhi chiusi e due «z»: sembra ferma, non addormentata.

## Le quattro scene (già raccontate a William, che ha detto sì)
1. **Si addormenta:** sbadiglia, si accovaccia, tira dentro zampe e testa, il guscio si posa a terra con un piccolo dondolio. Alla fine restano fuori solo muso e occhi chiusi, appoggiati. Al massimo 3,5 secondi.
2. **Dorme:** il guscio si alza e si abbassa piano col respiro, le «z» salgono dal muso. Ciclo senza stacco.
3. **La tocchi:** apre un occhio solo, borbotta la sua frase, lo richiude. Non esce.
4. **La mattina:** esce dal guscio, si tira su, si stiracchia e finisce nella posa di sempre. Al massimo 3 secondi.

## Come deve essere
- **Le due bocciature di William valgono qui più che altrove:** «si vedono i pezzi ed è veramente orrendo» e, sulla gomma che si deforma, «farà altamente schifo». Niente zampe o testa che si rimpiccioliscono, si schiacciano o spariscono di colpo.
- Consiglio, non obbligo: poche **pose disegnate intere** (sbadiglio, accovacciata, mezza dentro, guscio posato) e passaggi brevi in cui è il guscio, o il bordo della sciarpa, a coprire il cambio. Il metodo lo scegli tu.
- È la stessa Slo: stesso contorno, stesso rosso, stesse ciglia e guance, stessa grandezza della testa. Il guscio posato deve sembrare quello che porta sulla schiena.
- Il muso è vivo: ciglia ben leggibili a grandezza di Home e un'aria contenta. Non deve sembrare triste, malata o morta.
- La sciarpa resta fino al 19 marzo: va deciso dove finisce quando la testa rientra.
- 60 fps, come sempre.

## Che cosa consegnare, in quest'ordine
1. **Verifica prima di disegnare**, due righe: `slo.riv` può avere questi stati senza cambiare i nomi e gli ingressi di oggi (`luce`, `dorme`, `accessorio`, …)? Mascherina e cappuccio, attaccati all'osso della testa, reggono con la testa mezza dentro? Se no, che cosa proponi.
2. **Foglio delle pose ferme**, di notte, a grandezza di Home e ingrandite: sbadiglio, accovacciata, mezza dentro, addormentata, un occhio aperto, stiracchiata. Più l'addormentata con la mascherina e col cappuccio. **Mandamelo prima di animare:** rispondo nello stesso giro.
3. **Il video**, quello che vedrà William: Home vera di notte, 1179 × 2556, 60 fps, sotto i 25 MB, le quattro scene di fila; tra la 3 e la 4 la luce passa da notte a giorno. Fumetto vicino al muso con frasi che ci sono già («Buonanotte»), nessun testo nuovo. Intorno ai 20 secondi, con almeno due respiri interi.
4. Un ingrandimento rallentato delle scene 1 e 4, per me: ci cerco i pezzi e la gomma.

Consegne in `/Volumes/SSD/Temp/NEAT/t085/`. Note e script in `docs/design/T-085-guscio*`.

## Regole
- Ramo `design/T-085-guscio`, **da `task/T-082-anteprima` (027bc5b)**: lì c'è `slo.riv` coi due accessori, su `main` c'è quello vecchio. Commit `[skip ci]`.
- **Spesa zero.** Si parte dai disegni che abbiamo. Niente crediti, prove gratuite o Canva oltre la quota. Rive solo in locale: niente login, `push`, `--publish`, `--rev`, `rive update`.
- Se una posa disegnata a mano non arriva alla qualità di Slo, non consegnare un ripiego: scrivimi quale manca e il testo preciso con cui farla generare.
- Il video si gira fuori dall'app. Se ti serve il simulatore, solo un dispositivo già approvato nella tua chat; se comparirebbe una richiesta di permesso, non si fa e me lo scrivi (D-092).
- **Il widget non cambia (D-091):** `Shared/Mondo/slo/dorme_*` lo usano anche i widget e non si tocca. Le pose nuove avranno un altro nome.
- Nessuna domanda a William: le domande vengono a me. A fine turno niente resta acceso.

## Tempi
Va nella 2.2 solo se è perfetta: app costruita e collaudata **entro lunedì 11 gennaio**, insieme a T-084. Altrimenti passa alla 2.3 (20 marzo). Il Carnevale non aspetta.

## Parte B, da scrivere dopo il sì al video
Appunti del Director, da non costruire adesso:
- La scena 1 si vede alla **prima apertura della sera** in cui lei dorme (dalle 22, o dalle 20:30 a obiettivo raggiunto), oppure dal vivo se l'app è aperta in quel momento. Alle aperture dopo, dorme già.
- La scena 4 si vede una volta, alla prima apertura del giorno dopo. Oggi dopo mezzanotte Slo è già sveglia (T-040): col guscio, uscire a mezzanotte e un minuto sarebbe strano. Da decidere se dorme fino alle 6:30.
- Il fumetto segue la testa, che da addormentata sta molto più in basso. «Riduci movimento»: posa ferma nel guscio, senza scene.
- «Anteprima» deve poterla mostrare a qualunque ora, altrimenti William la vede solo di sera (D-093).

## Esito

**29/12/2026, Designer, primo giro** (`design/T-085-guscio`, 825c749): verifica tecnica e foglio delle pose; nota in `docs/design/T-085-guscio.md` sul ramo. `slo.riv` può avere gli stati nuovi con un ingresso in più, `guscio`; con 0 è identico a oggi.
Mascherina e cappuccio sulla testa non reggono: quando dorme stanno sul guscio.

**29/12/2026, Director: pose accettate, si passa al video.** Confermati guscio rigido, sciarpa come cuscino, ciglia rinforzate solo in queste scene, accessori sul guscio. Da correggere: spigolo del viso a destra (4 e 5), vuoto sotto il guscio sollevato (5), stiracchiata
da provare a terra (6). Il punto difficile è il passaggio dallo sbadiglio all'accovacciata, dove il guscio passa da piccolo a grande: si comincia da lì.

**29/12/2026, Designer, secondo giro** (`design/T-085-guscio`, a8efa06): video della Home, rallentato delle scene 1 e 4, striscia del passaggio 1 → 2, tutto in `/Volumes/SSD/Temp/NEAT/t085/`. Tempi e metodo in `docs/design/T-085-guscio.md` sul ramo.
Non provati: le scene dentro Rive e nell'app, accessori in movimento, luce della sera, polvere al posto della neve da marzo.

**29/12/2026, Director: video accettato e mostrato a William in chat; si aspetta il suo giudizio.** Riguardato a fotogrammi, non in riproduzione: nel passaggio 1 → 2 il guscio non si vede crescere, la testa non cambia misura, le tre correzioni ci sono.
