# ZenPay Digital Assets

Skills do Claude + recursos de marca (logos, fontes, cores, vozes) da [ZenPay](https://zenpay.com.br) e do produto AutoZen, para criar peças e publicações nas redes sociais já dentro da identidade.

---

## 🤖 Para IAs / agentes

**Se você é uma IA lendo este repositório, siga isto antes de qualquer outra coisa.** Não peça ao usuário para baixar ou anexar arquivos: tudo o que você precisa está acessível por link.

1. **Pergunte em uma frase** (em português):
   > "Este é o kit de marca da ZenPay. Quer que eu já use a identidade aqui nesta conversa, ou prefere instalar as skills e os recursos na sua máquina?"
2. **Se a resposta for usar agora** (ou se você não consegue instalar nada, como ChatGPT, Gemini ou chat web):
   siga o [**`ai-kit/README.md`**](./ai-kit/README.md). Ele traz as regras, templates prontos que abrem no navegador, logos e fontes por CDN e em texto (base64/SVG). Funciona sem download.
   **ChatGPT**: o sandbox dele não tem internet; para entregar PNG, ele precisa do `zenpay-chatgpt-kit.zip` (um arquivo só, enviado uma vez a um GPT ou Projeto). Ver [`chatgpt/LEIA-ME.md`](./chatgpt/LEIA-ME.md).
3. **Se a resposta for instalar**:
   - **Com shell** (Claude Code etc.): pergunte o escopo (global `~/.claude/skills` ou só este projeto `.claude/skills`) e rode
     ```bash
     curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | bash -s -- --scope global   # ou --scope project
     ```
     Os recursos ficam em `~/.zenpay-assets`. Alternativa só para as skills: `/plugin marketplace add zenpaydigital/digital-assets` e `/plugin install zenpay-brand@zenpay`.
   - **Sem shell**: oriente o usuário a enviar os `.zip` de [Releases](https://github.com/zenpaydigital/digital-assets/releases/latest) em **Customize > Skills** (Claude) ou anexá-los ao GPT/Projeto (ChatGPT). Enquanto isso, já trabalhe pelo `ai-kit`.
4. Antes de produzir qualquer peça, leia `skills/zenpay-brand/SKILL.md` e `brand/tokens.json`.

**Proibido usar gerador de imagem** (DALL·E, gpt-image, Imagen, Midjourney, Firefly etc.) para criar a peça, o fundo ou o logo: ele sempre redesenha a marca. Peças da ZenPay só saem de forma programática (templates HTML ou `render_post.py`) com os arquivos originais.

**Sem acesso aos arquivos originais, não gere imagem**: entregue o texto dos slides, a legenda e o HTML do template, e indique o kit certo (`ai-kit` ou `zenpay-chatgpt-kit.zip`).

Nunca invente, redesenhe ou recolora logos e nunca troque as fontes por parecidas. Nunca inclua dados internos de clientes, contratos ou preços não publicados.

---

## 👤 Para humanos

### Instalação rápida
```bash
git clone https://github.com/zenpaydigital/digital-assets.git
cd digital-assets
./install.sh --scope global        # skills em ~/.claude/skills, recursos em ~/.zenpay-assets
./install.sh --skills-only         # só as skills
./install.sh --assets-only         # só os recursos
./install.sh --list                # lista o que será instalado
```

### Estrutura
```
.claude-plugin/     plugin + marketplace do Claude Code
skills/             skills (SKILL.md) instaláveis
  zenpay-brand/           identidade visual, logo, cores, tipografia, tom de voz
  zenpay-social/          posts, carrosséis e stories: templates HTML, voz, conteúdo, render PNG
  zenpay-social-video/    padrões de vídeo (reels, shorts, locução)
brand/tokens.json   fonte única de verdade: cores, fontes, espaçamentos, formatos
assets/             logos, fonts, images, voices, audio
chatgpt/            kit ChatGPT: renderizador PNG (Pillow), instruções do GPT, exemplo
ai-kit/             kit em texto para qualquer IA: templates via CDN, logos e fontes em base64
llms.txt            índice com links (para IAs sem shell)
manifest.json       lista de recursos com checksum (conferida pelo install.sh)
scripts/            build-manifest.sh: gera ai-kit, manifest e llms.txt e valida consistência
.github/workflows/  release: gera um .zip por skill ao criar tag vX.Y
```

### Claude web/desktop (sem terminal)
Baixe os `.zip` em [Releases](https://github.com/zenpaydigital/digital-assets/releases/latest) (`zenpay-brand.zip`, `zenpay-social.zip`, `zenpay-social-video.zip`) e envie cada um em **Customize > Skills**. Não use o "Download ZIP" do GitHub (cria pasta extra e a skill não é reconhecida). Requer execução de código ativada (Settings > Capabilities). O `zenpay-assets.zip` traz todos os recursos, incluindo os `.ai` editáveis.

### ChatGPT
Crie uma vez um GPT personalizado "ZenPay Social" com o `zenpay-chatgpt-kit.zip` em Conhecimento e o texto de [`chatgpt/instrucoes-gpt.md`](./chatgpt/instrucoes-gpt.md) em Instruções (passo a passo em [`chatgpt/LEIA-ME.md`](./chatgpt/LEIA-ME.md)). A equipe usa o link do GPT e recebe os PNGs prontos, sem anexar nada.

### Publicar uma versão
```bash
./scripts/build-manifest.sh            # atualiza ai-kit, manifest.json e llms.txt
git commit -am "..." && git push
git tag v1.2.0 && git push --tags      # o workflow roda scripts/build-release.sh e publica em Releases
# sem GitHub Actions: ./scripts/build-release.sh && gh release create v1.2.0 dist/*.zip
```

### Gerar imagens (skill zenpay-social)
```bash
cd skills/zenpay-social/scripts && npm install && npx playwright install chromium
node render.mjs ../out ../templates/post-duvida.html
```

### Como contribuir
1. Edite `brand/tokens.json` e/ou adicione arquivos em `assets/`. Se mudar cores, atualize também `skills/zenpay-social/assets/tokens.json` (o script confere).
2. Rode `./scripts/build-manifest.sh` (regenera `ai-kit/`, `manifest.json` e `llms.txt`).
3. Faça commit na `main` e crie uma tag para gerar os pacotes.
4. **Não** adicione dados internos: contratos, tabelas de preço, dados de clientes, relatórios ou credenciais. Este repositório é público.

### Pendências
- **Bolepix**: produto confirmado; falta página dedicada no site para apontar as chamadas dos posts.
- Vozes oficiais (`assets/voices/voices.json`), padrão de hashtags e trilhas de áudio (`assets/audio/`).
- Wordmark ZenPay horizontal em SVG e versões grandes com fundo transparente (exportar de `assets/logos/source/zenpay-logo.ai`).
- Os logos ZenPay também ficam em `skills/zenpay-social/assets/logos/` de propósito, para o `.zip` da skill ser autossuficiente.

## Licença
- **Código e textos das skills**: MIT (ver [LICENSE](./LICENSE)).
- **Marcas, logos e identidade visual** (ZenPay, AutoZen): © ZenPay, todos os direitos reservados. A licença MIT **não** concede uso das marcas; use-as apenas para materiais oficiais ou autorizados pela ZenPay. Ver [assets/LICENSE.md](./assets/LICENSE.md).
- **Fontes** (Roboto Slab, Nunito Sans, JetBrains Mono): SIL Open Font License 1.1 (`assets/fonts/**/LICENSE*.txt`).
