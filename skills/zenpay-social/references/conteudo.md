# Conteúdo da ZenPay

## Quem é a ZenPay

- Infraestrutura de pagamentos por API REST, feita no Recife. Site: zenpay.com.br.
- Atende plataformas, ERPs, marketplaces e fintechs. **Não é banco.**
- Público das redes: empresas com sistema próprio que decidem a integração de pagamentos (time técnico e de produto).
- Objetivos do perfil: oferecer os serviços, esclarecer dúvidas e tornar a ZenPay referência no mercado.

## Serviços (só falar destes)

- Pix, incluindo Pix Agendado e Pix Parcelado
- Boleto registrado e DDA (Débito Direto Autorizado: o boleto aparece direto no app do banco do pagador)
- **Bolepix** (produto principal, ver abaixo)
- Cartão com parcelamento e split (divisão do valor entre vários recebedores, útil para marketplaces)
- Régua de cobrança por e-mail, SMS e WhatsApp
- Antecipação de recebíveis em D+1
- Cobranças recorrentes e parceladas
- Open Finance e conciliação
- Integrações por webhook (aviso automático que a ZenPay envia ao sistema do cliente quando algo acontece, como um pagamento)

## Bolepix: produto principal

Produto confirmado. Segue o modelo de mercado já adotado por outras infraestruturas de pagamento (boleto registrado com QR Code Pix dinâmico vinculado ao mesmo título). **Use só a ideia; escreva sempre com palavras próprias da ZenPay, nunca reaproveite texto de concorrentes nem cite nomes deles.**

### O que é
- Uma única cobrança que nasce com **linha digitável de boleto registrado e QR Code Pix**. Quem paga escolhe o meio; para quem cobra, é um título só, com um único status.
- Vencimento, valor, multa, juros e desconto são os mesmos nos dois meios.

### Como funciona (ideia para explicar em posts)
1. O sistema do cliente cria a cobrança pela API da ZenPay.
2. A resposta traz o boleto (PDF e linha digitável) e o QR Code Pix na mesma cobrança.
3. O pagador escolhe: Pix pelo QR (quitação na hora) ou boleto pelo app do banco ou lotérica.
4. Pago por um meio, o título é baixado e o outro deixa de valer: sem pagamento em dobro.
5. A ZenPay avisa o sistema por webhook e a conciliação acontece sozinha.

### Vantagens para destacar
- **Para quem cobra**: mais chances de receber no prazo (o pagador tem duas opções no mesmo documento), dinheiro do Pix disponível no mesmo dia, baixa automática, menos conciliação manual.
- **Para quem integra**: uma chamada de API, um status, um webhook por evento, sandbox e SDKs.
- **Para quem paga**: liberdade de escolher o meio, sem precisar pedir outra forma de pagamento.

### Cuidados nas peças
- Não use números de redução de inadimplência ou de conversão sem dado próprio confirmado pela equipe.
- Prazo de liquidação: Pix no mesmo dia (D+0); boleto conforme compensação (D+1), como no site.
- Nome de campo na API (`"method": "bolepix"`) é ilustrativo: sempre marcar "Exemplo ilustrativo".

> Para temas e mensagens vindos das páginas do site (Soluções, Régua com IA, Taxas, AutoZen, Blog), veja `conteudo-site.md`. Onde divergirem, o site publicado prevalece. O Bolepix é produto confirmado, ainda sem página no site.

## Voz

- Direta e confiante. Frases curtas, verbos no imperativo.
- Referências do site: "Seu sistema vira uma fintech." / "Integre uma vez. Receba para sempre."
- Termo técnico quando o leitor é técnico (API, webhook, split), sempre explicado em uma frase simples.
- Sem número, prazo, preço ou prova social que a equipe não tenha confirmado.
- Sem emoji na arte. Na legenda, no máximo um, e só se fizer sentido.
- Português do Brasil, caixa de frase.

## Pilares

| Pilar | Objetivo | Modelo |
|---|---|---|
| Autoridade | Mostrar domínio de pagamentos, conciliação e integração | `post-autoridade.html` |
| Serviços | O que a ZenPay entrega, um serviço por card | `post-servico.html` |
| Dúvidas | Pergunta real de cliente, resposta curta que começa por "Sim" ou "Não" | `post-duvida.html` |
| Bastidores e produto | Novidades da API e da documentação | `post-autoridade.html` ou carrossel |

## Ideias de temas

- Bolepix: o que é, como funciona, por que ajuda quem hoje só oferece boleto (sem número sem confirmação).
- "Pagou por Pix, o boleto ainda vale?" (Não: o título é um só e é baixado no primeiro pagamento.)
- Bolepix na prática: do `POST` da cobrança ao webhook de pagamento.
- "Preciso reescrever meu sistema para aceitar Pix?" (Não.)
- Webhook explicado em um post.
- Boleto x Pix x Bolepix: quando usar cada um.
- Split para marketplaces.
- Régua de cobrança: lembrete certo, no canal certo.
- Conciliação automática: adeus planilha.
- Sandbox: teste antes de ir para produção.

## Redes sociais

- Instagram oficial: `@zenpay.digital`.
