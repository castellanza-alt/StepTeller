# NEAT — glossario delle traduzioni

Lo tiene il **Traduttore** (dal 18/11/2026, T-014). Raccoglie come i termini fissi di NEAT sono **già** tradotti
nelle 10 lingue, presi dai fogli e dai cataloghi (non inventati): foglio «Glossario» e foglio «Testi» di
`NEAT_testi_tradotti.xlsx` (da cui `scripts/cataloghi.py` genera i cataloghi `*.xcstrings`), `NEAT_store_tradotto.xlsx`,
`NEAT_novita.xlsx`. Le regole di prima (prompt per ChatGPT in questa cartella) restano valide.

Regola di fondo (D-005): si traduce solo italiano approvato da William. Le bozze portano nella colonna «Note del
traduttore» la scritta `BOZZA T-0xx` finché l'italiano non è approvato.

## 1. Termini fissi

| Italiano | EN | ES | FR | DE | PT-BR | JA | KO | ZH-Hans | ZH-Hant |
|---|---|---|---|---|---|---|---|---|---|
| NEAT | NEAT | NEAT | NEAT | NEAT | o NEAT | NEAT | NEAT | NEAT | NEAT |
| Jolly | Joker (pl. Jokers) | Comodín (pl. Comodines) | Joker (pl. Jokers) | Joker (pl. Joker) | Coringa (pl. Coringas) | おまもり (contatore 個) | 지킴이 (contatore 개) | 护身符 (contatore 枚) | 護身符 (contatore 枚) |
| serie / streak | streak | racha | série | Serie | sequência | 連続記録 | 연속 기록 | 连续记录 | 連續紀錄 |
| di fila | in a row | seguido(s) | d’affilée | in Folge | seguido(s) | {n}日連続 | {n}일 연속 | 连续{n}天 | 連續{n}天 |
| obiettivo | goal | objetivo | objectif | Ziel | meta | 目標 | 목표 | 目标 | 目標 |
| chiudere / raggiungere l'obiettivo | reach your goal | alcanzar tu objetivo | atteindre ton objectif | dein Ziel erreichen | atingir sua meta | 目標を達成する | 목표를 달성하다 | 达成目标 | 達成目標 |
| passi | steps | pasos | pas | Schritte (abbr. SCHR.) | passos | 歩 / 歩数 | 걸음 / 걸음 수 | 步 / 步数 | 步 / 步數 |
| promemoria (serale) | (evening) reminder | recordatorio (nocturno) | rappel (du soir) | (Abend)erinnerung | lembrete (noturno) | (夜の)リマインダー | (저녁) 알림 | (晚间)提醒 | (晚間)提醒 |
| Notifiche (sezione, 1.2) | Notifications | Notificaciones | Notifications | Mitteilungen | Notificações | 通知 | 알림 | 通知 | 通知 |
| Salute (app Apple) | Health | Salud | Santé | Health | Saúde (no Saúde) | ヘルスケア | 건강 (건강 앱) | 健康 («健康») | 健康 (「健康」) |
| Backup | Backup | Copia de seguridad | Sauvegarde | Backup | Backup | バックアップ | 백업 | 备份 | 備份 |
| iCloud | iCloud | iCloud | iCloud | iCloud | iCloud (o iCloud) | iCloud | iCloud | iCloud | iCloud |
| account Apple | Apple Account | cuenta de Apple | compte Apple | Apple Account | Conta Apple | Apple Account | Apple 계정 | Apple 账户 | Apple 帳號 |
| tappeto | treadmill | cinta de correr | tapis de course | Laufband | esteira | トレッドミル | 러닝머신 | 跑步机 | 跑步機 |
| Storico | History | Historial | Historique | Verlauf | Histórico | 履歴 | 기록 | 历史记录 | 歷史紀錄 |
| Impostazioni | Settings | Ajustes | Réglages | Einstellungen | Ajustes | 設定 | 설정 | 设置 | 設定 |
| FATTO! | DONE! | ¡LISTO! | FAIT ! | FERTIG! | FEITO! | やった！ | 해냈다! | 搞定！ | 搞定！ |

Unità: km, km/h, MI, mph restano uguali in tutte le lingue; «K» per le migliaia anche in JA/KO/ZH. Numeri, date, mesi:
li formatta iOS. Cinese tradizionale = variante di Taiwan.

## 2. Tono per lingua

| Lingua | Forma | Note |
|---|---|---|
| EN | «you», diretto, frasi corte | |
| ES | «tú» (tus, alcanzas) | spagnolo neutro, «¡…!» davanti |
| FR | «tu» (ton, tes) | spazio prima di `! ? : ;`, apostrofo tipografico `’` |
| DE | «du» (dein, deine) | |
| PT-BR | «você» (sua, seu) | brasiliano: meta, esteira, celular |
| JA | misto: です・ます nelle Impostazioni e in VoiceOver, colloquiale (〜よ, 〜だよ) nell'introduzione e nelle notifiche | vedi incoerenza 3.4 |
| KO | 해요체 (〜요) | VoiceOver di Home e festa in 합니다체: vedi 3.5 |
| ZH-Hans / ZH-Hant | «你» | punteggiatura a tutta larghezza (：，。！) |

MAIUSCOLO dove l'italiano è maiuscolo (titoli manga); JA/KO/ZH ignorano il maiuscolo. Il «Limite» è in caratteri,
segnaposto sostituiti da numeri tipici (2 cifre, passi a 5).

## 3. Incoerenze trovate (non corrette, da decidere)

1. **`set.reminder.section`** (corretta in T-014): l'italiano è diventato «Notifiche» in T-011, ma **tutte** le 9 lingue
   dicevano ancora «Evening reminder», «Recordatorio nocturno»…
2. **EN, apostrofo**: quasi ovunque `'` (isn't, today's), ma `’` in `set.backup.note` («streak’s»). Va scelto uno.
3. **ES, obiettivo**: nell'app e nel glossario «objetivo», nella descrizione dello store «meta» («llegar a tu meta»,
   «alcanzas tu meta»).
4. **JA, tono**: Impostazioni e VoiceOver in です・ます, introduzione e notifiche (`n.*`) colloquiali con よ / だよ.
   I testi 1.2 seguono le notifiche (colloquiale) per le notifiche e i pop-up, です・ます per la nota delle Impostazioni.
5. **KO, registro**: `home.steps.vo` e `party.vo` in 합니다체, il resto in 해요체.
6. **KO, «알림»**: lo stesso termine per «promemoria» (`intro.4.kicker`, prima la sezione «저녁 알림») e ora per la sezione «Notifiche».
   Si capisce, ma il glossario del foglio dà 알림 = promemoria.
7. **EN/ES/FR/PT, Jolly disponibili**: `top.jolly.vo` «Jokers available», `st.jolly.vo` «Jokers ready» (ES disponibles /
   listos ecc.). Due parole per la stessa cosa in VoiceOver.
8. **Account Apple, maiuscole**: ES «cuenta de Apple» e FR «compte Apple» in minuscolo, mentre Apple scrive il nome con
   la maiuscola («Cuenta de Apple», «Compte Apple»); da verificare sulle pagine Apple prima di cambiarlo.
9. **ZH, spazi attorno alle parole latine**: «Apple 账户», «NEAT 备份», «使用 iCloud» con lo spazio; «无需打开App», «iCloud中»,
   «打开NEAT» senza. Nei testi della 1.2 si usa lo spazio («App 内», «iOS 会»); i testi più vecchi sono da uniformare.
10. **ES, `top.jolly`**: «COMODINES» ha 9 caratteri contro un limite di 8 (già annotato nel foglio, da guardare a
    schermo).
11. **Italiano (non mio da cambiare)**: «serie» e «streak» convivono nell'italiano; nelle traduzioni c'è un solo
    termine per lingua, come chiede il glossario.

## 4. Testi della 1.2 (T-014)

Italiano approvato da William il 19/11/2026. Righe tradotte nelle 9 lingue (nota «T-014 (Traduttore, 19/11)»):
`set.reminder.section`, `set.notify.toggle`, `set.notify.note`, `set.season.toggle`, `set.season.note`, 17 righe
`jolly.*` e 4 `jolly.gift.*` (pop-up), 9 righe `notif.*` (notifiche): 35 righe.
Scelte che valgono anche dopo:
- Pop-up: William ha visto parole uscire dal riquadro. Le targhette (`jolly.count`, `jolly.left`, una riga) e le frasi
  (2 righe) restano vicine alla lunghezza dell'italiano: dove EN/ES/FR/DE/PT erano molto più lunghe sono state
  accorciate (es. EN «YOU HAVE {n} JOKERS», DE «JETZT {n} JOKER», FR «ENCORE {n} JOKERS»).
- Dove l'app passa i numeri come testo e non come plurale (`{serie}`, `{n}` in `notif.jollyEarned.body`,
  `notif.jollyUsed.body`, `jolly.*.vo`), le lingue con il plurale usano la forma «Jokers left: {n}», «Jokers
  available: {n}», che regge anche con 1.
- Le righe `.one` / `.other` in JA/KO/ZH: iOS usa solo `.other`, quindi la frase di `.other` deve stare bene anche con 1.
- Controllo automatico (19/11): nessuna riga ha l'italiano fuori dalla colonna italiana, salvo parole uguali nelle due
  lingue già prima della 1.2 (Tema, Sistema, Backup, Serie, Privacy, Media).

## 5. NEAT NASTY (1.3, T-025)

Battute in `docs/design/T-021-nasty/catalogo/lingue/` (D-044…D-046), riscritte da ChatGPT e riviste dal Traduttore il
19/11/2026. Valgono i termini fissi della sezione 1 (in ES «objetivo», non «meta»; in ZH il contatore di 护身符 è 枚).

| Italiano | EN | ES | FR | DE | PT-BR | JA | KO | ZH-Hans | ZH-Hant |
|---|---|---|---|---|---|---|---|---|---|
| soprammobile (nomignolo, uno solo) | paperweight | florero | bibelot | Staubfänger | enfeite de estante | 置物 | 장식품 | 摆件 | 擺飾 |
| divano | couch | sofá | canapé | Sofa | sofá | ソファ | 소파 | 沙发 | 沙發 |
| **Normale** (livello 1) | Normal | Normal | Normal | Normal | Normal | ふつう | 보통 | 普通 | 普通 |
| **Piccante** (livello 2) | Spicy | Picante | Piquant | Bissig | Picante | ピリ辛 | 매운맛 | 辛辣 | 辛辣 |
| **Senza pietà** (livello 3, di serie, D-047) | No mercy | Sin piedad | Sans pitié | Gnadenlos | Sem dó | 容赦なし | 무자비 | 毫不留情 | 毫不留情 |
| Voce (sezione di Impostazioni) | Voice | Voz | Voix | Stimme | Voz | 口調 | 말투 | 语气 | 語氣 |
| Notifiche di NEAT: Poche · Normali · Tante | NEAT notifications: Few · Normal · Lots | Notificaciones de NEAT: Pocas · Normales · Muchas | Notifications de NEAT : Peu · Normal · Beaucoup | Mitteilungen von NEAT: Wenige · Normal · Viele | Notificações do NEAT: Poucas · Normais · Muitas | NEATの通知：少なめ · ふつう · 多め | NEAT 알림: 적게 · 보통 · 많이 | NEAT 通知：少 · 正常 · 多 | NEAT 通知：少 · 一般 · 多 |

Nomi dei livelli (T-028, 19/11/2026): al massimo 10 caratteri, perché stanno in un selettore a tre segmenti anche su
iPhone SE (circa 90 pt a segmento). «NASTY» resta solo il nome interno. DE «Bissig» (mordace) invece di «Scharf», che
in tedesco ha anche un senso sessuale; PT «Sem dó» è il modo brasiliano parlato (alternativa più lunga «Sem
piedade», 11); JA, KO e ZH chiamano la sezione Voce «tono di parlare» (口調, 말투, 语气/語氣) perché NEAT non ha audio.
Nei testi dello store i nomi dei livelli ci sono, le parolacce no.

Tono: NEAT dà del tu come nell'app; in JA e KO le battute usano il registro rozzo (お前, 〜やがれ; 반말) invece di
です・ます e 해요체, perché è un personaggio che insulta. Il livello Piccante resta senza parolacce (JA «君», 〜ね).
Parolacce del livello NASTY: EN fuck/shit; ES puta/mierda/carajo (spagnolo neutro); FR putain/merde/bordel; DE
Scheiße/verdammt; PT porra/caralho/merda; JA クソ e registro; KO 씨발/존나/좆; ZH-Hans 他妈/操; ZH-Hant 幹/靠 (Taiwan).
Niente bestemmie e niente insulti a gruppi.

## 6. NEAT 2.0, Slo (T-048)

Italiano approvato da William (23 e 24/12/2026). 263 righe tradotte il 24/12/2026 in `NEAT_2.0_testi_nuovi.xlsx`.
Slo parla in prima persona ed è **femmina** ovunque la lingua lo dica (ES «lista», FR «prête», «Enchantée», PT «pronta»,
«a Slo»). Il nome non si traduce e resta in lettere latine. «Noi» = Slo e chi legge, che camminano insieme.

| Italiano | EN | ES | FR | DE | PT-BR | JA | KO | ZH-Hans | ZH-Hant |
|---|---|---|---|---|---|---|---|---|---|
| traguardo (il posto dove aspetta Slo) | finish line | meta | ligne d’arrivée | Ziel | linha de chegada | ゴール | 결승선 | 终点 | 終點 |
| traguardo (i passi del giorno) | goal | objetivo | objectif | Ziel | meta | 目標 | 목표 | 目标 | 目標 |
| la strada, il cammino | road | camino | chemin | Weg | caminho | 道 | 길 | 路 | 路 |
| un quarto / metà / tre quarti | a quarter / halfway / three quarters | un cuarto (del camino) / la mitad / tres cuartos | un quart / la moitié / trois quarts | ein Viertel / die Hälfte / drei Viertel | um quarto (do caminho) / metade / três quartos | 4分の1 / 半分 / 4分の3 | 4분의 1 / 절반 / 4분의 3 | 四分之一 / 一半 / 四分之三 | 四分之一 / 一半 / 四分之三 |
| avanti rispetto al solito | ahead … more than usual | por delante … más que de costumbre | de l’avance … de plus que d’habitude | vorn … mehr als sonst | na frente … a mais que o normal | いつもより…多い | 평소보다 … 많아요 | 比平时多… | 比平時多… |
| indietro rispetto al solito | behind your usual | menos que de costumbre | de moins que d’habitude | weniger als sonst | a menos que o normal | いつもより…少なめ | 평소보다 … 적어요 | 比平时少… | 比平時少… |
| Dai, … (la spinta della sera) | Come on, | Vamos, | Allez, | Komm, | Vai, | さあ、 | 자, | 来吧， | 來吧， |
| bastano {min} minuti | just {min} minutes will do it | basta con {min} minutos | {min} minutes suffisent | {min} Minuten reichen | {min} minutos já bastam | {min}分あれば足りるよ | {min}분이면 돼요 | {min}分钟就够 | {min}分鐘就夠 |
| ci ha pensato un Jolly | a Joker had your back | un Comodín al rescate | un Joker a assuré | ein Joker hat geholfen | um Coringa resolveu | おまもりが守ったよ | 지킴이가 지켜줬어요 | 护身符帮了忙 | 護身符幫了忙 |

Regole nate qui:
- **«Ne» dopo un numero** («Te ne restano 2»): dove la lingua non ha «ne» si scrive il nome del Jolly, se no sembrano giorni.
  In tedesco serve comunque: «2.» a fine frase si legge «secondo».
- **ES e PT, un quarto**: «cuarto» e «quarto» sono anche una stanza, quindi nelle frasi «del camino», «do caminho».
- **PT, «anche 10 minuti»**: mai «até 10 minutos», che vuol dire «al massimo 10 minuti».
- **ES neutro**: «Vamos», «promedio»; non «Venga», «de media», che sono della Spagna.
- **DE, {giorno}**: due punti («Sonntag, 13. Dezember: Das Ziel…»), perché dopo «Am» la data andrebbe declinata.
- **FR**: nei testi della 2.0 lo spazio prima di `! ? : ;` è fisso (U+00A0), così il segno non va a capo da solo.
- **Un solo giorno**: «1 day in a row» e «1 Tag in Folge» non si dicono; EN «1-day streak», DE «1 Tag Serie».
- **Chi legge**: in EN, DE, JA, KO e ZH le tre forme (f, m, n) sono uguali. Cambiano solo in ES, FR e PT-BR.

Testi dello store della 2.0 (24/12/2026, `store.promo`, `store.description`, `novita.2.0`):

| Italiano | EN | ES | FR | DE | PT-BR | JA | KO | ZH-Hans | ZH-Hant |
|---|---|---|---|---|---|---|---|---|---|
| tartaruga (Slo) | tortoise | tortuga | tortue | Schildkröte | tartaruga | カメ | 거북이 | 小乌龟 | 小烏龜 |
| una città a fumetti | a comic-book city | una ciudad de cómic | une ville de bande dessinée | eine Comic-Stadt | uma cidade de quadrinhos | マンガのような街 | 만화 속 도시 | 漫画般的城市 | 漫畫般的城市 |
| dà una spinta | gives you a nudge | te da un empujoncito | te donne un petit coup de pouce | gibt dir einen kleinen Schubs | dá um empurrãozinho | そっと背中を押す | 살짝 힘을 실어줘요 | 推你一把 | 推你一把 |

- **EN**: «tortoise», non «turtle», che per gli inglesi è quella di mare. **ZH**: sempre «小», perché «乌龟» da solo è anche un insulto.
- **«Se ne salti uno»**: si scrive «un giorno», se no sembra di saltare un Jolly.
- **ES**: nello store ora «objetivo», come nell'app; «meta» resta solo per il traguardo e nel sottotitolo, che non cambia.
