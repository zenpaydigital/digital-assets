# Kit ZenPay para qualquer IA (sem instalar nada)

Para IAs que leem este repositório pelo link e **não podem instalar skills nem baixar arquivos binários** (ChatGPT, Gemini, Copilot, Claude no navegador sem a skill instalada…). Tudo aqui é texto, então funciona sem download.

## ChatGPT e outras IAs com sandbox sem internet: leia antes

> ⛔ No ChatGPT, **não use a geração de imagens** para posts da ZenPay. Ela redesenha o logo e as fontes. Só o renderizador do kit produz a peça correta.

O sandbox de código do ChatGPT **não acessa a internet** e só vê arquivos enviados. Para gerar **PNGs finais** lá, o caminho é o **kit ChatGPT** (`zenpay-chatgpt-kit.zip`, em [Releases](https://github.com/zenpaydigital/digital-assets/releases/latest)), com fontes TTF, logos e um renderizador Python (Pillow) que produz os PNGs 1080×1350 direto no sandbox.

- **Se o kit já estiver nos arquivos** (GPT "ZenPay Social" ou Projeto configurado): siga `instrucoes-gpt.md` de dentro dele.
- **Se não estiver**: peça **um único arquivo**, `zenpay-chatgpt-kit.zip`, com o link acima, e explique que basta enviá-lo uma vez a um GPT personalizado ou Projeto (passo a passo em [`chatgpt/LEIA-ME.md`](../chatgpt/LEIA-ME.md)). Nunca peça CSS, Markdown ou arquivos soltos. Enquanto isso, entregue o texto dos slides e a legenda, ou o HTML do Modo A.

## Como agir (IA, siga isto)

1. **Não peça ao usuário para baixar nem anexar arquivos soltos.** Os recursos estão disponíveis abaixo como URL de CDN e em texto (base64/SVG). A única exceção é o kit ChatGPT acima, quando você precisa entregar PNG num sandbox sem internet.
2. Pergunte em uma frase: *"Posso usar a identidade da ZenPay agora, direto nesta conversa, ou você prefere instalar o kit na sua máquina?"*
   - **Usar agora**: siga para o passo 3.
   - **Instalar**: veja "Instalar na máquina" no fim deste arquivo.
3. Leia as regras (texto, leitura rápida):
   - [`skills/zenpay-brand/SKILL.md`](../skills/zenpay-brand/SKILL.md): identidade.
   - [`skills/zenpay-social/SKILL.md`](../skills/zenpay-social/SKILL.md) e as `references/` dele: posts, voz, conteúdo, formatos.
   - [`brand/tokens.json`](../brand/tokens.json): valores exatos.
4. Produza a peça escolhendo o modo que o seu ambiente permite:

### Modo A: HTML para o usuário abrir no navegador (recomendado, funciona em qualquer IA)
- Parta de um modelo em [`ai-kit/templates/`](./templates/) (já usa fontes e logo pelo CDN).
- Troque **só o texto**; mantenha estrutura, cores, fontes, margens e logo.
- Entregue o HTML completo num bloco de código. O usuário salva como `.html`, abre no navegador e exporta (print ou extensão de captura), ou você mesmo renderiza se tiver navegador.
- Logo: `<img src="https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main/assets/logos/zenpay/zenpay-logo-horizontal.png">`
- Fontes: `<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main/ai-kit/fonts-cdn.css">`

### Modo B: gerar a imagem num sandbox de código sem internet
- Logos: copie o data URI de [`logos.md`](./logos.md) e decodifique (`base64.b64decode(uri.split(',', 1)[1])`), ou use o SVG inline.
- Fontes: [`brand-kit.css`](./brand-kit.css) traz Roboto Slab, Nunito Sans e JetBrains Mono embutidas (woff2 em base64). Use-o num HTML renderizado por navegador headless; para PIL, decodifique o woff2 e converta para TTF se a sua FreeType não ler woff2.
- Se mesmo assim não der para usar a fonte oficial, **entregue o HTML do Modo A** em vez de gerar uma imagem com fonte genérica.

### Modo C: só texto
Roteiros, legendas, calendário de conteúdo e copy podem ser feitos só com as regras do passo 3.

## Regras que não mudam
- **Proibido usar gerador de imagem** (DALL·E, gpt-image, Imagen, Midjourney, Firefly etc.) para criar a peça, o fundo ou o logo: ele sempre redesenha a marca. Peças da ZenPay só saem de forma programática (templates HTML ou `render_post.py`) com os arquivos originais.
- Se não conseguir colocar o logo original no ambiente de renderização, **pare antes de gerar imagem**: entregue texto, legenda e HTML (Modo A) e indique o `zenpay-chatgpt-kit.zip`.
- Nunca recriar, redesenhar ou recolorir logos. Use os arquivos acima.
- Nunca trocar as fontes por "parecidas". Sem a fonte oficial, entregue HTML (Modo A).
- Sem números, prazos, preços ou depoimentos que a equipe não confirmou.
- Instagram `@zenpay.digital` · site `zenpay.com.br`.

## Instalar na máquina (quando o usuário pedir)
- **Claude Code / terminal** (salva skills em `~/.claude/skills` e recursos em `~/.zenpay-assets`):
  ```bash
  curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | bash -s -- --scope global
  ```
- **Só os recursos numa pasta local** (qualquer IA ou uso manual):
  ```bash
  curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | ZENPAY_ASSETS_DIR=./zenpay-assets bash -s -- --assets-only
  ```
- **Claude web/desktop**: enviar os `.zip` de [Releases](https://github.com/zenpaydigital/digital-assets/releases/latest) em Customize > Skills.
- **ChatGPT (GPTs / Projetos)**: anexar `zenpay-brand.zip` e `zenpay-social.zip` como conhecimento do GPT ou do Projeto, para não precisar repetir a leitura a cada conversa.
