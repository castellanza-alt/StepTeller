#!/bin/zsh
# scatti.sh <simulatore> <prefisso> <luci fra virgolette> <percentuali...> : la Home il 12 febbraio (Parigi) nella copia di prova, coi piani di t089/giro. Venezia: GIORNO=2027-01-30. Muraglia: GIORNO=2027-02-08 LINGUA=zh-Hans PAESE=zh_CN. Accende e spegne il simulatore.
U=$1 P=$2 L=(${=3}); shift 3; T=/Volumes/SSD/Temp/NEAT/t089; O=$T/scatti; mkdir -p $O; A=$T/app/dd/Build/Products/Debug-iphonesimulator/StepTeller.app; B=it.castellanza.stepteller
xcrun simctl boot $U 2>/dev/null; xcrun simctl bootstatus $U >/dev/null
xcrun simctl status_bar $U override --time 9:41 --batteryState charged --batteryLevel 100 --wifiBars 3 --cellularBars 4
xcrun simctl install $U $A
typeset -A ora; G=${GIORNO:-2027-02-12}; ora=(giorno ${G}T10:30 sera ${G}T18:20 notte ${G}T20:10)
for l in $L; do for p in $@; do
  arg=(-stepteller.debugSfondi $T/giro -stepteller.debugSteps $((p*100)) -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight $l -stepteller.debugNow $ora[$l] -stepteller.slo.walked "$(date +%Y-%m-%d):$((p*100))" -AppleLanguages "(${LINGUA:-it})" -AppleLocale ${PAESE:-it_IT})
  [[ $l == notte ]] && arg+=(-stepteller.themeMode night) || arg+=(-stepteller.themeMode day)
  xcrun simctl launch --terminate-running-process $U $B $arg >/dev/null; sleep ${ATTESA:-14}; xcrun simctl io $U screenshot $O/$P-$l-$p.png 2>/dev/null
done; done
xcrun simctl terminate $U $B; sleep 3; xcrun simctl io $U screenshot $O/$P-schermata.png 2>/dev/null; xcrun simctl status_bar $U clear; xcrun simctl shutdown $U
