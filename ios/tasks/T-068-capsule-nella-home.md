# T-068 · Home: i passi ora per ora, a capsule, al posto della strada in basso

Director, 27/12/2026. **Developer.** Ramo `task/T-068-capsule`, da `main`. PR in bozza verso `main`. Decisione D-083.

**Che cosa ha approvato William:** `docs/design/T-067/approvata-giorno.jpg` e `approvata-notte.jpg` («1 · ore più fini»). Le misure e i colori stanno in `docs/design/T-067/misure.py`, funzione `fini` (`chart`, `ground`, `ribbon`, `note`), in punti
dello schermo 393 × 852. Lo script disegna sopra uno scatto più alto di 1,88 punti: le sue coordinate sono già quelle dell'app.

## 1. Versione
Si apre la **2.1**: «## 2.1 — in lavorazione» in cima al `CHANGELOG.md`, `MARKETING_VERSION: "2.1"` in `project.yml`, riga del cambio. `main` non contiene T-064 e deve restare così (D-082).

## 2. Le capsule, al posto di letto, strada, tacche, bandiera e testina
- Una capsula per ora, centrata su una linea; giallo → rosso di giorno e di sera, celeste → rosa con alone di notte. Il gradiente è fisso nello spazio: la capsula bassa ne mostra solo il centro.
- **Asse 6–24.** Diventa 0–24 se tra mezzanotte e le 6 ci sono almeno 200 passi in tutto, o se adesso è prima delle 6.
- **Altezza** ∝ (passi / massimo)^0,62, con massimo = il più alto fra l'ora migliore di oggi e **1.000**: i primi 40 passi del mattino non devono fare una capsula piena.
- **Ora di adesso:** bordo crema, anche se è ancora a zero. **Ore passate senza passi:** pallino chiaro. **Ore future:** pallino scuro.
- **Ore non ancora lette o non leggibili** (telefono bloccato, Salute lenta, senza permesso): tutti pallini scuri. Mai pallini chiari, che vogliono dire «zero passi», finché non lo si sa.
- **Etichette fini** 6, 12, 18, 24 e linee sottili come nell'immagine. Dove il telefono usa le 12 ore, il formato di iOS («6 AM»).
- **Più in alto di circa 4–5 punti rispetto all'immagine:** la barra di sistema in basso sta a 839–844 e nel disegno i numeri finiscono a 837. Devono stare staccati; guarda anche l'SE.
- **Movimento:** all'apertura le capsule crescono dai pallini, da sinistra a destra, mentre Slo cammina e il numero conta (0,6 s se lei non cammina). Dopo, si muove solo quella che cambia. 60 fps, a strati come `DayStrip`. Con «Riduci movimento» una dissolvenza.

## 3. Il nastro «su 10.000» si riempie
Giallo da sinistra, in proporzione all'obiettivo, insieme al conteggio (`DayCount.share`); tre tacche piccole a un quarto, metà e tre quarti. Il colpetto al passaggio di un quarto resta com'è oggi.

## 4. I minuti
- Cartellino di carta a destra del nastro, come nell'immagine, ma col testo che c'è già, `home.togo.walk` («38 minuti di camminata all'obiettivo», approvato con D-076 e in dieci lingue), su due o tre righe. **Nessun testo nuovo.** Senza «all'obiettivo» sembrerebbe camminata già fatta.
- A obiettivo raggiunto: «Obiettivo raggiunto!», in rosso come oggi. Quando i minuti li dice Slo il cartellino non c'è, come oggi.
- **Con cinque cifre** (12.345) il nastro va a destra e il cartellino non ci sta: usa una fascetta a una riga fra nastro e capsule, circa y 726–745. Provala anche col testo più lungo (francese, spagnolo). Se trovi di meglio, mostramelo.

## 5. Il fondo
Prato con raggi ai lati, colline morbide e sfumatura, come nell'immagine: verde di giorno, blu di notte; al tramonto l'oliva di oggi con lo stesso disegno. Solo nella Home: le altre pagine non cambiano. Colori in `Shared/SloDesign.swift`, mai nelle viste.

## 6. I dati
`hourlySteps` da mezzanotte ad adesso, riletto quando si rileggono i passi; ore dell'orologio come in `Usual` (cambio d'ora compreso). **Solo in memoria: niente salvato in più, niente rete**, così la pagina della privacy resta vera. Il numero grande resta quello di oggi: le capsule non lo
correggono. La parte che decide asse, altezze e stati sta in `StepTellerCore`, pura e con i suoi test. Per il Simulatore serve un argomento di Debug con le ore di oggi.

## 7. Che cosa non cambia
Slo, fumetto, paesaggio, serie, Jolly, widget, Storico. **Primo avvio:** tiene la strada di oggi, si decide prima dello store. **Testo molto grande:** pannello coi numeri com'è, capsule nella stessa fascia, etichette più grandi se ci stanno. **VoiceOver:** legge il numero come oggi e salta le capsule;
una frase sulle ore è un testo nuovo e la chiedo a William prima dello store.

## Da guardare
Giorno, tramonto, notte; 0 passi, prime ore del mattino, 6.240, 12.345 con obiettivo 15.000, obiettivo raggiunto, 100.000; dopo mezzanotte; senza permesso; Salute che risponde tardi; festa e ritorno alla Home; testo molto grande; «Riduci movimento»; iPhone grande e SE; italiano, francese, inglese a 12 ore.
**Icona di Slo** (D-066) ricontrollata.

Regole di sempre: test, Debug e Release, revisione indipendente del diff, riga nel CHANGELOG. Niente unito, nessuna build. **Mandami appena puoi uno scatto di giorno e uno di notte**, anche prima di aver finito, in `/Volumes/SSD/Temp/NEAT/t068/`. Alla fine simulatori spenti e file pesanti cancellati, tranne gli scatti.

## Esito
