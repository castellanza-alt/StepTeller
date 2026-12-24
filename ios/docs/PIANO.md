# NEAT — piano (stato vero del progetto)

Lo aggiorna solo il **Director**, a ogni unione in `main` e a ogni build. Prima stesura: 17 novembre 2026, ricostruita
da `CHANGELOG.md`, `STORE_CHECKLIST.md` e dalle chat precedenti (ora archiviate). Verificata dal Director il 17/11/2026
(git, PR, CI, pagine `neat/`): corretti i punti 2, 3 e 6 della sezione 5, aggiunti i compiti T-001…T-003.

## 1. Cos'è
NEAT («ogni passo conta») è l'app iPhone nativa (SwiftUI) nata dalla web app Step Teller: legge i passi da Apple Salute
(solo lettura) e dice quanti minuti di tappeto servono per l'obiettivo. Repo pubblico `castellanza-alt/StepTeller`,
cartella `ios/`; la radice è la web app su GitHub Pages e non si tocca. Bundle ID `it.castellanza.stepteller`.

## 2. Ultima build
| Versione | Build | Stato | Provata da William | Note |
|---|---|---|---|---|
| 2.0 | 1.266.1 | **in costruzione** dalle 18:08 del 24/12/2026 (ramo `uscita/2.0-prova`, c32ec64, codice uguale a 61856bb: faccione corto a ogni avvio anche in TestFlight, tappe entro il 5%; D-078). Icona D-066 ricontrollata | da provare | non in `main` |
| 2.0 | 1.264.1 | su TestFlight, gruppo «Personale», dalle 8:36 del 24/12/2026 (ramo `uscita/2.0-prova`, 8b06e70, codice uguale a 440f7e1: città d'inverno, sciarpa, solito, frasi nuove, dieci lingue; D-075) | **sì, 24/12** («va molto bene, onestamente», con ritocchi → D-076, T-056, T-057) | non in `main` |
| 2.0 | 1.265.1 | accettata da Apple alle 13:23 del 24/12/2026, gruppo «Personale»; sul telefono di William può comparire anche più di un'ora dopo (ramo `uscita/2.0-prova`, 0010139, codice uguale a fd9c032: ritocchi di D-076, primo avvio corretto, notifica ad app chiusa; D-077). Icona D-066 ricontrollata | **sì, 24/12** («Molto molto bella») | non in `main` |
| 2.0 | 1.263.1 | su TestFlight, gruppo «Personale», dalle 19:18 del 23/12/2026 (ramo `uscita/2.0-prova`, ef52e55: tutta l'app nello stile di D-065, T-041 M4; ancora «bandierina» e simboli sulla strada) | da provare | non in `main` |
| 2.0 | 1.262.1 | su TestFlight, gruppo «Personale», dalle 16:00 del 23/12/2026 (ramo `uscita/2.0-prova`, c67d5e8: Home nuova T-042, entrata di Slo T-040, icona T-043) | da provare | non in `main` |
| 2.0 | 1.261.1 | su TestFlight, gruppo «Personale», dalle 1:42 del 23/12/2026 (ramo `uscita/2.0-prova`, codice 45063ef; T-039). Prima di lei 1.258.1 e 1.260.1, superate | **vista, 23/12** («molto bene, facciamo solo qualche cambiamento» → T-040) | non in `main` |
| 1.3 | 1.212.1 | **non esce** (D-049, William 11/12): la voce cattiva è archiviata, il lavoro confluisce nella 2.0 | no |

> **1.3, fermi prima dell'invio (William, 19/11).** Pronto: build 1.204.1 su TestFlight, testi e Novità in 10 lingue,
> screenshot, età 13+ e note per il revisore negli script. Mancano: prova di William sul telefono; 1.2 pubblicata
> (D-046); poi, con il suo ok esplicito: `[store-prova]` → `[store]` → unire la #57 (privacy) → `[store-invio]`.

| 1.2.1 | 1.216.1 | pubblicata il 6/12/2026 (inviata il 5/12) dal ramo `uscita/1.2.1` (solo T-033 sul codice della 1.2, D-048); «Invia subito» di William, senza prova sul telefono | no |
| 1.2 | 1.162.1 | pubblicata il 19/11/2026 (10 lingue, Novità 1.2, testi nei riquadri) | no (invio subito per scelta di William) |
| 1.2 | 1.155.2 | su TestFlight dal 18/11/2026 (icona di Natale nuova, Home fino ai bordi, T-019) | no |
| 1.2 | 1.147.2 | su TestFlight dal 18/11/2026 (Natale rifatto, notifiche e pop-up; testi nuovi solo in italiano) | **sì, 18/11** («si va»; icona da rifare, striscia bianca in alto → T-019) |
| 1.1 | 1.97.1 | pubblicata il 18/11/2026 (approvata e uscita da sola nella notte) | **sì, 17/11** («funziona tutto») | copia iCloud, Backup, promemoria, niente passi a mano |
| 1.0 | 1.88.1 | pubblicata sull'App Store il 26/10/2026 | sì | |

## 3. Cosa funziona (1.1 su `main`)
Home + Storico «Dan Dan Dan» giorno/notte, streak e Jolly ogni 15 giorni, taratura, widget, promemoria serale,
miglia/km, 10 lingue, introduzione al primo avvio, copia in iCloud e Backup manuale. Dettaglio in `CHANGELOG.md`.

## 4. Provato davvero sul telefono
| Build | Cosa ha visto William | Data |
|---|---|---|
| 1.88.1 (1.0) | versione pubblicata | 26/10/2026 |
| 1.97.1 (1.1) | «c'è scritto 1.1 e funziona tutto» | 17/11/2026 |

## 5. Aperto
| # | Cosa | Stato | Compito |
|---|---|---|---|
| 4 | 1.1: invio ad Apple (Novità in 10 lingue già pronte, `RILASCIO.md`) | fatto: inviata il 17/11, approvata e pubblicata il 18/11 (rilascio automatico, non manuale: impostazione della scheda «dopo l'approvazione»); tag v1.1 su 8d5ccfb | Director |
| 7 | 1.2 «Natale»: notifica a obiettivo raggiunto, Jolly guadagnato/usato (notifica e pop-up), tema stagionale di Natale con icona, disattivabile (D-036) | notifiche e pop-up approvati da William (18/11), testi italiani da approvare; **Natale bocciato il 18/11 e da rifare** (D-040: stivale, neve, slitta, Jolly regalo, icona, illustrazioni Higgsfield), tutto insieme: invio entro il 1° dicembre a rischio | T-004…T-006, T-014, T-015 |
| 8 | Versione «NASTY» che insulta l'utente, alla Carrot Weather | impostazione decisa (D-044): NEAT personaggio, 3 livelli, tono da roast; T-008 da riscrivere | T-008 |
| 5 | 1.3 (era 1.2, D-036): app per Apple Watch, ramo `ia/1.2-watch` (601c235, 24/10) partito da `74fb221`, prima della 1.1: in conflitto con `main`, provata solo sul Simulatore. Non va in `main` prima che la 1.1 sia pubblicata (`main` = 1.1 per le build) | da riportare su `main` | T-002, T-003 |

Fatto e tolto dall'elenco: la pagina privacy (`neat/privacy`, IT+EN) parla già della copia in iCloud, online dal merge
della 1.1 (28/10, `8d5ccfb`). Rami `ia/1.0.1-promemoria` e `ia/rilascio`, già tutti in `main`, cancellati il 17/11 (ok di William).

## 5c. NEAT 2.0, dopo la prova di William (T-039)
- **Da lui:** giudizio dato il 23/12 («molto bene», tre cambiamenti → T-040); mancano testi italiani (`docs/design/T-039-testi.md`, approvata solo la schermata 0); ok al merge in `main`.
- **Difetti minori noti:** schermata 4 su iPhone SE, la scritta a mano copre la scheda; frase della tappa ripetuta a ogni
  apertura; etichetta dell'obiettivo sopra le ultime barre del grafico; «Una notifica sola» ma si accendono anche gli
  avvisi; Backup senza tema; etichette VoiceOver. Elenco in `comms/qa/T-039-collaudo-indipendente.md` (ramo T-039).
- **Mai provato:** iPhone vero (60 fps, memoria, apertura); «Salta» dopo l'aggiornamento (il QA, sospeso tra le 23:20 e le 3:51, lo prova
  adesso su `45063ef`); serie dal Backup senza copia iCloud; Salute con soli 30 giorni (iOS 27); widget sulla Home vera.
- **Build:** i Mac `macos-15` di GitHub non si liberavano (22/12), `macos-15-intel` sì. La scelta del Mac e i tre tentativi di
  esportazione sono solo in `uscita/2.0-prova`: portarli in T-039 prima del merge.
- **Poi:** altre nove lingue, stadi di crescita (servono i disegni), licenza Rive da chiarire prima dello store.

## 5b. Compiti
| Compito | Chi | Ramo | Stato |
|---|---|---|---|
| T-001 Collaudo della 1.1 sul Simulatore | QA | `qa/T-001` | fatto, unito 17/11 (#29): nessun difetto bloccante, rapporto in `comms/qa/T-001.md` |
| T-002 Apple Watch riportato su `main` aggiornato | Developer | `task/T-002-watch` | PR #28 in bozza, non si unisce prima della 1.1 pubblicata |
| T-003 Specifica grafica dell'Apple Watch | Designer | `design/T-003-watch` | fatto, unito 17/11 (#27): `docs/design/T-003-watch.md` |
| T-004 Tema stagionale di Natale (specifica e icona) | Designer | `design/T-004-natale` | fatto, unito 17/11 (#30) |
| T-005 Pop-up e testi di obiettivo e Jolly (specifica) | Designer | `design/T-005-popup-jolly` | fatto, unito 17/11 (#31): 22 testi italiani da far approvare a William |
| T-006 Notifiche e pop-up di obiettivo e Jolly | Developer | `task/T-006-notifiche` | fatto, unito 17/11 (#34), apre la 1.2 |
| T-007 Collaudo dell'Apple Watch (PR #28) | QA | `qa/T-007` | fatto, unito 17/11 (#35): funziona, complicazioni non provate |
| T-009 Scheda dello store dopo una versione pubblicata | Developer | `task/T-009-scheda` | fatto, unito 17/11 (#33) |
| T-010 Tema di Natale nell'app | Developer | `task/T-010-natale` | fatto, unito 17/11 (#36) |
| T-011 Pop-up e notifiche nella forma finale | Developer | `task/T-011-popup` | fatto, unito 17/11 (#37); testi italiani da approvare da William |
| T-012 Collaudo della 1.2 sul Simulatore | QA | `qa/T-012` | fatto, unito 17/11 (#38): 3 difetti → T-013 |
| T-013 Correzioni dal collaudo della 1.2 | Developer | `task/T-013-correzioni` | fatto, unito 17/11 (#39) |
| T-014 Glossario e traduzioni in bozza della 1.2 | Traduttore | `lang/T-014-traduzioni-1.2` | PR #41 aperta, in attesa dell'ok di William sui testi italiani |
| T-015 Natale rifatto (specifica, illustrazioni Higgsfield, tela Design) | Designer | `design/T-015-natale` | fatto, unito 18/11 (#42), approvato da William («Mi piace»); 16,5 crediti Higgsfield su 39 |
| T-016 Natale rifatto nell'app, Jolly regalo, 10 km/h (D-042) | Developer | `task/T-016-natale` | fatto, unito 18/11 (#43) |
| T-017 Collaudo del Natale rifatto e dei 10 km/h | QA | `qa/T-017` | fatto, unito 18/11 (#44): icona ingrandita (bloccante) e 6 minori → T-018 |
| T-018 Correzioni dal collaudo del Natale | Developer, Designer (regalo, icona SVG) | `task/T-018-correzioni`, `design/T-018-*` | fatto, unito 18/11 (#45, #46, #47) |
| T-019 Icona di Natale più chiara (3 proposte) e illustrazione fino in cima | Designer, Developer | `design/T-019-icona`, `task/T-019-bordo` | fatto 18/11: bordo #48, icona scelta da William #49 |
| T-020 Nessuna parola fuori dai riquadri, in tutte le lingue | Developer | `task/T-020-riquadri` | fatto 19/11 (#50) |
| T-021 NASTY: carattere di NEAT e catalogo delle battute (D-044) | Director | `docs/design/T-021-nasty/catalogo/` | fatto 19/11: 196 battute approvate da William |
| T-022 NASTY: progetto dell'app prima del codice | Director | `docs/design/T-022-nasty-progetto.md` | approvato da William 19/11 (D-045) |
| T-023 NASTY: il cuore, il fumetto e le schermate nuove | Designer | `design/T-023-nasty` | approvato da William 19/11 (cuori, animazioni), #52 |
| T-024 NASTY: situazioni, scelta della battuta e catalogo nel nucleo | Developer | `task/T-024-nasty-nucleo` | fatto 19/11 (#51) |
| T-025 NASTY: controllo delle battute nelle 9 lingue (riscritte da ChatGPT) | Traduttore | `lang/T-025-nasty` | fatto 19/11 (#53): 73 righe corrette; resa comica non giudicata da madrelingua |
| T-026 NASTY (1.3): privacy, store e testi dell'interfaccia | Director | `docs/design/T-026-nasty-testi.md` | approvato da William 19/11 |
| T-027 NASTY: l'interfaccia (cuore, fumetto, voce, notifiche, catalogo dal sito) | Developer | `task/T-027-nasty-app` | fatto 19/11 (#56); privacy nuova nella #57, da unire alla pubblicazione della 1.3 |
| T-028 NASTY (1.3): testi dell'interfaccia, privacy e store nelle lingue | Traduttore | `lang/T-028-nasty-testi` | fatto 19/11 (#54) |
| T-029 Collaudo della 1.3 (voce di NEAT) | QA | `qa/T-029` | fatto 19/11 (#59): nessun bloccante, 5 minori corretti in T-031 |
| T-030 Screenshot dello store per la 1.3 | Designer | `design/T-030-screenshot` | fatto 19/11 (#58) |
| T-031 Correzioni dal collaudo della 1.3 | Developer | `task/T-031-correzioni` | fatto 19/11 (#60) |
| T-032 Scheda dello store pronta per la 1.3 (età 13+, note per il revisore), senza inviare | Developer | `task/T-032-store` | fatto 19/11 (#61): niente scritto su App Store Connect |
| T-033 Promemoria serale sbagliato a obiettivo raggiunto («mancano 10.000») | Developer | `task/T-033-promemoria` | fatto 5/12 (#62): solo con un conteggio di oggi conosciuto; il difetto c'è anche nella 1.2 pubblicata |
| T-034 Correzione urgente 1.2.1 dal codice della 1.2, store avviabile a mano dal ramo | Developer | `uscita/1.2.1` (non si unisce) | fatto 5/12 (#63): build 1.216.1, inviata ad Apple il 5/12 |
| T-035 NEAT 2.0: mascotte e giornata tipo; scelta la lumaca Lemme (D-050), ora in pezzi animabili | Designer | `design/T-035-mascotte` | in corso, quarto giro 11/12 |
| T-036 NEAT 2.0: l'app ripensata attorno a Slo, tartaruga; strada che scorre (D-052, D-053, D-054) | Designer | `design/T-036-concetto` | quarto giro 12/12 bocciato da William (si vedono i pezzi); Slo femmina con ciglia (D-055); ottavo giro (Slo in piedi, D-056, animata in Rive) consegnato il 13/12, video in chat, giudizio di William atteso |
| T-037 NEAT 2.0: primo avvio con Slo, nome e genere per primi (D-057) | Designer | `design/T-037-primo-avvio` | schermate ferme consegnate 22/12, a William piacciono «moltissimo»; secondo giro (D-058, tutto dipinto come Slo e animato a 60 fps): consegna A, video delle schermate 1-3, vista da William il 22/12 («Sì, avanti»); consegna B (tutte e sette, in Rive, 1,65 MB) vista da William il 22/12 («Sì, procedi»); battito d'occhi, Slo chiara di notte, bottone della 5 e freccia della 3 corretti lo stesso giorno (`90bb9fa`), controllati dal Director e mandati in chat; dal vivo su iPhone «molto fluida» (T-038); terzo giro consegnato il 22/12 (`bc0d380`): apertura per chi usa già NEAT (D-059, testi approvati), nessun «avanti» perso (51 prove del Designer), immagini aperte da 78,4 a 46,6 MB (23,0 con `primo-avvio-app.riv`), puntino tolto; fotogrammi visti dal Director, video mandato a William, **in attesa del suo giudizio**. Da misurare su iPhone: memoria e fluidità della 0. Da ritoccare: macchia chiara a bordo netto sul prato vicino alla bandierina (3 e 7) |
| T-038 NEAT 2.0: prova della scena Rive di Slo su iPhone (fluidità, memoria, peso) | Developer | `task/T-038-prova-rive` | consegnato 22/12 (PR #67, bozza): il file si apre senza marchio Rive e senza piano a pagamento; pagina di prova pronta, solo nella build a parte 1.3.99. Build di prova **1.3.99 (1.249.1)** su TestFlight dal 22/12, dal ramo a `db63e5b`: eccezione a D-003 solo per questa prova, con il sì di William («Manda la prova»). **Misurata da William sul suo iPhone il 22/12** (iPhone19,7, iOS 27.3): 60,0 al secondo, 1 perso su 5347, peggiore 33 ms, apertura 290 ms, telefono non scaldato. Memoria da 75 a 241 MB (massima 248): da ridurre, l'app gira da iOS 17 e su iPhone vecchi non è provata. Giudizio di William: «Sì, è molto fluida.» La 1.3.99 non blocca niente: la 1.3 non esce e la prossima è la 2.0, più alta. Aperti: chiedere a Rive se il file si può pubblicare così (o piano a pagamento, D-035), prima dello store; per il Designer, «avanti» perso nei 0,3 s dopo la fine di una schermata e puntino nero in una nuvola |
| T-039 NEAT 2.0: tutta l'app nello stile di Slo (D-060) | Designer, Developer, QA | `design/T-039-neat-2`, `task/T-039-neat-2`, `qa/T-039` | build di prova 1.261.1 su TestFlight (23/12), PR #68 in bozza: collaudo chiuso senza bloccanti (`comms/qa/T-039.md` su `qa/T-039`, 960b314); vista da William («molto bene»), cambiamenti in T-040, poi testi, resti qui sotto e merge |
| T-040 Slo in primo piano, bottoni, fumetto vicino al volto (D-061) | Designer, Developer, QA | `design/T-040-primo-piano`, `task/T-040-primo-piano` | PR #69 in bozza: fumetto, comandi, Slo che spariva e «Salta» fatti (8ca3f31); entrata montata nell'app e attesa corretta (dd4107e); collaudo chiuso senza bloccanti (`comms/qa/T-040.md` su `qa/T-040`, 80a4125). Le tre correzioni (battute della 1.3 dopo l'aggiornamento, primo piano perso se si esce nell'attesa, posa dopo mezzanotte) sono fatte: f07c98a, 170 test. Ricollaudo chiuso il 23/12 senza bloccanti (02a505a su `qa/T-040`); restano per dopo le vecchie notifiche se si esce nei primi secondi e il primo piano perso se si esce con la testa in vista. Guscio costruito e messo da parte su `task/T-040-guscio`. Su iPhone vero da guardare: durata dell'attesa. Bottone scelto da William il 23/12: «2 guscio»; misure pronte (9039e5b), costruzione ferma in attesa della prova di T-041. William deve giudicare l'entrata; con il suo ok, build |
| T-041 La Home nel mondo illustrato (D-062) | Designer, Developer, QA | `design/T-041-mondo` | aperto il 23/12 dal video di William; vale per tutta l'app, si parte dalla Home; paesaggio fatto da noi con Canva. paesaggio approvato, testa nuova scartata (resta quella di oggi). Prova animata M2 (8fa8aea) approvata il 23/12 («mi piace molto la strada»): strada intera montata nelle tre luci (M3, b7c9bff), treno compreso; quota AI di Canva finita, nessun acquisto, ritocchi fatti e pezzi consegnati (c1db420). Prova tecnica buona sul Simulatore (446f423). M4: fermi di pulsante, feste, Storico, Impostazioni, primo avvio e widget pronti (0885708), approvati da William il 23/12 («Va bene», D-065): pulsante a targa al posto del guscio. Il Designer scrive la specifica, poi il Developer costruisce **M4, resto dell'app:** specifica completa (39296d3); tutto costruito e visto a schermo dal Developer: pulsante a targa e feste PR #71 (a21cd6b), primo avvio, Storico, Impostazioni, widget e correzioni dal QA PR #73 (26aa48a), entrambe in bozza; video e schermate mandati a William il 23/12, collaudo del QA in corso; **sì di William alla build il 23/12** («Sì, mettila»), quando collaudo e CI con Xcode 26.3 sono a posto. **Collaudo di 26aa48a senza bloccanti né medi** (c369012 su `qa/T-041-m4`, PR #74, solo Simulatore), CI verde; build di prova 1.263.1 su TestFlight dal 23/12. Otto minori: quattro in T-045, quattro dopo la scelta dello stile |
| T-042 L'interfaccia della Home a fumetto, via «Guarda avanti» (D-063) | Designer, poi Developer, QA | `design/T-041-mondo`, `task/T-042-home` | aperto il 23/12 dal mockup di William; fermi I1 visti da William, strada in basso B; specifica I2 allineata a D-064 (07425a2); testi approvati da William. Home costruita, PR #70 in bozza (c7e7168): video e schermate mandati a William il 23/12; correzioni e ritocchi fatti (897f558); build di prova 1.262.1 su TestFlight dal 23/12, su richiesta di William, col collaudo del QA ancora in corso e build di prova su TestFlight: **sì di William il 23/12** («Sì, mettila»), valido per questa build, a correzioni e collaudo a posto. Formato delle immagini WebP 3x, da confermare su iPhone Correzioni dai sospetti del QA in da65b45, dopo la build. CI verde su `macos-15-intel` (5c71ee1). **Collaudo del QA su c67d5e8: nessun bloccante** (c225a9e su `qa/T-042`, PR #72, solo Simulatore); un difetto medio già corretto in da65b45 e tre minori al Developer |
| T-043 Proposte per l'icona della 2.0 | Designer, poi Developer | `design/T-043-icona` | chiesto da William il 23/12, con due esempi suoi («Una cosa così»): Slo decisa, contorno grosso, retino. Scelta la B, solo il volto (D-066); è nella build di prova |
| T-044 Mockup nello stile stampa: crema, rosso, blu notte, nero | Designer | `design/T-044-stampa` | aperto il 23/12 da un'immagine di William («teniamo questo schema colori ma pensiamo a un maggiore dinamismo»): Home in tre versioni e un video breve, poi le altre schermate. Scelta la composizione A in piano (D-068); nove stili e la riga delle tre intensità (80db205) mandati a William il 23/12; scelto lo 04, Pop psichedelico (D-069), cielo fisso; cinque varianti di paesaggio (8013ccf) mandate a William; scelta la P2, con la P5 di notte. Video della camminata (d04ea01, 9 s, 60 fps) visto da William: «Troppo estremo. Troppi colori e pochi dettagli». Quattro fermi R1–R4 con meno colori e più dettagli (3437edb) mandati a William; **scelta la R3**. Paesaggio continuo di sei schermi, video di 9 s e fermo di notte (7dcee3a) mandati a William: «Mi piacciono i mockup ma poi i video no. Torniamo a qualcosa di più normale». **Chiuso:** resta lo stile dell'app (D-070) |
| T-045 «Obiettivo» al posto di «bandierina», strada dal letto al traguardo (D-067) | Developer, QA | `task/T-045-obiettivo` | aperto il 23/12; frasi approvate da William; non è nella build di prova al collaudo, va nella prossima. **PR #75 in bozza, 181388b:** parole, strada e quattro minori del QA, 188 test, vista sul Simulatore dal Developer; schermate mandate a William il 23/12; poi 9639d9d, carta del Jolly solo se la serie si salva (189 test, non vista a schermo). Collaudo in T-050; nessuna build chiesta |
| T-046 Paesaggio di città al posto del Giappone, neve posata e sciarpa (D-070) | Designer | `design/T-046-citta` | video di 10 s e notte consegnati (f64f88b), visti dal Director e mandati a William il 23/12 sera e **approvati il 24/12** («Sì ok tutto»). Seconda consegna: **A pronta (716d6b1)**, strada intera nelle tre luci e sciarpa nei file Rive, guardata dal Director, non ancora nell'app; **B pronta (9e8db3d)**, Storico, Impostazioni e widget, guardata dal Director; fermi mandati a William il 24/12. Il compito del Designer è finito. Poi integrazione del Developer, collaudo breve e **build di TestFlight, già autorizzata** (D-075) |
| T-047 Inverno nella 2.0: neve che scende, stagione come pacchetto da sostituire (D-071) | Developer, QA | `task/T-047-natale` | **PR #76 in bozza, 3b70bd1**, 185 test, circa 60 fotogrammi al secondo sul simulatore. Da correggere quando arrivano i disegni di T-046: i fiocchi hanno il contorno nero e sembrano palline; servono morbidi, senza contorno e mai davanti a Slo, come nel video del Designer (primo commit di T-048, passo 3) |
| T-048 Frasi definitive di Slo e dieci lingue (D-071) | Director, Developer, Traduttore, QA | `task/T-048-cataloghi` | **PR #78 in bozza, ec7e619:** neve morbida e cataloghi, 202 test, letti dal Director; **PR #79 in bozza, 0778b03:** nove lingue, 263 righe su 265, rilette, viste a campione dal Director, mai da madrelingua; **PR #80 in bozza, cae4940:** passo 5 fatto, tutte le schermate in nove lingue, 206 test, guardate dal Director: i testi ci stanno. Numero e parola che vanno a capo separati («22 / Tagen») e parole giapponesi spezzate passano a T-051; testi dello store e della privacy **approvati il 24/12**, tradotti in nove lingue (**PR #82 in bozza**), niente pubblicato; correzioni alla pagina della privacy **approvate il 24/12** (`T-048-store.md`, punto 5), fatte sulla stessa PR (28d31ed); correzioni alla pagina di supporto **approvate il 24/12** (punto 6), fatte sulla stessa PR (5bca23a); da fare dal Director: note per il revisore, età consigliata; 23 frasi della Home **approvate da William il 23/12** (`docs/design/T-048-testi.md`); altre notifiche, carte e Storico (A–H) **approvati il 23/12**, italiano completo; icona di D-066 controllata; circa 130 testi oggi solo in italiano nel codice |
| T-049 Il solito ora per ora: Slo dice se sei avanti o indietro (D-072) | Developer, QA | `task/T-049-solito` | **PR #77 in bozza, b9b331f**, 194 test, revisione indipendente fatta, schermate viste dal Director; mai su un iPhone vero; regola provata con dati finti; dalle 20 spinge comunque (D-073); frasi 24–28 e avviso della sera approvati |
| T-050 Collaudo di frasi, solito, lingue e strada, prima dei disegni nuovi | QA | `qa/T-050` | **fatto il 24/12 su cae4940, PR #81 in bozza (9de6a1e): nessun bloccante né medio**, quattro minori, solo Simulatore. Aggiornamento da 1.3 e 1.262.1, avviso della sera consegnato, Jolly, backup e primo avvio a posto. I minori sono in T-051; i disegni di T-046 si provano dopo il sì di William |
| T-051 Difetti minori di T-050, prima dei disegni | Developer, QA | `task/T-051-minori` | **PR #83 in bozza, 7375f52**, 211 test, otto punti su otto, visti solo sul Simulatore; il ritiro della notifica dopo la festa è letto nel codice, non visto. Riprova del QA insieme a T-052 |
| T-052 La città d'inverno e la sciarpa nell'app | Developer, QA | `task/T-052-citta` | **Fatta, PR #84 in bozza (440f7e1).** Home, altre schermate, widget, luci corrette; 211 test. Le pause viste nei video sono del registratore del Simulatore, non dell'app: la fluidità vera si guarda sull'iPhone di William. Due dettagli minimi del disegno, non urgenti, nell'Esito |
| T-053 Collaudo breve della città, prima di TestFlight | QA | `qa/T-053` | **fatto il 24/12, PR #85 in bozza: nessun bloccante né medio**, solo Simulatore. I quattro minori di T-050 corretti; due minori nuovi nel primo avvio → T-054 |
| T-054 Due difetti minori del primo avvio | Developer, QA | `task/T-054-primo-avvio` | **corretti il 24/12, PR #86 in bozza (63e32d4)**, visti dal Director nei video: la festa parte da sola una volta, il fumetto su SE è intero. **Riprovati dal QA il 24/12 con la Salute vera del Simulatore, PR #87 in bozza (431d98a): corretti, nessun difetto nuovo**, anche col Jolly e col regalo di Natale insieme alla festa. Non sul telefono. Non è nella build 1.264.1 |
| T-056 Ritocchi alla Home e widget più semplice, bozze (D-076) | Designer | `design/T-056-ritocchi` | **bozze mandate a William il 24/12** (e7879be): Home A, B, C; widget 1, 2; testo in basso. **Scelte da William il 24/12: Home B, widget 2.** Il Designer completa le misure |
| T-057 Apertura a ogni avvio in TestFlight, poi i ritocchi | Developer, QA | `task/T-057-ritocchi` | **parte A fatta, PR #88 in bozza (e53cd97)**, 215 test, solo Simulatore: apertura a ogni avvio in TestFlight, solito per il widget, minuti detti una volta. Corretta anche l'app che si chiudeva toccando una notifica ad app chiusa (917e8f9; c'era dalla 1.2, vista sul Simulatore con iOS 27): esce con la 2.0. **Parte B fatta (49438e9)**: Home B, widget 2, quattro testi nuovi in dieci lingue, 216 test. **Parte C fatta (fd9c032)**, 220 test, codice letto dal Director: il confronto resta anche dopo un aggiornamento a telefono bloccato (2 ore al massimo), francese più corto. Mai visti a schermo: li prova il QA |
| T-058 Collaudo breve dei ritocchi, prima di TestFlight | QA | `qa/T-058` | **fatto il 24/12, PR #89 in bozza**, solo rapporto: **nessun difetto bloccante né medio** su 49438e9 e fd9c032, solo Simulatore. Due minori, da sistemare prima dello store: «Siamo a metà!» detto anche a 6.240 su 10.000 (una volta); la descrizione dei widget nella galleria promette ancora minuti e serie. Al Designer: nel widget piccolo il numero è a 2–4 punti dal bordo alto. Mai visti: telefono vero bloccato, StandBy, aggiornamento dalla 1.2 |
| T-059 Il faccione di Slo a ogni avvio, corto, e «Siamo a metà!» solo a metà | Developer | `task/T-059-faccione` | **fatto il 24/12, PR #90 in bozza (c9679bf)**, 223 test, solo Simulatore. Faccia → Home in 1,8 s; dall'inizio del processo la Home è pronta a circa 4,0 s invece di 2,5 (Release, Simulatore), il blu dura circa 2 s comunque. **Sì di William (D-078):** **parte C fatta (61856bb)**, faccione corto anche in TestFlight, al primo avvio dopo un aggiornamento fino a 1 s di attesa; 222 test. Minore accettato: chiudendo del tutto l'app durante la faccia, la carta del Jolly o del regalo non torna (il Jolly sì). Poi T-061 e build. Mai provati: iPhone vero, VoiceOver, avvio da notifica |
| T-060 Immagini dello store per la 2.0 | Designer | `design/T-060-store` | sei definitive in italiano (ad79120): **sì di William, titoli compresi (D-079)**. Poi le dieci lingue, appena ci sono T-062 A e T-063 |
| T-061 Collaudo breve del faccione | QA | `qa/T-061` | **fatto il 24/12, PR #91 in bozza: nessun difetto grave né medio** su 61856bb, solo Simulatore; dopo l'aggiornamento dalla 1.265.1 dati conservati e faccia vista 5 volte su 5. Minore: sul Pro Max simulato due pause di circa 0,1 s durante la faccia, da chiedere a William sul telefono vero |
| T-062 Traduzioni: titoli delle immagini, galleria dei widget, privacy | Traduttore | `lang/T-062-testi`, privacy su `task/T-048-store` | in corso dal 24/12 |
| T-063 Widget piccolo, numero lontano dal bordo; testo della galleria | Developer | `task/T-063-widget` | in corso dal 24/12, sopra la #90; servirà un'altra build, da chiedere a William |
| T-008 Voce «NASTY»: carattere e testi italiani | Designer | `design/T-008-nasty` | fatto, unito 17/11 (#32): William sceglie il personaggio e approva i testi |

## 6. Dove si prova cosa
- **Linux / cloud:** `swift test` del core (`Sources/StepTellerCore`).
- **Mac mini:** Xcode, Simulatore, screenshot (`scripts/screenshots.sh`).
- **Telefono di William:** TestFlight, Salute vera, widget, notifiche, Apple Watch.
- **Che cosa vede chi prova su TestFlight:** ramo `task/T-055-stato-testflight` (sola lettura, `asc.py stato`, si avvia con un push su quel ramo; non in `main`). Il 24/12 alle 10 la 1.264.1 risultava disponibile ai
  collaudatori interni (`IN_BETA_TESTING`), ma a William è comparsa solo dopo, oltre un'ora e un quarto dall'accettazione: dirgli «è pronta» quando la vede lui, non quando Apple la accetta.

## 6b. Team
Tre sessioni, ognuna nel suo worktree: Designer `~/Developer/neat-design`, Developer `~/Developer/neat-dev`,
QA `~/Developer/neat-qa`. Parlano solo con il Director. Modello: Opus 5.5 o più economico, mai Fable (come briciola, D-046 là).

## 7. Documenti che restano validi
`ios/CLAUDE.md`, `RILASCIO.md` (numeri, registro, Novità), `CHANGELOG.md`, `STORE_CHECKLIST.md` (storico 1.0), `store/`, `localizzazione/`.
