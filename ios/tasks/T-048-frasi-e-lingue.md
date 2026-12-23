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
**Passo 3, Developer, 24/12/2026**
Fatto: neve, cataloghi, prova automatica, foglio per il Traduttore. PR in bozza sopra la 77; niente unito, nessuna build. **L'italiano non è cambiato di una parola** e nessuna frase approvata ha avuto bisogno
di essere cambiata per entrare nei cataloghi.

**Neve** (commit a parte): fiocchi morbidi, senza contorno, più piccoli, tutti dietro Slo. Fermi in `/Volumes/SSD/Temp/NEAT/t048/`: `neve-giorno.png`, `neve-notte.png`.

**Come funziona:** il nucleo sceglie la frase e dà chiave e numeri (`Phrase.swift`); l'app la scrive nella lingua del telefono (`L10n` in `Localization.swift`). I test leggono l'italiano dagli stessi cataloghi,
anche su Linux. Spiegato nel README, sezione «Lingue».

**Per il Traduttore:** `localizzazione/NEAT_2.0_testi_nuovi.xlsx`. 265 righe (210 testi, molti con singolare e plurale), circa 1.600 parole. Tre fogli: istruzioni; testi; «Da ricontrollare», 22 traduzioni
vecchie riusate con l'italiano ritoccato («streak» → «serie», maiuscole → minuscole). Compilato il foglio: `python3 scripts/cataloghi.py`, e si tolgono da `localizzazione/in_attesa.txt` gli ID tradotti.
**Finché non è tradotto, le altre lingue sono metà e metà:** nuovo in italiano, vecchio nella loro lingua (`testi-inglese-a-meta.png`). Prima di pubblicare, `in_attesa.txt` deve essere vuoto.

**Prova automatica** (`TextsTests`): fallisce se una parola mostrata è scritta nel codice, se una chiave non esiste o non si usa, se manca una lingua, se segnaposto, plurali o parti in rosso non tornano. Provata
rimettendo «Indietro» nel codice e togliendo una chiave dall'attesa: fallisce.

**Scelte mie**
- Quattro parole restano accanto a un numero disegnato a parte («4.200 PASSI», «22 giorni»): il numero viene sempre prima, in tutte le lingue.
- L'ora nell'anteprima dell'avviso e i nomi dei giorni seguono il telefono; in italiano sono come prima.
- VoiceOver dice prima il conto e poi serie e Jolly, in due frasi, invece di una frase incollata. Nel widget, con un passo solo, ora legge «1 passo», non «1 passi».

**Prove:** 202 test; Debug e Release compilano; schermate in italiano, inglese e giapponese (`testi-app`, `testi-primo-avvio`, `testi-feste`); VoiceOver letto su festa, Home e Storico. Revisione indipendente: 3,6 milioni
di frasi confrontate tra il nucleo vecchio e il nuovo, nessuna diversa. Sei difetti trovati e corretti: due buchi nella prova automatica; «Jolly» senza plurale; un'abbreviazione tedesca nello Storico; un titolo letto
attaccato in giapponese; una nota sul portoghese.

**Da sapere**
- **Permesso di Salute:** il testo è cambiato con la 2.0, ma nelle nove lingue c'è ancora quello della 1.x. È nel foglio, da rifare.
- **Caratteri giapponesi, coreani e cinesi:** quelli dei titoli contengono solo i segni dei testi vecchi. Dopo la traduzione vanno rifatti, se no i segni nuovi escono col carattere di iOS.
- Le righe della voce cattiva restano nel foglio vecchio, com'erano; non entrano nei cataloghi perché la 2.0 non le usa.
- Non provato: Linux (lo fa la CI della PR), un iPhone vero, la carta «Ci ha pensato un Jolly» a schermo (la frase è coperta dai test), la lunghezza delle altre lingue: si vede solo a traduzione fatta.

**Passo 4, Traduttore, 24/12/2026**
Fatto: 263 righe su 265 in nove lingue; restano in attesa solo i due esempi dell'avviso. PR in bozza sopra la 78; niente unito, nessuna build. Italiano non toccato.
`cataloghi.py` passa e `in_attesa.txt` ha solo quelle due righe. Le 22 di «Da ricontrollare» vanno bene com'erano.

**Rilettura:** ogni lingua riletta riga per riga da un lettore che non aveva visto la prima stesura (tre agenti, non persone di madrelingua). Corretti una sessantina di punti: errori veri («até 10 minutos» in portoghese
diceva il contrario), frasi tradotte alla lettera e modi di dire solo spagnoli.

**Le più lontane dall'italiano, e perché**
- `jolly.used` («Ci ha pensato un Jolly»): alla lettera non esiste. EN «A Joker had your back», ES «Un Comodín al rescate», FR «Un Joker a assuré», DE «ha aiutato», JA e KO «ha protetto», ZH «ha dato una mano».
- `slo.shout`: gridato, massimo 14 lettere. EN «We made it!», FR «On y est !», DE «Geschafft!», JA «ゴール！».
- `slo.done`: un complimento che vale per tutti («Well done», «Muy bien», «Bravo»), uguale nelle tre forme.
- `slo.touch.step`: EN «You take a step, I take a step», FR «Tu fais un pas, moi aussi»; alla lettera sembrava di spartirsi qualcosa.
- `slo.ahead` in JA («buon passo») e ZH («sei avanti sui tempi»): «davanti» lì vuole un avversario.
- «Te ne restano 2»: in EN, ES, DE e PT c'è il nome del Jolly, se no sembrano giorni.
- `jolly.used.day` in DE e PT: senza «Domenica» dentro la frase, per la forma della data di iOS.
- `slo.risk.jolly` in JA e KO: «anche se ti fermi qui», più naturale di «se».
- `party.steps` in JA e KO: «6.500 passi / traguardo 6.000»; «6.500 su 6.000» lì non ha senso.
- `first.meet`: EN «Get to know Slo», DE «Slo kennenlernen»; «Let's meet» è darsi appuntamento.

**Vicine al limite** (da guardare per prime nelle schermate)
- DE: `road.three` (22 su 22), `road.quarter`, `jolly.gift` (12 su 12), `first.skip` (12 su 12), `first.address`, `first.goal.usual`, `p.health.widget` (193 su 200).
- FR: `first.goal.usual` (30 su 30, 31 se la media supera 9.999), `first.meet` (20 su 20), `road.three`, `n.unknown`, `set.pace`.
- PT: `first.goal.usual` (come il francese), `history.title` (20 su 20), `road.three`. ES: `first.address`. EN: `road.three.near`.
- JA, KO e ZH: oltre la metà del limite, che è solo una stima, `party.thanks`, `history.value.*`, `first.goal.start`, `first.ready.*.name` con nomi lunghi; in KO anche `party.steps`, `history.missed.*`, `first.new`,
  `first.goal.usual`.

**Da decidere**
- In EN, DE, JA, KO e ZH la scelta femminile, maschile o neutro **non cambia nessun testo**, e i tre esempi del primo avvio sono uguali: lì la domanda e la voce in Impostazioni si potrebbero nascondere.
- In America Latina iOS chiama l'app «Configuración», non «Ajustes». Con un solo spagnolo resta «Ajustes», come già nella 1.x.

**Non provato:** le schermate nelle nove lingue (passo 5) e una lettura di persone madrelingua. I percorsi di iOS (`home.health.path`) sono scritti a memoria, non controllati su un telefono.
