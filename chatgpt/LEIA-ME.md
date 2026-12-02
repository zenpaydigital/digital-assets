# Kit ZenPay para ChatGPT

Este kit permite que o ChatGPT (ou qualquer IA com sandbox Python) gere **PNGs finais 1080×1350** dos posts e carrosséis da ZenPay, com fontes e logo oficiais, **sem internet e sem HTML intermediário**.

## Por que um kit para enviar uma vez

No ChatGPT, a navegação lê o GitHub, mas o sandbox que gera imagens **não tem internet** e só enxerga arquivos enviados. Por isso o ChatGPT não consegue pegar fontes e logos sozinho. Enviando este kit **uma vez** a um GPT personalizado ou Projeto, ninguém mais precisa anexar nada.

## Configuração (uma vez, 2 minutos)

**Opção 1, GPT personalizado (recomendado para a equipe):**
1. ChatGPT > Explorar GPTs > Criar > Configurar.
2. Nome: `ZenPay Social`. Em **Instruções**, cole o conteúdo de `instrucoes-gpt.md`.
3. Em **Conhecimento**, envie `zenpay-chatgpt-kit.zip` (baixe em [Releases](https://github.com/zenpaydigital/digital-assets/releases/latest)).
4. Em **Recursos**, ative **Interpretador de código e análise de dados**.
5. Salve e compartilhe o link com a equipe.

**Opção 2, Projeto do ChatGPT (uso pessoal):** crie um Projeto, envie `zenpay-chatgpt-kit.zip` em Arquivos e cole `instrucoes-gpt.md` em Instruções.

## Como a IA gera as imagens

1. Descompacta o kit no sandbox: `unzip -o /mnt/data/zenpay-chatgpt-kit.zip -d /mnt/data/zp`.
2. Escreve um JSON com os slides (modelo em `exemplo-carrossel.json`).
3. Roda: `python3 /mnt/data/zp/zenpay-chatgpt-kit/render_post.py slides.json /mnt/data/saida`.
4. Confere cada PNG e entrega os arquivos para download, mais a legenda.

## Layouts disponíveis

| Layout | Uso | Campos principais |
|---|---|---|
| `capa` | Capa de carrossel, post de autoridade | `titulo`, `apoio`, `selo` ou `rotulo`, `codigo` opcional |
| `claro` | Explicação, serviços | `titulo`, `apoio` opcional, `cards` (1 a 4) |
| `escuro` | Vantagens, destaques | `titulo`, `cards` (1 a 4) |
| `duvida` | Pergunta de cliente | `titulo` (a pergunta), `resposta.inicio` ("Sim." / "Não."), `resposta.texto` |
| `chamada` | Último slide, CTA | `titulo`, `passos` (lista), `destaque` (ex.: `zenpay.com.br`) |

Campos comuns: `rotulo`, `selo`, `rodape_esq` (padrão `@zenpay.digital`), `rodape_dir`, `pagina` (automática em carrossel), `seta: true` (chevron "deslize").

## Conteúdo do kit
- `render_post.py`: renderizador (só precisa de Pillow).
- `fonts/`: Roboto Slab, Nunito Sans e JetBrains Mono em TTF (licença OFL).
- `logos/`: logo ZenPay horizontal, símbolo e logo AutoZen.
- `brand/tokens.json`: cores, fontes, espaçamentos.
- `referencias/`: voz, conteúdo, temas do site, marca, formatos.
