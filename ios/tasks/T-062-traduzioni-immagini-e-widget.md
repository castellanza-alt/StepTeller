# T-062 · Traduzioni: titoli delle immagini dello store e due testi del widget

Director, 24/12/2026. **Traduttore.** Ramo `lang/T-062-testi`, da `lang/T-057-testi` (c2fae95). L'italiano è approvato da William (D-079): non si cambia.

## A. Titoli delle sei immagini, nove lingue
| | Titolo (due righe) | Targa rossa | |
|---|---|---|---|
| 1 | Tu cammini, / Slo va avanti | Il contapassi che cammina con te | **nuovi** |
| 2 | Quanti te ne / mancano? | Te lo dice Slo, in minuti di camminata | titolo già tradotto, **targa nuova** |
| 3 | Sempre sotto / gli occhi | Widget per Home e blocco schermo | già tradotti |
| 4 | Ogni giorno / allunga la serie | Ogni 15 giorni di fila arriva un Jolly | già tradotti |
| 5 | Guarda quanta / strada hai fatto | Settimane, mesi, anni e record | **nuovi** |
| 6 | I tuoi dati / sono solo tuoi | Nessuno li vede, nemmeno noi | già tradotti, con «Niente account», «Niente pubblicità», «Niente tracciamento» |

- Quelli già tradotti sono nelle immagini della 1.3 (`localizzazione/NEAT_store_tradotto.xlsx`): si riusano, controllando solo che le parole siano quelle dell'app 2.0 (serie, Jolly, Slo, camminata come in Home).
- Prima riga d'oro, seconda bianca: la frase deve spezzarsi bene in due. **Lunghezze:** resta entro quelle delle prove del Designer (`TITOLI` in `docs/design/T-060-store/store.py`, ramo `design/T-060-store`); francese, tedesco e giapponese lì sono suoi, solo per misurare: rifalli.
- Mai il genere di chi legge. Stesso tono e stesso modo di dare del tu/lei dell'app.
- **Consegna:** `localizzazione/T-062-titoli.json`, stessa forma di `TITOLI`, dieci lingue, più le tre targhette della 6.

## B. Due testi del widget
1. `w.gallery.desc`, nove lingue: «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.» Le parole del confronto sono quelle del widget («più del solito», «meno del solito»). Nel foglio `NEAT_2.0_testi_nuovi.xlsx`, come per T-057; il Developer
   lo porta nel catalogo (T-063). Il limite scritto era 70 caratteri e l'italiano lo passa: resta corto dove puoi, ma non togliere senso.
2. **Pagina della privacy**, italiano e inglese, sul ramo `task/T-048-store` (PR #82): nell'elenco dei dati passati al widget «serie, Jolly, l'ultimo conteggio dei passi di oggi e di quanto sei avanti o indietro rispetto al solito»; in inglese la stessa cosa con le parole di quella pagina
   («Jokers», «your usual»). Nient'altro nella pagina. **Non va online:** il ramo non si unisce.

## Regole
Una seconda lettura indipendente per lingua, come nelle altre traduzioni; scrivi i dubbi veri, non più di cinque. Nessuna spesa, niente su App Store Connect, niente unito. Prima la parte A: la aspetta il Designer.

## Esito
(Traduttore)
