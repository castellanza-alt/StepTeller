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

## Consegna
PR in bozza sopra quella di T-051, riga nel CHANGELOG, `swift test`. In `/Volumes/SSD/Temp/NEAT/t052/`: un video della Home dall'app vera (Slo cammina, 60 fps), e schermate di casa, ponte, piazza e parco nelle tre luci. L'icona resta quella
di D-066: controllarla. Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
**Developer, 24/12/2026. Parte A fatta**, PR in bozza sopra la #83. La parte B segue in un commit a parte. Provato **solo sul Simulatore** (iPhone e SE).

1. **File e script.** Copiati identici alla consegna; i 99 pezzi della strada sono tutti alti `h × 3`. I quattro valori sono in `scripts/strada.py`, che dai piani interi rifà la cartella uguale al byte. Se
   un'altezza è sbagliata si ferma **prima** di svuotare la cartella: provato rimettendo 1810.
2. **Nell'app.** Il treno esce da dietro la casa gialla e sparisce dietro il palazzo color cotto (guardato di giorno; di notte si intravede appena, coperto dal fumetto; di sera non seguito per intero). Acqua sotto il ponte senza riquadro visibile, seguita
   in movimento di sera. Dall'immagine ferma a Slo animata nessun salto della sciarpa, nelle tre luci. Primo piano dell'avvio che diventa Slo piccola: bene, provato di giorno.
3. **Leggibilità.** Fumetto, numeri, targhe e strada in basso si leggono in tutti i punti guardati (cinque lungo la strada, nelle tre luci), su iPhone e su SE.
4. **Prestazioni, prima e dopo.** Contatore dell'app: 60 fotogrammi al secondo e nessuno saltato, sia prima sia dopo. Memoria correndo tutta la strada: da 102–107 a 101–103 MB; al cambio di luce il massimo va
   da 125–177 a 128–130 MB.

**Difetto del disegno, per il Designer:** la lanterna sotto l'arco dell'orologio, di sera e di notte, ha un quadrato giallo che sporge dietro il cappello (`difetto-lanterna.png`). È nei piani consegnati
(`case-sera`, `case-notte`): non l'ho ritoccato. Con la correzione bastano i due pezzi `case_sera_6` e `case_notte_6`.

**Pause nella camminata, c'erano già.** Registrando lo schermo mentre Slo fa tutta la strada di corsa si vedono due o tre pause di circa 170 millesimi di secondo, in punti simili a ogni giro. Con le immagini e la
Slo di T-051 sono uguali, quindi non vengono dalla città. Il contatore dell'app non le vede, perché guarda solo il thread principale: lo «zero saltati» qui sopra, e quello dei compiti di prima, vale con questo limite.
Causa non cercata; va guardato su un iPhone vero. Si vedono anche nel video consegnato.

**Fino alla parte B** i widget mostrano Slo con la sciarpa sui fondi vecchi, perché le pose sono le stesse; anche Storico e Impostazioni hanno ancora i disegni di prima.

**Prove:** 211 test, Debug e Release compilano, icona di D-066 invariata. Revisione indipendente: niente di bloccante; corretti il controllo dello script e due commenti sul treno.
**Non provati:** un iPhone vero, l'iPhone grande.

**In `/Volumes/SSD/Temp/NEAT/t052/`:** `home-cammina-60fps.mp4`, `iphone-casa-ponte-piazza-parco.png`, `iphone-tre-luci.png`, `se-tre-luci.png`, `difetto-lanterna.png`.
