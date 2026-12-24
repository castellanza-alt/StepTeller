# T-056 · Ritocchi alla Home e widget più semplice: bozze

Designer, 24/12/2026. Compito `tasks/T-056-ritocchi-home-e-widget.md`, decisione D-076. **Aspetta la scelta di William: le misure per il Developer arrivano dopo.**

## Le due immagini per William
In `/Volumes/SSD/Temp/NEAT/t056/` (non nel repo, pesano):
- `T-056-home.jpg`: la Home com'è oggi, A, B, C. Sotto ognuna, di notte, 22 giorni e 3 Jolly.
- `T-056-widget.jpg`: piccolo e medio su una vera schermata Home, com'è oggi, 1, 2. A sinistra i suoi numeri col telefono chiaro, a destra 6.240 passi col telefono scuro.

Due colonne e non quattro in fila: in chat, in fila, ogni telefono sarebbe largo due centimetri.

## Home in alto (via bandiera e fascetta in tutte e tre)
| | Serie | Jolly |
|---|---|---|
| **A** (consigliata) | la targa d'oro di oggi con la fiamma, «2 GIORNI DI FILA» su una riga | una carta con la stella e il numero su un bollino, accanto alla targa |
| **B** | solo fiamma e numero, senza parole | solo carta e numero |
| **C** | fiamma grande col numero dentro, «GIORNI DI FILA» su due righe | tante cartine quanti sono; da 6 in su una carta e il numero |

- **Perché la A:** dice a parole di che cosa si parla, che è la cosa che a William mancava, e resta la targa che c'è già in Storico e Impostazioni.
- **Rischio della B:** è la più piccola, ma chi non conosce la fiamma delle serie deve indovinare, e la carta con lo 0 ancora di più.
- Zero Jolly: carta grigia con 0 in A e B; in C il posto vuoto della carta. Zero giorni: fiamma grigia.
- Parole: in A «giorni di fila» esiste già tradotto (`st.best.streak`). In C serve l'a capo dentro la frase, da fissare lingua per lingua.

## In basso
«Ancora 113 minuti di camminata» ci sta intera (159 punti su 393), non serve abbreviare. Quando Slo dice già i minuti all'obiettivo la fascetta manca e la strada resta com'è.

**Da decidere:** stamattina a schermo ci sono due conti di minuti, «Cammina 27 minuti e sei in pari» e «Ancora 113 minuti di camminata». Senza «all'obiettivo» possono sembrare in contrasto.
Proposta: «113 minuti di camminata all'obiettivo». È una frase nuova da tradurre in ogni caso.

## Widget
| | Fondo | Numero | Confronto | Slo |
|---|---|---|---|---|
| **1** (consigliata) | carta chiara; blu notte col telefono scuro | nero o crema, senza bordo | SF Rounded; nel piccolo su tre righe | intera, accanto |
| **2** | blu del cielo; blu notte col telefono scuro | bianco col bordo, come nella Home | Anton, su una riga | da vicino, tagliata dal bordo |

- **Perché la 1:** è la più semplice, il numero è la prima cosa che si vede e la riga del confronto è più grande.
- Obiettivo raggiunto: «Obiettivo raggiunto!» e Slo che esulta. Nessun dato: «Apri NEAT». Solito non ancora conosciuto: la riga manca.
- «Meno del solito», «più del solito» e «Come al solito» sono frasi nuove del widget: da tradurre (oggi ci sono solo dentro le frasi di Slo).
- Trasparente e colorato: tutto bianco, oppure i numeri nella tinta scelta; Slo grigia coi contorni, come oggi.

## Controlli
- `T-056-home-casi.jpg`: 365 giorni con 12 Jolly, tedesco, inglese con 5 Jolly, 1 giorno e 1 Jolly, zero e zero, sulle tre luci; e la sera senza fascetta. Niente tocca i due pulsanti a destra.
- `T-056-widget-casi-piccolo.jpg` e `-medio.jpg`: indietro, avanti, in linea, obiettivo, nessun dato, tedesco a cinque cifre, per chiaro, scuro, trasparente e colorato. Trasparente e colorato sono simulati da me, non presi da iOS.
- I 27 minuti nel fumetto li ho calcolati io col suo passo (9.672 passi in 113 minuti): il numero vero può differire di poco.
- Non provato: testo molto grande, iPhone SE, giapponese e coreano. Si fa sulla variante scelta.

## Come si rifanno
`T-056-ritocchi/home.py [casi]` e `T-056-ritocchi/widget.py [casi]`, col Python di `t037-animato/venv`. Solo disegni nostri; la fiamma è un tracciato in `home.py`. Nessun credito, nessuna generazione.

## Esito
Bozze pronte il 24/12/2026. Scelta di William: (da scrivere)
