#!/bin/zsh
# gira.sh <nome> <accessorio> <forme|-> <mondo|-> <giorno|sera|notte> <ora ISO> <passi prima> <passi> <secondi> <gesti> <frase>
U=4BCA310D-C790-4D62-9BA1-65BDBE59923B; T=/Volumes/SSD/Temp/NEAT/t077
n=$1 a=$2 f=$3 m=$4 l=$5 o=$6 w=$7 p=$8 s=$9 g=${10} fr=${11}
arg=(-stepteller.debugSteps $p -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight $l -stepteller.debugNow $o -stepteller.slo.walked "$(date +%Y-%m-%d):$w" -prova.accessorio $a -prova.gesti "$g" -prova.frase "$fr" -AppleLanguages "(it)" -AppleLocale it_IT)
[[ $f != - ]] && arg+=(-prova.forme $f); [[ $m != - ]] && arg+=(-stepteller.debugMondo $m)
[[ $l == notte ]] && arg+=(-stepteller.themeMode night) || arg+=(-stepteller.themeMode day)
xcrun simctl terminate $U it.castellanza.stepteller 2>/dev/null
xcrun simctl io $U recordVideo --codec=h264 --force $T/ripresa/$n-intero.mov 2>$T/ripresa/$n.log & R=$!
until grep -q "Recording started" $T/ripresa/$n.log 2>/dev/null; do sleep .2; done
xcrun simctl launch $U it.castellanza.stepteller $arg; sleep $s
kill -INT $R; wait $R
ffprobe -v error -count_frames -show_entries stream=width,height,nb_read_frames,r_frame_rate,avg_frame_rate,duration -of csv=p=0 $T/ripresa/$n-intero.mov
