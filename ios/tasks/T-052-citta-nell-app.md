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
(Developer)
