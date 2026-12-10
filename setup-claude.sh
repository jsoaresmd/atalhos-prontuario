#!/bin/sh
# Liga o repositório aos caminhos que os scripts usam (/home/claude/...).
# Uso: sh setup-claude.sh   (rodar na raiz do repositório)
R="$(cd "$(dirname "$0")" && pwd)"
B="${ATALHOS_BASE:-/home/claude}"
mkdir -p "$B"
ln -sfn "$R/extensao" "$B/atalhos-prontuario"
ln -sfn "$R/receitas" "$B/receitas"
ln -sfn "$R/test" "$B/test"
ln -sfn "$R/loja" "$B/loja"
for f in "$R"/dados/*; do ln -sfn "$f" "$B/$(basename "$f")"; done
echo "ok: caminhos ligados em $B"
