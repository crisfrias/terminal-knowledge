#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "$0")/.." && pwd)"
TOOL="$SCRIPT_DIR/terminal-knowledge.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
"$TOOL" --help | grep -q 'USO:'
"$TOOL" --list | grep -qi '^vim$'
"$TOOL" --convert md ViM --output "$tmp/salida.md" >/dev/null
[[ -f "$tmp/salida.md" ]]
grep -q 'Ctrl+D' "$tmp/salida.md"
if command -v pandoc >/dev/null && command -v xelatex >/dev/null; then
  "$TOOL" --convert pdf vim --output "$tmp/salida.pdf" >/dev/null
  [[ -s "$tmp/salida.pdf" ]]
fi
printf 'Pruebas CLI OK.\n'
