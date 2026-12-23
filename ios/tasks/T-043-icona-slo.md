# T-043 · Proposte per l'icona della 2.0

Director, 23/12/2026. **Designer**, dopo i pezzi 1 e 2 della specifica M4 (T-041). Poi William sceglie, poi il Developer.

**William:** «Ottimo. Poi mi fai delle proposte per l'icona?»

## Da dove si parte
La build di prova ha già un'icona provvisoria: Slo su un verde che sfuma, coi colori del vecchio mondo (`App/AppIcon.icon` sul ramo dell'app). Con la Home nuova
stona. Dell'icona di Natale William aveva detto: «non è bella, troppo confusa» (18/11). Quindi: **un soggetto solo, pochi colori, si capisce da piccola.**

## La direzione la dà William (23/12, due immagini: «Una cosa così»)
Stanno in `/Volumes/SSD/Temp/NEAT/t043/rif/`, fuori dal repo. Superano le quattro strade che avevo scritto prima (muso, spunta, mondo, simbolo).
1. `william-1-cammina.png`: Slo di profilo, a figura intera, sale su una roccia col piede alzato e la suola in vista; cielo blu con le nuvole.
2. `william-2-muso.png`: il muso enorme di tre quarti, occhio stretto e deciso, linee di velocità su blu notte; il guscio si vede appena.

In comune: contorno nero molto grosso, crema, rosso e blu, retino a puntini, occhio a fessura, guancia rossa, sorriso appena accennato. **Aria decisa e calma**,
non tenera. È l'espressione dell'icona: nell'app Slo resta quella di oggi (D-062).

Provate da piccole dal Director (`rif/piccole.png`): la 1 si capisce anche a 58 punti, tartaruga che cammina, ma cielo, erba e roccia hanno troppi dettagli; la 2
colpisce di più, ma da piccola il guscio sparisce e può sembrare un uovo, e la bocca finisce sul bordo.

## Che cosa serve
Tre proposte ridisegnate da noi in quello stile, vicine agli esempi:
- **A. Cammina:** la 1 con lo sfondo ridotto a cielo, una nuvola e un pezzo di roccia. Slo più grande.
- **B. Muso:** la 2 col guscio ben visibile e la bocca dentro la zona sicura.
- **C. Insieme:** testa grande della 2, guscio e piede alzato della 1, linee di velocità.

Di quella consigliata anche una versione **con le ciglia** (D-055): negli esempi non ci sono, la scelta è di William.

## Regole
- Forme piene disegnate da noi, a vettori: gli esempi fanno da guida, non si ricalcano i loro difetti (angoli arrotondati, bordo bianco, grana).
- Slo deve restare Slo: niente che ricordi personaggi di altri.
- Niente crediti, niente acquisti (D-035). Niente scritte dentro l'icona.
- Ognuna nelle versioni di iOS: chiara, scura, colorata e trasparente. In colorata e trasparente deve restare riconoscibile.
- Pensata a livelli per Icon Composer; soggetto dentro la zona sicura, niente bordi o angoli disegnati.
- L'icona di Natale (`AppIconNatale`) non si tocca qui: dopo la scelta si vede se rifarla con Slo.

## Consegna
In `/Volumes/SSD/Temp/NEAT/t043/`:
1. una tavola sola per William, da leggere sul telefono: le proposte grandi, con lettera e nome;
2. una seconda tavola con le stesse a grandezza vera su una schermata Home finta (icone vicine generiche, nessun marchio altrui), in chiaro e in scuro, e a 29 punti.
Note brevi in `ios/docs/design/T-043-icona/T-043-icona.md` su un ramo `design/T-043-icona`.

## Esito
**William ha scelto la B, solo il volto, senza ciglia (23/12).** Sorgente: `docs/design/T-043-icona/B-muso.icon`, livelli SVG, versioni chiara, scura, colorata e trasparente.
Il Director l'ha messa nella build di prova così com'è. Le altre proposte restano sull'SSD, in `/Volumes/SSD/Temp/NEAT/t043/`. Icona di Natale non toccata.
Note: `docs/design/T-043-icona/T-043-icona.md`.
23/12: tre proposte più una con le ciglia (`design/T-043-icona`, f19f8ff). William: «Facciamo la seconda, quella con solo il volto». Scelta la **B** senza ciglia, montata in
`App/AppIcon.icon` e in `Shared/Mondo/icona.webp` su `uscita/2.0-prova` (c67d5e8). Compilata con lo strumento di Apple; su un iPhone vero ancora da guardare.
