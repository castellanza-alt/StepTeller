#!/bin/bash
# T-036: una immagine per schermata, con Chrome senza finestra. Uso: scatta.sh CARTELLA_DI_USCITA [nome…]
set -euo pipefail
QUI="$(cd "$(dirname "$0")" && pwd)"; OUT="$1"; shift || true; mkdir -p "$OUT"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROF="$(mktemp -d /Volumes/SSD/Temp/NEAT/t036/chrome.XXXXXX)"
LISTA=("$@"); [ ${#LISTA[@]} -gt 0 ] || LISTA=($(cd "$QUI/schermate" && ls *.html | sed 's/\.html$//'))
for n in "${LISTA[@]}"; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-first-run --user-data-dir="$PROF" --allow-file-access-from-files \
    --force-device-scale-factor=3 --window-size=393,852 --screenshot="$OUT/$n.png" "file://$QUI/schermate/$n.html" >/dev/null 2>&1
done
find "$PROF" -delete
