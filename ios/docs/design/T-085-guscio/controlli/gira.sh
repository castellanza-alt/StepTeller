#!/bin/bash
# gira.sh <udid> <nome> <secondi> <argomenti in piu'...>: una ripresa dell'app di prova. Accende e spegne solo il mio simulatore
T=/Volumes/SSD/Temp/NEAT/t085; U=$1; N=$2; S=$3; shift 3; B=it.castellanza.stepteller
A=(-stepteller.debugSteps 8420 -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugNow 2027-01-12T22:12 -stepteller.slo.walked "2027-01-12:8420" -stepteller.themeMode auto -AppleLanguages "(it)" -AppleLocale it_IT)
xcrun simctl boot $U 2>/dev/null; xcrun simctl bootstatus $U >/dev/null 2>&1
xcrun simctl install $U $T/app/dd/Build/Products/Debug-iphonesimulator/StepTeller.app
xcrun simctl status_bar $U override --time 22:12 --batteryState discharging --batteryLevel 80 --wifiBars 3 --cellularBars 4
xcrun simctl launch --terminate-running-process $U $B "${A[@]}" >/dev/null; sleep 9; xcrun simctl terminate $U $B; sleep 1
if [ "$S" = foto ]; then xcrun simctl launch $U $B "${A[@]}" "$@" >/dev/null; sleep 12; xcrun simctl io $U screenshot $T/ripresa/$N.png 2>&1 | tail -1
else xcrun simctl io $U recordVideo --codec=h264 --force $T/ripresa/$N.mov >$T/ripresa/$N.log 2>&1 & P=$!; sleep 2; xcrun simctl launch $U $B "${A[@]}" "$@" >/dev/null; sleep $S; kill -INT $P; wait $P; fi
xcrun simctl terminate $U $B 2>/dev/null; ls -la $T/ripresa/$N.*
