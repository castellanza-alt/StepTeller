# T-081 · «Novità» della 2.2 in dieci lingue

Director, 28/12/2026. **Traduttore.** Ramo `lang/T-081-novita-2.2`, da `main`. Decisione D-089. William vede l'italiano nell'email del 5 gennaio, insieme alla versione finita (D-086): se lo cambia, si rifà.

- **Testo italiano:** in fondo a `docs/stagioni/proposte/2026-12-28-b.md`. Sono due: uno per tutte le lingue, uno per cinese (tutti e due) e coreano, con la riga della Muraglia solo in cinese semplificato.
- **Dove:** riga `novita.2.2` in `localizzazione/NEAT_novita.xlsx`, poi `python3 scripts/store_metadata.py`. Nella colonna italiana il testo italiano per tutti.
- **Regole di sempre:** tono di Slo, mai il genere di chi legge, Slo è femmina, date scritte come si usa in ogni lingua. In cinese 春节 / 春節, in coreano 설날, mai «Capodanno cinese»; in coreano il segno è la pecora.
- I nomi delle feste devono essere quelli delle frasi di T-079 (Carnival, Karneval, 카니발 축제…).
- **Variante se il Carnevale salta:** traducila e lasciala nell'Esito, non nel foglio.
- Seconda lettura indipendente, come in T-079. Finito entro il **2 gennaio**. Commit e push sul ramo, nessuna PR, nessuna unione, nessun commit `[store]`.

## Esito

Traduttore, 28/12/2026. Riga `novita.2.2` in cima al foglio «Novità», nove lingue più l'italiano, e `store/metadata.json` rigenerato: cambia solo la voce 2.2. Una seconda lettura indipendente, fatta da un agente: un errore in giapponese, corretto, e otto ritocchi di stile, applicati e riletti solo dal Traduttore. Nessuna persona madrelingua ha letto i testi.

**Dubbio sull'italiano, per il Director (non toccato).** «Per il Carnevale 2027 cammina a Venezia» non dice da quando. L'invio è entro il 15 gennaio: chi aggiorna prima del 23 legge il presente, apre l'app e trova l'inverno. Proposta: «**Dal 23 gennaio, per il Carnevale 2027, cammina a Venezia**, con la mascherina sulla fronte.» Se va bene, l'inizio del secondo paragrafo diventa:

| Lingua | Al posto di | Si scrive |
|---|---|---|
| EN | For Carnival 2027, she's walking through Venice | From January 23, for Carnival 2027, she's walking through Venice |
| ES | Por el Carnaval de 2027 camina por Venecia | Desde el 23 de enero, por el Carnaval de 2027, camina por Venecia |
| FR | Pour le Carnaval 2027, elle se promène à Venise | À partir du 23 janvier, pour le Carnaval 2027, elle se promène à Venise |
| DE | Zum Karneval 2027 spaziert sie durch Venedig | Ab dem 23. Januar spaziert sie zum Karneval 2027 durch Venedig |
| PT-BR | No Carnaval de 2027, ela caminha por Veneza | A partir de 23 de janeiro, para o Carnaval de 2027, ela caminha por Veneza |
| JA | 2027年は、Sloも | 2027年は1月23日から、Sloも |

Queste sei righe non hanno avuto la seconda lettura.

**Se il Carnevale salta,** il secondo paragrafo diventa:

| Lingua | Testo |
|---|---|
| EN | From February 10 to 24, 2027, she's walking through Paris, with hearts instead of snow. It all changes by itself, and at the end Slo comes home. |
| ES | Del 10 al 24 de febrero de 2027 camina por París, con corazones en lugar de nieve. Todo cambia solo y, al final, Slo vuelve a casa. |
| FR | Du 10 au 24 février 2027, elle se promène à Paris, avec des cœurs à la place de la neige. Tout change tout seul, et à la fin Slo rentre à la maison. |
| DE | Vom 10. bis 24. Februar 2027 spaziert sie durch Paris, mit Herzen statt Schnee. Das wechselt alles von selbst, und am Ende kommt Slo wieder nach Hause. |
| PT-BR | De 10 a 24 de fevereiro de 2027, ela caminha por Paris, com corações no lugar da neve. Tudo muda sozinho e, no fim, a Slo volta para casa. |
| JA | 2027年2月10日から24日まで、Sloはパリを歩きます。雪のかわりにハートが舞います。すべて自動で切り替わり、最後にSloはおうちに帰ります。 |

**Se salta la Muraglia,** in cinese semplificato si toglie «远处是长城。»; il resto non cambia.

**Scelte**
- **Coreano e cinese** traducono l'altro testo italiano: nella colonna italiana c'è quello per tutti, e la colonna «Contesto» lo dice.
- **Cappuccio:** in coreano 털모자, «cappello di pelo», in cinese 羊毛帽, «cappello di lana». La parola per «cappuccio» farebbe pensare a una felpa.
- **Mascherina:** in spagnolo «máscara», come nella frase dell'app, e non «antifaz», più preciso.
- **Giapponese:** spiega che il Carnevale è una festa in maschera, come chiesto.
- **Coreano:** 설날 e anno della pecora. **Cinese:** 春节 / 春節.
