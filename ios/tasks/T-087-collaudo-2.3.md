# T-087 · Collaudo della 2.3: Slo si addormenta nel guscio

Director, 30/12/2026. **QA.** Ramo `qa/T-087`, da `origin/task/T-085-guscio` (736bce1, PR 108). Compito: `tasks/T-085-slo-nel-guscio.md`, sezione B2 con la tabella degli incroci; decisioni D-094, D-098, D-099. Il termine di paragone è la 2.2 pubblicata (tag `v2.2`, 2770386), già collaudata in T-086.
**Questo file lo modifica solo il Director.** Rapporto in `comms/qa/T-087.md` sul tuo ramo.

**Simulatori: solo `QA80-ProMax` e `QA80-SE`** (D-092), mai cancellati né ricreati; per ripartire da zero si disinstalla l'app. Quello che farebbe comparire una richiesta a William non si fa: «non provato», e avanti col resto.

## Primo giro: il sonno
1. **La tabella degli incroci di B2, riga per riga**, a orari simulati veri e non da «Anteprima». Per ogni riga: visto, o non provato e perché.
2. **Le sei correzioni della revisione che il Developer non ha riprovato** (19374c9): leggere il commit e provarle una per una. Due sono già riprovate: festa lasciata aperta di notte, obiettivo alzato con «Riduci movimento».
3. **Avvio in background e apertura ore dopo** (`RootView`, `store.bed.opened`): lanciata prima delle 22 e vista dopo; lanciata di notte e vista al mattino. Anche l'app lasciata aperta e ripresa il giorno dopo, e due giorni dopo.
4. **Prima sera di chi aggiorna** dalla 2.2 con serie, Jolly, nome e scelte: niente si perde, niente presentazione che riparte. **Prima installazione alle 23:** introduzione, poi Slo sveglia che si sdraia una volta sola. E alle 7 del mattino: non si «alza» subito dopo essersi presentata.
5. **Orologio che si sposta:** fuso cambiato di qualche ora avanti e indietro mentre dorme, cambio dell'ora legale. Non deve restare a terra di giorno né ripetere la scena a ogni apertura.
6. **Scene interrotte:** app in secondo piano, Storico, Impostazioni e scorrimento della strada a metà delle scene 1 e 4. Nessun salto, nessun pezzo in vista, nessun fumetto che resta via.
7. **Fluidità:** fotogrammi al secondo nelle scene 1 e 4 e mentre dorme, memoria con lo `slo.riv` nuovo (1,58 MB contro 0,5), tempo d'avvio, a confronto con la 2.2 sullo stesso telefono. Il Mac deve essere scarico: se non lo è, scriverlo.

## Secondo giro: intorno
8. **Fumetto e «z»:** non si coprono mai, nelle dieci lingue, col nome più lungo ammesso, su Pro Max, SE e SE coi testi di Accessibilità.
9. **Feste:** mascherina a Carnevale e cappuccio della Capra in cinese, addormentata, in discesa e in risalita, nelle tre luci. Paesaggi di Venezia, Muraglia e Parigi.
10. **Capodanno:** notte del 30 (dorme), 31 dalle 21, mezzanotte, 3:00 del 1° (si sdraia), mattina del 1°. «Il tuo 2026» uguale alla 2.2.
11. **I cinque difetti minori di T-086:** ognuno chiuso, senza peggiorare i telefoni e i testi normali.
12. **«Anteprima»:** prima voce e scelta di partenza; la scelta già fatta resta; niente nella Release e nell'app aperta come dallo store. Il pisolino a ogni ritorno, il tocco, le due memorie vere intatte.
13. **Niente si è mosso:** un giorno normale fra le 10 e le 20 identico alla 2.2; widget identici, mattina, sera e notte; le due memorie nuove assenti da iCloud e dal Backup.
14. **«Riduci movimento»** e albero di accessibilità (non VoiceOver a orecchio). Icona D-066 invariata.

## Già deciso, non è un difetto (D-099 e il compito)
- Il 31 dicembre prima delle 6:30 dorme: è ancora la notte del 30.
- Obiettivo raggiunto mentre dorme: si alza, cammina fino al traguardo, festeggia e si sdraia di nuovo.
- Una carta che l'aspetta al mattino: all'avvio appare a terra, si alza in fretta, e quel giorno la scena del risveglio salta.
- SE coi testi di Accessibilità: fuochi più piccoli, sopra le case. I fuochi aspettano iOS 4 secondi e non più 8.
- Faccione saltato quando il telefono è molto carico: c'era già (T-059).

## Consegna
Un messaggio al Director dopo il primo giro e uno alla fine, col verdetto in testa: «si può mandare su TestFlight» oppure che cosa correggere, distinguendo bloccante e minore. Rapporto, PR in bozza, scatti e video in `/Volumes/SSD/Temp/NEAT/t087/`. Simulatori e registrazioni spenti alla fine. Nessuna domanda a William.

## Esito

**30/12/2026, QA, primo giro su 736bce1 (simulatori): il sonno regge, nessun difetto bloccante.** Confermate le sei correzioni di 19374c9; avvio in background e apertura ore dopo (su una copia di prova con le notifiche silenziose, stesso codice di Slo); aggiornamento dalla 2.2; prima installazione alle 23 e alle 7;
fuso e ora legale; scene interrotte; fluidità, memoria e avvio come la 2.2. Non provati: iPhone vero, VoiceOver a orecchio, difetto 1 sulla 2.2.
**Difetto 1, minore, da correggere prima della build:** al mattino, con l'app rimasta in memoria dalla sera, Slo si sveglia nel posto di ieri e il paesaggio sfuma alla partenza solo quando è in piedi (3 volte su 3, con la Salute vera).
**Director:** fotogrammi guardati, si corregge subito: succederebbe quasi ogni mattina. Al ritorno il giorno nuovo la porta alla partenza **prima che si veda**, anche se Salute non ha ancora risposto. Causa probabile, letta e non provata: `sleepOn` scrive `count.show(steps, share: nil)`, e in
`opened()` il ritorno a casa del giorno nuovo parte solo se `remote.count.share` c'è; al rientro in primo piano `stays` è falso perché è mattina, quindi `remote.stand` non parte. Il QA continua il secondo giro su 736bce1 e poi riprova la correzione e i punti che tocca.
**Foglio di Salute nel simulatore:** si può accettare, solo su `QA80-ProMax` e `QA80-SE` e con dati finti: è una finestra dell'iPhone di prova, non una richiesta a William, e rientra nel suo sì generale al lavoro assegnato. Restano vietate le richieste dell'app di Claude (D-092).

**30/12/2026, ore 11:55, QA, secondo giro su 736bce1: «si può mandare su TestFlight» appena corretto il difetto 1**, nessun difetto nuovo (rapporto nella PR 109 in bozza). Fumetto e «z» in 30 casi, feste, Capodanno, difetti di T-086 chiusi, «Anteprima» assente nella Release; Storico, Impostazioni e widget identici al pixel alla 2.2.
Non provati: iPhone vero, batteria, VoiceOver a orecchio, iPhone di misura media, widget sulla Home vera, attesa dei fuochi di 4 secondi (letta nel codice). **Director:** accettato. Manca la riprova sul commit della correzione; poi la build.

**30/12/2026, ore 12:35, QA, riprova su ee9720c: difetto 1 chiuso, nessun difetto aperto, «si può mandare su TestFlight»** (rapporto nella PR 109, 968da68). Mattina con la Salute vera del simulatore 3 volte su 3 giusta, anche coi passi letti in background; ritorni nello stesso giorno, dopo mezzanotte e dopo le 12 a posto. 291 test.
**Director:** accettato, T-087 chiuso. Tre inezie accettate e non corrette ora, da riprendere quando si tocca quel codice: di sera, coi passi nuovi non ancora dati dalla Salute, il paesaggio cambia con una dissolvenza di 0,3 s; di giorno il fumetto mostra per 0,3 s la frase dell'arrivo prima che parta; la mattina le barre di ieri restano 0,2 s.
La build parte da c298b9a (ee9720c più i testi di T-088) appena la verifica di GitHub è verde: il primo tentativo non è mai partito perché GitHub non aveva un Mac libero, rilanciato alle 12:28.
**30/12/2026, ore 14:01:** verifica verde su c298b9a, build **1.279.1** elaborata da Apple e nel gruppo «Personale». Registro aggiornato in 3226eb1.
