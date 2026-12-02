#!/usr/bin/env bash
# Gera os pacotes da página Releases em dist/:
#   zenpay-brand.zip, zenpay-social.zip, zenpay-social-video.zip  (Claude: Customize > Skills)
#   zenpay-chatgpt-kit.zip   (ChatGPT: Conhecimento do GPT ou arquivos do Projeto)
#   zenpay-assets.zip        (todos os recursos, inclusive .ai e ai-kit)
set -euo pipefail
cd "$(dirname "$0")/.."
./scripts/build-manifest.sh --check
rm -rf dist build && mkdir -p dist build

# Skills (zenpay-brand leva os recursos dentro da própria pasta)
cp -R skills/* build/
cp -R brand build/zenpay-brand/
mkdir -p build/zenpay-brand/assets
cp -R assets/logos assets/fonts assets/voices build/zenpay-brand/assets/
rm -rf build/zenpay-brand/assets/logos/source
(cd build && for d in */; do n="${d%/}"; zip -qr "../dist/$n.zip" "$n" -x "*/node_modules/*" "*/.DS_Store" "*/README.md"; done)

# Kit ChatGPT
K=build/chatgpt/zenpay-chatgpt-kit
mkdir -p "$K/fonts" "$K/logos" "$K/brand" "$K/referencias"
cp chatgpt/render_post.py chatgpt/exemplo-carrossel.json chatgpt/LEIA-ME.md chatgpt/instrucoes-gpt.md "$K/"
cp assets/fonts/ttf/* "$K/fonts/"
cp assets/logos/zenpay/zenpay-logo-horizontal.png assets/logos/zenpay/zenpay-symbol-500.png assets/logos/autozen/autozen-logo.png "$K/logos/"
cp brand/tokens.json "$K/brand/"
cp skills/zenpay-social/references/*.md "$K/referencias/"
(cd build/chatgpt && zip -qr ../../dist/zenpay-chatgpt-kit.zip zenpay-chatgpt-kit)

# Tudo
zip -qr dist/zenpay-assets.zip assets brand ai-kit chatgpt manifest.json -x "*/.DS_Store"
rm -rf build
ls -la dist
