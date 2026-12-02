---
name: zenpay-social
description: Cria material gráfico para redes sociais da ZenPay (posts, carrosséis e stories do Instagram, LinkedIn) com a identidade visual, a voz e os temas oficiais da marca. Usar sempre que pedirem post, carrossel, story, arte, legenda ou calendário de conteúdo da ZenPay ou do Bolepix.
---

# ZenPay Social

Skill para produzir peças de redes sociais da ZenPay já dentro da identidade da marca. Tudo o que é preciso está nesta pasta. Não invente cores, fontes ou fatos fora do que está aqui.

## Antes de criar

Leia, nesta ordem:

1. `references/conteudo.md`: quem é a ZenPay, serviços, Bolepix, voz e pilares de conteúdo.
2. `references/conteudo-site.md`: mensagens, páginas e temas do site zenpay.com.br (use para escolher o assunto e manter o discurso alinhado).
3. `references/marca.md`: cores, fontes, espaçamentos, logo e regras de contraste.
4. `references/formatos.md`: tamanhos, estrutura fixa dos posts e regras de carrossel.

Valores exatos (hex, tamanhos de fonte, raios) estão em `assets/tokens.json`.

## Fluxo de trabalho

1. **Entenda o pedido.** Identifique o pilar (Autoridade, Serviços, Dúvidas, Bastidores e produto) e o formato (post 4:5, carrossel, story). Se o pedido não deixar claro, escolha o pilar mais próximo e diga qual escolheu.
2. **Escolha um modelo** em `templates/`:
   - `post-autoridade.html`: capa com degradê azul, título curto e exemplo de API.
   - `post-servico.html`: fundo claro com grade de 4 cards, um serviço por card.
   - `post-duvida.html`: fundo azul, pergunta como título e resposta que começa por "Sim" ou "Não".
   - `carrossel-bolepix-*.html`: carrossel de 4 slides (capa, como funciona, vantagens, chamada). Use como referência de ritmo para qualquer carrossel.
3. **Copie o modelo e troque só o conteúdo.** Mantenha estrutura, margens, fontes e cores. Cada slide é um arquivo HTML de 1080×1350 px.
4. **Escreva o texto** seguindo a voz de `references/conteudo.md` e as mensagens do site em `references/conteudo-site.md`. Sem emoji na arte. Sem número, prazo ou prova social que a equipe não tenha confirmado.
5. **Gere as imagens.** Salve os HTML novos em `templates/` (ou outra pasta irmã de `assets/`, para o caminho da logo funcionar). Se houver ambiente de código:
   ```bash
   cd scripts && npm install && npx playwright install chromium   # uma vez
   node scripts/render.mjs out templates/meu-post-1.html templates/meu-post-2.html
   ```
   Se não houver, entregue o HTML e diga que precisa ser exportado.
6. **Confira cada PNG** abrindo a imagem: fontes carregadas (Roboto Slab nos títulos, não uma serifa genérica), texto sem cortar, logo nítida, contraste correto.
7. **Escreva a legenda** quando for post de feed: gancho na primeira linha, 3 a 5 linhas de corpo, chamada para zenpay.com.br e até 8 hashtags.
8. **Entregue** as imagens na ordem de postagem (`nome-1.png`, `nome-2.png`...) e a legenda em bloco de código. Liste no fim tudo o que precisa ser confirmado pela equipe antes de publicar.

## Regras que não mudam

- Nunca use gerador de imagem (DALL·E, gpt-image, Imagen, Midjourney etc.) para a peça, o fundo ou o logo. As imagens saem só dos templates renderizados com os arquivos originais.

- Logo sempre `assets/logos/zenpay-wordmark.png` no topo à esquerda, 200×80 px. Nunca recolorir, esticar, recortar ou aplicar sombra. Sem a pasta local, use `https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main/assets/logos/zenpay/zenpay-logo-horizontal.png` (mesmo arquivo) ou os templates de `ai-kit/templates/` do repositório; nunca recrie o logo.
- Títulos em Roboto Slab 700, textos em Nunito Sans, código em JetBrains Mono.
- `grey-500` só sobre fundo escuro. Texto sobre `amber` ou `grey-400` usa `ink-900`.
- Trecho de API ou código é sempre marcado "Exemplo ilustrativo".
- Perfil do Instagram: `@zenpay.digital`. "Link na bio" é texto literal de chamada, não placeholder.
- Português do Brasil, frases em caixa de frase (só a primeira letra maiúscula).
- Peças do produto **AutoZen** usam o logo AutoZen (skill `zenpay-brand`, `assets/logos/autozen/`), não o wordmark ZenPay.
- Nunca use dados de clientes, contratos, preços não publicados ou depoimentos não confirmados.
