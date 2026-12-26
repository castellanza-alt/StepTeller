#!/bin/zsh
# Rende le 9 tavole con la Rive CLI e monta le immagini di consegna in /Volumes/SSD/Temp/NEAT/t036-piatta/
# (una per variante con le tre pose, piu' il confronto con il riferimento di William). Serve ffmpeg.
set -e
QUI=${0:a:h}; OUT=/Volumes/SSD/Temp/NEAT/t036-piatta; T=$OUT/tmp; mkdir -p $T
python3 $QUI/build_piatta.py; rive $QUI/slo-piatta --verify | tail -1
for v in contorno senza rilievo; do for p in tre-quarti lato saluto; do
  rive $QUI/slo-piatta --artboard=$v-$p --screenshot=$T/$v-$p.png >/dev/null 2>&1 &
done; done; wait
for v in contorno senza rilievo; do
  ffmpeg -y -loglevel error -i $T/$v-tre-quarti.png -i $T/$v-lato.png -i $T/$v-saluto.png -filter_complex hstack=inputs=3 -q:v 2 $OUT/slo-piatta-$v.jpg
done
# da sinistra: riferimento, contorno, senza, rilievo
ffmpeg -y -loglevel error -i $QUI/../../riferimenti/slo-tartaruga-william.jpg -i $T/contorno-tre-quarti.png -i $T/senza-tre-quarti.png -i $T/rilievo-tre-quarti.png \
  -filter_complex "[0]scale=600:600[r];[r][1][2][3]hstack=inputs=4" -q:v 2 $OUT/confronto-riferimento-piatta.jpg
ls $OUT
