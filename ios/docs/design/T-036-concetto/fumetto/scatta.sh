#!/bin/zsh
# Rende le tavole con la Rive CLI e monta le immagini di consegna in /Volumes/SSD/Temp/NEAT/t036-fumetto/. Serve ffmpeg.
set -e
QUI=${0:a:h}; OUT=/Volumes/SSD/Temp/NEAT/t036-fumetto; T=$OUT/tmp; mkdir -p $T
python3 $QUI/build_fumetto.py; rive $QUI/slo-fumetto --verify | tail -1
for a in piedi-tre-quarti piedi-lato piedi-saluto quattro-zampe vignetta home-giorno home-notte; do
  rive $QUI/slo-fumetto --artboard=$a --screenshot=$T/$a.png >/dev/null 2>&1 &
done
rive $QUI/../manga/slo-manga --artboard=pulita-tre-quarti --screenshot=$T/manga.png >/dev/null 2>&1 &
wait
# da sinistra: riferimento, manga pulita (sesto giro), fumetto a quattro zampe, fumetto in piedi
ffmpeg -y -loglevel error -i $QUI/../../riferimenti/slo-tartaruga-william.jpg -i $T/manga.png -i $T/quattro-zampe.png -i $T/piedi-tre-quarti.png \
  -filter_complex "[0]scale=600:600[r];[r][1][2][3]hstack=inputs=4" -q:v 2 $OUT/confronto-riferimento-manga-fumetto.jpg
ffmpeg -y -loglevel error -i $T/piedi-tre-quarti.png -i $T/piedi-lato.png -i $T/piedi-saluto.png -filter_complex hstack=inputs=3 -q:v 2 $OUT/slo-fumetto-in-piedi.jpg
ffmpeg -y -loglevel error -i $T/vignetta.png -q:v 2 $OUT/slo-fumetto-vignetta.jpg
ffmpeg -y -loglevel error -i $T/home-giorno.png -i $T/home-notte.png -filter_complex vstack=inputs=2 -q:v 2 $OUT/slo-fumetto-home.jpg
ls $OUT
