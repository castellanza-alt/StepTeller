#!/bin/bash
# home.sh [posto notte] [posto giorno]: le due schermate vuote della Home, dall'app di PROVA sul simulatore T060 (iPhone 17 Pro Max). Mai dall'app del repo.
# La copia di prova (t085/app/src/ios) ha due aggiunte che nel repo non ci sono: -prova.vuota 1 (niente Slo, fumetto, fiocchi) e -prova.posto 0..1 (la strada ferma li').
# Con Slo vera, per misurarla (allinea.py): lo stesso senza -prova.vuota, in t085/vera/. L'ora finta si scrive 2026-12-29T22:12, senza secondi ne' fuso.
T=/Volumes/SSD/Temp/NEAT/t085; U=4BCA310D-C790-4D62-9BA1-65BDBE59923B; B=it.castellanza.stepteller; G=${3:-2026-12-29}; G2=${4:-2026-12-30}; PN=${1:-0.53}; PG=${2:-0.53}
xcrun simctl boot $U; xcrun simctl bootstatus $U >/dev/null 2>&1
scatta(){ # luce ora passi tema giorno posto
 xcrun simctl status_bar $U override --time $2 --batteryState discharging --batteryLevel 80 --wifiBars 3 --cellularBars 4
 xcrun simctl launch --terminate-running-process $U $B -stepteller.debugSteps $3 -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight $1 -stepteller.debugNow $5T$2 -stepteller.slo.walked "$5:$3" -stepteller.themeMode $4 -prova.vuota 1 -prova.posto $6 -AppleLanguages "(it)" -AppleLocale it_IT
 sleep 14; xcrun simctl io $U screenshot $T/home-$1.png 2>&1 | tail -1; }
scatta notte 22:12 8420 night $G $PN; scatta giorno 07:24 240 day $G2 $PG
xcrun simctl status_bar $U clear; xcrun simctl shutdown $U
$T/py.sh - <<'E'
from PIL import Image
T='/Volumes/SSD/Temp/NEAT/t085/'; a=[Image.open(T+f'home-{l}.png').convert('RGB') for l in ('notte','giorno')]; o=Image.new('RGB',(1320,1434)); [o.paste(i.resize((660,1434)),(660*n,0)) for n,i in enumerate(a)]; o.save(T+'vista.jpg',quality=88)
E
