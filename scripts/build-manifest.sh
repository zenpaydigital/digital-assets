#!/usr/bin/env bash
# Gera manifest.json com checksum de tudo em assets/ e brand/.
set -euo pipefail
cd "$(dirname "$0")/.."
{
  echo '{ "files": ['
  first=1
  while IFS= read -r f; do
    [[ $first -eq 0 ]] && echo ','
    first=0
    printf '  {"path":"%s","sha256":"%s"}' "$f" "$(sha256sum "$f" | cut -d' ' -f1)"
  done < <(find assets brand -type f ! -name README.md | sort)
  echo; echo '] }'
} > manifest.json
echo "manifest.json atualizado"
