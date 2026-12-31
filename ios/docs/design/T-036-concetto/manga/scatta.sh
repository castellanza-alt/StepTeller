#!/bin/zsh
# Rende le tavole con la Rive CLI e monta le immagini di consegna in /Volumes/SSD/Temp/NEAT/t036-manga/. Serve ffmpeg.
set -e
QUI=${0:a:h}; OUT=/Volumes/SSD/Temp/NEAT/t036-manga; T=$OUT/tmp; mkdir -p $T
python3 $QUI/build_manga.py; rive $QUI/slo-manga --verify | tail -1
for a in pulita-tre-quarti pulita-lato pulita-saluto carica-tre-quarti carica-lato carica-saluto home-giorno home-notte; do
  rive $QUI/slo-manga --artboard=$a --screenshot=$T/$a.png >/dev/null 2>&1 &
done
rive $QUI/../piatta/slo-piatta --artboard=contorno-tre-quarti --screenshot=$T/piatta.png >/dev/null 2>&1 &
wait
for v in pulita carica; do
  ffmpeg -y -loglevel error -i $T/$v-tre-quarti.png -i $T/$v-lato.png -i $T/$v-saluto.png -filter_complex hstack=inputs=3 -q:v 2 $OUT/slo-manga-$v.jpg
done
# da sinistra: riferimento, piatta con contorno (quinto giro), manga pulita, manga carica
ffmpeg -y -loglevel error -i $QUI/../../riferimenti/slo-tartaruga-william.jpg -i $T/piatta.png -i $T/pulita-tre-quarti.png -i $T/carica-tre-quarti.png \
  -filter_complex "[0]scale=600:600[r];[r][1][2][3]hstack=inputs=4" -q:v 2 $OUT/confronto-riferimento-piatta-manga.jpg
# sopra giorno, sotto notte
ffmpeg -y -loglevel error -i $T/home-giorno.png -i $T/home-notte.png -filter_complex vstack=inputs=2 -q:v 2 $OUT/slo-manga-home.jpg
ls $OUT
