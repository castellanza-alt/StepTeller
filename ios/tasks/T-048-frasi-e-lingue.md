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
7. **Testi dello store e della privacy in italiano:** `docs/design/T-048-store.md`, **approvati il 24/12**. Traduzione: passo 6 nel dettaglio.
8. **Store:** Novità, descrizione e schermate nuove in dieci lingue. Invio ad Apple solo dopo la prova su TestFlight e un altro sì di William (D-075).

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

**Passo 5, Developer, 24/12/2026**
Fatto: la 2.0 vista schermata per schermata in nove lingue e rifinita. PR in bozza sopra la 79; niente unito, nessuna build. Italiano non toccato. **Nessuna riga torna al Traduttore.**

- **Esempio dell'avviso:** è l'avviso vero (stesso codice, stessi testi); via le due chiavi di prova, `in_attesa.txt` vuoto.
- **Femminile, maschile o senza genere (D-074):** l'app confronta le tre forme nella sua lingua e chiede solo se sono diverse. Resta in italiano, spagnolo, francese e portoghese; in inglese, tedesco,
  giapponese, coreano e cinese spariscono la schermata del primo avvio (sei trattini invece di sette) e la voce in Impostazioni. La scelta già fatta si conserva.
- **Caratteri dei titoli:** rifatti con tutti i segni dei testi, da 289 a 372 per lingua. `FontTests` legge i caratteri e fallisce se ne manca uno (provata con quelli vecchi: 22–34 mancanti per lingua).
- **Voci di iOS:** confrontate con i testi di iOS 27.0. Sbagliato solo il cinese semplificato: ora «隐私与安全».

**Difetti trovati guardando, corretti**
- Nella schermata dell'obiettivo i numeri erano scritti all'italiana in ogni lingua («14.000» anche in inglese). Ora una prova vieta il formato italiano fuori da `Localization.swift`.
- Impostazioni, «Iniziata il»: in tedesco, spagnolo e portoghese finiva in «3 Jok…». Dove non ci sta, il mese si scrive corto.
- Widget: «passi» sottile in giapponese, coreano e cinese; ora nel carattere più pesante di iOS.
- Storico in tedesco: «Schritte» per intero al posto di «Schr.», lo spazio c'è.

**Ritocchi miei a tre traduzioni:** `set.you.note` in inglese e tedesco (lì resta solo il nome: «Stays on this iPhone.», «Bleibt auf diesem iPhone.») e `st.metric.steps` in tedesco.

**Schermate:** `/Volumes/SSD/Temp/NEAT/t048/lingue/`, un foglio per schermata con le nove lingue: `_home1…3`, `_sera`, `_vuoto`, `_p0…7` (primo avvio), `_f-*` (feste e carte), `_storico1…2`, `_imp1…3`, `_w1…3` (widget).
In `lingue-se/` le più strette su iPhone SE in tedesco, francese, spagnolo, portoghese e coreano. Le righe vicine al limite che si vedono nelle schermate ci stanno tutte. Le frasi dei fumetti di Home e Storico, che sono tante,
sono state misurate tutte in ogni lingua: massimo tre righe, anche col 6% di spazio in meno.

**Prove:** 206 test, Debug e Release compilano. Revisione indipendente: quattro rilievi, corretti (l'esempio dell'avviso ora conta i minuti col passo tarato, come l'avviso vero; `screenshots.sh` salta la schermata che
non c'è; un commento e una riga del registro).

**Da sapere**
- Il titolo dei fumetti in coreano è meno nero che nelle altre lingue: iOS non ha un coreano più pesante.
- Il widget si è visto nell'anteprima dell'app, non sulla Home vera: lì i titoli asiatici usano il carattere di iOS, non i nostri.
- Non provato: il testo ingrandito nelle nove lingue, un iPhone vero, una lettura di persone madrelingua.

**Passo 6, Traduttore, 24/12/2026**
Fatto: Novità 2.0, frase in cima e descrizione in nove lingue, nei due fogli e in `store/metadata.json` (generato dallo script); pagina della privacy in italiano e inglese. PR in bozza sopra la 80; niente unito, niente
pubblicato, nessuna build. L'italiano dello store è quello approvato, copiato dal documento. Nome, sottotitolo, parole chiave e Novità delle versioni vecchie non cambiano.

**Lunghezze:** frase in cima al massimo 130 caratteri su 170 (francese); descrizione 1.115 e Novità 635 su 4.000.

**Rilettura:** ogni lingua riletta da capo da un lettore che non aveva visto la prima stesura (tre agenti, non persone di madrelingua). Corretti gli errori veri: in francese «ti dice cosa ti resta da fare» invece di quanto manca;
in giapponese «come cammini» invece di quanto; in coreano la «spinta» era quella di chi strofina la schiena; in cinese «bastano pochi minuti» prometteva troppo; il Jolly «se ne salti uno» sembrava saltare il Jolly.

**Lontane dall'italiano, e perché**
- «NEAT cambia faccia. Si chiama Slo»: il FR dice «Voici Slo» e il JA «le è nata una faccia nuova», perché alla lettera il soggetto non si capiva.
- «Cambia luce»: ES, FR, DE e PT dicono «una luce diversa di giorno, di sera e di notte»; alla lettera sembrava che cambiasse durante il giorno.
- In giapponese Slo è «una tartaruga femmina» (女の子): lì il genere non si vede dal pronome.

**Privacy, cambiato:** le due voci nuove, la data, e la frase su Salute: «NEAT li rilegge quando serve, li elabora sul telefono e ne conserva solo quello che trovi in questo elenco».

**Privacy, correzioni approvate da William il 24/12/2026** («Vanno bene»; tabella al punto 5 di `docs/design/T-048-store.md`): applicate tutte e sei, in italiano come approvate e in inglese. Sono backup, elenco dei dati,
copia in iCloud, notifiche, strada per togliere l'accesso a Salute (una sola, quella dell'app), cosa succede senza accesso. In inglese «Joker» al posto di «Jolly».

**Pagina di supporto, cambiato:** la sezione si chiama «Notifiche». In inglese «Joker», e i nomi delle voci sono quelli dell'app in inglese (prima erano in italiano: «Avvisami la sera», «Streak e Jolly → Come funzionano»).

**Pagina di supporto, correzioni approvate da William il 24/12/2026** («Vanno bene»; tabella al punto 6 di `docs/design/T-048-store.md`): applicate tutte, in italiano parola per parola e in inglese con i nomi
dell'app e di iOS e la frase di Slo del catalogo («I can't see your steps.»). Tolta anche la strada dall'app Salute, come nella privacy.
- In inglese, sul cambio di iPhone: «Your name and, in the languages where it changes the words, how Slo talks to you». L'app in inglese non chiede come rivolgersi (D-074): alla lettera sarebbe stato falso.

**Pagina di supporto, impreciso nella 2.0** (non cambiato)
1. «Dati in Salute: […] guarda se oggi ci sono passi»: Slo dice di non vedere i passi solo se da una settimana non ne arriva nessuno, quindi conta la settimana, non solo oggi.
2. «Le stesse regole sono nell'app»: il Jolly di Natale, ora nell'elenco della pagina, non è tra le regole di «Come funzionano».

**Fuori dalle pagine:** i testi e le immagini degli screenshot dello store sono ancora quelli della 1.x.

**Non provato:** lo store vero e una lettura di persone madrelingua.
## Passo 6 nel dettaglio (Traduttore): store e privacy
Ramo `task/T-048-store` da `origin/task/T-048-rifinitura` (PR #80, cae4940), PR in bozza sopra la #80. L'italiano di `docs/design/T-048-store.md` è approvato: non si cambia.
1. **Novità 2.0, frase in cima, descrizione** in nove lingue: riga nuova `novita.2.0` in `NEAT_novita.xlsx`, righe `store.promo` e `store.description` in `NEAT_store_tradotto.xlsx`; poi `python3 scripts/store_metadata.py`.
   `store/metadata.json` non si scrive a mano. Limiti di Apple: frase in cima 170 caratteri, gli altri 4.000. Nome, sottotitolo e parole chiave non cambiano.
2. Stesse parole dell'app: Slo, traguardo, obiettivo, serie, Jolly e «il tuo solito» come nei cataloghi. Slo è femmina dove la lingua lo dice; chi legge senza genere. Dove l'originale non funziona in una lingua si riscrive tenendo il senso.
3. **Pagina della privacy**, `neat/privacy/index.html`, italiano e inglese: le due voci del punto 4, la frase «I dati di Salute restano in Salute…» resa vera, la data (in alto, tutte e due le lingue). È pubblica: va online solo
   quando il Director unisce in `main`. Se altro nella pagina non è più vero nella 2.0, dirlo nell'Esito, senza cambiarlo.
4. Rilettura da capo di ogni lingua, senza guardare la prima stesura. Riga nel CHANGELOG se la CI la chiede.
5. **Aggiunto il 24/12:** le correzioni del punto 5 di `T-048-store.md`, approvate da William, nella pagina della privacy (`neat/privacy/index.html`) e in quella di supporto (`neat/supporto/index.html`), italiano e inglese.
   L'italiano è quello della tabella. In inglese «Joker», come nell'app. Nella pagina di supporto solo il nome della sezione e del comando; se altro lì non è più vero nella 2.0, nell'Esito.
6. **Aggiunto il 24/12:** le correzioni del punto 6 di `T-048-store.md`, approvate da William, nella pagina di supporto (`neat/supporto/index.html`), italiano e inglese, nella PR #82. In inglese i nomi delle voci sono quelli
   dell'app e di iOS in inglese, e la frase di Slo è quella già tradotta nel catalogo.
7. Nei messaggi dei commit **niente** `[store]`, `[store-prova]`, `[store-invio]`, `[testflight]`.

## Esito
