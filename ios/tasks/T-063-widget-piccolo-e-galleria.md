# T-063 · Widget piccolo: il numero lontano dal bordo. Testo della galleria

Director, 24/12/2026. **Developer.** Ramo `task/T-063-widget`, da `task/T-059-faccione` (61856bb), PR in bozza sopra la #90. Un cambio piccolo: nient'altro.

1. **Widget piccolo:** il numero sta a 2–4 punti dal bordo in alto, contro i 14 a sinistra. Portalo a **circa 14 anche in alto**, misurati sul bordo nero delle cifre, senza rimpicciolirlo se possibile e senza coprire il confronto o la faccia di Slo. Nel medio controlla che sia già giusto.
   Da guardare: 0, 6.240, 12.345 e 100.000 passi; con e senza confronto; francese e tedesco, i più larghi; chiaro, scuro, trasparente e colorato; iPhone grande e SE.
2. **Descrizione nella galleria** (`w.gallery.desc`): italiano nuovo approvato, «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.» Le altre nove lingue arrivano dal Traduttore (T-062, foglio `NEAT_2.0_testi_nuovi.xlsx`): importale quando te lo dico.
   Supera il limite di 70 caratteri scritto nel catalogo: guarda nella galleria vera se si legge tutta, anche sull'SE, e aggiorna il limite con quello misurato. Se iOS la taglia, dimmelo.
3. **Per il Designer:** appena il punto 1 è a posto spingi il commit e scrivimelo, anche prima di aver finito il resto: con quello rifà gli scatti delle immagini dello store.

Regole di sempre: test, Debug e Release, revisione indipendente del solo cambio, riga nel CHANGELOG. Niente unito, nessuna build. Il simulatore è tuo per il punto 1, poi **spegnilo e lascialo al Designer**; il punto 2 si guarda quando ha finito lui.

## Esito
(Developer)
