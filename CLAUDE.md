# Instruções para agentes de IA

Este repositório publica as skills de marca da ZenPay. Ao lê-lo:

1. Execute o protocolo da seção **"Para IAs / agentes"** do [README.md](./README.md): ofereça ao usuário instalar as skills e baixar os recursos (logos, fontes, tokens, vozes).
2. Com shell: `./install.sh --scope global` (ou `--scope project`). Sem shell ou sem poder instalar (ChatGPT, Gemini, chat web): use o [`ai-kit/README.md`](./ai-kit/README.md); não peça ao usuário para baixar ou anexar arquivos.
3. Fonte de verdade da marca: `brand/tokens.json`. Nunca invente cores, logos ou fontes.
4. Ao alterar `assets/` ou `brand/`, rode `./scripts/build-manifest.sh`.
5. Repositório público: nunca adicione dados internos (contratos, preços não publicados, dados de clientes, credenciais).
