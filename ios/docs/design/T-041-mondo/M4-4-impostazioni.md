# T-041 M4 · Pezzo 4: Impostazioni

**Per il Developer. Pronto da costruire dopo il pezzo 3**, da cui prende pagina, schede e voci. Cambia solo l'aspetto di `SettingsView`: righe, ordine, testi e azioni restano.
Fermi `5-impostazioni-*` in `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/`. **Immagini definitive in `consegna/pagine/`:** `impostazioni-giorno|sera|notte`, WebP.

**L'idea:** il fumetto sta solo nella testata. Sotto si legge e si sceglie: schede dritte, carattere di sistema, niente inclinato tranne la voce scelta.

## 1. Testata, da y 0 a 136
Come nello Storico: paesaggio 440 × 142 centrato, fondo a y 138, ombra dietro l'ora, tondo indietro (38, 82), targa oro «Impostazioni» a (72, 60).
Chiude il bordo bianco e nero da (0, 133) a (L, 119); sotto comincia subito il fondo pagina, senza prato. Con la zona sicura si sposta come nello Storico (SE: 30 più su).
La testata **scorre via** con la pagina, come oggi.

## 2. Righe e comandi
Prima sezione a y 128. Schede e colori del pezzo 3.

| Pezzo | Come |
| --- | --- |
| Riga | alta almeno 51, margini 15, SF Rounded 17 `semibold`; valore a destra `bold`. Fra le righe tratteggio 2 al 20% |
| Titolo di sezione | 20 `heavy`; sottotitolo («Come mi rivolgo a te») 16 `bold` |
| Nota sotto la scheda | 14 `medium`, `#5F584C`; di notte `#C3CBE2` |
| Scelta | tondo bianco 26 col bordo 2,8; scelto: punto rosso 12 e scritta `heavy` |
| − e + | tondi 42 in aree 48, ombra 3,5; numero **Anton 42**, sotto 14 `bold`. Il numero resta un campo: toccandolo si scrive |
| Interruttore | 52 × 29, **angolo 9 e non più pillola**, bordo 2,8, levetta quadrata 23. Acceso: rosso con la spunta bianca. Spento: `#E9DFCB` (notte `#C9BBA0`). La spunta serve a chi non vede il colore |
| Ora | il selettore di iOS, su fondo `#E9DFCB` angolo 8. Con l'avviso spento la riga va al 40% e non si tocca, come oggi |
| Tema, Unità | voci del pezzo 3 |
| «Come funzionano» | si apre dentro la scheda in 0,25 s; ogni regola ha un segno rosso a quattro angoli |
| Esporta, Importa, Privacy, Supporto | riga con il simbolo a destra |
| «fatto» sopra la tastiera | targa di carta del pulsante (pezzo 1), alta 44, Anton 19 |

Gli avvisi di sistema (importazione) restano di iOS.

## 3. Notte e sera
- **Notte** (`-notte`, `-notte-giu`): pagina `#1B2C50`, schede sfumate `#EFE4CF` → `#DCCDB1`, titoli `#FFF3DA`. Tondi e levette restano bianchi. Rosso su carta `#A8120C`.
- **Sera** (`-sera`): cambia solo il paesaggio. La pagina è quella del giorno.
- Se si cambia il **Tema** qui, tutta la pagina passa da una luce all'altra in 0,3 s, senza tornare in cima.

## 4. Telefoni, testo grande, accessibilità
- **SE e Pro Max:** stesse misure, schede larghe L − 32 (`-SE`, `-ProMax`).
- **Da AX1** (`-testo-grande`, `-giu`): nome e valore su due righe, voci in colonna coi pallini. − e + restano 48; se il numero non ci sta fra i due, si stringe fino a 0,7. Interruttore a destra, centrato sulla riga.
- **Riduci movimento:** interruttori, voci e regole cambiano in dissolvenza 0,2 s. **Aumenta contrasto:** tratteggi pieni al 50%.
- **VoiceOver:** come oggi; `accessibilityRepresentation` degli interruttori resta.
- **Contrasti:** note 6,5 di giorno e 8,5 di notte; voce scelta 5,8; titoli di notte 12,5; sottotitoli su carta almeno 6,4.

## 5. Non provato
Niente nell'app: tastiera, selettore dell'ora e cambio di tema dal vivo vanno guardati lì. **Nessun testo nuovo.** Sorgente: `m4_pezzi.py`.
