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

## Terzo giro: rifare (29/12, dopo il giudizio di William)
William sul video: «non è bellissima come animazione sai? e il guscio diventa immenso.» Ha ragione su entrambe, e l'errore è anche del Director, che aveva accettato il guscio grande nelle pose e guardato il video solo a fotogrammi. **Dove questa sezione contrasta con le
quattro scene e con le pose accettate, vale questa.**

**Che cosa non andava**
1. **Il guscio raddoppia.** In piedi è alto circa 590 px di Slo; a terra è lungo 1146, 1,65 volte la testa. Nascondere il cambio non serve: si confronta il prima col dopo.
2. **Non si vede mai sdraiarsi.** Cade in 8 fotogrammi, per un attimo resta una testa sola nella neve, poi un altro guscio le spunta da dietro. È un trucco, non un movimento: mancano il peso e il sonno che arriva.

**Come deve essere**
- **Il guscio ha una misura sola, quella che porta sulla schiena.** Riferimento: `docs/design/riferimenti/slo-tartaruga-william.jpg`, il disegno di William a quattro zampe: guscio dietro la testa, **più basso della testa**, in vista solo a sinistra. È quella proporzione, sdraiata.
- **La testa resta fuori tutta.** È più grande del guscio, non ci può entrare. Sta appoggiata sulla sciarpa, davanti, con la nuca contro il bordo; dentro il guscio vanno corpo e zampe. Prova due versioni: **A** bordo dietro la testa; **B** bordo appena sopra la nuca, come un
  berretto tirato indietro, mai fin sulla fronte.
- **Si sdraia in vista, un movimento solo:** sbadiglia, la testa ciondola una volta, piega le gambe, il corpo si inclina in avanti, il mento arriva sulla sciarpa, le zampe rientrano sotto il guscio, un sospiro. Con calma: anche 4,5 secondi. Prima di scendere si carica, quando
  arriva la testa rimbalza appena e il guscio la segue in ritardo di qualche fotogramma.
- **Niente sbuffo di neve per coprire.** Se serve un secondo disegno del guscio (di schiena → di lato), il cambio avviene dietro la testa, nella stessa posizione e alla stessa misura.
- **Il respiro è di tutta Slo**, non solo del guscio: guscio che si alza poco, testa che lo segue di 2 o 3 px in ritardo.
- La mattina fa la strada opposta: si stiracchia con le zampe davanti e si rialza in vista, senza sbuffo.
- Restano valide: niente pezzi in vista, niente gomma, testa sempre della stessa grandezza, ciglia leggibili, spesa zero, widget intatto. Mascherina e cappuccio: con la testa tutta fuori forse tornano sulla testa, controllalo.

**Consegne, in quest'ordine**
1. **La posa addormentata ferma, A e B**, di notte nella Home vera, a grandezza di Home e ingrandita, accanto a Slo in piedi alla stessa scala con segnata la misura del guscio in tutte e due. Più tre pose del passaggio: gambe piegate, corpo inclinato, mento a terra. **Mandamela
   prima di animare:** la scelta fra A e B la fa il Director e la vede anche William.
2. **Il video**, come prima (Home vera, 60 fps, intorno ai 20 secondi), e un foglio a 10 fotogrammi al secondo delle scene 1 e 4.
3. **Se il passaggio in piedi → sdraiata non viene bello coi pezzi che abbiamo, dillo subito** e non consegnare un ripiego: allora lei si vede già addormentata quando si apre l'app, senza la scena 1. Meglio una cosa sola fatta bene. Se invece manca un disegno, scrivi quale e il testo
   per farlo generare.

## Parte B: nell'app (sì di William il 29/12: «SI mettila»)
**Esce con la 2.3 (D-096).** Completata dal Director il 29/12 alle 18:45, con la 2.2 già inviata ad Apple. Prima il Designer (B1), poi il Developer (B2), poi il QA. **La 2.2 è pubblicata dal 29/12 alle 22:14: il Developer comincia (30/12).**

### Quando succede (è quello che William ha letto prima del suo sì)
| Momento | Che cosa si vede |
|---|---|
| Dorme | dalle 22:00, o dalle 20:30 a obiettivo raggiunto, **fino alle 6:30**. Dopo mezzanotte oggi è sveglia (T-040): nell'app non più. I widget restano come sono (D-091) |
| Scena 1, si sdraia | una volta per sera: alla prima apertura in cui dorme, oppure dal vivo se l'app è aperta in quel momento. Dopo una festa, il faccione o una camminata, mai insieme. Alle aperture dopo dorme già |
| Scena 2, respira | finché dorme |
| Scena 3, il tocco | apre un occhio, ripete la sua frase, lo richiude. Un tocco durante la scena non la fa ripartire |
| Scena 4, si alza | una volta, alla prima apertura fra le 6:30 e le 12:00, prima di camminare. Più tardi è già in piedi |
| Notte di Capodanno | resta sveglia come nella 2.2 (`NewYear.staysUp`) |
| Senza dati di Salute | sveglia a qualunque ora, come oggi |

- **Frasi:** solo quelle che ci sono già. Dopo mezzanotte il giorno è nuovo e i passi ripartono: vanno bene solo le frasi della notte che non parlano di obiettivo o di passi. Se non ce n'è nessuna, scriverlo al Director: un testo nuovo passa da William.
- **Fumetto:** segue la testa, che da addormentata sta molto più in basso; le «z» restano sotto il fumetto. Anche su SE e col testo grande.
- **«Riduci movimento»:** posa ferma nel guscio, nessuna scena, dissolvenza breve.
- **«Anteprima»** (D-093): una voce che la mostra a qualunque ora, tutte e quattro le scene; solo in TestFlight.

### B1 · Designer, adesso
Ramo `design/T-085-guscio`, com'è. `slo.riv` è identico nella 2.2 inviata, non serve cambiare base.
1. **`slo.riv` definitivo** con le quattro scene del video accettato (3b40825). Con `guscio` a 0 dev'essere identico a oggi in tutto il resto: nomi, ingressi, pose, accessori. Non deve pesare molto più di 1,57 MB.
2. **Quello che nel video non era provato:** la scena 3 dentro Rive; luce della sera e del giorno; mascherina e cappuccio in movimento in tutte e quattro le scene.
3. **Interruzioni:** dalla scena 1 o dalla 4 si può uscire a metà (app chiusa, festa, tocco) senza salti né pezzi in vista.
4. **Pose ferme** per «Riduci movimento» e per quando Rive non è ancora pronto: giorno, sera, notte, ognuna senza accessori, con mascherina e con cappuccio. Nomi nuovi, per esempio `guscio_notte`: **`Shared/Mondo/slo/dorme_*` non si tocca.**
5. **Misure per il Developer:** punto della testa a cui agganciare il fumetto, durata delle scene, nomi e valori degli ingressi, ordine in cui cambiarli.
6. Note in `docs/design/T-085-guscio.md`; un video di confronto in `/Volumes/SSD/Temp/NEAT/t085/`: quello accettato accanto a quello girato dall'app col file definitivo.

Valgono tutte le regole qui sopra: spesa zero, Rive solo in locale, D-092, niente resta acceso.

### B2 · Developer: via libera dal 30/12/2026
**Base:** ramo `task/T-085-guscio` da `task/T-086-capodanno`. Apre la **2.3** in `CHANGELOG.md` e `project.yml`. Da `origin/design/T-085-guscio` (3053e9d) prende `App/Slo/slo.riv`, le nove `App/Strada/slo/guscio_*.webp` e la nota `docs/design/T-085-guscio.md`:
la sezione «Parte B1» in cima ha valori, ordine degli ingressi, durate e misure del fumetto, e non si ripete qui. `controlli/prova-b1.diff` serve solo a vedere dove si aggancia `guscio`: **non si copia**.

**La regola dell'orario, in `StepTellerCore`, con le prove**
- `SloDay.sleeps`: anche dopo mezzanotte, fino alle 6:30 escluse, con o senza obiettivo. I test di T-040 che dicono il contrario si aggiornano. I widget non la usano: restano identici.
- Che cosa fare lo decide una funzione pura (sveglia, si sdraia, dorme, si alza) da ora, obiettivo, dati, notte di Capodanno e due memorie: l'ultima notte in cui si è sdraiata e l'ultima mattina in cui si è alzata. **La notte porta la data della sera in cui comincia:** l'una di notte
  del 5 è ancora la notte del 4. Le memorie stanno solo su questo telefono, mai in iCloud né nel Backup.
- **Frase dopo mezzanotte:** `slo.night` (col nome, se c'è). Mai `slo.newDay` («Io sono pronta», mentre dorme) né `slo.night.missed` (parla di ieri). Nessun testo nuovo.

**Gli incroci, decisi dal Director**
| Caso | Che cosa succede |
|---|---|
| Avvio da zero, prima volta della sera | faccione come oggi, camminata, poi scena 1 |
| Avvio da zero, **dorme già** | **niente faccione**: l'azzurro si scioglie sulla Home con lei a terra (`guscio` 2 prima che si veda). Sveglia in primo piano e un attimo dopo addormentata non ha senso |
| Avvio da zero, prima apertura del mattino | niente faccione, solo quella volta: dorme, scena 4, poi cammina. Dopo la scena 4 non saluta con la zampa |
| Sotto gli occhi di chi guarda | da sveglia a dormire è **sempre** la scena 1, mai `guscio` 2: anche dopo una festa, o se scoccano le 22 con l'app aperta. «Una volta per sera» vale per le aperture |
| Alle 6:30 con l'app aperta | scena 4 |
| Festa o carta mentre dorme | `guscio` 0, 1,2 secondi, poi la festa; alla fine scena 1 |
| Festa o carta ad aspettarla, al mattino | è già in piedi, la scena 4 per quel giorno è saltata |
| **Passi nuovi mentre dorme** | numero e capsule si aggiornano, lei **non cammina e la strada non scorre**. Il suo posto cambia alla prossima apertura, prima che si veda, oppure con la dissolvenza che c'è già per il giorno nuovo |
| Mezzanotte con l'app aperta | continua a dormire; strada e numeri passano al giorno nuovo con quella dissolvenza |
| App chiusa a metà della scena 1 o 4 | vale come vista: alla riapertura dorme già, o è già in piedi |
| Dito sulla strada, «torna qui» | come oggi: scorre il paesaggio, lei resta al suo posto sulla strada e dorme |
| Tocco durante le scene 1 e 4 | niente, nemmeno la vibrazione |
| Tocco mentre dorme | scena 3; il fumetto, che resta visibile come oggi, fa un piccolo rimbalzo. VoiceOver ripete la frase, come oggi |
| Senza dati di Salute | sveglia, come oggi. Se i dati arrivano mentre guarda e a quell'ora dorme: scena 1 |

**Il resto**
- `dorme` resta falso quando `guscio` non è 0; nell'app `dorme_*` non serve più, ma i file restano dove sono.
- Fumetto assente nelle scene 1 e 4, poi torna. Non deve mai coprire le «z»: Pro Max, SE e SE col testo grande.
- **«Anteprima»:** una voce «Slo si addormenta» («Slo falls asleep»), prima della lista e scelta di partenza. Periodo: «ogni sera dalle 22» («every evening from 10 pm»). A ogni ritorno sulla Home sta in piedi un secondo, si sdraia, dorme 15 secondi e intanto si può
  toccare, poi si alza e resta sveglia fino al ritorno dopo; a qualunque ora, con la luce che c'è, dicendo `slo.night`. Non tocca le due memorie. Si toglierà nella 2.4: scriverlo accanto al codice.
- **I cinque difetti minori di T-086:** fuochi quasi invisibili su SE coi testi di Accessibilità; vignette che non seguono il testo molto grande; punto di troppo per VoiceOver senza la distanza; 月 giapponese un po' chiuso (se serve un disegno, dirlo al Director); cielo vuoto circa 15
  secondi con l'obiettivo già raggiunto e iOS molto lento sulle notifiche.

**Non si tocca:** widget, `Shared/Mondo/slo/dorme_*`, icona, regole di Capodanno (`NewYear.staysUp`: alle 3 del 1° gennaio si sdraia, scena 1).
**Consegna:** PR in bozza verso `task/T-086-capodanno`, prove, compilazione anche con l'Xcode di GitHub, un video a 60 fotogrammi al secondo della sera e uno del mattino **a orari veri simulati**, non da «Anteprima», in `/Volumes/SSD/Temp/NEAT/t085/`. D-092: solo i dispositivi già approvati.
Le Novità della 2.3 le scrive il Director e le approva William. Poi il QA.

## Esito

**29/12/2026, Designer, primo giro** (`design/T-085-guscio`, 825c749): verifica tecnica e foglio delle pose; nota in `docs/design/T-085-guscio.md` sul ramo. `slo.riv` può avere gli stati nuovi con un ingresso in più, `guscio`; con 0 è identico a oggi.
Mascherina e cappuccio sulla testa non reggono: quando dorme stanno sul guscio.

**29/12/2026, Director: pose accettate, si passa al video.** Confermati guscio rigido, sciarpa come cuscino, ciglia rinforzate solo in queste scene, accessori sul guscio. Da correggere: spigolo del viso a destra (4 e 5), vuoto sotto il guscio sollevato (5), stiracchiata
da provare a terra (6). Il punto difficile è il passaggio dallo sbadiglio all'accovacciata, dove il guscio passa da piccolo a grande: si comincia da lì.

**29/12/2026, Designer, secondo giro** (`design/T-085-guscio`, a8efa06): video della Home, rallentato delle scene 1 e 4, striscia del passaggio 1 → 2, tutto in `/Volumes/SSD/Temp/NEAT/t085/`. Tempi e metodo in `docs/design/T-085-guscio.md` sul ramo.
Non provati: le scene dentro Rive e nell'app, accessori in movimento, luce della sera, polvere al posto della neve da marzo.

**29/12/2026, Director: video accettato e mostrato a William in chat; si aspetta il suo giudizio.** Riguardato a fotogrammi, non in riproduzione: nel passaggio 1 → 2 il guscio non si vede crescere, la testa non cambia misura, le tre correzioni ci sono.

**29/12/2026, William: video bocciato.** «non è bellissima come animazione sai? e il guscio diventa immenso.» → «Terzo giro: rifare», qui sopra.

**29/12/2026, Designer, terzo giro, pose ferme** (`design/T-085-guscio`, 03d7203): guscio di 600 in piedi e a terra, rifatto come un solido unico che si può solo inclinare; il passaggio da in piedi a sdraiata si può animare.

**29/12/2026, Director: scelta la A, si passa al video.** La B taglia la testa e aggiunge un bordo che non c'è. Da sistemare animando:
1. Il primo fotogramma è identico alla Slo di oggi: nel passaggio 1 → 2 il bordo crema si allarga, non deve.
2. Sciarpa: niente cambio secco fra 8 e 9. La fascia sparisce sotto il mento che scende, il cuscino esce da sotto quando il mento tocca.
3. Zampa destra (9 e 10): spunta dalla guancia come staccata. Più bassa e a terra, oppure già nascosta quando arriva il mento. Zampa sinistra (11): resta un moncone fra testa e guscio, deve rientrare senza fermarsi lì.
4. Ombra a terra anche sotto guscio e coda, che adesso sembrano appena sollevati.
5. **Il video si fa con lo stesso numero di disegni del guscio che andrebbe nell'app:** prima una prova veloce in Rive di quanti ne servono e quanto pesano, poi le scene. Quello che William vede deve essere quello che avrà.
6. Un occhio aperto: la testa si alza appena, il guscio non si muove da solo.

**29/12/2026, William, vista la posa A:** «ok, forse nell'animazione farei un piccolo trick: il guscio si incrementa di volume del 15% e la testa si riduce del 15%, così dicenta tutto piu proporzionato». **Provato dal Director da fermo: è meglio, si fa.** Supera «una misura sola» e
«testa sempre della stessa grandezza», solo in queste scene.
- In piedi guscio 600 e testa 1,00; addormentata guscio 690 e testa 0,85, in larghezza e altezza insieme (niente schiacciamenti). Mento e terra restano dov'erano, nuca contro il guscio.
- Cambio spalmato su tutta la discesa, con la stessa curva del movimento; la mattina al contrario. Mai a figura ferma, mai in pochi fotogrammi.
- Con la testa cala tutto quello che ci sta sopra, accessori compresi. Ciglia e contorno leggibili a grandezza di Home.
- Confronto fermo: `/Volumes/SSD/Temp/NEAT/t085/T-085-proporzioni.jpg`, fatto con `proporzioni-director.py` nella stessa cartella (prova veloce, non è codice da tenere).

**29/12/2026, Designer, video nuovo (3b40825):** `/Volumes/SSD/Temp/NEAT/t085/T-085-si-sdraia-2.mp4`, 24,75 secondi a 60 fotogrammi al secondo, con le proporzioni di William. 16 disegni del guscio, pezzi nuovi 922 KB, `slo.riv` da 506 KB a 1,57 MB.
Il guscio che si vede passa da 65.700 a 120.000 px² di Slo: cresce lui e la testa più piccola lo scopre.
**Controllato dal Director:** foglio a 10 fotogrammi al secondo, discesa, risalita e tocco da vicino, Slo addormentata a grandezza piena, cambio fra tutti i fotogrammi (i picchi guardati sono battiti di ciglia). I sei punti sono chiusi, la testa non sembra sgonfiarsi.
**Mandato a William in chat, si aspetta il suo giudizio.** Non provati: iPhone vero, scena 3 dentro Rive, luce della sera, mascherina e cappuccio in movimento.

**29/12/2026, William, visto il video nuovo: «SI mettila. a che ora succede?»** Accettato. Parte B dopo il Capodanno (T-086), nella 2.3.

**29/12/2026, Designer, parte B1** (`design/T-085-guscio`, 3053e9d): `slo.riv` definitivo (1,58 MB) con le quattro scene, nove pose ferme, misure e ordine degli ingressi nella nota, video di confronto `T-085-confronto-app.mp4`.
**Accettato dal Director:** guardati il confronto a un fotogramma al secondo, discesa e risalita da vicino a dieci, le nove pose e gli accessori in movimento. Coincide col video di William; nessun pezzo in vista. Sul ramo cambiano solo `slo.riv` e le nove immagini nuove, niente widget.
Non provati: iPhone vero; una festa che la sveglia dentro l'app; `annuisce` da sdraiata (non si manda).
**B2 completata dal Director:** aggiunti gli incroci con faccione, passi nuovi, feste e mezzanotte (D-098). Il Developer aspetta la risposta di Apple sulla 2.2.

**30/12/2026, ore 8:50, Director:** Apple ha pubblicato la 2.2 il 29/12 alle 22:14. **B2 avviata**, ramo `task/T-085-guscio` da `task/T-086-capodanno` (ef4221d).

**30/12/2026, ore 9:30, Director:** la 2.2 è in `main` (c956ad4). La PR di B2 va in bozza verso **`main`**, non più verso `task/T-086-capodanno`; il codice di partenza è lo stesso.

**30/12/2026, Developer, parte B2** (`task/T-085-guscio`, 736bce1, PR 108 in bozza verso `main`): tutto il compito, cinque difetti di T-086 compresi; 290 test, Debug e Release con Xcode 27.3; revisione indipendente con otto punti, tutti corretti, due riprovati.
Video alle ore simulate vere: `T-085-B2-sera-22-30.mp4` e `T-085-B2-mattina-7-30.mp4` in `/Volumes/SSD/Temp/NEAT/t085/`. Non provati: iPhone vero, VoiceOver a orecchio, app avviata in background e aperta ore dopo.
**Accettato dal Director:** letto il codice del sonno e della Home, guardati i due video a un fotogramma al secondo e la discesa e la risalita da vicino a cinque: come il video di William, nessun pezzo in vista, il fumetto sta sopra le «z». Widget non toccati. I punti lasciati aperti sono decisi in D-099. **Ora il QA (T-087).**

### Novità 2.3, italiano (approvate da William il 30/12: «Vanno bene»)
«Buonanotte, Slo. / La sera, dalle 22, Slo sbadiglia, si sdraia e dorme nel guscio. Con l'obiettivo raggiunto va a dormire prima, dalle 20:30. / La mattina, dalle 6:30, apri NEAT e la vedi svegliarsi. / Se la tocchi mentre dorme, si muove nel sonno. / Obiettivo, serie e Jolly restano come sono.»
Traduzione in nove lingue e paragrafo «NEW IN 2.3» delle note per il revisore: T-088. Il sì vale per il testo, non per l'invio ad Apple.
