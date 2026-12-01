---
name: zenpay-brand
description: Identidade visual da ZenPay — logo, paleta de cores, tipografia, tom de voz e uso de recursos. Use sempre que criar qualquer peça, documento, site ou apresentação para a ZenPay, ou quando mencionarem marca, logo, cores ou fontes da ZenPay.
---

# ZenPay — Identidade Visual

## Antes de começar
1. Verifique se os recursos estão instalados: `ls ~/.zenpay-assets` (ou `./assets`). Se não, ofereça rodar `install.sh` do repositório `zenpaydigital/digital-assets`.
2. Leia `brand/tokens.json` (ou `~/.zenpay-assets/brand/tokens.json`). **É a fonte de verdade**; nunca invente valores.
3. Se algum valor estiver como `TODO`, avise o usuário em vez de adivinhar.

## Regras
- **Logo**: use apenas os arquivos de `assets/logos/` (ZenPay em `zenpay/`, produto AutoZen em `autozen/`; ver `assets/logos/README.md`). Não distorça, recolora ou aplique efeitos. Use o logo AutoZen só em peças do produto. Respeite área de respeito e tamanho mínimo dos tokens.
- **Cores**: use somente a paleta dos tokens; garanta contraste mínimo WCAG AA (4.5:1 para texto).
- **Tipografia**: fontes de `assets/fonts/`; instale/registre antes de renderizar. Heading e body conforme tokens.
- **Tom de voz**: conforme `tone_of_voice`; idioma padrão pt-BR.
- **Imagens**: prefira as de `assets/images/`; imagens geradas devem seguir a paleta.

## Checklist final
- [ ] Logo correto e legível · [ ] Só cores da paleta · [ ] Fontes corretas · [ ] Texto sem erros e no tom da marca
