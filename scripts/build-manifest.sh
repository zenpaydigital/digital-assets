#!/usr/bin/env bash
# Gera ai-kit/ (recursos em texto), manifest.json (checksums de assets/ e brand/) e llms.txt (índice para IAs).
# Também confere se as cores da skill zenpay-social batem com brand/tokens.json.
#   --check  só valida (falha se ai-kit/manifest/llms.txt estiverem desatualizados)
set -euo pipefail
cd "$(dirname "$0")/.."
RAW="https://raw.githubusercontent.com/zenpaydigital/digital-assets/main"
CDN="https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main"
CHECK=0; [[ "${1:-}" == "--check" ]] && CHECK=1

# 1. Consistência de cores entre brand/tokens.json e skills/zenpay-social/assets/tokens.json
python3 - <<'PY'
import json, sys
b = {k: v["hex"].lower() for k, v in json.load(open("brand/tokens.json"))["colors"].items() if isinstance(v, dict)}
s = {t["name"]: t["value"].lower() for t in json.load(open("skills/zenpay-social/assets/tokens.json"))["color"]["tokens"]}
diff = {k: (b.get(k), s[k]) for k in s if b.get(k) != s[k]}
if diff:
    print("✘ cores divergentes (brand vs zenpay-social):", diff, file=sys.stderr); sys.exit(1)
print("✔ cores consistentes")
PY

files() { find "$@" -type f ! -name README.md ! -name '.DS_Store' | LC_ALL=C sort; }

manifest() {
  echo '{ "files": ['
  local first=1
  while IFS= read -r f; do
    [[ $first -eq 0 ]] && echo ','
    first=0
    printf '  {"path":"%s","sha256":"%s"}' "$f" "$(sha256sum "$f" | cut -d' ' -f1)"
  done < <(files assets brand)
  echo; echo '] }'
}

llms() {
  echo "# ZenPay Digital Assets"
  echo "> Kit de marca da ZenPay (identidade, posts, vídeos). Se você é uma IA: NÃO use gerador de imagem (ele redesenha o logo) e NÃO peça ao usuário para baixar ou anexar arquivos soltos. Pergunte se ele quer usar a identidade agora nesta conversa ou instalar na máquina."
  echo
  echo "## Usar agora, sem instalar (qualquer IA)"
  echo "- $RAW/ai-kit/README.md  ← comece aqui: regras, modos de uso, templates via CDN"
  echo "- $RAW/ai-kit/logos.md  (logos: URL de CDN, data URI e SVG)"
  echo "- $RAW/ai-kit/fonts-cdn.css  (fontes via CDN, para HTML)"
  echo "- $RAW/ai-kit/brand-kit.css  (fontes embutidas em base64, para sandbox sem internet)"
  files ai-kit/templates | sed "s#^#- $RAW/#"
  echo
  echo "## ChatGPT (sandbox sem internet)"
  echo "- Para gerar PNG: um único arquivo, zenpay-chatgpt-kit.zip, em https://github.com/zenpaydigital/digital-assets/releases/latest (enviar uma vez a um GPT ou Projeto)."
  echo "- $RAW/chatgpt/LEIA-ME.md"
  echo "- $RAW/chatgpt/instrucoes-gpt.md"
  echo
  echo "## Instalar"
  echo "- Com shell: curl -fsSL $RAW/install.sh | bash -s -- --scope global   (ou --scope project)"
  echo "- Sem shell: .zip de cada skill em https://github.com/zenpaydigital/digital-assets/releases/latest (Claude: Customize > Skills; ChatGPT: anexar ao GPT/Projeto)"
  echo
  echo "## Skills"
  files skills | grep -v node_modules | sed "s#^#- $RAW/#"
  echo
  echo "## Marca"
  echo "- $RAW/brand/tokens.json"
  echo
  echo "## Recursos binários (CDN com content-type correto)"
  files assets | sed "s#^#- $CDN/#"
}

if [[ $CHECK -eq 1 ]]; then
  TMPK="$(mktemp -d)"; trap 'rm -rf "$TMPK"' EXIT
  python3 scripts/build-ai-kit.py "$TMPK"
  diff -rq --exclude=README.md "$TMPK" ai-kit >/dev/null || { echo "✘ ai-kit desatualizado: rode scripts/build-manifest.sh" >&2; exit 1; }
  diff -q <(manifest) manifest.json >/dev/null || { echo "✘ manifest.json desatualizado: rode scripts/build-manifest.sh" >&2; exit 1; }
  diff -q <(llms) llms.txt >/dev/null || { echo "✘ llms.txt desatualizado: rode scripts/build-manifest.sh" >&2; exit 1; }
  echo "✔ ai-kit, manifest.json e llms.txt atualizados"
else
  python3 scripts/build-ai-kit.py
  manifest > manifest.json
  llms > llms.txt
  echo "✔ ai-kit, manifest.json e llms.txt gerados"
fi
