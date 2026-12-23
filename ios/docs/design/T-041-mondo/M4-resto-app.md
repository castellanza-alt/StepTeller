# T-041 M4 · Il mondo illustrato nel resto dell'app (Designer, 23/12/2026)

**Approvati da William il 23/12 (D-065).** Specifica in sei pezzi, tutti pronti, nell'ordine in cui conviene costruirli:

| | Specifica | Immagini definitive (`t041/m4/consegna/`) |
| --- | --- | --- |
| 1 | `M4-1-pulsante.md` | nessuna |
| 2 | `M4-2-feste.md` | nessuna |
| 3 | `M4-3-storico.md` | `pagine/storico-*` |
| 4 | `M4-4-impostazioni.md` | `pagine/impostazioni-*` |
| 5 | `M4-5-primo-avvio.md` | nessuna |
| 6 | `M4-6-widget.md` | `widget/`, 30 fondali |

**Dove i pezzi e questo foglio non vanno d'accordo, valgono i pezzi.** Cambia rispetto ai fermi approvati: nel primo avvio Slo sta a x 158 e non 124, perché lì finisce l'entrata;
nello Storico il giorno scelto ha la targhetta rossa; nel widget medio il fondale segue l'ultima tappa raggiunta.

**I fermi.** 14 immagini su 393 × 852 in `/Volumes/SSD/Temp/NEAT/t041/m4/`; tutte insieme in `M4-tutto.png`.
Solo immagini che avevamo già e disegno vettoriale: niente crediti, niente acquisti. Nessun testo nuovo, nessun nome di posto.

## Un pulsante solo (`1-pulsante`)
**Una targa rossa a quattro angoli storti**, come il titolo della Home: bordo nero, retino in basso, ombra nera dura, due schizzi d'inchiostro.
Vale in tutta l'app e **sostituisce la pillola e il guscio** (il guscio l'aveva scelto William, D-061: serve il suo sì).
- 345 × 58 a 24 dai lati, ombra 6; tutta l'area si tocca. Angoli: (5, 6) (347, 0) (334, 55) (−4, 59).
- Scritta in Anton 27, maiuscola, bianca con bordo nero; si stringe da sola per le lingue lunghe.
- **Premuto:** scende di 5 sull'ombra e si scurisce. **Spento:** grigio, senza ombra né schizzi. **Secondario:** la stessa, color carta.
- **Testo grande:** stessa forma, più alta, SF Rounded senza maiuscole e senza retino.

Nelle pagine da leggere la stessa forma, piccola, segna la voce scelta (Settimana, Passi, Tema).

## Schermate
| Fermo | Idea |
| --- | --- |
| `2-festa-obiettivo-giorno`, `-notte` | È la Home che esplode: il numero resta dov'era, al posto della strada arriva il pulsante. Il vuoto verde non c'è più |
| `3-jolly-guadagnato`, `-usato`, `-regalo` | Stesso disegno: la carta al posto della bandiera, una didascalia al posto del numero. «Usato» è calmo: niente raggi né coriandoli. «Regalo» ha il fiocco |
| `4-storico-giorno`, `-giorno-giu`, `-notte` | I giorni stanno sulla strada a onde della Home e scorrono col dito. Bandierina rossa presa, bianca floscia non presa, carta per il Jolly, Slo per oggi |
| `5-impostazioni-giorno`, `-giorno-giu` | Fumetto solo nella testata. Sotto, fondo crema, schede dritte, carattere di sistema |
| `6-primo-avvio-chi-aggiorna`, `-obiettivo` | Slo e fumetto nel mondo, comandi sul prato. L'entrata in primo piano resta com'è (D-061) |
| `7-widget` | Piccolo: numero, Slo e barra. Medio: la Home in piccolo, con la strada a onde. Anche sera, presa e senza dati |

## Regole
- **Anton** solo per titoli, numeri e pulsanti. Tutto ciò che si legge resta in SF Rounded, dritto.
- **Inclinato** solo ciò che si guarda; schede, righe e comandi sono dritti.
- Pagine: fondo `#FFF6E3` di giorno, `#1B2C50` di notte; schede con angolo 12, bordo 2,6, ombra 3.
- In fondo alle pagine il contenuto sfuma, così la barra di iOS non copre una scritta.

**Contrasti misurati.** Bianco sul pulsante da 4,0 in alto a 5,5 in basso, più il bordo nero; voce scelta 5,8; note su crema 6,5; rosso su carta 5,7
di giorno e 4,9 di notte; giorni sul prato 6,0 e 12,3 di notte; titoli di notte 12,5. Pulsante spento 3,3, voluto.

## Deciso (Director, 23/12/2026)
1. **Pezzo 2:** il Jolly guadagnato oggi si mostra **dopo** la festa della bandierina che l'ha fatto vincere.
2. **Pezzo 5:** la nota a mano «poi te lo chiede l'iPhone» **si toglie**, come nei fermi.
3. Vanno bene i cambi rispetto ai primi fermi: Slo a x 158 nel primo avvio, fondale del widget sull'ultima tappa raggiunta.

## Non provato
Niente nell'app, in nessuno dei sei pezzi. Altre lingue: misurato solo il tedesco delle feste. I dati dei fermi sono di esempio.

Sorgenti: `m4.py` (forme, pulsante), `m4_feste.py`, `m4_pezzi.py` (Storico, Impostazioni), `m4_avvio.py`, `m4_widget.py`, `m4_widget_fermi.py`; `m4_pagine.py` ha i primi fermi approvati.
