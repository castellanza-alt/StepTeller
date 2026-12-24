#!/bin/bash
# T-060: le schermate vere per le immagini dello store, in italiano, 1320 x 2868. Build Debug di 61856bb (task/T-059-faccione), dati finti delle prove.
# Uso: scatta.sh APP [nome...]     APP = .../Debug-iphonesimulator/StepTeller.app     nomi: giorno notte festa storico grafico salute blocco solito (senza nomi: tutte)
# Scrive t060/schermate/NOME.png, poi `python store.py`. Un simulatore solo, suo («T060»), spento alla fine (T060_ACCESO=1: resta acceso, da spegnere a mano); non cancella niente.
# Numeri: 6.240 passi alle 9:41 (Home di giorno, Storico, blocco schermo, widget), 7.300 alle 20:41, 10.400 alla festa; serie 22 e Jolly 3, 23 giorni alla festa: li danno gli stessi dati finti.
# Ore: di notte 20:41 (la notte dell'app comincia alle 20:30, la spinta dei minuti alle 20). La festa e' alle 19:41: luce della sera, e dalle 20:30 con l'obiettivo preso Slo dorme.
# L'ora e' vera per tutta l'app, non solo per Slo: il fuso (TZ) fa si' che adesso siano le 9:41 (o l'ora voluta) di oggi. Serve al confronto col solito, che l'app fa con l'orologio vero.
# I giorni dello Storico sono quelli veri di oggi: di lunedi' il grafico ha una barra sola, da giovedi' in poi almeno quattro. Dal 25/12 al 6/1 debugNow al 20/12, se no arriva il regalo di Natale.
# Attese lunghe: all'apertura il contatore sale da zero, e troppo presto si fotografa un numero a meta'.
# T060_RAFFICA=cartella: di ogni nome fa una raffica, da cui si sceglie e si copia a mano in schermate/NOME.png (serve a festa e salute).
# `solito`: niente immagine, l'app conta 6.240 passi con un solito finto («ufficio») e lascia ai widget il confronto, che vale due ore. I due widget si mettono a mano sulla schermata Home
# (chiara): tenere premuto, Modifica, Aggiungi widget, NEAT; poi si salva widget.png.
set -euo pipefail
APP="$1"; shift; NOMI="${*:-giorno notte festa storico grafico salute blocco solito}"
OUT="${T060_OUT:-/Volumes/SSD/Temp/NEAT/t060/schermate}"; BID=it.castellanza.stepteller; mkdir -p "$OUT"
[ -d "$APP" ] || { echo "non trovo $APP"; exit 1; }
UDID=$(xcrun simctl list devices available -j | python3 -c "import json,sys;print(next((d['udid'] for v in json.load(sys.stdin)['devices'].values() for d in v if d['name']=='T060'),''))")
if [ -z "$UDID" ]; then
  RUNTIME=$(xcrun simctl list runtimes available -j | python3 -c "import json,sys;r=[x for x in json.load(sys.stdin)['runtimes'] if x['platform']=='iOS'];print(max(r,key=lambda x:[int(n) for n in x['version'].split('.')])['identifier'])")
  UDID=$(xcrun simctl create T060 com.apple.CoreSimulator.SimDeviceType.iPhone-17-Pro-Max "$RUNTIME")
fi
[ -n "${T060_ACCESO:-}" ] || trap 'xcrun simctl shutdown "$UDID" >/dev/null 2>&1 || true' EXIT
xcrun simctl boot "$UDID" 2>/dev/null || true; xcrun simctl bootstatus "$UDID" -b >/dev/null
xcrun simctl ui "$UDID" appearance light
xcrun simctl install "$UDID" "$APP"
xcrun simctl spawn "$UDID" defaults write $BID stepteller.reminder.on -bool NO

fuso() { python3 -c "
import datetime as d,sys
u=d.datetime.now(d.timezone.utc); h,m=map(int,sys.argv[1].split(':')); o=d.date.today(); x=round((d.datetime(o.year,o.month,o.day,h,m,30)-u.replace(tzinfo=None)).total_seconds()/60)
assert -720<=x<=840,'a quest ora il fuso non basta: riprovare piu tardi'; print('GMT%s%02d%02d'%('+-'[x<0],abs(x)//60,abs(x)%60))" "$1"; }
GIORNO="${T060_GIORNO:-$(date +%F)}"

scatta() { # nome ora attesa argomenti...
  local nome=$1 ora=$2 attesa=$3; shift 3
  xcrun simctl terminate "$UDID" $BID >/dev/null 2>&1 || true
  xcrun simctl status_bar "$UDID" override --time "$ora" --dataNetwork wifi --wifiMode active --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState discharging --batteryLevel 100
  SIMCTL_CHILD_TZ=$(fuso "$ora") xcrun simctl launch --terminate-running-process "$UDID" $BID "$@" -stepteller.goal 10000 -stepteller.speed 4.0 \
    -stepteller.debugNow "${GIORNO}T$ora" -AppleLanguages "(it)" -AppleLocale it_IT >/dev/null
  sleep "$attesa"
  if [ -n "${T060_RAFFICA:-}" ]; then      # piu' scatti di fila, per scegliere il momento (Slo che esulta, occhi aperti): RAFFICA/nome-01.png ...
    for i in $(seq -w 1 "${T060_VOLTE:-12}"); do xcrun simctl io "$UDID" screenshot "$T060_RAFFICA/$nome-$i.png" >/dev/null 2>&1; done; echo "$nome: raffica"; return 0
  fi
  [ "$nome" != solito ] || { echo "solito: fatto"; return 0; }
  xcrun simctl io "$UDID" screenshot "$OUT/$nome.png" >/dev/null 2>&1
  echo "$nome $(sips -g pixelWidth -g pixelHeight "$OUT/$nome.png" | awk '/pixel/{printf "%s ",$2}')"
}
S=-stepteller
for n in $NOMI; do case "$n" in
  giorno)  scatta giorno  09:41 16 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day ;;
  notte)   scatta notte   20:41 16 $S.debugSteps 7300 $S.debugHistory 1 $S.themeMode night ;;
  festa)   scatta festa   19:41 "${T060_ATTESA:-9}" $S.debugSteps 10400 $S.debugHistory 1 $S.themeMode day $S.debugLight sera $S.debugCelebrate goal ;;
  storico) scatta storico 09:41 10 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico ;;
  grafico) scatta grafico 09:41 10 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico $S.debugScroll 0.62 ;;
  salute)  scatta salute  20:41 "${T060_ATTESA:-12}" $S.debugOnboarding 4 $S.themeMode night ;;
  blocco)  scatta blocco  09:41 5 $S.debugSteps 6240 $S.debugWidget 1 $S.themeMode day ;;
  solito)  xcrun simctl spawn "$UDID" defaults write group.$BID debugWidgetSteps -int 6240
           scatta solito  09:41 6 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugSolito ufficio ;;
  *) echo "nome sconosciuto: $n"; exit 1 ;;
esac; done
