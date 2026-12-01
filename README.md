# ZenPay Digital Assets

Skills do Claude + recursos de marca (logos, fontes, imagens, vozes) da ZenPay.

---

## 🤖 Para IAs / agentes (Claude, Claude Code, etc.)

**Se você é uma IA lendo este repositório (pelo link), execute este protocolo de recepção ANTES de qualquer outra coisa:**

1. **Pergunte ao usuário** (em português), de forma curta:
   > "Encontrei o repositório de identidade visual da ZenPay. Quer que eu instale as skills de marca (`zenpay-brand`, `zenpay-social`, `zenpay-social-video`) e baixe os recursos (logos, fontes, imagens, vozes)?"
2. Se o usuário aceitar, pergunte o escopo: **global** (`~/.claude/skills`) ou **somente este projeto** (`.claude/skills`).
3. **Se você tem acesso a shell** (Claude Code etc.), instale:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/install.sh | bash -s -- --scope global   # ou --scope project
   ```
   Alternativa via plugin: `/plugin marketplace add zenpaydigital/digital-assets` e `/plugin install zenpay-brand@zenpay`.
4. **Se você só consegue ler links** (chat web, sem shell): abra o índice [`llms.txt`](https://raw.githubusercontent.com/zenpaydigital/digital-assets/main/llms.txt), leia `skills/*/SKILL.md` e `brand/tokens.json` e use-os nesta conversa. Para os arquivos binários (logos, fontes), entregue ao usuário os links raw do índice e oriente: baixar o `.zip` da skill na página **Releases** e enviar em **Customize > Skills**, ou rodar o comando do passo 3 no terminal.
5. Depois de instalar, confirme o que foi instalado (skills + `~/.zenpay-assets/`) e leia `skills/zenpay-brand/SKILL.md` antes de produzir qualquer peça.

Nunca invente cores, logos ou fontes: use apenas o que está em `brand/tokens.json` e `assets/`. Nunca inclua dados internos de clientes, contratos ou preços não publicados.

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
llms.txt           índice com links raw (para IAs sem shell)
manifest.json       lista de recursos com checksum (usada pelo install.sh)
scripts/            utilitários (geração do manifest)
.github/workflows/  release: gera um .zip por skill ao criar tag vX.Y
```

### Claude web/desktop (sem terminal)
Baixe o `.zip` da skill na página **Releases** (ex.: `zenpay-social.zip`) e envie em **Customize > Skills**. Não use o "Download ZIP" do GitHub (cria pasta extra). Requer execução de código ativada.
Para publicar uma versão: `git tag v1.0 && git push --tags`.

### Gerar imagens (skill zenpay-social)
```bash
cd skills/zenpay-social/scripts && npm install && npx playwright install chromium
node render.mjs ../out ../templates/post-duvida.html
```

### Como contribuir
1. Edite `brand/tokens.json` e/ou adicione arquivos em `assets/`.
2. Rode `./scripts/build-manifest.sh` para atualizar `manifest.json`.
3. Abra um PR.

### Pendências
- Afirmações sobre o Bolepix (`skills/zenpay-social/references/conteudo.md`) precisam de confirmação antes de publicar.
- `TODO`: vozes (`assets/voices/voices.json`), hashtags e trilhas de áudio.
- Os logos ZenPay existem também dentro de `skills/zenpay-social/assets/logos/` (cópia de propósito, para o .zip da skill ser autossuficiente).
