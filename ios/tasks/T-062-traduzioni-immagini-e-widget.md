# T-062 · Traduzioni: titoli delle immagini dello store e due testi del widget

Director, 24/12/2026. **Traduttore.** Ramo `lang/T-062-testi`, da `lang/T-057-testi` (c2fae95). L'italiano è approvato da William (D-079): non si cambia.

## A. Titoli delle sei immagini, nove lingue
| | Titolo (due righe) | Targa rossa | |
|---|---|---|---|
| 1 | Tu cammini, / Slo va avanti | Il contapassi che cammina con te | **nuovi** |
| 2 | Quanti te ne / mancano? | Te lo dice Slo, in minuti di camminata | titolo già tradotto, **targa nuova** |
| 3 | Sempre sotto / gli occhi | Widget per Home e blocco schermo | già tradotti |
| 4 | Ogni giorno / allunga la serie | Ogni 15 giorni di fila arriva un Jolly | già tradotti |
| 5 | Guarda quanta / strada hai fatto | Settimane, mesi, anni e record | **nuovi** |
| 6 | I tuoi dati / sono solo tuoi | Nessuno li vede, nemmeno noi | già tradotti, con «Niente account», «Niente pubblicità», «Niente tracciamento» |

- Quelli già tradotti sono nelle immagini della 1.3 (`localizzazione/NEAT_store_tradotto.xlsx`): si riusano, controllando solo che le parole siano quelle dell'app 2.0 (serie, Jolly, Slo, camminata come in Home).
- Prima riga d'oro, seconda bianca: la frase deve spezzarsi bene in due. **Lunghezze:** resta entro quelle delle prove del Designer (`TITOLI` in `docs/design/T-060-store/store.py`, ramo `design/T-060-store`); francese, tedesco e giapponese lì sono suoi, solo per misurare: rifalli.
- Mai il genere di chi legge. Stesso tono e stesso modo di dare del tu/lei dell'app.
- **Consegna:** `localizzazione/T-062-titoli.json`, stessa forma di `TITOLI`, dieci lingue, più le tre targhette della 6.

## B. Due testi del widget
1. `w.gallery.desc`, nove lingue: «I passi di oggi e quanto sei avanti o indietro rispetto al solito. Sul blocco schermo, minuti e serie.» Le parole del confronto sono quelle del widget («più del solito», «meno del solito»). Nel foglio `NEAT_2.0_testi_nuovi.xlsx`, come per T-057; il Developer
   lo porta nel catalogo (T-063). Il limite scritto era 70 caratteri e l'italiano lo passa: resta corto dove puoi, ma non togliere senso.
2. **Pagina della privacy**, italiano e inglese, sul ramo `task/T-048-store` (PR #82): nell'elenco dei dati passati al widget «serie, Jolly, l'ultimo conteggio dei passi di oggi e di quanto sei avanti o indietro rispetto al solito»; in inglese la stessa cosa con le parole di quella pagina
   («Jokers», «your usual»). Nient'altro nella pagina. **Non va online:** il ramo non si unisce.

## Regole
Una seconda lettura indipendente per lingua, come nelle altre traduzioni; scrivi i dubbi veri, non più di cinque. Nessuna spesa, niente su App Store Connect, niente unito. Prima la parte A: la aspetta il Designer.

## Esito
Traduttore, 24/12/2026. Fatto A e B; niente unito.
- **A** (4134759): `localizzazione/T-062-titoli.json`, chiavi `titoli` (forma di `TITOLI`) ed `etichette`. Misurati con i caratteri interi e la formula di `store.py`: nessun segno manca; corpo minimo 46 (giapponese 6, già approvato), poi 50 (portoghese 4).
- **Dopo la risposta del Director:** inglese 1 «You walk, / Slo moves» (prima «Slo moves forward», corpo 48); tedesco, targa 1 «Der Schrittzähler, der dich begleitet»; francese «d'affilée» anche in `NEAT_store_tradotto.xlsx` (`shot4.sub`), sul ramo `task/T-048-store`, che ha il foglio più nuovo.
- **B1**: riga `w.gallery.desc` in fondo a `NEAT_2.0_testi_nuovi.xlsx`. Il foglio parte da quello di `task/T-063-widget` (senza le 13 righe tolte dal Developer), non da `lang/T-057-testi`: unendo può dare conflitto, si tiene **questo**. `cataloghi.py` provato in una copia di quel ramo: passa e cambia solo questo testo. Lunghezze da 38 a 119 caratteri (italiano 102).
- **B2** (89005d3, `task/T-048-store`): una riga in italiano e una in inglese nella pagina della privacy.
- Riletto da un agente indipendente, uno per tutte le lingue: nessun errore grave. Nessuna persona madrelingua; niente visto sulle immagini, nell'app o nella pagina aperta.

**Cambi e dubbi**
1. Francese, targa 4: «d'affilée» al posto di «de suite», già approvato, perché lo dice il glossario. Approvato dal Director, foglio dello store allineato.
2. Tedesco, targa 1: «mit jemandem gehen» vuol dire anche «stare insieme». Cambiato in «der dich begleitet».
3. Tedesco, targa 2: «Gehminuten» (parola dello store), in Home «Minuten Fußweg». Va bene al Director.
4. Descrizione del widget: in giapponese, coreano e cinese «tempo/minuti rimanenti», perché «minuti» da solo si capirebbe come minuti camminati.
5. Privacy: la pagina dice che il tuo solito non va nei backup, ma la differenza dal solito è fra i dati del widget, che possono andarci. Controllato dal Director: la pagina è coerente.
6. Cinese, immagine 2, «quanti»: 幾/几 si usa di norma sotto dieci, e nella targa si può leggere «qualche minuto». Ora 多少: tradizionale «還差 / 多少步？», targhe «…還要走多少分鐘» e «…还要走多少分钟». Allineato il foglio dello store su `task/T-048-store`. Nell'app 幾分鐘 era in tre testi: vedi sotto.

**Dopo, nel foglio dell'app (il catalogo lo rigenera il Developer):**
- `w.lock.steps`, riga nuova che vince su quella vecchia: 歩, 걸음, 步, 步 (prima «numero di passi»), come `goal.unit`; le altre lingue uguali. Vale nel widget medio e nel blocco schermo rettangolare, sempre dopo il numero; VoiceOver non la legge, usa `w.vo.*`. I segni ci sono nei caratteri ridotti dell'app.
- Tradizionale: «還差多少分鐘» in `set.pace.note`, `p.health.read`, `p.health.widget`.
- `cataloghi.py` provato in una copia di `task/T-063-widget` (1808c0d): passa e cambiano solo questi testi.
