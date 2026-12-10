#!/bin/sh
# Gera o zip da loja (manifest na raiz) em dist/.
R="$(cd "$(dirname "$0")" && pwd)"
V=$(grep '"version"' "$R/extensao/manifest.json" | sed 's/[^0-9.]//g')
mkdir -p "$R/dist"
rm -f "$R/dist/atalhos-prontuario-loja-$V.zip"
(cd "$R/extensao" && zip -qr "$R/dist/atalhos-prontuario-loja-$V.zip" . -x '*.DS_Store')
echo "dist/atalhos-prontuario-loja-$V.zip"
