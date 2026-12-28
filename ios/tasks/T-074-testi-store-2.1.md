# T-074 · Testi dello store per la 2.1, nove lingue

Director, 27/12/2026. **Traduttore. Urgente: la 2.1 va ad Apple stasera (D-085).** Ramo `lang/T-074-store`, da `task/T-070-serie-jolly`. L'italiano è approvato da William («Sì vai», 27/12): non si cambia.

## A. Novità, riga nuova `novita.2.1` in `localizzazione/NEAT_novita.xlsx`
```
Quando cammini di più? Adesso si vede.

Nella Home, sotto Slo, c'è una capsula per ogni ora: più passi fai, più cresce.

• Il nastro dell'obiettivo si riempie man mano che cammini.
• Nella presentazione Slo ti spiega anche serie e Jolly. La rivedi quando vuoi dalle Impostazioni.
• Obiettivo, serie e Jolly restano come sono.
```

## B. Una frase della descrizione
Primo punto dell'elenco, nel foglio della scheda (quello che legge `scripts/store_metadata.py`):
- oggi: «I passi di oggi, letti da Salute: sono loro a portare Slo dal letto al traguardo.»
- nuova: «I passi di oggi, letti da Salute e mostrati ora per ora: sono loro a portare Slo al traguardo.»

Il resto della scheda non cambia.

## Regole
- Le parole dell'app: serie, Jolly, obiettivo, Salute, «Rivedi la presentazione di Slo» (`set.*`), come in T-071 e nella 2.0. Slo è «lei».
- «Capsula» è la barretta arrotondata del grafico: dove la parola fa pensare a una pillola o a un'astronave, scegli quella naturale per una barra di un grafico.
- Mai il genere di chi legge. Niente promesse su salute, peso, calorie.
- Poi `python3 scripts/store_metadata.py`, che rigenera `store/metadata.json`: nel diff devono cambiare solo la descrizione e la 2.1.

Una seconda lettura indipendente per lingua. Commit e push del ramo, niente unito, niente su App Store Connect.

## Esito
**Director, 27/12/2026: fatto**, `lang/T-074-store` (1c36148), già in `uscita/2.1`. Letti tutti: nel JSON cambiano solo la frase della descrizione e la 2.1. «Capsula» è diventata «barra» nelle altre lingue. Nessun madrelingua.
