# T-049 · Slo sa com'è il tuo solito, ora per ora

Director, 23/12/2026. **Developer**, dopo T-047, poi QA. Ramo `task/T-049-solito`, da `task/T-047-natale`. Decisione: D-072.

**William:** «Vorrei che questa applicazione guardasse come normalmente l'utente fa i propri passi durante il giorno. Intendo dire proprio a livello orario qual è il grafico dei passi. […] Senza
mostrarlo all'utente, se avesse un grafico storico dei passi ora per ora, saprebbe ora per ora dire all'utente se è avanti o indietro rispetto al suo solito.»

## Perché
Oggi «indietro» vuol dire meno passi di una giornata regolare dalle 7 alle 21, uguale per tutti. Prova con dati finti (400 giorni a testa, quattro tipi di persona): chi cammina la sera risulta indietro quasi
**ogni** pomeriggio (99–100% dei giorni), chi è irregolare circa due volte su tre. Con la regola qui sotto: 3–12% e circa 27%.

## Regola (funzione pura in `StepTellerCore`, coi test)
1. **Dati:** passi ora per ora degli ultimi 56 giorni finiti, `HKStatisticsCollectionQuery` con intervallo di un'ora, somma statistica come per i giorni. Nessun permesso nuovo. Salute dà anche i giorni prima
   dell'installazione, quindi funziona da subito. Si scartano i giorni senza dati o sotto i 500 passi.
2. **Feriali e fine settimana separati.** Se di un tipo ci sono meno di 10 giorni validi si usano tutti; se sono meno di 10 in tutto il solito **non si conosce** e Slo non dice né avanti né indietro.
3. **Il solito a quest'ora:** per ogni giorno, passi fatti fino a questo minuto (dentro l'ora in proporzione); poi la mediana e la metà centrale dei giorni (dal 25° al 75° percentile).
4. **Avanti:** sopra il 75° percentile **e** almeno 500 passi più della mediana. **Indietro:** sotto il 25° **e** almeno 500 meno. In mezzo: **in linea**.
5. Il numero detto è la differenza dalla mediana, arrotondata alle centinaia. I minuti si calcolano su quel numero.

## Che cosa cambia in Slo
- La regola fissa 7–21 sparisce. Se il solito non si conosce valgono le frasi 3 e 4 di `T-048-testi.md`.
- Precedenze di prima: nessun dato, obiettivo, notte, quarto appena preso, serie in pericolo, quasi a un quarto, ultimo tratto vengono prima. Poi avanti, in linea, indietro.
- **In linea** si alterna con le frasi 3 e 4, che restano le più frequenti. **Indietro** alterna la 26 e la 5; mai con la serie in pericolo, cioè dalle 20 (chiarito in T-051). La 26 solo se non supera i passi che mancano all'obiettivo.
- Dalle 18 alle 20, se è avanti o indietro, le frasi 24 e 26 si alternano con la 11 e la 12.
- Frasi 24–26 approvate da William il 23/12.

## Dalle 20 Slo spinge comunque (D-073)
William: «dopo una certa ora deve iniziare comunque a stimolare l'utente. Per esempio dopo le ore 20 devi dirgli qualcosa del tipo: dai, ti mancano 1000 passi, virgola, bastano n minuti.»
- Dalle 20 alle 22, a obiettivo non raggiunto, **niente** avanti, in linea o indietro, anche se è il suo solito: valgono la 27 (fino a 45 minuti) o la 28 (oltre). La 28 dice i passi di 10 minuti al suo passo,
  arrotondati alle centinaia. Vengono prima di «quasi a un quarto», quarto appena preso e ultimo tratto.
- Con la serie in pericolo si alternano la 27 e la 17; dalle 21, con un Jolly e più di 45 minuti, la 28 e la 18.
- Singolari: «ti manca 1 passo», «basta 1 minuto».
- Dalle 22 Slo dorme come oggi; prima di mezzanotte, a obiettivo mancato, si alternano la 14 e la 13.
- **Avviso della sera:** testi nuovi in `T-048-testi.md`, stessa ora e stesse regole di oggi. Approvati da William il 23/12.

## Limiti
- **Non si mostra:** nessun grafico, nessuna voce in Impostazioni o Storico.
- I numeri del solito restano sul telefono: né iCloud, né Backup, né rete. Si ricalcolano una volta al giorno alla prima apertura; l'ultimo calcolo si tiene, così Slo parla subito.
- Nei widget e nelle altre notifiche non cambia niente; il solito non entra nemmeno nell'avviso della sera.
- Cambio dell'ora e viaggi: ore del calendario del telefono.

## Consegna
PR in bozza sopra quella di T-047, riga nel CHANGELOG. Test: i quattro tipi di persona, pochi giorni, fine settimana, cambio dell'ora, mezzanotte, arrotondamento. In Debug un solito finto da scegliere
all'avvio (sera, pranzo, ufficio, nessuno) per vederlo sul simulatore. Schermate dei tre casi in `/Volumes/SSD/Temp/NEAT/t049/`. Nessuna unione, nessuna build.

## Esito
