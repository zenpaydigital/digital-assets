#!/usr/bin/env bash
# Instala as skills ZenPay e baixa os recursos de marca.
#
# Uso: ./install.sh [--scope global|project] [--skills-only | --assets-only] [--list]
#   ou: curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | bash -s -- --scope global
#
#   --scope global   skills em ~/.claude/skills (padrão)
#   --scope project  skills em ./.claude/skills (projeto atual)
#   Recursos sempre em ~/.zenpay-assets (ou $ZENPAY_ASSETS_DIR).
set -euo pipefail

REPO="zenpaydigital/digital-assets"
BRANCH="${ZENPAY_BRANCH:-main}"
SCOPE="global"; DO_SKILLS=1; DO_ASSETS=1; LIST=0

usage() { cat <<'U'
Uso: install.sh [--scope global|project] [--skills-only | --assets-only] [--list]
U
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --scope) SCOPE="${2:-}"; shift 2 || { usage; exit 1; };;
    --skills-only) DO_ASSETS=0; shift;;
    --assets-only) DO_SKILLS=0; shift;;
    --list) LIST=1; shift;;
    -h|--help) usage; exit 0;;
    *) echo "Opção desconhecida: $1" >&2; usage; exit 1;;
  esac
done
[[ "$SCOPE" == "global" || "$SCOPE" == "project" ]] || { echo "--scope deve ser global ou project" >&2; exit 1; }

# Fonte: este repositório clonado (identificado pelo marketplace + skill zenpay-brand) ou download do GitHub.
SRC=""
if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi
if [[ -z "$SRC" || ! -f "$SRC/.claude-plugin/marketplace.json" || ! -d "$SRC/skills/zenpay-brand" ]]; then
  command -v curl >/dev/null || { echo "curl é necessário" >&2; exit 1; }
  TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
  echo "→ Baixando $REPO@$BRANCH ..."
  curl -fsSL "https://codeload.github.com/$REPO/tar.gz/refs/heads/$BRANCH" | tar -xz -C "$TMP" --strip-components=1
  SRC="$TMP"
fi

if [[ "$SCOPE" == "project" ]]; then SKILLS_DIR="$PWD/.claude/skills"; else SKILLS_DIR="$HOME/.claude/skills"; fi
ASSETS_DIR="${ZENPAY_ASSETS_DIR:-$HOME/.zenpay-assets}"

if [[ $LIST -eq 1 ]]; then
  echo "Skills (→ $SKILLS_DIR):"; ls "$SRC/skills" | sed 's/^/  /'
  echo "Recursos (→ $ASSETS_DIR):"; (cd "$SRC" && find assets brand -type f ! -name README.md | sort | sed 's/^/  /')
  exit 0
fi

if [[ $DO_SKILLS -eq 1 ]]; then
  mkdir -p "$SKILLS_DIR"
  for s in "$SRC"/skills/*/; do
    name="$(basename "$s")"
    rm -rf "${SKILLS_DIR:?}/$name"
    cp -R "$s" "$SKILLS_DIR/$name"
    echo "✔ skill $name → $SKILLS_DIR/$name"
  done
fi

if [[ $DO_ASSETS -eq 1 ]]; then
  mkdir -p "$ASSETS_DIR"
  rm -rf "${ASSETS_DIR:?}/assets" "${ASSETS_DIR:?}/brand"
  cp -R "$SRC/assets" "$SRC/brand" "$ASSETS_DIR/"
  [[ -f "$SRC/manifest.json" ]] && cp "$SRC/manifest.json" "$ASSETS_DIR/"

  # Verifica integridade pelo manifest
  if [[ -f "$ASSETS_DIR/manifest.json" ]] && command -v python3 >/dev/null; then
    python3 - "$ASSETS_DIR" <<'PY' || { echo "✘ checksum divergente nos recursos" >&2; exit 1; }
import hashlib, json, os, sys
root = sys.argv[1]
bad = [f["path"] for f in json.load(open(os.path.join(root, "manifest.json")))["files"]
       if hashlib.sha256(open(os.path.join(root, f["path"]), "rb").read()).hexdigest() != f["sha256"]]
if bad: print("\n".join(bad), file=sys.stderr); sys.exit(1)
PY
    echo "✔ checksums conferidos"
  fi
  echo "✔ recursos → $ASSETS_DIR"

  # Fontes: instala para o usuário (Linux e macOS)
  case "$(uname -s)" in
    Darwin) FD="$HOME/Library/Fonts" ;;
    *)      FD="$HOME/.local/share/fonts/zenpay" ;;
  esac
  if find "$ASSETS_DIR/assets/fonts" -name '*.[ot]tf' 2>/dev/null | grep -q .; then
    mkdir -p "$FD"
    find "$ASSETS_DIR/assets/fonts" -name '*.[ot]tf' ! -name '*VariableFont*' -exec cp {} "$FD/" \;
    command -v fc-cache >/dev/null && fc-cache -f "$FD" >/dev/null 2>&1 || true
    echo "✔ fontes instaladas em $FD"
  fi
fi

echo "Pronto. Reinicie a sessão do Claude para carregar as skills."
