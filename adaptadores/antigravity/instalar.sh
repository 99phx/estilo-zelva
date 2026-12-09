#!/usr/bin/env bash
# Instala a skill animacao-cel-3d num workspace do Google Antigravity.
#   bash instalar.sh /caminho/do/workspace        (padrão: a pasta atual)
#   bash instalar.sh --global                     (skills globais em ~/.gemini/config/skills)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
SKILLS="$AQUI/../../plugin/skills"
if [ "${1:-}" = "--global" ]; then
  DEST_S="$HOME/.gemini/config/skills"; DEST_R="$HOME/.gemini/config/rules"
else
  WS="$(cd "${1:-.}" && pwd)"; DEST_S="$WS/.agents/skills"; DEST_R="$WS/.agents/rules"
fi
mkdir -p "$DEST_S" "$DEST_R"
for d in "$SKILLS"/*/; do
  n="$(basename "$d")"
  rm -rf "$DEST_S/$n"
  cp -R "$d" "$DEST_S/$n"
  echo "skill: $DEST_S/$n"
done
cp "$AQUI/regra_animacao_cel_3d.md" "$DEST_R/animacao-cel-3d.md"
echo "regra: $DEST_R/animacao-cel-3d.md"
echo
echo "Pronto. No Antigravity, peça: \"use a skill animacao-cel-3d e rode o exemplo do vidro\"."
echo "Para criar o projeto: python3 \"$DEST_S/animacao-cel-3d/scripts/novo_projeto.py\" <pasta> --exemplo vidro"
