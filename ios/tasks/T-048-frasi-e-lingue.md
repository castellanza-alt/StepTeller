# T-048 · Frasi definitive e dieci lingue

Director, 23/12/2026. **Director** (testi), **Developer** (cataloghi), **Traduttore** (9 lingue), poi QA. Decisione: D-071.

**William:** «Dobbiamo poi decidere un attimo quali frasi dice, perché non sono sempre convinto delle frasi che abbiamo messo e poi dovremo ritradurre tutto per poter pubblicare sullo store e non
abbiamo tanto tempo.»

## Com'è adesso (contato su 9639d9d)
I testi nuovi della 2.0 sono scritti in italiano dentro il codice: circa 130, circa 900 parole. **In ogni altra lingua oggi si vede l'italiano.** Una cinquantina di testi di Impostazioni, grafici e widget
sta già nei cataloghi in dieci lingue e si riusa. La voce cattiva non si traduce né si tocca.

## Passi
1. **Frasi della Home:** 1–23 approvate il 23/12 (`docs/design/T-048-testi.md`); 24–28 e l'avviso della sera pure (T-049).
2. **Resto dei testi** mai approvati (altre notifiche, carte, Storico): tabella A–H in `T-048-testi.md`, **approvata il 23/12**. L'italiano è completo.
3. **Developer, dopo T-047 e T-049:** tutti i testi nei cataloghi, con plurali e parti in rosso, prova che nessun testo mostrato resti fuori. Non dipende dalle parole definitive. Togliere le chiavi non più usate.
4. **Traduttore, solo sui testi approvati:** 9 lingue, forme col genere dove la lingua le chiede, limiti di lunghezza del fumetto e delle targhe.
5. **Icona:** quella nuova, il volto di Slo (D-066). William, 23/12: «ricordati di usare l'icona nuova». Controllata nel ramo di T-045: file identici all'approvata, anche nell'anteprima dell'avviso;
   nessuna icona vecchia rimasta. Da ricontrollare in ogni build e nelle immagini dello store.
6. **Pagina della privacy** (`neat/privacy/index.html`, italiano e inglese), prima di pubblicare la 2.0: oggi dice che i dati di Salute restano solo in Salute. Con la 2.0 sul telefono restano anche i passi
   ora per ora degli ultimi 56 giorni (T-049), il nome e come rivolgersi. Testo al Director, poi a William: è una pagina pubblica.
7. **Testi dello store e della privacy in italiano:** `docs/design/T-048-store.md`, mandati a William il 24/12.
8. **Store:** Novità, descrizione e schermate nuove in dieci lingue. Invio ad Apple solo col sì di William.

## Passo 3 nel dettaglio (Developer)
Ramo `task/T-048-cataloghi` da `task/T-049-solito`, PR in bozza sopra la #77.
1. **Prima, un commit a parte, la neve:** come nel video del Designer (`/Volumes/SSD/Temp/NEAT/t046/T-046-home-giorno.mp4`). Fiocchi morbidi, senza contorno, più piccoli; nessuno davanti a Slo: in
   `t049/avanti.png` uno le sta sulla fronte come una macchia. Correzione del Director: «alcuni davanti» di T-047 non vale più.
2. **Tutti i testi mostrati** nei cataloghi, italiano compreso, anche VoiceOver, notifiche, widget e primo avvio. Una frase è una voce sola: niente pezzi incollati («siamo» + «a metà»), perché in altre lingue
   l'ordine cambia. Plurali con le regole del catalogo. Tre forme (f, m, n) dove servono. Parti in rosso segnate dentro la frase. I test su Linux devono continuare a girare.
3. **Una prova automatica** che fallisce se un testo mostrato resta fuori o manca in una lingua.
4. **Per il Traduttore, un file unico** in `localizzazione/`: chiave, italiano, dove appare, segnaposto, spazio massimo, plurali, forme col genere. Solo i testi nuovi: quelli già tradotti si riusano.
5. La voce cattiva non si tocca.

## Passo 4 nel dettaglio (Traduttore)
Ramo `task/T-048-lingue` da `origin/task/T-048-cataloghi` (PR #78, ec7e619), PR in bozza sopra la #78. L'italiano del foglio è approvato: non si cambia.
1. `localizzazione/NEAT_2.0_testi_nuovi.xlsx`: 265 righe in nove lingue, più le 22 di «Da ricontrollare». Glossario e tono come in `GLOSSARIO.md`, col suo aggiornamento (Slo, traguardo, avanti e indietro rispetto al solito).
2. **Slo è femmina** in ogni lingua che lo dice («Io sono pronta»). Chi legge ha tre forme: f, m, n; la n non deve far capire nessun genere.
3. Frasi da fumetto: corte, parlate, come le direbbe chi è nato in quella lingua. Se una traduzione fedele suona da manuale, si riscrive tenendo il senso.
4. **Saltare** `first.reminder.example` e `first.reminder.example.name`: l'esempio nel primo avvio deve essere uguale all'avviso vero, approvato il 23/12 («Dai, ti mancano 1.800 passi» · «Bastano 18 minuti.»),
   e userà quei testi. Lo cambia il Developer dopo le traduzioni.
5. Poi `python3 scripts/cataloghi.py`, `in_attesa.txt` con solo quelle due righe, `swift test`. Rilettura finale di ogni lingua, fatta da capo e senza guardare la prima stesura.
6. In Esito: le frasi più lontane dall'italiano con il perché, e quelle vicine al limite di lunghezza.

## Passo 5 nel dettaglio (Developer, dopo il 4)
Ramo `task/T-048-rifinitura` da `origin/task/T-048-lingue` (PR #79, 0778b03), PR in bozza sopra la #79.
1. Esempio dell'avviso nel primo avvio uguale a quello vero, con gli stessi testi; via le due chiavi `first.reminder.example*`; `in_attesa.txt` vuoto.
2. La scelta f, m, n nascosta dove non cambia nulla (D-074), decisa dalla lingua dell'app e non da un elenco sparso nel codice; il primo avvio salta quella schermata e il conto delle schermate torna.
3. Caratteri dei titoli rifatti per giapponese, coreano e cinesi, con tutti i segni nuovi; prova automatica che nessun segno manchi.
4. Schermate nelle nove lingue: Home, primo avvio, festa, carta del Jolly, Storico, Impostazioni, widget. Prima le righe che il Traduttore segna vicine al limite. Se un testo non ci sta, si adatta lo spazio;
   se non basta, la riga torna al Traduttore: niente testi tagliati né rimpiccioliti fino a non leggersi.
5. `home.health.path`: controllare sul simulatore i nomi veri delle voci di iOS in ogni lingua.

## Esito
