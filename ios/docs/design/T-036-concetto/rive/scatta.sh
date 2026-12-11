#!/bin/zsh
# Video di prova da una tavola Rive: ./scatta.sh NOME FOTOGRAMMI PASSO [opzioni di rive, es. --artboard=SloCammina --data=saluta=true]   (60 fotogrammi = 1 secondo)
# SLO_PROGETTO=slo-foto per la variante a immagini.
# Rende un png ogni PASSO fotogrammi con `rive --screenshot --advance` e li monta con ffmpeg a 30 al secondo.
set -e
QUI=${0:a:h}; PROG=${SLO_PROGETTO:-slo}; NOME=$1; N=$2; PASSO=${3:-2}; shift 3 2>/dev/null; ALTRO="$*"
TMP=/Volumes/SSD/Temp/NEAT/t036-rive/$NOME; mkdir -p $TMP
seq 0 $PASSO $((N-1)) | xargs -P 6 -I{} sh -c "rive $QUI/$PROG $ALTRO --screenshot=$TMP/f\$(printf %04d {}).png --advance={} >/dev/null 2>&1"
i=0; for f in $TMP/f*.png; do mv $f $TMP/s$(printf %04d $i).png; i=$((i+1)); done
ffmpeg -y -loglevel error -framerate $((60/PASSO)) -i $TMP/s%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 /Volumes/SSD/Temp/NEAT/t036-rive/$NOME.mp4
ls -la /Volumes/SSD/Temp/NEAT/t036-rive/$NOME.mp4
