# T-036 — NEAT 2.0, l'app ripensata attorno a Slo (concetto)

Ruolo: **Designer**. Ramo `design/T-036-concetto`, worktree `/Volumes/SSD/Developer/neat-design`. Decisione: D-052.

## Perché
Vedendo Slo montata sulla Home di oggi, William: «No aspetta. L'interfaccia della app deve cambiare RADICALMENTE.
Ora deve cambiare proprio TUTTO. Niente piedi in primo piano. Lo slider dei passi via, sarà SLO a comunicare
all'utente queste info quando entra o tramite notifica. Devi proprio riconcettualizzare tutto.»
La 1.x è un cruscotto: numeri enormi, gamba in parallasse, manopola della velocità. La 2.0 è un **personaggio**: apri
l'app e c'è Slo, che ti dice com'è andata e cosa manca. L'ambizione dichiarata da William: un'app che potrebbe vincere
i premi di design dell'App Store.

## Cosa resta fermo
- **Slo**, la lumaca: rosso e nero (D-051), super deformed e tenera, base il sesto giro di T-035
  (`r6-lumaca-manga.jpg`, corpo bianco), animata con Rive. Cresce e decresce in cinque stadi con i passi (D-050).
- Tono morbido, mai senso di colpa (D-049). Nessuna parola che dia un genere a chi legge.
- I dati che l'app sa già calcolare: passi di oggi e obiettivo, minuti e chilometri che mancano, streak, Jolly,
  storico. Salute in sola lettura, niente rete, niente account.
- Notifiche durante il giorno (il «ritmo della giornata» di D-049).

## Cosa esce
- Gamba e scarpa in primo piano, parallasse, prospettive estreme come elemento portante.
- La manopola della velocità sulla Home. (Se la velocità del tapis roulant serve ancora, dove va o se si toglie è da
  proporre: dillo tu.)
- I numeri giganti come protagonisti: i numeri li **dice Slo** (fumetto, voce scritta, notifica). Possono restare in
  piccolo dove servono per controllare, ma non sono il centro.

## Cosa fare
1. **Due o tre concetti diversi tra loro**, non varianti di colore. Per ognuno: l'idea in tre righe e come cambia il
   rapporto con l'utente (per esempio: Slo in una stanza che si arreda; Slo su una strada che si allunga durante il
   giorno; Slo a tutto schermo come in una chat). Inventa tu; questi sono solo esempi.
2. Per ogni concetto, le schermate chiave, **a grandezza iPhone**:
   - apertura dell'app di mattina, a metà giornata indietro, a obiettivo raggiunto, di sera (cosa dice Slo, come);
   - storico (come si vede la crescita di Slo e i giorni passati);
   - impostazioni (cosa resta: obiettivo, orari delle notifiche, …);
   - tre notifiche sul blocco schermo con Slo;
   - widget piccolo e medio.
3. **Primo avvio** (in uno solo dei concetti, il tuo preferito): come si incontra Slo, il permesso di Salute, l'uovo
   o lo stadio 1.
4. Di' quale consigli e perché in due righe; segna cosa costa di più da costruire (al Developer chiederemo le stime).

## Come consegnare (regola di William)
Immagini singole per la chat, una per schermata, con i percorsi nel ramo; più una pagina unica che si apre
direttamente sul confronto. Niente «apri la tela, vai alla tavola 2».

## Non fare
- Niente codice dell'app, niente unioni. Niente testi definitivi: le frasi di Slo sono esempi di tono, in italiano.
- Spesa: 8 crediti del generatore rimasti, nessun acquisto (D-035). Le schermate componile senza generatore (HTML o
  SwiftUI di prova, con l'immagine di Slo del sesto giro); i crediti solo se servono pose nuove di Slo, e dimmelo prima.
- File pesanti in `/Volumes/SSD/Temp/NEAT/`, cancellati alla fine; nessun simulatore lasciato acceso.

## Esito
