# Primo avvio animato (T-037, secondo giro, D-058)

Le sette schermate del primo avvio in una scena Rive (consegna B): mondo, Slo e interfaccia nella stessa tavola,
con la macchina a stati. **I video si riprendono da Rive** (uno scatto della riga di comando per fotogramma, a 60 al
secondo). Niente è disegnato a mano: tutto esce da questi script. I file pesanti vanno in
`/Volumes/SSD/Temp/NEAT/t037-animato/`, mai nel repo.

| File | A cosa serve |
| --- | --- |
| `mondo.py` | il mondo modellato in Blender (strada, prato, casa, casetta, alberi, cespugli, fiori, panchina, bandierine, colline, nuvole, luna), reso a strati trasparenti in tre luci: giorno, sera (oro e rosa), notte (luna e finestre accese) |
| `atlante.py` | immagini più leggere in memoria: butta i quadretti vuoti, rimpicciolisce quelli lisci, li rimette a posto con una rete di vertici |
| `prova_tocchi.py` | manda «avanti» in ogni fotogramma attorno alla fine delle schermate e controlla che nessun tocco si perda |
| `volto.py` | le parti nuove del volto: testa senza bocca, quattro bocche, occhi chiusi e chiusi felici (il battito passa da aperto a chiuso: ogni posa a metà sembra uno sguardo cattivo) |
| `luci_slo.py` | i pezzi di Slo nelle tre luci (sera: tinta calda; notte: i colori restano i suoi, ombra fredda dal lato opposto alla luna, filo chiaro sul bordo verso la luna e caldo verso la casa), a metà misura |
| `camminata.py` | la camminata di tre quarti, separata: si sostituisce da sola se arriva Slo di profilo |
| `regia_b.py` | cosa succede in ogni fotogramma delle sette schermate: Slo, strada, tastiera, sera, interfaccia; le reazioni comandate dall'app |
| `ui.py` | l'interfaccia a strati (fumetti, campo, scelte, scheda, stepper, notifica, bottoni, note con l'alone crema), scattata da Chrome |
| `rive_avvio.py` | scrive la scena Rive (`scene.rml` e immagini WebP) |
| `riprendi_b.py` | riprende i video dalla scena Rive con gli ingressi della macchina a stati |
| `controlla.py` | fotogrammi distinti, salti tra fotogrammi vicini, fogli di fotogrammi in sequenza |
| `regia.py`, `slo.py`, `film.py`, `prova_rive.py` | la consegna A (composta in Python) e la prima prova di Rive con mondo e Slo |

## La scena Rive

Tavola `PrimoAvvio` 786 × 1704. Macchina a stati `PrimoAvvio`, ingressi nel modello di dati:

| Ingresso | Tipo | A cosa serve |
| --- | --- | --- |
| `gia_utente` | sì/no | chi usa già NEAT: percorso 0, 1 (solo il nome), 2, 3, 7, con cinque trattini. Va dato insieme a `schermata` = 0 |
| `schermata` | numero 0-7 | da quale schermata partire (di suo 1) |
| `avanti` | scatto | passa alla schermata dopo; **dalla 7 fa correre via Slo** |
| `notte` | sì/no | luce di notte (luna, stelle, finestre accese, Slo con la luna sui bordi) |
| `senza_dati` | sì/no | la 5 senza i dati di Salute |
| `esulta`, `annuisce` | scatti | reazioni di Slo (nel video: al più e al meno della 5) |
| `interfaccia` | sì/no | testi e bottoni disegnati nella scena (nell'app sono nativi: no) |

Ogni schermata è un'animazione che parte dove finisce la precedente, poi un ciclo d'attesa (respiro, battito d'occhi).
**La 7 e la corsa (T-039).** La 7 dura 4,4 s: Slo torna sulla strada, esulta e aspetta a x 131, la stessa della Home. Corre solo
con un altro `avanti`: 0,2 s per caricarsi, poi via verso destra. La corsa dura 1,6 s e **lo schermo è libero da 1,45 s dopo il
tocco**. Poi Slo resta fuori e altri `avanti` non fanno niente. Vale anche per la 7 corta di chi usa già NEAT.

Livelli sempre accesi: fiori, stoffa delle bandiere (rete di vertici), stelle, finestre, tre nuvole.

**Testi della schermata 0:** sono tutti in `TESTI_0`, in cima a `ui.py`. Per cambiarli: modificare lì, poi
`python ui.py $T/ui2 annuncio1 annuncio2 bolla0 bolla1b btn_conosci`, `rive_avvio.py` e `rive ... --once`.

**Versione per l'app:** con `--senza-interfaccia` la scena ha gli stessi nomi e ingressi ma niente testi e bottoni
disegnati (nell'app sono nativi): metà della memoria.

## Rifare tutto

Serve Python con numpy, pillow, scipy, opencv; Blender (provato con 5.2), ffmpeg, Google Chrome, `rive`.

```
T=/Volumes/SSD/Temp/NEAT/t037-animato
export PYTHONPATH=../../T-036-concetto/rive/slo-in-piedi
blender -b --factory-startup --python mondo.py -- $T/strati2 giorno
blender -b --factory-startup --python mondo.py -- $T/strati_sera sera
blender -b --factory-startup --python mondo.py -- $T/strati_notte notte
blender -b --factory-startup --python mondo.py -- $T/strati2 giorno tessere     # N E A T della schermata 0
blender -b --factory-startup --python mondo.py -- $T/strati_notte notte tessere
python volto.py $T/volto
python luci_slo.py $T/volto $T/slo
python ui.py $T/ui2
python rive_avvio.py $T $T/rive/avvio
rive $T/rive/avvio --verify && rive $T/rive/avvio --once
python riprendi_b.py $T/rive/avvio $T/primo-avvio-giorno.mp4 giorno      # anche notte-1, notte-3, notte-7, senza-dati-5, zero-uno, tre-sette
python prova_tocchi.py $T/rive/avvio $T/tocchi
python controlla.py distinti $T/primo-avvio-giorno.mp4
```
