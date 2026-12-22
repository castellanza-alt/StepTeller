# T-037 — Primo avvio con Slo (schermate ferme)

Designer · ramo `design/T-037-primo-avvio`, aperto da `design/T-036-concetto` (lì ci sono i sorgenti di Slo) · 22/12/2026

## Perché
William ha mandato in chat dieci fotogrammi di un video che mostra il primo avvio di Gentler Streak: «Molto bello e da
replicare.» Poi: «Noi abbiamo il nostro di personaggio, quindi direi di usare Slo. E poi chiaramente prima di questo
deve chiedere nome e genere, così sa se usare il maschile o il femminile.» → D-057.

Si replica **la struttura**, non la grafica: niente fagiolo arancione, niente palme e nuvole loro, niente testi loro.

## Cosa prendere da lì
- È il personaggio che parla, in prima persona; i bottoni sono la risposta di chi legge.
- Un'idea per schermata: titolo corto, una o due righe, un bottone grande in basso.
- La scena resta ferma sotto e cambiano testo ed espressione: sembra una conversazione, non pagine da sfogliare.
- Si spiega con un pezzo vero dell'app e due note scritte a mano.
- I permessi arrivano dopo la presentazione, con il motivo.

## Le schermate
I testi sono una bozza del Director: migliorali, ma restano da approvare da William.
1. **Nome.** «Ciao, sono Slo. E tu?» Campo per il nome, tastiera aperta, «Salta» discreto. Il nome è facoltativo.
2. **Genere.** «Piacere, Marta! Come preferisci che ti parli?» Tre scelte, ognuna con un esempio detto da Slo:
   al maschile («Sei arrivato!»), al femminile («Sei arrivata!»), senza genere («Ce l'hai fatta!»).
3. **La strada.** «Tu cammini, io vado avanti.» La strada della Home (D-053) con una tappa e la bandierina, due note.
4. **Salute.** «Mi fai vedere i tuoi passi?» Solo lettura, i dati non lasciano l'account Apple. Un solo bottone, che
   apre la richiesta di iOS. Non imitare la schermata di sistema con gli interruttori già accesi.
5. **Obiettivo, con i dati veri.** «Di solito fai 6.200 passi. Partiamo da 7.000?» con meno e più. Disegna anche la
   variante **senza dati**: si sceglie e basta, senza dire che il permesso è stato negato (iOS non lo fa sapere).
6. **Promemoria.** «La sera ti dico quanto manca?» Ora modificabile, una notifica d'esempio firmata Slo, «No, grazie».
7. **Si parte.** «Andiamo, Marta?» Slo sulla strada, pronta al primo passo.

Fino alla scelta del genere, e per chi sceglie «senza genere», ogni testo è neutro.
La pagina «Voce» di oggi (parolacce comprese) non c'è: proposta del Director, per il tono morbido di D-049.

## Aspetto
Slo è quella di D-056, presa dall'immagine di William senza ridisegnarla. Rosso e nero (D-051), nessuno stile piatto,
manga o fumetto. Espressioni: ne servono due o tre (bocca chiusa, bocca aperta, felice); se una non viene bene,
meglio una in meno, e scrivilo. Scritte che reggono testi più lunghi del 40% e nomi lunghi.

## Consegna
In `/Volumes/SSD/Temp/NEAT/t037/`, da mostrare in chat sul telefono: un PNG per schermata (formato iPhone, giorno), le
schermate 1, 3 e 7 anche di notte, e un'immagine unica con tutte in fila. Sorgenti in
`docs/design/T-037-primo-avvio/`. Schermate ferme: nessuna animazione, nessun codice dell'app.
Commit e push del ramo, PR in bozza, Esito onesto qui sotto.

**Divieti:** nessuna spesa né crediti; niente `rive login`, `--publish`, `--rev`, `push`, `rive update`; niente sul
disco interno; nessun processo lasciato acceso.

## Esito
### Esito (22/12/2026, Designer)
Sette schermate ferme del primo avvio, con Slo che parla e la strada della Home ferma sotto. Nessuna animazione,
nessun codice dell'app, nessuna spesa.

**Da guardare** (in `/Volumes/SSD/Temp/NEAT/t037/`)
- `primo-avvio-tutte.png`: tutte in fila. Sopra le sette di giorno; sotto 1, 3 e 7 di notte, la 5 senza dati di
  Salute e una prova con nome e testi lunghi.
- Un PNG per schermata (1179 × 2556, iPhone): `1-nome`, `2-genere`, `3-strada`, `4-salute`, `5-obiettivo`,
  `5-obiettivo-senza-dati`, `6-promemoria`, `7-si-parte`, le tre `-notte` e `2-genere-prova-lunghi`.

**Come è fatto**
- Struttura di Gentler Streak: Slo parla in prima persona in alto, un'idea per schermata, un bottone rosso grande in
  basso. Sotto c'è sempre la stessa scena: la strada della Home con la casa, Slo davanti. Cambiano il testo e la posa.
- La 3 spiega la strada con due note scritte a mano: la tappa e la bandierina, cioè l'obiettivo.
- **Salute (4):** un bottone solo, «Va bene», e una nota scritta a mano: poi te lo chiede l'iPhone. Nessuna imitazione
  della schermata di sistema.
- **Obiettivo (5):** con i dati c'è la media vera e la proposta un po' più alta. Senza dati si sceglie e basta, con
  tre scelte rapide, e non si dice che il permesso manca.
- **Promemoria (6):** ora modificabile, una notifica d'esempio firmata Slo, «No, grazie» sotto.
- **Testi:** neutri fino alla scelta del genere. Dopo, nell'esempio con Marta al femminile, «Pronta, Marta?» (7); per
  «senza genere» la 7 direbbe «Si parte, Marta?». La pagina «Voce» non c'è. I testi sono da approvare da William.
- **Prova testi lunghi:** con «Maria Vittoria» e frasi più lunghe del 40% nella 2, tutto sta in pagina, senza tagli.

**Cosa non regge o manca**
- **Espressioni:** Slo ha tre pose (ferma, saluta, braccio alzato), prese dalla scena Rive dell'ottavo giro di T-036
  senza ridisegnarla. **La bocca è sempre la stessa**, il sorriso chiuso dell'immagine di William: bocca aperta e
  «felice» non le ho fatte, perché andrebbero dipinte sopra l'immagine e non verrebbero all'altezza. Le pose «saluta» e
  «braccio alzato» si somigliano.
- Slo è sempre di tre quarti, ferma: non c'è una posa di lato che cammina (il passo di Rive, ripreso fermo, porta con
  sé i segni del terreno).
- Di notte Slo è solo un po' più scura: non c'è una versione dipinta per la notte.
- La tastiera della 1 e la notifica della 6 sono disegnate da me, simili a quelle di iOS ma non uguali.

**Sorgenti** in `docs/design/T-037-primo-avvio/`: `build_avvio.py` (scrive `schermate/*.html`; usa la strada di
`../T-036-concetto/build_strada.py`), `scatta.sh` (Chrome senza finestra), `asset/slo-*.png` (le tre pose). I
fotogrammi di Gentler Streak li ho solo guardati: non sono nel repo. Nessun processo acceso.
