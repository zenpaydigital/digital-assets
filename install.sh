#!/usr/bin/env bash
# Instala as skills ZenPay e baixa os recursos de marca.
# Uso: ./install.sh [--scope global|project] [--skills-only|--assets-only] [--list]
set -euo pipefail

REPO="zenpaydigital/digital-assets"
BRANCH="${ZENPAY_BRANCH:-main}"
RAW="https://raw.githubusercontent.com/$REPO/$BRANCH"
SCOPE="global"; DO_SKILLS=1; DO_ASSETS=1; LIST=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --scope) SCOPE="$2"; shift 2;;
    --skills-only) DO_ASSETS=0; shift;;
    --assets-only) DO_SKILLS=0; shift;;
    --list) LIST=1; shift;;
    -h|--help) sed -n '2,3p' "$0"; exit 0;;
    *) echo "Opção desconhecida: $1" >&2; exit 1;;
  esac
done

# Fonte: clone local ou download temporário
SRC="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [[ ! -d "$SRC/skills" ]]; then
  TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
  echo "→ Baixando $REPO@$BRANCH ..."
  curl -fsSL "https://codeload.github.com/$REPO/tar.gz/refs/heads/$BRANCH" | tar -xz -C "$TMP" --strip-components=1
  SRC="$TMP"
fi

if [[ "$SCOPE" == "project" ]]; then SKILLS_DIR=".claude/skills"; else SKILLS_DIR="$HOME/.claude/skills"; fi
ASSETS_DIR="${ZENPAY_ASSETS_DIR:-$HOME/.zenpay-assets}"

if [[ $LIST -eq 1 ]]; then
  echo "Skills:"; ls "$SRC/skills"
  echo "Recursos:"; (cd "$SRC" && find assets brand -type f ! -name README.md | sort)
  exit 0
fi

if [[ $DO_SKILLS -eq 1 ]]; then
  mkdir -p "$SKILLS_DIR"
  for s in "$SRC"/skills/*/; do
    name="$(basename "$s")"
    rm -rf "${SKILLS_DIR:?}/$name"; cp -r "$s" "$SKILLS_DIR/$name"
    echo "✔ skill $name → $SKILLS_DIR/$name"
  done
fi

if [[ $DO_ASSETS -eq 1 ]]; then
  mkdir -p "$ASSETS_DIR"
  cp -r "$SRC/assets" "$SRC/brand" "$ASSETS_DIR/"
  [[ -f "$SRC/manifest.json" ]] && cp "$SRC/manifest.json" "$ASSETS_DIR/"
  echo "✔ recursos → $ASSETS_DIR"
  # Fontes: registra para o usuário, se houver
  if find "$ASSETS_DIR/assets/fonts" -name '*.[ot]tf' 2>/dev/null | grep -q .; then
    FD="$HOME/.local/share/fonts/zenpay"; mkdir -p "$FD"
    find "$ASSETS_DIR/assets/fonts" -name '*.[ot]tf' ! -name '*VariableFont*' -exec cp {} "$FD/" \;
    command -v fc-cache >/dev/null && fc-cache -f "$FD" || true
    echo "✔ fontes instaladas em $FD"
  fi
fi

echo "Pronto. Reinicie a sessão do Claude para carregar as skills."
