#!/bin/zsh
# aspetta che il Mac sia tranquillo, poi riprende due aperture vere (faccione compreso); spegne tutto da se'
T=/Volumes/SSD/Temp/NEAT/t077; U=4BCA310D-C790-4D62-9BA1-65BDBE59923B; O=$T/scatti/avvio
for i in {1..90}; do l=$(sysctl -n vm.loadavg | awk '{print int($2)}'); (( l < 18 )) && break; sleep 10; done; echo "carico $l"
xcrun simctl boot $U; xcrun simctl bootstatus $U >/dev/null; sleep 40
arg=(-stepteller.debugSteps 6000 -stepteller.debugLaunch 1 -stepteller.debugHistory 1 -stepteller.goal 10000 -stepteller.debugLight giorno -stepteller.debugNow 2027-02-09T10:30 -stepteller.themeMode day -AppleLanguages "(it)" -AppleLocale it_IT "$@")
xcrun simctl launch $U it.castellanza.stepteller $arg; sleep 8; xcrun simctl terminate $U it.castellanza.stepteller; sleep 3
xcrun simctl io $U recordVideo --codec=h264 --force $O/faccia.mov 2>$O/log2 & R=$!
until grep -q "Recording started" $O/log2; do sleep .2; done
xcrun simctl launch $U it.castellanza.stepteller $arg; sleep 8; kill -INT $R; wait $R
xcrun simctl terminate $U it.castellanza.stepteller; xcrun simctl shutdown $U
cd $O && ffmpeg -v error -y -i faccia.mov -vf "fps=8,scale=200:-1,tile=12x6" -frames:v 1 faccia.png; uptime
