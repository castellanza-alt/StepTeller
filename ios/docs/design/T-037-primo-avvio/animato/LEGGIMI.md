# Primo avvio animato (T-037, secondo giro, D-058)

Schermate 1-3 in un solo video continuo a 60 fotogrammi al secondo (consegna A). Niente è disegnato a mano: tutto
esce da questi script. I file pesanti vanno in `/Volumes/SSD/Temp/NEAT/t037-animato/`, mai nel repo.

| File | A cosa serve |
| --- | --- |
| `mondo.py` | il mondo modellato in Blender (strada, prato, casa, alberi, cespugli, fiori, panchina, bandierine, colline, nuvole), reso a strati trasparenti: luce dall'alto a sinistra come su Slo, colore morbido a poche tinte, contorno nero Freestyle dello stesso peso del suo |
| `volto.py` | le parti nuove del volto: testa senza bocca, bocca chiusa (quella di William, staccata), bocca che parla, aperta e felice, occhi chiusi e chiusi felici |
| `slo.py` | Slo montato dai pezzi dell'ottavo giro di T-036 (`../../T-036-concetto/rive/slo-in-piedi/scena`) con gli stessi perni e le stesse trasformazioni di Rive, più sguardo, bocca e occhi chiusi |
| `regia.py` | cosa succede in ogni fotogramma: Slo (camminata e corsetta coi piedi fermi sul terreno, saluto, salto, sguardo, bocca, battiti), scorrimento della strada, tastiera |
| `ui.py` | l'interfaccia a strati (fumetti, campo, scelte, bottoni, note scritte a mano, tastiera), scattata da Chrome senza finestra |
| `film.py` | compone ogni fotogramma (cielo, nuvole, colline con parallasse, primo piano, fiori che dondolano, bandiere che ondeggiano, Slo, interfaccia) e lo passa a ffmpeg |
| `controlla.py` | fotogrammi distinti, salti tra fotogrammi vicini, fogli di fotogrammi in sequenza |

## Rifare tutto

Serve Python con numpy, pillow, scipy, opencv; Blender (provato con 5.2), ffmpeg, Google Chrome.

```
T=/Volumes/SSD/Temp/NEAT/t037-animato
blender -b --factory-startup --python mondo.py -- $T/strati giorno
python volto.py $T/volto
python ui.py $T/ui
python film.py $T/strati $T/volto $T/ui $T/primo-avvio-123.mp4
python controlla.py distinti $T/primo-avvio-123.mp4
```

## Verso Rive

Gli strati del mondo (`strati/*.png` con `strati.json`: posizione a scorrimento zero e quanto scorre) e le parti
del volto (`volto/*.png` con `volto.json`: centri in coordinate del ritaglio di Slo) sono già pezzi da mettere in
Rive; i canali di `regia.py` sono quelli di `anima.py` più `occhi.ap`, `bocca.forma` e lo sguardo. Il video di
questa consegna non passa da Rive: la scena Rive del primo avvio non è ancora montata.
