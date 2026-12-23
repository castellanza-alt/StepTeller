# T-041 M4 · Pezzo 6: i widget

**Per il Developer. Si può costruire da solo**, dopo il pezzo 1 per le scritte in Anton. Cambiano `StepsWidgetView` e `StepsWidget`.
Fermi `7-widget-luci`, `7-widget-colorati`, `7-widget-blocco` in `/Volumes/SSD/Temp/NEAT/t041/m4/consegna/`. **Immagini definitive in `consegna/widget/`:** 30 fondali, 2,2 MB in WebP, guardati tutti.
Vanno nella cartella dell'estensione, non nell'app. Serve anche Anton nell'estensione (`UIAppFonts`).

## 1. Il fondale
Nome: `piccolo|medio` - `0|25|50|75|100` - `giorno|sera|notte`. Tratto = **l'ultima tappa raggiunta**: 38% → `25`, 75% → `75`, `100` solo a obiettivo preso. Senza dati, `0`.
Fatti sulla misura più grande (170 × 170 e 364 × 170); sugli altri telefoni si riducono per l'altezza e si centrano. Se ne apre **uno solo** per volta, già alla misura giusta: l'estensione ha poca memoria.

**La luce.** Oggi segue solo l'aspetto del telefono. Da ora usa la regola dell'app, `SloLight.of(tema, minuto, telefono scuro)`:
- il tema (`stepteller.themeMode`) oggi sta nelle preferenze dell'app: va copiato in `SharedStore`, e a ogni cambio si ricarica il widget;
- la sequenza ha, oltre ad adesso, una voce con gli stessi dati al **prossimo cambio di luce** (6:30, 18:00, 20:30; con «Orario» 7, 18, 19). Così la sera arriva anche se iOS non aggiorna i passi;
- dopo mezzanotte la voce ha «0» passi, non quelli di ieri.

## 2. A colori (`7-widget-luci`)
Disegno su 158 × 158 e 338 × 158; per gli altri telefoni si moltiplica per altezza / 158.

| | Piccolo | Medio |
| --- | --- | --- |
| Numero | Anton 33, base (13, 41), bianco, bordo nero 4 | Anton 43, base (15, 50); accanto «PASSI» 18 |
| Nastro dell'obiettivo | (19, 47), Anton 12, −2° | (22, 58), 12,5 |
| Tempo che manca | non c'è, come oggi | secondo nastro (103, 55), 11,5 |
| Slo | piedi (116, 127), scala 0,40 | piedi (274, 105), scala 0,46 |
| Prato | bordo da y 133 a 127 | bordo da y 111 a 95 |
| Strada | barra da x 14 a 132, y 146, larga 8,5 più bordo, e bandierina | la stradina della Home a 0,85, con le tre tappe |
| **Preso** | Slo a x 66 con le braccia alzate, bandiera a scacchi alta 66 a x 103, nastro rosso «Bandierina presa!» al posto della barra | braccia alzate, secondo nastro rosso |
| **Senza dati** | «APRI NEAT» Anton 27, Slo al centro 0,44 | uguale, Anton 34 (non disegnato nei fermi) |

- Numeri lunghi: si stringono fino a 0,6; mai sopra Slo. Nel medio il secondo nastro si stringe fino a x 236.
- Nel piccolo la parola «passi» non c'è (approvato): la dice VoiceOver.
- Slo è un'immagine fissa: le pose `saluta` ed `esulta`, nelle tre luci.

## 3. Colorati, trasparenti e StandBy (`7-widget-colorati`)
Quando la schermata Home è colorata o trasparente, iOS **toglie il fondale e riduce tutto a una tinta sola**. I bordi neri delle nostre scritte diventerebbero macchie piene.
Serve quindi una **seconda versione, semplice**, non quella a colori adattata:

- si usa quando `widgetRenderingMode` non è `.fullColor` **oppure** `showsWidgetContainerBackground` è falso (StandBy). Mondo, prato e nastri stanno solo in `containerBackground`, o non si disegnano;
- **niente bordi, ombre, nastri o retini.** Numero in Anton senza contorno (36, medio 42), testi SF Rounded 15 `bold`, tutto bianco;
- barra larga 9 da x 16, y 139: fondo al 32%, parte fatta piena; in fondo la bandierina, **vuota se manca strada, piena se è presa**. Lo stato non dipende dal colore;
- Slo con `.widgetAccentedRenderingMode(.desaturated)`: grigia, coi suoi contorni. Piedi (120, 127) scala 0,44; medio (284, 127) scala 0,52. In StandBy a colori;
- `widgetAccentable()`: numero, parte fatta della barra e bandierina. Il resto no.

Nel fermo, dall'alto: trasparente, colorato (arancio d'esempio), StandBy.

## 4. Schermata di blocco (`7-widget-blocco`)
Una tinta sola: solo forme piene, niente Slo, che a quella misura sarebbe una macchia.

| | Come |
| --- | --- |
| Tondo, 72 | anello 7 come oggi, con sopra la bandierina (vuota o piena) e sotto il numero in Anton 20, base y 47, largo al massimo 44: «3.800», «10,2K», «104K». Senza dati: anello vuoto e «—», senza il puntino d'inizio |
| Rettangolo | numero Anton 27 e «PASSI» 14; riga SF Rounded 15 `bold`; barra 9 a y 60 con **i tre punti delle tappe** e la bandierina a x 147, da y 51 a 67 |
| Riga | invariata: bandierina e «3.800 passi» |

`widgetAccentable()` come oggi, più la bandierina. Fondo trasparente; nel tondo `AccessoryWidgetBackground`.

## 5. Accessibilità
- **VoiceOver:** la frase di oggi (`WidgetText.summary`), in tutte le versioni.
- **Testo grande:** le misure non crescono, come oggi: lo spazio è fisso. Il minimo che si legge è 11,5 nel nastro del medio.
- **Aumenta contrasto:** si usa la versione semplice del §3 su fondo pieno `#1B2C50`. **Riduci movimento:** non c'è movimento; al cambio di numero usare la dissolvenza, non lo scorrimento delle cifre.
- **Privacy:** con il telefono bloccato, se la persona nasconde i dati, `privacySensitive()` sul numero e sulla barra.
- **Contrasti:** numeri bianchi col bordo nero su ogni fondale; il fondale è già scurito in alto. Nella versione semplice il testo prende il contrasto da iOS.

## 6. Non provato
Niente su un telefono o sul Simulatore. **Colorati, trasparenti e StandBy sono la mia ricostruzione di come li mostra iOS**: vanno guardati dal vero prima di chiudere il pezzo, soprattutto Slo grigia sul trasparente chiaro.
Tedesco e giapponese da provare nel medio. **Nessun testo nuovo.** Sorgenti: `m4_widget.py` (fondali), `m4_widget_fermi.py` (fermi).
