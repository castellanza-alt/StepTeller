#!/bin/bash
# T-060: le schermate vere per le immagini dello store, in italiano, 1320 x 2868. Build Debug di task/T-059-faccione, dati finti delle prove.
# Uso: scatta.sh APP [nome...]     APP = .../Debug-iphonesimulator/StepTeller.app     nomi: notte festa storico grafico salute blocco (senza nomi: tutte)
# Scrive t060/schermate/NOME.png, poi `python store.py`. Un simulatore solo, suo («T060»), spento alla fine; non cancella niente.
# Numeri: 6.240 passi alle 9:41 (Storico, blocco schermo), 7.300 alle 20:41, 10.400 alla festa; serie 22 e Jolly 3, 23 giorni alla festa: li danno gli stessi dati finti.
# Ore: di notte 20:41 (la notte dell'app comincia alle 20:30, la spinta dei minuti alle 20). La festa e' alle 19:41: luce della sera, e dalle 20:30 con l'obiettivo preso Slo dorme.
# La data finta (20/12) serve solo a Slo: dal 25/12 arriverebbe il regalo di Natale. I giorni dello Storico sono quelli veri di oggi: di lunedi' il grafico ha una barra sola.
# `widget` non e' qui: i due widget si mettono a mano sulla schermata Home (chiara), con gli stessi passi e il solito finto, e si salva widget.png.
set -euo pipefail
APP="$1"; shift; NOMI="${*:-notte festa storico grafico salute blocco}"
OUT="${T060_OUT:-/Volumes/SSD/Temp/NEAT/t060/schermate}"; BID=it.castellanza.stepteller; mkdir -p "$OUT"
[ -d "$APP" ] || { echo "non trovo $APP"; exit 1; }
UDID=$(xcrun simctl list devices available -j | python3 -c "import json,sys;print(next((d['udid'] for v in json.load(sys.stdin)['devices'].values() for d in v if d['name']=='T060'),''))")
if [ -z "$UDID" ]; then
  RUNTIME=$(xcrun simctl list runtimes available -j | python3 -c "import json,sys;r=[x for x in json.load(sys.stdin)['runtimes'] if x['platform']=='iOS'];print(max(r,key=lambda x:[int(n) for n in x['version'].split('.')])['identifier'])")
  UDID=$(xcrun simctl create T060 com.apple.CoreSimulator.SimDeviceType.iPhone-17-Pro-Max "$RUNTIME")
fi
trap 'xcrun simctl shutdown "$UDID" >/dev/null 2>&1 || true' EXIT
xcrun simctl boot "$UDID" 2>/dev/null || true; xcrun simctl bootstatus "$UDID" -b >/dev/null
xcrun simctl ui "$UDID" appearance light
xcrun simctl install "$UDID" "$APP"
xcrun simctl spawn "$UDID" defaults write $BID stepteller.reminder.on -bool NO

scatta() { # nome ora attesa argomenti...
  local nome=$1 ora=$2 attesa=$3; shift 3
  xcrun simctl terminate "$UDID" $BID >/dev/null 2>&1 || true
  xcrun simctl status_bar "$UDID" override --time "$ora" --dataNetwork wifi --wifiMode active --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState discharging --batteryLevel 100
  xcrun simctl launch --terminate-running-process "$UDID" $BID "$@" -stepteller.goal 10000 -stepteller.speed 4.0 \
    -stepteller.debugNow "2026-12-20T$ora" -AppleLanguages "(it)" -AppleLocale it_IT >/dev/null
  sleep "$attesa"
  xcrun simctl io "$UDID" screenshot "$OUT/$nome.png" >/dev/null 2>&1
  echo "$nome $(sips -g pixelWidth -g pixelHeight "$OUT/$nome.png" | awk '/pixel/{printf "%s ",$2}')"
}
S=-stepteller
for n in $NOMI; do case "$n" in
  notte)   scatta notte   20:41 8 $S.debugSteps 7300 $S.debugHistory 1 $S.themeMode night ;;
  festa)   scatta festa   19:41 9 $S.debugSteps 10400 $S.debugHistory 1 $S.themeMode day $S.debugLight sera $S.debugCelebrate goal ;;
  storico) scatta storico 09:41 7 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico ;;
  grafico) scatta grafico 09:41 7 $S.debugSteps 6240 $S.debugHistory 1 $S.themeMode day $S.debugTab storico $S.debugScroll 0.62 ;;
  salute)  scatta salute  20:41 12 $S.debugOnboarding 4 $S.themeMode night ;;
  blocco)  scatta blocco  09:41 5 $S.debugSteps 6240 $S.debugWidget 1 $S.themeMode day ;;
  *) echo "nome sconosciuto: $n"; exit 1 ;;
esac; done
