# T-079 · Le cinque frasi di febbraio in nove lingue

Director, 28/12/2026. **Traduttore.** Ramo `lang/T-079-feste`, da `main`. Decisione D-087. Testi italiani in `tasks/T-078-feste-a-data.md`: sono decisi dal Director, William li vede col prodotto finito. Se ne cambia uno, si rifà.

- Cinque frasi, chiavi `season.carnival.*`, `season.goat.*`, `season.hearts.day`, per i cataloghi come gli altri testi (`localizzazione/`). Consegna i testi, l'integrazione la fa il Developer in T-078.
- **Tono di Slo:** breve, ironica, affettuosa. Meglio una battuta diversa che funziona di una traduzione fedele che non fa ridere. Sta nel fumetto della Home: non più lunga dell'italiano di un terzo.
- **Mai il genere di chi legge.** Slo è femmina.
- **Capra:** `season.goat.day` in cinese comincia con l'augurio locale (春节 / 春節), in coreano con quello di 설날. Mai «Capodanno cinese», in nessuna lingua. In coreano il segno è la pecora (양); in giapponese è 未年, che lì è cominciato
  il 1° gennaio: la frase deve essere giusta anche il 5 e il 6 febbraio. In inglese Goat; nelle altre lingue il nome in uso per il segno.
- **Carnevale:** il nome che si usa davvero (Karneval o Fasching, Mardi Gras o Carnival…): scegli quello che capiscono più persone e scrivi perché. In giapponese, cinese e coreano deve capirsi anche da chi non lo festeggia.
- **Cuori:** in Brasile gli innamorati si festeggiano il 12 giugno: la frase non nomina la festa in nessuna lingua.
- Per ogni lingua una riga: che cosa vuol dire alla lettera la tua frase, e quanto ne sei sicuro. Segnala ogni dubbio culturale: nessuno della squadra è madrelingua.

## Esito

Traduttore, 28/12/2026. Cinque righe nuove in fondo a `localizzazione/NEAT_2.0_testi_nuovi.xlsx`, dieci lingue, nessuna più lunga dell'italiano di un terzo. I cataloghi non cambiano finché il codice non usa le chiavi.
Una seconda lettura indipendente per lingua, fatta da un agente; le correzioni sue sono applicate e non rilette. Nessuna persona madrelingua ha letto le frasi.

**Per il Director, due dubbi sull'italiano (non toccato)**
1. `season.goat.day` esce anche il 5, ma l'anno comincia il 6. Nelle altre lingue dice «arriva» o «comincia». Proposta: «Arriva l'anno della Capra. Io resto tartaruga.»
2. `season.goat.touch`, «Con queste corna»: in italiano le corna fanno pensare al tradimento. Proposta: «Anche da capra vado piano lo stesso.»

**Per il Developer (T-078)**
- `cataloghi.py` dopo aver messo le chiavi nel codice, poi `font_asia.py`: ai caratteri dei titoli mancano segni in giapponese, coreano e cinese (羊, 양, 仮, 狂, 龟…), e senza `FontTests` fallisce.
- Il foglio è un file binario: se cambia anche in T-078, si prende intero quello di questo ramo e ci si riportano le modifiche.

**Carnevale, il nome scelto**
- Inglese *Carnival*: Mardi Gras è un giorno solo, il 9. Negli Stati Uniti «carnival» è anche il luna park: la maschera chiarisce.
- Tedesco *Karneval*: capito dappertutto; Fasching e Fastnacht sono regionali. In Baviera e in Austria può suonare «del Nord».
- Coreano *카니발 축제*, «festa di Carnevale»: 카니발 da solo è anche un monovolume Kia. Giapponese: la frase spiega la festa. Cinese *狂欢节 / 狂歡節*.

**Alla lettera, nell'ordine: Carnevale, tocco · Capra, tocco · cuori**

| Lingua | Significato | Sicurezza |
|---|---|---|
| EN | È Carnevale: oggi camminiamo in maschera. · Dietro questa maschera nessuno capisce che sono io. Giusto? · Arriva l'anno della Capra. Io sono ancora una tartaruga. · Corna comprese, sono sempre lenta. Non scherzo («kid» è anche il capretto). · Una passeggiata con chi ti vuole bene? Vengo anch'io. | Alta |
| ES | È Carnevale: oggi si cammina in maschera. · Con la maschera non mi riconosce nessuno. Vero? · Arriva l'anno della Capra. Io resto tartaruga. · Oggi sono matta come una capra, ma vado piano (modo di dire; evita «cuernos», il tradimento). · Una passeggiata con qualcuno che ti vuole bene? Vengo anch'io. | Alta |
| FR | È Carnevale: oggi, passeggiata in maschera («balade masquée» fa il verso a «bal masqué»). · Con questa maschera nessuno mi riconosce. Non è vero? · Ecco l'anno della Capra. Io resto tartaruga. · Divento capra, ma piano piano («devenir chèvre» = uscire di testa). · Una passeggiata con qualcuno che ti vuole bene? Vengo anch'io. | Alta; media sul tocco della Capra |
| DE | È Karneval: oggi andiamo a passeggio in maschera. · Con la maschera non mi riconosce nessuno. O no? · Comincia l'anno della Capra. Io resto tartaruga. · Corna sì, ma nessuna voglia di fretta («null Bock»: Bock è anche il caprone). · Una passeggiata con le persone che ami? Vengo anch'io. | Alta; media su «null Bock», colloquiale e un po' anni Ottanta |
| PT-BR | È Carnevale: oggi si cammina in maschera. · Con questa maschera nessuno mi riconosce, eh? · Comincia l'anno della Capra. Io continuo a essere tartaruga. · Nemmeno vestita da capra vado più veloce (evita «chifres», il tradimento). · Una passeggiata con chi ti vuole bene? Vengo anch'io. | Alta |
| JA | Oggi è Carnevale. È una festa in cui si cammina con la maschera. · Se metto la maschera, nessuno si accorge che sono io, vero? · Quest'anno è l'anno della Pecora. Per me ogni anno è l'anno della Tartaruga. · Anche con le corna, cammino piano. · Due passi con una persona cara? Vengo anch'io! | Media: 未年 vale tutto il 2027, quindi è giusta il 5 e il 6; «anno della Tartaruga» non esiste, è la battuta |
| KO | Oggi è la festa di Carnevale. Mettiamo la maschera e camminiamo. · Con la maschera nessuno mi riconoscerà, vero? · Tanta fortuna per l'anno nuovo! Anche nell'anno della Pecora io sono una tartaruga. · Anche se mi sono spuntate le corna, sono lenta uguale. · Vai a passeggio con una persona cara? Voglio venire anch'io. | Media: l'augurio si usa anche nei giorni prima di 설날 (il 7) |
| ZH-Hans, ZH-Hant | È arrivato il Carnevale! Oggi si passeggia in maschera. · Con la maschera nessuno mi riconosce. Vero? · Buona Festa di Primavera! Arriva l'anno della Capra, io sono sempre una piccola tartaruga. · Anche con le corna da capra, cammino piano. · Una passeggiata con chi ti vuole bene? Voglio venire anch'io. | Media: 羊 è capra e pecora insieme. «Tartaruga» detto a qualcuno può essere un insulto, ma 小乌龟 / 小烏龜 detto di sé è affettuoso e l'app lo usa già |

**Altri dubbi culturali**
- Giapponese e coreano: il segno è la pecora. Il cappuccio di lana con le corna arricciate va bene; corna dritte da capra stonerebbero.
- Carnevale in Asia è poco sentito: la frase si capisce, ma la mascherina può sembrare un costume qualunque.
- Cuori: in giapponese e coreano «una persona cara» invece di «chi ti vuole bene», che lì suona innaturale. Vale anche per famiglia e amici.

**Aggiornamento del 28/12/2026**
- Il Director ha accettato le due proposte: `season.goat.day` e `season.goat.touch` hanno l'italiano nuovo nel foglio, uguale a T-078 su `main`. Le traduzioni reggono anche con quello.
- Rilette dal Traduttore le undici correzioni della seconda lettura: una sola cambiata, PT-BR `season.goat.day`, «Começa» al posto di «Chega», che a inizio frase può suonare «basta!».
