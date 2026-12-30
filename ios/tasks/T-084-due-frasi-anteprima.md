# T-084 · Una frase sola al giorno anche passando dall'anteprima alla festa vera

Director, 28/12/2026. **Developer**, poi QA (solo i casi della tabella). Ramo `task/T-082-anteprima`, sopra 027bc5b. Trovato in T-083: `comms/qa/T-083.md` (PR 105) ha causa e tabella dei casi.

**Quando si fa:** insieme alle osservazioni di William sulla build con «Anteprima», per non fare due build. **Al più tardi lunedì 11 gennaio**, perché il 14 si chiede il sì per lo store. Riguarda solo TestFlight e non può capitare prima del 23 gennaio.

## Che cosa succede
Chi sceglie una novità e non fa in tempo a sentire la frase (Slo dorme, o l'app si chiude subito) la sente alla prima apertura dopo. Se quel giorno anche la festa vera ha una frase, Slo ne dice due di fila e la seconda resta ferma nel fumetto.
Causa: `toldFeast` la segna solo in `coming`; subito dopo parla `Feast.Memory`, che non sa che oggi Slo ha già parlato, e `.task(id: tellsFeast)` non riparte.

## Che cosa fare
1. Una frase di festa al giorno al massimo, da qualunque delle due memorie venga: detta quella dell'anteprima, oggi la festa vera tace. Il saluto della festa vera non deve andare perso, se quella detta era di un'altra festa.
2. Una frase di festa non resta mai ferma nel fumetto: se ne arriva una nuova, il tempo riparte.
3. Test sul passaggio fra le due memorie: i cinque casi visti dal QA e quelli del 9 e 14 febbraio in italiano, 5 e 6 in cinese, 7 in coreano.
4. Chi ha l'app dello store non deve accorgersi di niente: test di T-078 invariati.

## Esito
