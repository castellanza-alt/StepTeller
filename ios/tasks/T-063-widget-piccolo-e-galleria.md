# T-063 · Widget piccolo: il numero lontano dal bordo. Testo della galleria

Director, 24/12/2026. **Developer.** Ramo `task/T-063-widget`, da `task/T-059-faccione` (61856bb), PR in bozza sopra la #90. Un cambio piccolo: nient'altro.

1. **Widget piccolo:** il numero sta a 2–4 punti dal bordo in alto, contro i 14 a sinistra. Portalo a **circa 14 anche in alto**, misurati sul bordo nero delle cifre, senza rimpicciolirlo se possibile e senza coprire il confronto o la faccia di Slo. Nel medio controlla che sia già giusto.
   Da guardare: 0, 6.240, 12.345 e 100.000 passi; con e senza confronto; francese e tedesco, i più larghi; chiaro, scuro, trasparente e colorato; iPhone grande e SE.
2. **Descrizione nella galleria** (`w.gallery.desc`): italiano nuovo approvato, «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.» Le altre nove lingue arrivano dal Traduttore (T-062, foglio `NEAT_2.0_testi_nuovi.xlsx`): importale quando te lo dico.
   Supera il limite di 70 caratteri scritto nel catalogo: guarda nella galleria vera se si legge tutta, anche sull'SE, e aggiorna il limite con quello misurato. Se iOS la taglia, dimmelo.
3. **Per il Designer:** appena il punto 1 è a posto spingi il commit e scrivimelo, anche prima di aver finito il resto: con quello rifà gli scatti delle immagini dello store.

Regole di sempre: test, Debug e Release, revisione indipendente del solo cambio, riga nel CHANGELOG. Niente unito, nessuna build. Il simulatore è tuo per il punto 1, poi **spegnilo e lascialo al Designer**; il punto 2 si guarda quando ha finito lui.

## Esito
**Punto 1, Developer, 24/12/2026: fatto.**

- **Margine:** il bordo nero delle cifre comincia a 14 punti dall'alto (prima 2,7; 8 con 100.000). A sinistra è a 12, com'era: i 14 erano del bianco. Vale per il widget largo 158: sugli altri telefoni cresce o cala con lui, circa 13 sull'SE e 15 sul Pro Max.
- **Numero:** stessa grandezza di prima. La riga scende con lui, alla stessa distanza.
- **Slo:** un decimo più piccola (scala 0,76 → 0,68) e appena più a destra, stessa inquadratura con la sciarpa. Senza, la riga le copriva la testa.
- **Medio:** il bordo nero è a 24 punti dall'alto. Era già giusto, non toccato.
- **StandBy:** misure di prima. Lì Slo è intera e la riga abbassata le toccava la testa (trovato dalla revisione). Il numero bianco resta a 5 punti dall'alto.

| Dove | Visto |
|---|---|
| Widget vero, iPhone, codice definitivo | 12.345, «Obiettivo raggiunto!», chiaro |
| Widget vero, iPhone, prima degli ultimi due ritocchi (StandBy; Slo 1 punto più in basso) | 6.240 con confronto: chiaro, scuro, trasparente, colorato |
| Griglia di prova, 158 punti | 0, 6.240, 12.345, 88.888, 100.000; con e senza riga; italiano, francese, tedesco, giapponese |
| Griglia di prova, SE (148) e Pro Max (170) | gli stessi numeri, italiano e francese, prima di quei ritocchi |
| Griglia di prova, sfondo nero di StandBy | gli stessi numeri, italiano e francese |

222 test, Debug e Release, revisione indipendente. Widget veri sull'SE con 6.240 passi e il confronto, piccolo e medio (24/12): numero, riga e Slo interi, niente coperto. **Non provato:** widget veri sul Pro Max (solo griglia e anteprima della galleria), StandBy e iPhone veri.

**Per il Designer:** `design/T-056-ritocchi` riporta ancora le misure vecchie del piccolo (47, 69 e Slo w − 52 / 213 / 0,76). Ora: numero 14 + 0,927 × grandezza, riga 22 sotto, Slo w − 47 / 208 / 0,68.

**Punto 2, Developer, 24/12/2026: testi nell'app e guardati nella galleria vera.**

- Preso il foglio del Traduttore (`lang/T-062-testi`, f629b2c), solo quel file: rispetto al nostro cambia una riga. Cataloghi rigenerati con `cataloghi.py`: cambia solo `w.gallery.desc`, dieci lingue, italiano approvato compreso.
- **Limite nel commento:** da 70 a 170 caratteri, misurato: un testo di prova di 170 sta in 4 righe sull'SE, si legge intero e l'anteprima non rimpicciolisce. Vale per le lettere latine; in giapponese, cinese e coreano ce ne stanno circa la metà (stima). La più lunga oggi è lo spagnolo, 119.
- 222 test, Debug e Release; nell'estensione compilata il testo nuovo c'è (controllati italiano, tedesco, giapponese).
- **Galleria vera:** si legge tutta e non copre né l'anteprima né il pulsante, su SE e Pro Max. SE: italiano, spagnolo, tedesco e francese 3 righe, giapponese 2. Pro Max: spagnolo e tedesco 3, italiano, francese e giapponese 2. iOS non la taglia. Le altre lingue sono più corte e non le ho guardate; tranne l'italiano sull'SE, le ho viste con una build di prova con i testi del catalogo e il telefono in italiano.

**Punto 3, Developer, 24/12/2026: «passi» accanto al numero, dal foglio di T-062 (da4787d).**

- Nel catalogo cambiano sette valori: `w.lock.steps` in giapponese, coreano e due cinesi (歩, 걸음, 步, 步) e «還差多少分鐘» in tre testi del cinese tradizionale. Più la nota di contesto di `w.lock.steps`. Il limite di 170 caratteri è rimasto.
- **Widget veri su iPhone, telefono in giapponese e poi in coreano, 6.240 passi:** nel medio e nel blocco schermo rettangolare la parola sta accanto al numero, sulla stessa base, intera e staccata il giusto. Niente coperto.
- 222 test, Debug e Release. **Non provato:** gli stessi widget in cinese, e su SE e Pro Max.
