#!/bin/bash
# T-036: una immagine per schermata, con Chrome senza finestra. Uso: scatta.sh CARTELLA_DI_USCITA [nome…]
set -euo pipefail
QUI="$(cd "$(dirname "$0")" && pwd)"; OUT="$1"; shift || true; mkdir -p "$OUT"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROF="$(mktemp -d /Volumes/SSD/Temp/NEAT/t036/chrome.XXXXXX)"
LISTA=("$@"); [ ${#LISTA[@]} -gt 0 ] || LISTA=($(cd "$QUI/schermate" && ls *.html | sed 's/\.html$//'))
scatto() { "$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-first-run --user-data-dir="$PROF/$1" --allow-file-access-from-files \
    --force-device-scale-factor="${SCALA:-3}" --window-size=393,852 --screenshot="$OUT/$1.png" "file://$QUI/schermate/$1.html" >/dev/null 2>&1; }
export -f scatto; export CHROME PROF OUT QUI SCALA
printf '%s\n' "${LISTA[@]}" | xargs -P 6 -I{} bash -c 'scatto {}'
find "$PROF" -delete
