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

- O que é: uma única cobrança com linha digitável de boleto registrado **e** QR Code Pix. O cliente escolhe como pagar; para o sistema de quem cobra, é uma cobrança só.
- Conteúdo deve destacar o Bolepix e explicar as vantagens para quem usa as APIs da ZenPay:
  - Emissão pela API
  - Webhook em cada evento, para conciliar sem planilha
  - Sandbox (ambiente de testes) e SDKs (bibliotecas prontas para programar a integração)
- **Confirmar com a equipe antes de publicar:**
  - Se o Bolepix é emitido em uma única requisição pelo mesmo endpoint de cobrança.
  - Se o Pix pago pelo QR do Bolepix liquida em D+0 (o site cita D+0 para Pix em geral).
  - O nome do campo na API (`"method": "bolepix"` nos modelos é ilustrativo).

> Para temas e mensagens vindos das páginas do site (Soluções, Régua com IA, Taxas, AutoZen, Blog), veja `conteudo-site.md`. Onde divergirem, o site publicado prevalece, exceto o Bolepix (ver aviso lá).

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

- Bolepix: o que é, como funciona, por que reduz inadimplência de quem só aceita boleto (sem número sem confirmação).
- "Preciso reescrever meu sistema para aceitar Pix?" (Não.)
- Webhook explicado em um post.
- Boleto x Pix x Bolepix: quando usar cada um.
- Split para marketplaces.
- Régua de cobrança: lembrete certo, no canal certo.
- Conciliação automática: adeus planilha.
- Sandbox: teste antes de ir para produção.

## Redes sociais

- Instagram oficial: `@zenpay.digital`.
