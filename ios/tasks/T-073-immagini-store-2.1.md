# T-073 · Immagini dello store per la 2.1

Director, 27/12/2026. **Designer. Urgente: la 2.1 va ad Apple stasera (D-085).** Ramo `design/T-073-store-2.1` da `design/T-060-store` (54a7666), che ha gli strumenti (`docs/design/T-060-store/`: `scatta.sh`, `simulatore.py`, `store.py`).

**Perché:** le immagini 1 e 2 mostrano in basso la vecchia strada, che dalla 2.1 non c'è più: ora ci sono le capsule ora per ora, il nastro che si riempie e il cartellino dei minuti. Composizione, titoli e targhe sono approvati (D-079) e **non cambiano**.

| Immagine | Che cosa rifare |
|---|---|
| 1 | la fascia in basso: numero, nastro giallo, cartellino dei minuti, capsule di giorno |
| 2 | lo schermo di notte, con le capsule celesti e rosa; il fumetto resta «Dai, ti mancano 2.700 passi…» |
| 4 | lo schermo della festa: nastro e prato nuovi |
| 6 | lo schermo di Salute: i trattini in alto ora sono otto (sette dove la domanda sul genere non c'è) |
| 3 e 5 | niente, a meno che tu non veda una differenza con l'app di adesso |

- **App:** compila Debug da `task/T-070-serie-jolly` (0098110). La Home è già quella finale; il Developer sta cambiando solo la schermata 3 del primo avvio.
- **Ore d'esempio:** l'argomento di Debug di T-068. Verosimili (casa-lavoro, pausa pranzo, sera), con la somma uguale al numero grande e l'ora di adesso uguale a quella dello schermo.
- **Nella 1 le capsule devono leggersi in miniatura:** è la prima immagine che si vede sullo store. Se serve ingrandisci la fascia, non i titoli.
- Dieci lingue, stesse misure di oggi, in `store/screenshots/<lingua>/0N.jpg`. Controlla in ogni lingua che il cartellino dei minuti si legga e non tocchi niente.

**Prima l'italiano:** appena le quattro sono pronte, un foglio in `/Volumes/SSD/Temp/NEAT/t073/T-073-it.jpg` e avvisami; poi vai avanti con le altre lingue senza aspettare. Alla fine un foglio con tutte (`T-073-tutte.jpg`), commit e push del ramo. Un simulatore alla volta: anche Developer e QA stanno
lavorando. Alla fine simulatori spenti, scatti di lavoro cancellati. Nessuna spesa.

## Esito
Fatto il 27/12, `design/T-073-store-2.1` d843178. Le 1, 2, 4 e 6 in dieci lingue; la 3 e la 5 non cambiano. Guardate dal Director in tutte le lingue, in `uscita/2.1` e sullo store. Cartella di lavoro `t073` tenuta finché Apple non approva, poi si cancella.
