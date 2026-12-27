#!/bin/bash
# T-060: le schermate vere per le immagini dello store, dieci lingue di fila, 1320 x 2868. Build Debug del commit indicato dal Director, dati finti delle prove.
# Uso: scatta.sh APP [lingua...]     APP = .../Debug-iphonesimulator/StepTeller.app     senza lingue: it en es fr de pt-BR ja ko zh-Hans zh-Hant (circa mezz'ora, in sottofondo)
#      T060_NOMI="notte festa" scatta.sh APP de      solo quelle schermate; nomi: giorno notte festa storico grafico salute blocco widget
# Scrive t060/schermate/<lingua>/NOME.png, poi `python store.py`. Un simulatore solo, suo («T060», iPhone 17 Pro Max), spento alla fine; non cancella niente.
#
# Lingua: si cambia quella del telefono, a simulatore spento, non solo quella dell'app: cosi' il widget, che e' un programma a parte, parla la stessa lingua. Poi si riaccende.
# Widget: i due widget NEAT (piccolo e medio) sono gia' sulla schermata Home del simulatore, messi a mano una volta; restano anche dopo il riavvio e il cambio di build.
#   Se stanno su un'altra pagina, a simulatore spento quella pagina diventa la prima (prima_pagina, con copia di IconState.plist). L'app conta 6.240 passi con un solito finto
#   («ufficio») e lascia il confronto ai widget, che si ridisegnano perche' un attimo prima i passi erano altri. L'immagine e' la schermata Home vera.
# Numeri: 6.240 passi alle 9:41 (Home di giorno, Storico, blocco schermo, widget), 7.300 alle 20:41, 10.400 alla festa; serie 22 e Jolly 3, 23 giorni alla festa: li danno gli stessi dati finti.
# Ore: di notte 20:41 (la notte dell'app comincia alle 20:30, la spinta dei minuti alle 20). La festa e' alle 19:41: luce della sera, e dalle 20:30 con l'obiettivo preso Slo dorme.
#   L'ora e' vera per tutta l'app, non solo per Slo: il fuso (TZ) fa si' che adesso siano le 9:41 (o l'ora voluta) di oggi. Serve al confronto col solito. In alto, l'ora come la scrive ogni paese.
# Giorno: per Slo e' sempre T060_GIORNO, il 24/12/2026 (prima del regalo di Natale). Lo Storico e il confronto usano pero' il giorno vero, che non si puo' fingere: percio' tutte le lingue lo stesso
#   giorno (si ferma se in schermate/ ce n'e' un altro), di giovedi' o venerdi' (prima la settimana ha poche barre; sabato e domenica il confronto direbbe 5.900 piu' del solito), fra le 9:41 e le 22:30.
# Slo che esulta, occhi aperti: di notte (10 scatti), festa (25, subito: esulta solo nei primi secondi) e salute (12) si fa una raffica in t060/raffica, e store.py sceglie quello piu' vicino all'italiano approvato.
set -Eeuo pipefail
APP="$1"; shift; LINGUE="${*:-it en es fr de pt-BR ja ko zh-Hans zh-Hant}"; NOMI="${T060_NOMI:-giorno fascia notte festa salute}"
T060=${NEAT_STORE:-/Volumes/SSD/Temp/NEAT/t073}; OUT=$T060/schermate; RAFFICA=$T060/raffica; BID=it.castellanza.stepteller; GIORNO="${T060_GIORNO:-2026-12-24}"
QUI="$(cd "$(dirname "$0")" && pwd)"; PY=/Volumes/SSD/Temp/NEAT/t037-animato/venv/bin/python; export PYTHONDONTWRITEBYTECODE=1; mkdir -p "$OUT" "$RAFFICA"
[ -d "$APP" ] || { echo "non trovo $APP"; exit 1; }
OGGI=$(date +%F); case "$NOMI" in *storico*|*grafico*|*widget*) CONTA=1 ;; *) CONTA= ;; esac      # solo queste mostrano il giorno vero
case "$(date +%u)${CONTA:-no}" in 41|51|?no) ;; *) [ -n "${T060_FORZA:-}" ] || { echo "oggi non e' giovedi' o venerdi': vedi «Giorno» (T060_FORZA=1 per farlo lo stesso)"; exit 1; } ;; esac
if [ -n "$CONTA" ] && [ -f "$OUT/giorno.txt" ] && [ "$(cat "$OUT/giorno.txt")" != "$OGGI" ] && [ -z "${T060_FORZA:-}" ]; then echo "le schermate sono del $(cat "$OUT/giorno.txt"): rifarle tutte (T060_FORZA=1)"; exit 1; fi
[ -z "$CONTA" ] || echo "$OGGI" > "$OUT/giorno.txt"

UDID=$(xcrun simctl list devices available -j | python3 -c "import json,sys;print(next((d['udid'] for v in json.load(sys.stdin)['devices'].values() for d in v if d['name']=='T060'),''))")
[ -n "$UDID" ] || { echo "manca il simulatore «T060» (iPhone 17 Pro Max) coi due widget NEAT sulla schermata Home"; exit 1; }
DATI=$(xcrun simctl list devices -j | python3 -c "import json,sys;print(next(d['dataPath'] for v in json.load(sys.stdin)['devices'].values() for d in v if d['udid']==sys.argv[1]))" "$UDID")
spegni() { xcrun simctl shutdown "$UDID" >/dev/null 2>&1 || true; }
trap spegni EXIT; trap 'echo "fermo alla riga $LINENO (${L:-})"' ERR; INSTALLATA=

paese() { case "$1" in it) echo it_IT ;; en) echo en_US ;; es) echo es_ES ;; fr) echo fr_FR ;; de) echo de_DE ;; pt-BR) echo pt_BR ;; ja) echo ja_JP ;; ko) echo ko_KR ;; zh-Hans) echo zh_CN ;; zh-Hant) echo zh_TW ;; *) echo "lingua sconosciuta: $1" >&2; exit 1 ;; esac; }
mostra() { case "$1" in it|es|fr|de|pt-BR|zh-Hans) echo "$2" ;; ja) echo "${2#0}" ;; *) python3 -c "import sys;h,m=sys.argv[1].split(':');print('%d:%s'%((int(h)-1)%12+1,m))" "$2" ;; esac; }      # la stessa di ORE in store.py
fuso() { python3 -c "
import datetime as d,sys
u=d.datetime.now(d.timezone.utc); h,m=map(int,sys.argv[1].split(':')); o=d.date.today(); x=round((d.datetime(o.year,o.month,o.day,h,m,30)-u.replace(tzinfo=None)).total_seconds()/60)
q=d.datetime.now(); assert (9,41)<=(q.hour,q.minute)<=(22,30),'si puo fare solo fra le 9:41 e le 22:30'; print('GMT%s%02d%02d'%('+-'[x<0],abs(x)//60,abs(x)%60))" "$1"; }

telefono_in() { # lingua: a simulatore spento cambia lingua e paese del telefono e mette i widget sulla prima pagina
  spegni; "$PY" "$QUI/simulatore.py" "$DATI" "$1" "$(paese "$1")" "$BID"
  xcrun simctl boot "$UDID"; xcrun simctl bootstatus "$UDID" -b >/dev/null
  xcrun simctl ui "$UDID" appearance light; [ -n "$INSTALLATA" ] || { xcrun simctl install "$UDID" "$APP"; INSTALLATA=1; }; xcrun simctl spawn "$UDID" defaults write $BID stepteller.reminder.on -bool NO
}
barra() { xcrun simctl status_bar "$UDID" override --time "$(mostra "$L" "$1")" --dataNetwork wifi --wifiMode active --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState discharging --batteryLevel 100; }
lancia() { # ora argomenti...
  local ora=$1; shift; barra "$ora"; local tz; tz=$(fuso "$ora")
  SIMCTL_CHILD_TZ=$tz xcrun simctl launch --terminate-running-process "$UDID" $BID "$@" -stepteller.goal 10000 -stepteller.speed 4.0 \
    -stepteller.debugNow "${GIORNO}T$ora" -AppleLanguages "($L)" -AppleLocale "$(paese "$L")" >/dev/null
}
foto() { xcrun simctl io "$UDID" screenshot "$1" >/dev/null 2>&1; }
scatto() { # nome ora attesa argomenti...      attese lunghe: all'apertura il contatore sale da zero, e troppo presto si fotografa un numero a meta'
  local nome=$1 ora=$2 attesa=$3; shift 3; lancia "$ora" "$@"; sleep "$attesa"
  for i in 1 2 3 4 5 6; do foto "$OUT/$L/$nome.png"; "$PY" "$QUI/store.py" pulita "$OUT/$L/$nome.png" && return 0; sleep 4; done; echo "   $nome: resta la barretta grigia, NON VA"; }
raffica() { # nome ora attesa volte argomenti...      se nessuno scatto va bene si riapre l'app, fino a sei volte
  local nome=$1 ora=$2 attesa=$3 volte=$4; shift 4
  for giro in 1 2 3 4 5 6; do
    lancia "$ora" "$@"; sleep "$attesa"; for i in $(seq -w 1 "$volte"); do foto "$RAFFICA/$L-$nome-$giro$i.png"; done
    "$PY" "$QUI/store.py" scegli "$L" "$nome" && return 0
  done; }

S=-stepteller
# I passi ora per ora (T-068): giorno di lavoro con pausa pranzo, passeggiata la sera; la somma e' il numero grande, l'ultima ora quella dello schermo. Di giorno sono quelle del disegno approvato (T-067).
MATTINO=7:320,8:1180,9:240,10:180,11:260,12:410,13:1460,14:220,15:190,16:380,17:1400      # 6.240 alle 17:41
SERA=$MATTINO,18:460,19:380,20:220                                                          # 7.300 alle 20:41
FESTA=7:420,8:1480,9:310,10:240,11:330,12:520,13:1780,14:260,15:240,16:420,17:1650,18:900,19:1850      # 10.400 alle 19:41
for L in $LINGUE; do
  echo "== $L ($(date +%H:%M))"; mkdir -p "$OUT/$L"; telefono_in "$L"
  # a simulatore appena acceso l'app va a scatti: la festa perde l'esultanza e i widget restano senza la riga del solito. Se non si comincia dalla Home, prima la si apre a vuoto
  case "$NOMI" in giorno*) ;; *) for _ in 1 2 3; do lancia 09:41 -stepteller.debugSteps 6240 -stepteller.debugHistory 1 -stepteller.themeMode day; sleep 9; done ;; esac
  for n in $NOMI; do case "$n" in
    giorno)  scatto  giorno  17:41 16 $S.debugSteps 6240 $S.debugOre $MATTINO $S.debugHistory 1 $S.themeMode day ;;
    fascia)  for c in nero bianco; do scatto "giorno-$c" 17:41 13 $S.debugSteps 6240 $S.debugOre $MATTINO $S.debugHistory 1 $S.themeMode day $S.debugMondo "$T060/mondi/$c"; done ;;
    notte)   raffica notte   20:41 16 10 $S.debugSteps 7300 $S.debugOre $SERA $S.debugHistory 1 $S.themeMode night ;;
    festa)   raffica festa   19:41 5 25 $S.debugSteps 10400 $S.debugOre $FESTA $S.debugHistory 1 $S.themeMode day $S.debugLight sera $S.debugCelebrate goal ;;
    storico) scatto  storico 09:41 10 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico ;;
    grafico) scatto  grafico 09:41 10 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico $S.debugScroll 0.62 ;;
    salute)  raffica salute  20:41 12 12 $S.debugOnboarding 4 $S.themeMode night ;;
    blocco)  scatto  blocco  09:41 5 $S.debugSteps 6240 $S.debugWidget 1 $S.themeMode day ;;
    widget)  lancia 09:41 $S.debugSteps 6000 $S.debugHistory 1 $S.themeMode day; sleep 5
             lancia 09:41 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugSolito ufficio; sleep 8
             xcrun simctl terminate "$UDID" $BID >/dev/null 2>&1 || true; sleep 10; foto "$OUT/$L/widget.png" ;;
    *) echo "nome sconosciuto: $n"; exit 1 ;;
  esac; echo "   $n"; done
done
echo "fatto ($(date +%H:%M))"
