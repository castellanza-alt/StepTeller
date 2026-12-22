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

## Secondo giro: tutto nello stile di Slo, tutto animato (22/12/2026)

William sulle schermate ferme: «Mi piace moltissimo. Ma sia chiaro: tutto da fare con lo stile di Slo e tutto animato.
Deve essere come un cartone animato fluidissimo (60 fps).» → D-058. Struttura, ordine e testi restano quelli.

**Il metro di giudizio.** Guardando il video si deve pensare a un cartone animato, non a un'app con una figurina che si
muove. Valgono ancora le sue bocciature: niente pezzi visibili, niente effetto gomma, niente disegno piatto.

**1. Il mondo come Slo.** Casa, colline, panchina, fiori, alberi, strada, bandierina, cielo e nuvole con lo stesso
aspetto della sua immagine: volume morbido, luce dalla stessa parte, contorno nero dello stesso peso, forme gonfie e
tenere. Rosso, nero e crema dominanti. Strada consigliata, da superare se trovi di meglio: modellare gli oggetti in
Blender (è installato, gratis), renderli con luce morbida e contorno, ed esportarli a strati trasparenti per Rive.
Anche campi, bottoni e fumetti di testo devono appartenere a quel mondo, restando leggibili.
Notte: luce sua (luna, finestra accesa), anche su Slo, non la scena di giorno scurita.

**2. Slo che recita.** Parti dalla scena Rive dell'ottavo giro e correggi quello che si vede lì: quando batte gli occhi
la faccia resta vuota; movimenti timidi (braccio solo fino all'orizzontale, gambe di pochi gradi); scheggia tra braccio
lontano e guancia (esulta 45/115, saluto 49/136); bocca sempre uguale. Servono bocca chiusa, aperta e felice, sguardo
che segue campo e bottoni, movimenti più ampi con anticipazione, peso e code (testa, coda, braccia in ritardo).

**3. Tutto si muove, con misura.** La scena non è mai ferma: nuvole, erba, bandierina, luce, profondità quando la
strada scorre. Niente tagli tra le schermate: è una sola scena continua. Cosa fa Slo in ciascuna:
1 entra camminando e saluta; 2 reagisce al nome e alla scelta; 3 la strada scorre fino alla tappa e alla bandierina;
4 si avvicina curiosa; 5 reagisce a più e meno; 6 cala la sera e la finestra si accende; 7 parte verso destra.
Il testo resta sempre leggibile e i bottoni rispondono subito: nessuna animazione fa aspettare chi legge.

**4. 60 fps veri.** Animazione e video a 60 fotogrammi distinti al secondo, non 30 raddoppiati: contali. Tieni leggeri
file e strati e scrivi il peso del `.riv`. La prova su iPhone la farà il Developer: tu non dichiararla fatta.

**Difetti da correggere:** nella 3 la freccia della tappa non arriva alla panchina e il tratteggio tocca «la bandierina».

**Due consegne.**
- **A, prima di fare il resto:** schermate 1, 2 e 3 in un solo video continuo, più un fermo immagine del mondo accanto
  all'immagine di William. Fermati e consegna: William la vede prima che il resto venga costruito.
- **B, dopo il via del Director:** tutte e sette in un video continuo di giorno, 1, 3 e 7 di notte, 5 senza dati.

In `/Volumes/SSD/Temp/NEAT/t037-animato/`, video verticali formato iPhone a 60 fps, H.264, leggeri abbastanza per la
chat (sotto i 25 MB). Sorgenti in `docs/design/T-037-primo-avvio/animato/`, senza file pesanti nel repo.
Prima di consegnare guarda i fotogrammi in sequenza e ingranditi: tagli, buchi, scatti, salti nel ciclo.

**Via alla consegna B (22/12/2026).** William sul video della A: «Sì, avanti». Il mondo e la recitazione restano così;
da correggere, visti dal Director nei fotogrammi:
- **Camminata:** è il punto più debole. Le gambe si spostano di poco e Slo dondola invece di camminare: passo più
  ampio, piede che si alza e si appoggia, peso che passa da una gamba all'altra. Lavora di tre quarti; l'immagine di
  profilo è stata chiesta a William e può arrivare: tieni la camminata separata, così si sostituisce senza rifare il resto.
- **Battito d'occhi:** a metà chiusura gli occhi si schiacciano e sembra arrabbiata. Palpebra che scende, non occhio
  schiacciato; chiusura in pochissimi fotogrammi.
- **Saluto:** il braccio arriva all'orizzontale; se più su non viene pulito, dagli vita con polso e corpo.
- **Salto della 2:** la testa copre «Ce l'hai fatta!». Slo non copre mai testo o bottoni, in nessuna schermata.
- **Scheda della 2:** mentre compare, le nuvole si vedono attraverso le scritte.
- **Nota «una tappa» della 3:** la linea della collina passa dentro la scritta.
- **Colline e prato:** più spenti e semplici di Slo; più volume e un colore meno smorto.
- **Rive:** la A era composta in Python. La B deve girare davvero in Rive (macchina a stati, ingressi per le
  reazioni) e i video si riprendono da lì. Se qualcosa in Rive non regge, dillo e mostra la differenza.

**Correzioni alla consegna B (22/12/2026).** William: «Sì, procedi». Visti dal Director nei fotogrammi:
- **Battito d'occhi, non risolto:** a palpebra a metà Slo ha uno sguardo cattivo (giorno, secondo 20; notte 1, verso il
  secondo 5,7). Il bordo della palpebra è dritto e scende verso il naso. Deve essere un arco che segue l'occhio, più
  alto al centro, oppure si passa da aperto a chiuso senza la posa a metà. Nessun fotogramma deve sembrare arrabbiato.
- **Notte:** Slo è tutta azzurra, pancia compresa, e sembra un altro personaggio. Deve restare chiara, con pancia
  crema, guance e guscio rosso riconoscibili: luna sui bordi e ombre fredde, non una tinta uniforme.
- **Schermata 5:** a 7.500 il bottone dice ancora «Partiamo da 7.000». Il bottone segue il numero.
- **Schermata 3:** la freccia della tappa finisce a destra della panchina, nel prato; deve indicarla.
- Slo resta di tre quarti: l'immagine di profilo non c'è.

Consegna leggera: niente video intero da capo. Un confronto fermo di Slo di giorno e di notte accanto all'immagine di
William, un clip corto del battito a velocità normale e rallentato, le clip di notte 1 e 7, un fermo della 3 e della 5, il
nuovo `.riv`. Non toccare nomi della tavola, della macchina a stati e degli ingressi: li usa T-038.

**Se non arrivi all'altezza** (bocche, posa di lato, oggetti dipinti), non consegnare un ripiego: scrivi nell'Esito
cosa manca e prepara il testo preciso con cui William può farsi generare l'immagine, come ha fatto con Slo.

**Divieti invariati:** nessuna spesa né crediti; niente `rive login`, `--publish`, `--rev`, `push`, `rive update`;
niente sul disco interno; nessun processo lasciato acceso; nessun codice dell'app.

## Esito
