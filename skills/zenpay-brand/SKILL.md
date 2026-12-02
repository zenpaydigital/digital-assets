---
name: zenpay-brand
description: Identidade visual e de voz da ZenPay (e do produto AutoZen): logos, paleta, tipografia, tom de voz e onde encontrar os recursos oficiais. Use sempre que criar qualquer peça, documento, site, apresentação ou post da ZenPay/AutoZen, ou quando mencionarem marca, logo, cores ou fontes da ZenPay.
---

# ZenPay — Identidade

## 1. Localize os recursos (nesta ordem)

| Onde | Quando existe |
|---|---|
| `./brand/tokens.json` e `./assets/` **dentro desta pasta da skill** | Skill instalada pelo `.zip` da página Releases |
| `~/.zenpay-assets/brand/tokens.json` e `~/.zenpay-assets/assets/` | Instalado pelo `install.sh` |
| `brand/tokens.json` e `assets/` na raiz do repositório | Trabalhando dentro do clone de `zenpaydigital/digital-assets` |
| `https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main/<caminho>` | Nada local (chat sem shell, outras IAs). Para HTML que o usuário abre no navegador |
| `ai-kit/` do repositório (logos e fontes em base64, templates prontos) | Sandbox sem internet, ou nenhuma das opções acima. Ver `ai-kit/README.md` |

Se nada local existir, **não peça ao usuário para baixar ou anexar arquivos**: use o CDN ou o `ai-kit`. Se houver shell e o usuário quiser instalar:
`curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | bash -s -- --scope global`

Os caminhos citados abaixo (`brand/…`, `assets/…`) são relativos à raiz encontrada acima.

## 2. Fonte de verdade

`brand/tokens.json`: cores, fontes, estilos de texto, espaçamentos, raios, formatos, logos e perfil social. **Nunca invente valores.** Se algo estiver como `TODO`, avise o usuário em vez de adivinhar.

## 3. Regras essenciais

- **Logo ZenPay** (`assets/logos/zenpay/`):
  - `zenpay-logo-horizontal.png`: logo principal (wordmark branco em retângulo azul). Funciona sobre qualquer fundo; sobre azul, dê 24px de folga.
  - `zenpay-wordmark-blue-140x44.png` / `-white-140x44.png`: só em tamanhos pequenos (assinaturas, rodapés).
  - `zenpay-symbol.svg`: símbolo "Z" para avatar e ícone.
  - Nunca recolorir, esticar, recortar, rotacionar ou aplicar sombra. Largura mínima 160px.
  - **Nunca use gerador de imagem** (DALL·E, gpt-image, Imagen, Midjourney etc.) para a peça ou o logo: ele redesenha a marca. Sem o arquivo original no ambiente, não gere imagem; entregue texto e HTML.
- **Logo AutoZen** (`assets/logos/autozen/`): apenas em peças do produto AutoZen (sistema para proteção veicular). Não misturar com a assinatura ZenPay como se fossem a mesma marca.
- **Cores**: azul `#0071bc` domina; acento âmbar `#dca11d`; fundo claro `#f4faff`; texto `#3f4756`. Contraste mínimo WCAG AA. `grey-500` (`#a2acbd`) só sobre fundo escuro; texto sobre âmbar usa `ink-900`.
- **Fontes**: Roboto Slab 700 (títulos), Nunito Sans (texto), JetBrains Mono (código). As três são Google Fonts gratuitas; Roboto Slab está em `assets/fonts/`.
- **Voz**: direta e confiante, frases curtas, pt-BR, caixa de frase. Sem emoji na arte. Sem número, prazo, preço ou depoimento que a equipe não tenha confirmado. A ZenPay **não é banco**: é infraestrutura de pagamentos por API.
- **Perfil**: Instagram `@zenpay.digital` · site `zenpay.com.br`.
- **Privacidade**: nunca use dados de clientes, contratos, tabelas internas ou credenciais em peças.

## 4. Qual skill usar

- Posts, carrosséis, stories, legendas, calendário → `zenpay-social`
- Vídeos, reels, roteiros, locução → `zenpay-social-video`
