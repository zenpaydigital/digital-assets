---
name: zenpay-social-video
description: Padrões para vídeos da ZenPay em redes sociais (reels, shorts, TikTok, stories em vídeo, institucionais), com roteiro, legendas, trilha e locução nas vozes oficiais. Use ao criar, roteirizar ou editar vídeos da ZenPay ou do AutoZen.
---

# ZenPay — Vídeos

## Antes de criar
1. Siga a skill `zenpay-brand` (identidade e onde estão os recursos).
2. Para assunto, voz e mensagens, leia na skill irmã `zenpay-social`: `references/conteudo.md` e `references/conteudo-site.md` (em `../zenpay-social/` quando instaladas juntas).
3. Reaproveite o visual dos templates de `zenpay-social` (degradê azul, cards, Roboto Slab nos títulos) nos quadros de texto do vídeo.

## Especificações
- Vertical 1080×1920 (reels, shorts, stories, TikTok) · Horizontal 1920×1080 (YouTube, institucional).
- 30 fps · MP4 H.264 · áudio AAC 48 kHz.
- Duração: reels/shorts 15 a 45 s; institucional até 90 s.
- Área segura no vertical: 250px livres no topo e na base (interface do app).

## Estrutura
1. **Gancho (0 a 3 s)**: pergunta ou promessa em texto grande na tela.
2. **Desenvolvimento**: uma ideia por vídeo, cortes a cada 2 a 4 s.
3. **Fechamento (últimos 3 s)**: chamada (ex.: "Fale com o time: link na bio", `zenpay.com.br`) + logo.

## Legendas
Sempre legendar em pt-BR. Nunito Sans 600 para legenda corrida, Roboto Slab 700 para frases de destaque. Alto contraste, dentro da área segura, no máximo 2 linhas.

## Voz e áudio
- Locução: somente as vozes de `assets/voices/voices.json` (ElevenLabs, via `voice_id`).
- **Se a lista ainda estiver como `TODO`**, não escolha uma voz por conta própria: pergunte ao usuário qual usar e sugira registrá-la no `voices.json`.
- Trilha de `assets/audio/` (quando houver) cerca de 20 dB abaixo da locução.
- Locução no tom da marca: direta, sem exagero, ritmo natural.

## Entrega
1. Roteiro em tabela: cena · texto na tela · locução · duração.
2. Arquivo final `zenpay_<tema>_<formato>_<AAAAMMDD>.mp4`.
3. Legenda do post (gancho, 3 a 5 linhas, chamada, até 8 hashtags) e lista do que a equipe precisa confirmar antes de publicar.
