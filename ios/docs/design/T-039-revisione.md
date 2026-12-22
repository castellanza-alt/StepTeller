# T-039 · Revisione visiva dell'app

Designer. Confronto tra gli screenshot in `/Volumes/SSD/Temp/NEAT/t039/app/` e i fermi in `t039/fermi/`. Misure in punti (app larga
402, fermi 393). Dalla differenza più visibile alla meno visibile.

## Giro 1 · 22/12, screenshot delle 22:43–22:45
Guardati: `home-giorno`, `storico`, `storico2`, `imp`, `widget`, `intro0`–`intro7`. **Lo stile è quello giusto**: caratteri, carte, rosso
lucido, schede, interlinee e Slo tornano. Gli screenshot usano ancora il mondo vecchio.

**Da correggere**
1. **Mondo vecchio.** Mancano sole e nuvole nuove; nello Storico e nei widget il prato taglia le colline con una riga dritta. Si risolve
   copiando `consegna/mondo/` (commit `78ef2dd`) e leggendo la voce `cielo`. Nei widget: solo `strada_giorni`, a 0,42, senza
   `colline_vicine`, così le colline stanno sotto «su 10.000».
2. **Storico, oggi finisce su lunedì.** «Oggi» copre «Lun» e Slo copre la bandierina di ieri. Tra ieri e oggi ci sono circa 22 punti: ne
   servono **72**. La specifica era ambigua, ora è scritta al §6.
3. **Bandierine piatte in tre punti:** targhetta «22 giorni», fine della barra in Home, «Il tuo meglio». Vanno i gagliardetti dipinti
   (`gagliardetto_rosso`, `gagliardetto_bianco`): alti 22, 28 e 74. Nella barra l'asta sta 4 **oltre** la fine della barra, oggi ci sta sopra.
4. **Riga grigia dentro le carte**, circa 4 sotto il bordo alto (carta della Home, Impostazioni, schede). È l'ombra della carta che
   si vede all'interno: va disegnata solo fuori, dietro una carta piena.
5. **Slo alle 22:43** dice «Buonanotte» ma ride a occhi aperti e felici. Dalle 22 alle 6:30 la posa è `dorme`, con qualunque tema. Se era la
   reazione a un tocco va bene: da controllare.
6. **Widget medio:** tra «passi» e «65 min alla bandierina» restano circa 10. Con cinque cifre si toccano. Se non ci stanno, via la parola
   «passi»; il numero e i minuti non si rimpiccioliscono.
7. **Icona dello Storico** in alto: barre piene e pesanti. Tre barrette sottili, linea 2,6, estremi tondi, alte 8, 16 e 11; accanto, due
   cursori invece di tre.
8. **Storico che scorre:** il titolo «I tuoi passi» si vede sfocato dietro l'ora. Togliere l'effetto di sistema in alto; il contenuto
   sfuma nel colore del cielo in 12, sotto la barra di stato.
9. **Widget del blocco schermo:** testo nero e barra bianca. Tutto bianco. Se è solo l'anteprima, basta verificarlo sul blocco vero.
10. **Notifica d'esempio nella presentazione** (`intro6`): il quadratino con la «N» diventa l'icona nuova (`icona-chiara-1024.png`), stessa
    misura 38, senza contorno nero.

**Va bene così, non toccare:** carta della Home alta 125 (nel fermo 136): respira lo stesso e lascia più prato.

**Non ancora visti:** sera e notte in Home, feste, avvio, «Guarda avanti», senza dati, bandierina presa, resto di Impostazioni, icona, iPhone SE,
testo molto grande.

**Decisioni del Director**
- Con «Sistema» legato all'ora, la riga in Impostazioni («giorno con l'aspetto chiaro del telefono…») non è più vera. Proposta: «Sistema: il
  cielo segue l'ora del giorno.» E la scelta «Orario» (giorno dalle 7 alle 19) diventa quasi un doppione.

## Primo avvio · corretto il 22/12
`consegna/primo-avvio-app.riv` (uguale a `t039/primo-avvio-app.riv`), stessi nomi e ingressi.
- **Schermata 7:** Slo esulta e aspetta a sinistra, a x 131. Corre via solo con `avanti` dalla 7; lo schermo è libero da 1,45 s dopo il tocco.
  La 7 ora dura **4,4 s** (era 5,7).
- **Prato, bandierine e finestra tonda** come nella Home, nelle tre luci.
- Provato nella scena Rive: 102 prove di tocco, nessuno perso. Non provato dentro l'app.
