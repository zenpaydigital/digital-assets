# Formatos e estrutura

## Tamanhos

| Formato | Tamanho | Observação |
|---|---|---|
| Feed Instagram (padrão) | 1080×1350 (4:5) | Todos os modelos estão neste tamanho. |
| Carrossel | 1080×1350 por slide | Até 10 slides; ideal 4 a 6. |
| Story / Reels (capa) | 1080×1920 (9:16) | Manter 250px livres no topo e embaixo (área coberta pela interface do app). |
| Feed quadrado / LinkedIn | 1080×1080 | Reduzir títulos em ~15% e usar 2 cards em vez de 4. |
| LinkedIn (link/artigo) | 1200×627 | Título curto e logo; sem grade de cards. |

Para story e quadrado, adapte a partir dos modelos 4:5 mantendo margens de 88px, fontes, cores e a ordem dos blocos.

## Estrutura fixa de um post

1. **Topo:** logo à esquerda; rótulo curto à direita (ex.: "API de pagamentos", "O que entregamos", "Dúvida de cliente") ou selo âmbar com o nome do produto.
2. **Título** em Roboto Slab.
3. **Conteúdo:** linha de apoio, grade de cards, card de resposta ou bloco de código.
4. **Rodapé:** `@zenpay.digital` à esquerda e chamada à direita; em carrossel, numeração `1/4` à direita.

## Carrossel

Ritmo de referência (`templates/carrossel-bolepix-*`):

1. **Capa:** degradê, selo âmbar com o tema, título forte, linha de apoio e "Deslize para ver..." com seta.
2. **Explicação:** fundo claro, título e um bloco visual que mostra o conceito.
3. **Vantagens:** fundo `ink-700`, grade de 4 cards em cores alternadas.
4. **Chamada:** degradê, título com verbo no imperativo, passos curtos e `zenpay.com.br` em destaque.

Alterne fundos entre slides (degradê → claro → escuro → degradê) para dar ritmo. Numere todos os slides.

## Checklist antes de entregar

- [ ] Fontes certas renderizadas (abrir o PNG e conferir)
- [ ] Nenhum texto cortado ou encostando na margem
- [ ] Contraste conforme `marca.md`
- [ ] Código marcado "Exemplo ilustrativo"
- [ ] Nenhum número, prazo ou preço sem confirmação
- [ ] Placeholders de perfil e link sinalizados
- [ ] Legenda pronta, com chamada e hashtags
