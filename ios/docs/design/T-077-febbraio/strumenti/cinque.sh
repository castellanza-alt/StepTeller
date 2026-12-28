#!/bin/zsh
# cinque.sh <simulatore> <prefisso> <app> <luce...> : la Home di Carnevale al 5, 25, 40, 60 e 95% dell'obiettivo (data finta, 7 febbraio 2027). Accende il simulatore e alla fine lo spegne.
U=$1 P=$2 A=$3; shift 3; O=/Volumes/SSD/Temp/NEAT/t077/scatti
xcrun simctl boot $U 2>/dev/null; xcrun simctl bootstatus $U >/dev/null
xcrun simctl status_bar $U override --time 9:41 --batteryState charged --batteryLevel 100 --wifiBars 3 --cellularBars 4
xcrun simctl install $U $A
typeset -A ora; ora=(giorno 2027-02-07T10:30 sera 2027-02-07T18:20 notte 2027-02-07T20:10)
typeset -A luce; luce=(giorno day sera evening notte night)
for l in $@; do for p in 5 25 40 60 95; do
  arg=(-stepteller.debugSteps $((p*100)) -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight $l -stepteller.debugNow $ora[$l] -stepteller.slo.walked "$(date +%Y-%m-%d):$((p*100))" -AppleLanguages "(it)" -AppleLocale it_IT)
  [[ $l == notte ]] && arg+=(-stepteller.themeMode night) || arg+=(-stepteller.themeMode day)
  xcrun simctl launch --terminate-running-process $U it.castellanza.stepteller $arg >/dev/null
  sleep ${ATTESA:-14}; xcrun simctl io $U screenshot $O/$P-$l-$p.png 2>/dev/null
done; done
xcrun simctl terminate $U it.castellanza.stepteller; xcrun simctl status_bar $U clear; [[ -n $RESTA ]] || xcrun simctl shutdown $U
