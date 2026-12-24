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

## B. Tutto il resto (disegni in arrivo dal Designer)
Primo avvio, Storico, Impostazioni, festa, carta del Jolly, widget, e l'elenco dei file vecchi da togliere. Te lo dico quando arriva. Alla fine nell'app non deve restare nessun pezzo del paesaggio giapponese: una
ricerca nei file e una passata a schermo.

## Consegna
PR in bozza sopra quella di T-051, riga nel CHANGELOG, `swift test`. In `/Volumes/SSD/Temp/NEAT/t052/`: un video della Home dall'app vera (Slo cammina, 60 fps), e schermate di casa, ponte, piazza e parco nelle tre luci. L'icona resta quella
di D-066: controllarla. Un simulatore alla volta, spento a fine turno. Nessuna unione, nessuna build.

## Esito
(Developer)
