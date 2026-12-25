# T-052 · La città d'inverno e la sciarpa nell'app (2.0)

Director, 24/12/2026. **Developer**, subito dopo T-051; poi QA. Ramo `task/T-052-citta`, da `task/T-051-minori`. Decisioni: D-070, D-071, D-075. Disegni approvati da William il 24/12.

**Perché:** è l'ultimo lavoro prima della build di TestFlight che William ha già autorizzato (D-075).

## A. La Home (disegni pronti)
Specifica: `ios/docs/design/T-046-citta.md` su `design/T-046-citta` (716d6b1), prima sezione. File in `/Volumes/SSD/Temp/NEAT/t046/consegna/`. Il Director ha guardato le tre luci, il video e Slo in tutti gli stati, e ha
confrontato i pezzi con `mondo.json`: nomi, larghezze e altezze
tornano (99 pezzi). I 18 pezzi di `citta` avevano un pixel di troppo: **corretti in 716d6b1**; chi li ha copiati prima li ricopi. In `scripts/strada.py` far fallire il taglio se un'altezza non è `h × 3`.
1. Copiare `Strada/`, `Slo/slo.riv`, `Intro/slo-entrata.riv` e `Mondo/slo/` sopra quelli di oggi. In `scripts/strada.py` i quattro valori della specifica
   (`train`, `water`, `lamps` e la fine di `citta`, da 1810 a 1809).
2. Provare sul simulatore, nelle tre luci: il treno esce da dietro la casa gialla e sparisce dietro il palazzo color cotto; l'acqua sotto il ponte senza riquadro visibile; la lanterna sotto l'arco; il passaggio
   dall'immagine ferma a Slo animata, senza salti della sciarpa; il primo piano dell'avvio che diventa Slo piccola.
3. Fumetto, numeri, targhe e strada in basso leggibili sulla neve in ogni punto, anche su SE.
4. Fotogrammi al secondo e memoria, prima e dopo.
Un commit a parte per A, spinto appena va.

## B. Tutto il resto (disegni pronti, 9e8db3d)
Specifica: «Seconda consegna · B» in `T-046-citta.md`. Guardati dal Director; nomi, misure e formato uguali a quelli di oggi.
1. `Pagine/` (6 file) in `App/Pagine/` e `Sfondi/` (30 file) in `LiveActivity/Sfondi/`. Primo avvio, festa e carta del Jolly prendono la città da A. File da cancellare: nessuno, sono tutti sovrascritti.
2. Guardare sul simulatore: primo avvio completo, Storico col fumetto più lungo (può coprire la torre: va bene se il testo si legge), Impostazioni, festa, i due Jolly; widget piccolo e medio nelle tre luci e ai
   cinque tratti, anche colorati e trasparenti, StandBy se il simulatore lo permette.
3. **I testi dei fermi del Designer non valgono** (alcuni sono frasi vecchie): valgono quelli dei cataloghi.
4. Una passata a schermo: nessun pezzo del paesaggio giapponese, nessuna Slo senza sciarpa, tranne l'icona e il volto nelle notifiche, che restano quelli di D-066.

## C. Dopo B (aggiunto il 24/12 dal Director)
1. **Lanterna sotto l'arco:** il quadrato giallo dietro il cappello, di sera e di notte. **Corretta dal Designer (bc9d4d9), guardata dal Director:** 38 file da ricopiare da `t046/consegna/`, i 18 `case_sera_*` e `case_notte_*` di `Strada/` e i 20 `*-sera` e `*-notte` di `Sfondi/`. Stesse misure; corretti
   anche i lampioni e l'ombra dietro la fontana.
2. **Pause nella camminata:** due o tre di circa 170 millesimi a ogni giro, sempre negli stessi punti, già in T-051. William chiede un movimento «fluidissimo (60 fps)», quindi si cerca la causa adesso. Per prima cosa
   capire se è l'app o la registrazione del Simulatore (stessa corsa con Instruments, che vede anche il processo di disegno di iOS e non solo il thread principale). Le immagini sono già decodificate fuori dal thread
   principale: guardare che cosa succede in quei punti (pezzo nuovo che entra, treno, acqua, tappa presa, fumetto). Se la correzione è piccola si fa; se è grande o la causa è solo del Simulatore, si scrive nell'Esito e
   si va avanti: **non ferma la build**, che serve proprio a vederlo su un iPhone vero.

## Consegna
PR in bozza sopra quella di T-051, riga nel CHANGELOG, `swift test`. In `/Volumes/SSD/Temp/NEAT/t052/`: un video della Home dall'app vera (Slo cammina, 60 fps), e schermate di casa, ponte, piazza e parco nelle tre luci. L'icona resta quella
di D-066: controllarla. Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
**Developer, 24/12/2026. Parti A e B fatte**, in due commit; PR #84 in bozza sopra la #83. Niente unito, nessuna build. Provato **solo sul Simulatore** (iPhone e SE).

### A. La Home
1. **File e script.** Copiati identici alla consegna; i 99 pezzi della strada sono tutti alti `h × 3`. I quattro valori sono in `scripts/strada.py`, che dai piani interi rifà la cartella uguale al byte. Se
   un'altezza è sbagliata si ferma **prima** di svuotare la cartella: provato rimettendo 1810.
2. **Nell'app.** Il treno esce da dietro la casa gialla e sparisce dietro il palazzo color cotto (guardato di giorno; di notte si intravede appena, coperto dal fumetto; di sera non seguito per intero). Acqua sotto il ponte senza riquadro visibile, seguita
   in movimento di sera. Dall'immagine ferma a Slo animata nessun salto della sciarpa, nelle tre luci. Primo piano dell'avvio che diventa Slo piccola: bene, provato di giorno.
3. **Leggibilità.** Fumetto, numeri, targhe e strada in basso si leggono in tutti i punti guardati (cinque lungo la strada, nelle tre luci), su iPhone e su SE.
4. **Prestazioni, prima e dopo.** Contatore dell'app: 60 fotogrammi al secondo e nessuno saltato, sia prima sia dopo. Memoria correndo tutta la strada: da 102–107 a 101–103 MB; al cambio di luce il massimo va
   da 125–177 a 128–130 MB.

**Lanterna sotto l'arco:** aveva un quadrato giallo dietro il cappello, di sera e di notte. Corretta dal Designer, vedi C.

**Pause nella camminata:** sono della registrazione del Simulatore, non dell'app. Vedi C.

### B. Il resto
1. **File:** 6 in `App/Pagine/` e 30 in `LiveActivity/Sfondi/`, uguali alla consegna; nessuno da cancellare. In tutto l'app pesa 996 KB in meno.
2. **Schermate** guardate su iPhone e SE nelle tre luci: Storico, Impostazioni, festa, Jolly guadagnato, Jolly usato. Primo avvio: tutte e otto le schermate su iPhone, cinque su SE.
   Un fumetto lungo dello Storico, tre righe (giorno salvato dal Jolly, in tedesco), copre la torre e si legge intero.
3. **Widget piccolo e medio.** Nella schermata di anteprima dell'app: cinque tratti nelle tre luci. **Widget veri** sulla Home del telefono: di giorno a 0, 50 e 100, di notte a 25 e 75; trasparente e con tonalità grigia, la
   sciarpa si legge. La sera vera no (dipende dall'ora del Mac); non provati una tinta colorata e StandBy.
4. **Resti del vecchio paesaggio:** nessuno, nei file e a schermo. Nel codice restano petali e lucciole: sono il motore delle stagioni di T-047, spento con la neve.
   Senza sciarpa ci sono solo l'icona, il volto nelle notifiche e la testina rotonda sulla strada piccola.

### C. Lanterna e pause
1. **Lanterna: corretta.** Copiati i 38 file del Designer (`bc9d4d9`), identici alla consegna: le case della strada e i fondali dei widget, sera e notte. Con la lanterna sono a posto anche i sei lampioni e la
   fontana del caffè. Stesse misure. Guardati nell'app su iPhone, sera e notte: Home in sei punti della strada, widget ai cinque tratti.
   `scripts/strada.py` dai piani nuovi rifà il pezzo 5 delle case alto un punto in meno, e un `mondo.json` che gli corrisponde: è una riga vuota in cima, a schermo non cambia niente.
   **Due dettagli per il Designer, non urgenti,** visti solo ingrandendo: attorno alla fontana il contorno è un po' più spesso che di giorno (spalla destra della colonna e sopra le due cannelle); di notte il
   bordo del tavolino di destra è grigio freddo. Stanno in `case_*_6`, `medio-100` e `piccolo-100`.
2. **Pause: le fa il registratore del Simulatore (`simctl … recordVideo`) sullo schermo grande.** Nell'app non c'è niente da correggere; nessun file di codice toccato. Come si è visto, con lo stesso giro della strada:
   - Le pause non stanno in punti fissi, come avevo scritto nella parte A: arrivano a tempo, ogni 1,4 secondi circa (0,55 con Instruments acceso), uguali camminando e correndo.
   - Con Instruments acceso insieme alla registrazione, il video dell'iPhone ha 102 buchi, fino a 258 ms. Nello stesso giro l'app ha saltato **zero** fotogrammi (il peggiore 23 ms), e nei 30 secondi di traccia, tra camminata
     e corsa, `backboardd`, il processo che disegna, non si è mai fermato per più di 50 ms. Senza registrare, la traccia di `backboardd` è uguale.
   - Sullo SE, che ha un terzo dei pixel, lo stesso giro registrato non ha **nessun** buco: `se-corsa-60fps.mp4`. Lì l'app ha saltato 9 fotogrammi nella corsa, col Mac molto carico per altri lavori; a Mac libero, sull'iPhone, zero.
   - Senza la Slo animata di Rive i buchi nella corsa sono 3, contro 23 e 9 in due giri normali: ci sono meno fotogrammi da registrare. Prova meno solida, il Mac era molto carico.
   Quindi per i video di movimento conviene lo SE. Resta da guardare la camminata su un iPhone vero, con la build: il Simulatore non dice quanto regge il telefono.

**Prove:** 211 test, Debug e Release compilano, icona di D-066 invariata. Tre revisioni indipendenti (A, B e luci corrette): niente di bloccante; corretti il controllo dello script e due commenti sul treno.
**Non provati:** un iPhone vero, l'iPhone grande.

**In `/Volumes/SSD/Temp/NEAT/t052/`:** `home-cammina-60fps.mp4` (iPhone, con le pause della registrazione), `se-corsa-60fps.mp4` (SE, senza); Home: `iphone-casa-ponte-piazza-parco.png`, `iphone-tre-luci.png`, `se-tre-luci.png`; resto: `iphone-pagine-feste.png`, `iphone-primo-avvio.png`,
`se-altre-schermate.png`, `iphone-widget-anteprima.png`, `iphone-widget-veri.png`;
luci corrette: `iphone-luci-corrette.png`, `iphone-widget-luci-corrette.png` (le altre immagini di sera e di notte hanno ancora le luci di prima).
