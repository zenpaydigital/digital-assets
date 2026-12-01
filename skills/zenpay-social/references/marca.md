# Identidade visual da ZenPay

Fonte: site zenpay.com.br e logo oficial. Valores completos em `../assets/tokens.json`.

## Cores

| Token | Hex | Uso |
|---|---|---|
| `brand-blue` | `#0071BC` | Cor dominante. Fundos de destaque, cards, botões. Texto branco ou `surface-50` sobre ela. |
| `brand-blue-deep` | `#04396A` | Início do degradê das capas (vai para `brand-blue`). |
| `amber` | `#DCA11D` | Acento: brilho no canto do degradê, selo, card de destaque. Texto sobre ela: `ink-900`. |
| `surface-50` | `#F4FAFF` | Fundo claro e texto sobre azul ou tinta. |
| `white` | `#FFFFFF` | Texto sobre `brand-blue` em cards. |
| `ink-900` | `#1A1F2C` | Texto sobre `amber` e `grey-400`. |
| `ink-800` | `#1E2330` | Títulos sobre `surface-50`. |
| `ink-700` | `#252B36` | Fundo escuro de card e slide. |
| `ink-600` | `#3F4756` | Texto de corpo sobre `surface-50`. |
| `grey-500` | `#A2ACBD` | Texto secundário **só** sobre fundo escuro. |
| `grey-400` | `#C2C9D5` | Card neutro e texto secundário sobre `ink-700`. |

Degradê de capa:

```css
background:
  radial-gradient(ellipse 900px 500px at 100% 100%, rgba(220,161,29,0.55), rgba(220,161,29,0) 70%),
  linear-gradient(165deg, #04396A 0%, #0071BC 100%);
```

## Tipografia

| Estilo | Fonte | Tamanho / altura de linha |
|---|---|---|
| Título de capa | Roboto Slab 700, `letter-spacing: -0.02em` | 128px / 1.02 (3 a 5 palavras) |
| Título de post | Roboto Slab 700, `-0.02em` | 100px / 1.05 |
| Título de card | Roboto Slab 700 | 38px / 1.15 |
| Linha de apoio | Nunito Sans 400 | 36px / 1.4 |
| Texto de card | Nunito Sans 400 | 27px / 1.4 |
| Rótulo do topo | Nunito Sans 600 | 28px |
| Rodapé | Nunito Sans 400 | 24px / 1.3 |
| Código | JetBrains Mono 500 | 26px / 1.5 |

Todas são Google Fonts gratuitas.

## Espaço e forma

- Margem dos posts: 88px nas laterais e no topo, 80px embaixo.
- Espaço entre cards: 24px. Padding de card: 36px (resposta: 48px).
- Raios: cards e código 24px, card de resposta 28px, selo 999px (pílula).
- Sem sombra. Um card por ideia, cores alternadas: azul, tinta (`ink-700`), âmbar, cinza claro.

## Logo

- `assets/logos/zenpay-wordmark.png` (500×180): Z estilizado + nome, fundo azul embutido. Topo dos posts em 200×80px. Nunca menor que 160px de largura.
- `assets/logos/zenpay-icon.jpg` (500×500): só o Z. Foto de perfil e avatar.
- Não recolorir, esticar, recortar ou aplicar sombra.
- Sobre fundo `brand-blue`, deixar folga de 24px para o retângulo da logo não se fundir ao fundo.
