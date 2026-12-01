# Conteúdos do site zenpay.com.br (base para posts)

O site é a fonte pública de mensagens da marca. Use-o para escolher temas e manter o discurso alinhado. Páginas: Início, Soluções (`/services`), Régua de Cobrança com IA (`/regua`), Taxas e Tarifas (`/price`), AutoZen (`/autozen`), Quem somos (`/about`), Blog, Carreiras, Fale com um especialista (`/contact`), Criar conta (`/register`).

## Mensagens centrais (repetir com consistência)

- **"Seu sistema vira uma fintech."** (promessa principal) · "Integre uma vez. Receba para sempre."
- "API de pagamentos pronta para o seu negócio" · "Uma API. Boleto, Pix, Cartão, Régua e Antecipação."
- **Embedded Finance**: "Não somos banco. Somos o motor financeiro que plataformas, ERPs, marketplaces e fintechs usam para emitir cobranças, automatizar recebimentos e antecipar recebíveis."
- Público: fintechs, ERPs, marketplaces, SaaS, e-commerce, e gestores financeiros de PMEs.
- CTAs do site: "Criar conta grátis", "Ver demonstração", "Conhecer as soluções", "Começar integração", "Ativar régua com IA", "Fale com um especialista".

## Temas por página (ideias de posts)

### Soluções (`/services`)
- **Emissão de Boleto, Pix e Cartão em uma chamada de API**, conectada ao SPI e à CIP (Pix D+0, Boleto D+1 conforme o site).
- **Régua de cobrança com IA**, **Antecipação de recebíveis em D+1**, **Split para marketplaces**.
- Três pilares: *integração em uma tarde* (REST, Swagger, sandbox, SDKs), *conformidade e segurança* (PCI-DSS, LGPD, Banco Central), *webhooks e conciliação*.
- Citação institucional: "Transparência não é uma promessa; é a arquitetura. Taxas claras, SLA público, API documentada."

### Régua de Cobrança com IA (`/regua`)
- Tese: inadimplência quase nunca é falta de dinheiro; é falta de **cadência, canal e contexto**.
- Como funciona: sequência antes, no dia e após o vencimento; IA escolhe canal (e-mail, SMS, WhatsApp, voicebot) e horário por CPF; negociação com desconto/parcelamento dentro da política, fechada por link self-service; conciliação via webhook; prova de envio para auditoria.
- Perguntas reais do FAQ (ótimas para posts de Dúvidas): "Funciona se eu já tenho um gateway?" (sim, opera desacoplada); "A IA pode disparar mensagem errada?" (não: usa templates aprovados, a IA escolhe template e canal, não escreve texto livre); WhatsApp via Cloud API oficial da Meta, com opt-in/opt-out auditável (LGPD).
- Oferta: trial de 30 dias, setup em 10 minutos, sem cartão.

### Taxas e Tarifas (`/price`)
- Conceito: preço justo, **sem mensalidade obrigatória** no plano inicial, você paga pelo que processa. Pix (QR estático/dinâmico, conciliação por EndToEndId), Boleto (multa, juros e desconto configuráveis), Cartão (Visa, Master, Elo, Amex, Hiper; tokenização), Open Finance (ITP autorizado), Split, estornos sem custo.
- **Não publique valores/taxas nos posts** sem confirmação; direcione para a página.

### Open Finance, Pix Agendado, DDA, Pix Parcelado
- "Open Finance, DDA, Pix Agendado e novas modalidades antes que o mercado exija." Pagamentos automáticos com Pix Agendado confirmados por webhook; cobrança recorrente e parcelada por Pix ou cartão.

### Quem somos (`/about`)
- Valores: API de classe mundial, compliance e segurança, inovação contínua, transparência absoluta, responsabilidade. Foco em developers e fintechs. Feita no Recife.

### AutoZen (`/autozen`): produto para proteção veicular (associações)
- Sistema de gestão em dois frentes: **Portal do Gestor** (indicadores, cobranças, inadimplência, despesas e resultado por veículo) e **App do Associado** (iOS e Android).
- Destaques: **cadastro automatizado** (IA lê CNH e CRLV por OCR e preenche o formulário; campos de baixa confiança vão para conferência humana), **vistoria guiada pelo celular** com silhueta-guia, câmera ao vivo e pontuação de confiança (**prevenção a fraudes**), **cobrança recorrente por boleto e Pix** com baixa automática, LGPD.
- Use sempre o logo e o tom do AutoZen (`assets/logos/autozen/`), separado da identidade ZenPay.

### Blog (backlog de pautas já existentes)
Integração de Boleto e Pix em menos de um dia · Open Finance: o que muda para sua empresa · Transformar seu SaaS em plataforma financeira · Reduzir inadimplência com automação de cobrança · Pix Parcelado e antecipação · Split para marketplaces · Webhooks e conciliação · PCI-DSS e LGPD · Embedded Finance · Pix Agendado e DDA · Antecipação de recebíveis: como funciona e quando usar · Caso de ERP integrado.
Detalhes técnicos úteis (do guia de integração): autenticação por API Key, JSON em todos os endpoints, fluxo cliente → cobrança → boleto/QR Pix, webhooks assinados, responder HTTP 200 em < 5 s e processar de forma assíncrona, até 5 tentativas com backoff exponencial.

## Atenção antes de publicar

- **Números do site são pontos de partida, não fatos para reuso**: "reduza inadimplência em 40%", "34% em três meses", contadores de cobranças/empresas/uptime e dados de mercado (ex.: PMEs inadimplentes) precisam de confirmação e fonte da equipe.
- **Depoimentos do site** (nomes, cargos, empresas) não devem virar prova social em posts sem confirmação de que são reais e autorizados.
- **Bolepix** é produto confirmado, mas ainda não tem página no site: use `conteudo.md` como referência e direcione a chamada para `zenpay.com.br` ou "fale com o time".
- Prazos de liquidação (D+0/D+1) e regras do Pix dependem do caso; cite com cautela e como "conforme o site".
- Dados de clientes, contratos e tabelas internas **nunca** entram em posts.
