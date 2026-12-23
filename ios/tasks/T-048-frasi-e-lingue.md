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
7. **Store:** Novità, descrizione e schermate nuove in dieci lingue. Invio ad Apple solo col sì di William.

## Passo 3 nel dettaglio (Developer)
Ramo `task/T-048-cataloghi` da `task/T-049-solito`, PR in bozza sopra la #77.
1. **Prima, un commit a parte, la neve:** come nel video del Designer (`/Volumes/SSD/Temp/NEAT/t046/T-046-home-giorno.mp4`). Fiocchi morbidi, senza contorno, più piccoli; nessuno davanti a Slo: in
   `t049/avanti.png` uno le sta sulla fronte come una macchia. Correzione del Director: «alcuni davanti» di T-047 non vale più.
2. **Tutti i testi mostrati** nei cataloghi, italiano compreso, anche VoiceOver, notifiche, widget e primo avvio. Una frase è una voce sola: niente pezzi incollati («siamo» + «a metà»), perché in altre lingue
   l'ordine cambia. Plurali con le regole del catalogo. Tre forme (f, m, n) dove servono. Parti in rosso segnate dentro la frase. I test su Linux devono continuare a girare.
3. **Una prova automatica** che fallisce se un testo mostrato resta fuori o manca in una lingua.
4. **Per il Traduttore, un file unico** in `localizzazione/`: chiave, italiano, dove appare, segnaposto, spazio massimo, plurali, forme col genere. Solo i testi nuovi: quelli già tradotti si riusano.
5. La voce cattiva non si tocca.

## Esito
