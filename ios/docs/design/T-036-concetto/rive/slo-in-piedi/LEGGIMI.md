# Slo in piedi, animata in Rive (T-036, ottavo giro)

L'immagine di William (`ios/docs/design/riferimenti/slo-tartaruga-in-piedi-william.jpg`, D-056) tagliata in dieci pezzi (più due veli scuri per gli occhi),
completata sotto ogni pezzo e montata in Rive con quattro animazioni e una macchina a stati. Tutto è generato dagli
script di questa cartella: niente è ritoccato a mano, né nei pezzi né nel file Rive.

## Cosa c'è

| File | A cosa serve |
| --- | --- |
| `base.py`, `pittura.py` | strumenti comuni: ritaglio di lavoro, tratti e poligoni ridisegnati, riempimento dei colori |
| `regioni.py`, `maschere.py` | a quale pezzo appartiene ogni pixel; i contorni neri sono i confini |
| `corpo.py`, `dietro.py`, `ombra.py` | ciò che l'immagine non mostra: il corpo sotto testa, braccio e gamba vicini; coda, braccio e gamba lontani sotto il corpo; l'ombra a terra sotto la figura |
| `taglia.py` | taglia i pezzi; i bordi prendono la trasparenza dall'inchiostro misurato pixel per pixel |
| `occhi.py` | stacca i due occhi dalla testa (per il battito di ciglia), ridipinge la pelle sotto e fa i veli `buio_s`/`buio_d`, che scuriscono l'occhio mentre si chiude (riga nera piena, senza riflessi schiacciati) |
| `esporta.py` | scrive i pezzi in `scena/` (WebP senza perdita) e `scena/pezzi.json` (posizioni e perni) |
| `anima.py` | le quattro animazioni, i limiti di ogni giuntura, la macchina a stati |
| `monta.py`, `rml.py` | scrive `scena/scene.rml`, il progetto Rive in formato testo |
| `riprendi.py`, `filma.py` | fotogrammi, video e provini presi dalla scena con la riga di comando di Rive |
| `controlla.py` | controllo automatico: fondo che si vede dentro la figura, scatti tra fotogrammi |
| `posa.py`, `prova_*.py` | prove di posa e fogli ingranditi usati per tarare tagli e limiti |

## Rifare tutto

Serve Python con numpy, pillow, scipy, opencv e scikit-image, e la riga di comando di Rive (`rive`, provata con la 1.8.0).
I file pesanti vanno in `/Volumes/SSD/Temp/NEAT/t036-rive2/` (vedi `TMP` in `base.py`), mai nel repo.

```
python esporta.py            # taglia, ridipinge, scrive i pezzi in scena/
python monta.py              # scrive scena/scene.rml (con `pose` al posto di niente: le pose di prova)
rive scena --verify          # deve dare 0 errori e 0 avvisi
rive scena --once            # scena/build/slo-in-piedi.riv (la cartella build/ resta fuori dal repo)
python filma.py scatta       # tutti i fotogrammi, su bianco e su scuro
python controlla.py buchi    # nessun fondo deve vedersi dentro la figura
python controlla.py salti    # nessuno scatto tra un fotogramma e l'altro
python filma.py video        # un mp4 per animazione e per fondo
```

Non usare `rive login`, `--publish`, `--rev`, `push` né `rive update`: caricano sul conto Rive o cambiano lo strumento.

## Come si comanda

Tavola `Slo`, 1200 × 1560, fondo trasparente. Macchina a stati `Slo`, modello di dati `Slo` con tre ingressi:

| Ingresso | Tipo | Effetto |
| --- | --- | --- |
| `cammina` | interruttore | acceso: `passo` (in posto, col terreno che scorre); spento: `respiro` |
| `saluta` | scatto | `saluto` una volta, poi torna a `respiro` (o a `passo` se `cammina` è acceso) |
| `esulta` | scatto | `esulta` una volta (due salti), poi torna come sopra |

I passaggi tra uno stato e l'altro sfumano in 120-320 millisecondi: tutte le animazioni scrivono gli stessi canali.

## Limiti da rispettare se si aggiungono movimenti

Ogni giuntura regge fino a un certo punto: i valori sono in `LIMITI` (`anima.py`) e `monta.py` rifiuta un'animazione che
li supera. Il braccio lontano, alzandosi, ha un tratto di pochi gradi in cui il suo contorno corre accanto a quello
della guancia: lì non ci si ferma (`sfioro`, sempre in `anima.py`).
