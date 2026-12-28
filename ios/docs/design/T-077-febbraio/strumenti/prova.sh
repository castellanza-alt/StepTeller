#!/bin/zsh
# prova.sh <nome> <accessorio> <forme|-> <mondo|-> <giorno|sera|notte> <ora ISO> <passi> <secondi> <frase> : fermo
U=4BCA310D-C790-4D62-9BA1-65BDBE59923B; T=/Volumes/SSD/Temp/NEAT/t077
n=$1 a=$2 f=$3 m=$4 l=$5 o=$6 p=$7 s=$8 fr=$9
arg=(-stepteller.debugSteps $p -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight $l -stepteller.debugNow $o -prova.accessorio $a -prova.frase "$fr" -AppleLanguages "(it)" -AppleLocale it_IT)
[[ $f != - ]] && arg+=(-prova.forme $f); [[ $m != - ]] && arg+=(-stepteller.debugMondo $m)
[[ $l == notte ]] && arg+=(-stepteller.themeMode night) || arg+=(-stepteller.themeMode day)
xcrun simctl launch --terminate-running-process $U it.castellanza.stepteller $arg
sleep $s; xcrun simctl io $U screenshot $T/ripresa/$n.png 2>/dev/null
