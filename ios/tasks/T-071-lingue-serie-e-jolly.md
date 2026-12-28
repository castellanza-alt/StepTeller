# T-071 · Traduzioni: la schermata su serie e Jolly del primo avvio

Director, 27/12/2026. **Traduttore.** Ramo `lang/T-071-testi`, da `task/T-070-serie-jolly` (e1cf634). L'italiano è quello scelto da William (D-084): non si cambia. Com'è a schermo: `docs/design/T-070/approvata-A.jpg`.

## I testi, nove lingue
| Chiave | Italiano | Dove |
|---|---|---|
| `first.streak` | Ci vediamo anche domani? | titolo del fumetto: meglio una riga, al massimo due da 30 caratteri |
| `first.streak.why` | Ogni volta che arrivi all'obiettivo, la \*serie\* si allunga di un giorno. E se un giorno salta, ci pensa un \*Jolly\*. | sotto il titolo, al massimo 150 caratteri |
| `first.streak.days` | Serie | titolo della riga con la fiamma |
| `first.streak.days.what` | I giorni di fila in cui arrivi all'obiettivo. | una riga da circa 45 caratteri, al massimo due |
| `first.streak.jolly` | Jolly | titolo della riga con la carta |
| `first.streak.jolly.what` | Ne guadagni uno ogni %1$@ giorni di fila.\nSalva la serie da solo. | due righe da circa 42 caratteri |

- **Le stesse parole del resto dell'app** per serie, Jolly e obiettivo: `set.rules.*`, `jolly.*`, `GLOSSARIO.md`. È la prima volta che chi installa le incontra: deve ritrovarle uguali nelle Impostazioni.
- «Salva la serie da solo» vuol dire **in automatico**, senza fare niente: non «senza aiuto».
- «se un giorno salta» = se un giorno non arrivi all'obiettivo. Leggero, senza rimprovero.
- `*…*` segna le due parole in rosso: restano intorno a serie e Jolly. `%1$@` è il 15, `\n` è l'a capo.
- Mai il genere di chi legge. Stesso tu/lei dell'app.

## Consegna
Foglio `localizzazione/NEAT_2.0_testi_nuovi.xlsx`, cataloghi rigenerati con `cataloghi.py`, le sei chiavi tolte da `in_attesa.txt`, test dei testi verdi. PR in bozza verso `task/T-070-serie-jolly`; poi il Developer la porta nel suo ramo.

Una seconda lettura indipendente per lingua, come sempre; scrivi i dubbi veri, non più di cinque. Nessuna spesa, niente unito.

## Esito
Traduttore, 27/12/2026. Fatto: sei testi in nove lingue nel foglio, cataloghi rigenerati, `in_attesa.txt` senza le sei chiavi, `swift test` verde. Niente unito.
- **Parole:** serie, Jolly e obiettivo sono quelle di Storico, Impostazioni e `jolly.*`; «da solo» è «automaticamente» in tutte.
- **Riletto** da un agente indipendente, uno per tutte le lingue: nessun errore vero; applicati quattro ritocchi di stile. Nessuna persona madrelingua.
- **Larghezze** stimate con San Francisco arrotondato: titoli al massimo 312 punti (italiano 299), righe del Jolly al massimo 258 (italiano 255). Non visto a schermo.

**Da sapere**
1. Titolo: in spagnolo e portoghese «Ci vediamo domani?», senza «anche», per stare su una riga; in tedesco «Kommst du morgen wieder?».
2. Giapponese, titolo: «Camminiamo insieme anche domani?». La traduzione più vicina usava un segno che manca nei caratteri ridotti dell'app.
3. Francese, riga del Jolly: 258 punti, la più lunga. Se va a capo: «Un tous les 15 jours d'affilée.»
4. `first.streak.days.what` va su due righe in spagnolo, tedesco e portoghese, forse in francese.
